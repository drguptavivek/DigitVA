"""Merge snapshot files of instrument translation rows into the database.

A snapshot is a JSON object with a header and ``rows`` (``item_kind``,
``item_key``, ``field``, ``text``; ``locale`` and ``source`` per row or in the
header, the row's own value winning). Merging is re-runnable and never loses
work: human text (imported/edited) always wins over machine text, a stored human
row is never overwritten, and nothing is invented (no locale, no item).
Policy: docs/current-state/cli-reference.md ("merge-rows").
"""

import json
import logging
from collections import Counter
from datetime import UTC, datetime

import sqlalchemy as sa

from app import db
from app.models.mas_instrument_locales import (
    FIELD_CONSTRAINT_MESSAGE,
    FIELD_GUIDANCE,
    FIELD_HINT,
    FIELD_LABEL,
    ITEM_KIND_CHOICE,
    ITEM_KIND_QUESTION,
    SOURCE_EDITED,
    SOURCE_IMPORTED,
    SOURCE_MACHINE,
    MapInstrumentTranslations,
    MasInstrumentLocales,
)
from app.services.instrument_translation_service import (
    InstrumentTranslationError,
    reference_items,
    validate_translation_text,
)
from app.services.machine_translation_service import script_ok

log = logging.getLogger(__name__)

ITEM_KINDS = (ITEM_KIND_QUESTION, ITEM_KIND_CHOICE)
FIELDS = (FIELD_LABEL, FIELD_HINT, FIELD_GUIDANCE, FIELD_CONSTRAINT_MESSAGE)
SOURCES = (SOURCE_IMPORTED, SOURCE_EDITED, SOURCE_MACHINE)
HUMAN_SOURCES = (SOURCE_IMPORTED, SOURCE_EDITED)
OUTCOMES = (
    "added", "replaced_machine", "already", "kept_machine", "kept_human", "kept_human_conflict",
    "skipped_no_locale", "skipped_unknown_item", "skipped_empty",
    "skipped_english_copy", "skipped_mixed_script", "skipped_invalid",
    "skipped_human_unconfirmed",
)
HUMAN_UNCONFIRMED_REASON = "needs taken_from in the file and --accept-human"
CONFLICT_LIMIT = 20
ENGLISH_COPY_MIN_CHARS = 12  # shorter strings (Yes, numbers, codes) may be identical


def read_snapshot(path) -> list[dict]:
    """Rows of one snapshot file, each with locale, item_kind, item_key, field, text, source.

    ``taken_from`` is the header's origin label ("staging"), or "" when absent or
    not a non-empty string; a human row is only trusted when it is set.
    """
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    rows = data.get("rows") if isinstance(data, dict) else None
    if not rows:
        raise InstrumentTranslationError(f"{path}: the file has no rows.")
    taken_from = data.get("taken_from")
    taken_from = taken_from.strip() if isinstance(taken_from, str) else ""
    out = []
    for number, raw in enumerate(rows, start=1):
        locale = (raw.get("locale") or data.get("locale") or "").strip()
        source = raw.get("source") or data.get("source") or SOURCE_MACHINE
        where = f"{path}: row {number}"
        if not locale:
            raise InstrumentTranslationError(f"{where} has no locale.")
        if raw.get("item_kind") not in ITEM_KINDS:
            raise InstrumentTranslationError(f"{where} has item_kind {raw.get('item_kind')!r}.")
        if raw.get("field") not in FIELDS:
            raise InstrumentTranslationError(f"{where} has field {raw.get('field')!r}.")
        if source not in SOURCES:
            raise InstrumentTranslationError(f"{where} has source {source!r}.")
        if not raw.get("item_key"):
            raise InstrumentTranslationError(f"{where} has no item_key.")
        out.append({
            "locale": locale, "item_kind": raw["item_kind"], "item_key": raw["item_key"],
            "field": raw["field"], "text": raw.get("text") or "", "source": source,
            "taken_from": taken_from,
        })
    return out


def _is_machine(source) -> bool:
    return not source or source == SOURCE_MACHINE


def _verdict(row, stored, reference, known_locale, accept_human=False) -> str:
    """The outcome for one row against what is stored (None when no row)."""
    if not known_locale:
        return "skipped_no_locale"
    key = (row["item_kind"], row["item_key"], row["field"])
    english = reference.get(key)
    if english is None:
        return "skipped_unknown_item"
    text = row["text"].strip()
    if not text:
        return "skipped_empty"
    if text == english.strip() and len(text) > ENGLISH_COPY_MIN_CHARS:
        return "skipped_english_copy"
    if not script_ok(row["locale"], text):
        return "skipped_mixed_script"
    try:
        validate_translation_text(text, english)
    except InstrumentTranslationError:
        return "skipped_invalid"
    if stored is None:
        verdict = "added"
    # Same text as a stored machine draft still counts: a human has now vouched for it.
    elif (stored.text or "").strip() == text and not (
        _is_machine(stored.source) and row["source"] in HUMAN_SOURCES
    ):
        return "already"
    elif _is_machine(stored.source):
        verdict = "kept_machine" if row["source"] == SOURCE_MACHINE else "replaced_machine"
    elif row["source"] == SOURCE_MACHINE:
        return "kept_human"  # a machine draft never competes with stored human text
    else:
        return "kept_human_conflict"  # two different human texts
    # A human row is served at once, so it needs the file's origin and the operator's say-so.
    if verdict in ("added", "replaced_machine") and row["source"] in HUMAN_SOURCES and not (
        row.get("taken_from") and accept_human
    ):
        return "skipped_human_unconfirmed"
    return verdict


def merge_rows(instrument_code, rows, *, apply, now=None, actor_id=None, accept_human=False,
               files=()) -> dict:
    """Merge ``rows`` (from :func:`read_snapshot`) into the instrument's translations.

    One transaction, one query per locale; the caller commits. Without ``apply``
    nothing is written. A human row (imported/edited) is applied only with
    ``accept_human`` and a ``taken_from`` on the row; otherwise it is counted as
    ``skipped_human_unconfirmed``. ``actor_id`` becomes ``updated_by`` of every
    row written; ``files`` (base names) only go into the log line. Returns ``{"locales": {code: Counter-like dict},
    "conflicts": first 20, "conflict_total": n, "touched": [codes]}``.
    """
    instrument_code = instrument_code.strip().upper()
    now = now or datetime.now(UTC)
    reference = reference_items(instrument_code)
    locales = {
        loc.locale_code: loc
        for loc in db.session.scalars(
            sa.select(MasInstrumentLocales).where(
                MasInstrumentLocales.instrument_code == instrument_code
            )
        )
    }
    stored_by_locale: dict[str, dict] = {}
    counts: dict[str, Counter] = {}
    conflicts, conflict_total, touched = [], 0, set()
    for row in rows:
        code = row["locale"]
        if code in locales and code not in stored_by_locale:
            stored_by_locale[code] = {
                (r.item_kind, r.item_key, r.field): r
                for r in db.session.scalars(
                    sa.select(MapInstrumentTranslations).where(
                        MapInstrumentTranslations.instrument_code == instrument_code,
                        MapInstrumentTranslations.locale_code == code,
                    )
                )
            }
        key = (row["item_kind"], row["item_key"], row["field"])
        stored = stored_by_locale.get(code, {}).get(key)
        verdict = _verdict(row, stored, reference, code in locales, accept_human)
        counts.setdefault(code, Counter())[verdict] += 1
        if verdict == "kept_human_conflict":
            conflict_total += 1
            if len(conflicts) < CONFLICT_LIMIT:
                conflicts.append({
                    "locale": code, "item_key": row["item_key"], "field": row["field"],
                    "stored_source": stored.source,
                })
        if not apply or verdict not in ("added", "replaced_machine"):
            continue
        text = row["text"].strip()
        if stored is None:
            stored = MapInstrumentTranslations(
                instrument_code=instrument_code, locale_code=code,
                item_kind=row["item_kind"], item_key=row["item_key"], field=row["field"],
            )
            db.session.add(stored)
            stored_by_locale[code][key] = stored
        stored.text, stored.source, stored.updated_at = text, row["source"], now
        stored.updated_by = actor_id
        touched.add(code)
    for code in touched:
        locales[code].version = (locales[code].version or 0) + 1
        locales[code].updated_at = now
    if apply:
        db.session.flush()
    for code, n in sorted(counts.items()):
        if n["added"] or n["replaced_machine"]:  # counts only: no text, no emails
            log.info(
                "instrument translation merge | instrument=%s | locale=%s | %s | files=%s | actor=%s | mode=%s",
                instrument_code, code, ", ".join(f"{o}={n[o]}" for o in OUTCOMES if n[o]),
                ",".join(files), actor_id, "apply" if apply else "dry-run",
            )
    return {
        "locales": {c: {o: n[o] for o in OUTCOMES} for c, n in sorted(counts.items())},
        "conflicts": conflicts,
        "conflict_total": conflict_total,
        "touched": sorted(touched),
    }
