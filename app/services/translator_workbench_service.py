"""Translator Question-by-Question Revalidation Workbench service (digitva-gqp5t).

Unifies:
- Tracks 1–3 (WHO 2022 VA, Social Autopsy, DigitVA Layers) built in exact form
  order via :func:`app.services.instrument_translation_pdf.build_pdf_context`
  (with ``include_suggestions=False`` so pending district-staff suggestions
  never leak to translators), overlaid with raw editable text from
  ``map_instrument_translations`` and ``reference_items``.
- Track 4 (Home, Interview & Coding Screens) grouped cleanly via
  :mod:`app.services.ui_string_screens`.
- The Revalidation Ledger (``map_translation_reviews``) with automatic
  ``content_hash`` staleness detection.
- Deduplicated multi-model proposals (PROPOSED audit fixes + DB machine drafts +
  cached Flash / Argon / Sonnet AI proposals from ``map_translation_proposals``).
"""

from __future__ import annotations

import hashlib
import json
import threading
import urllib.parse
from collections import OrderedDict
from dataclasses import dataclass
from datetime import UTC, datetime

import sqlalchemy as sa
from flask import current_app

from app import db
from app.models.map_translation_reviews import (
    REVIEW_CONFIRMED,
    REVIEW_CORRECTED,
    REVIEW_FLAGGED,
    SCOPE_INSTRUMENT,
    SCOPE_UI_SCREEN,
    MapTranslationProposal,
    MapTranslationReview,
)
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
)
from app.models.mas_ui_string_override import MasUiStringOverride
from app.services import instrument_translation_pdf as pdf_svc
from app.services.authz.translators import translator_locales
from app.services.instrument_translation_pdf import (
    _display_text,
    build_pdf_context,
    is_rtl_locale,
    load_locale_provenance,
)
from app.services.instrument_translation_service import (
    BASE_INSTRUMENT_CODE,
    BASE_LOCALE,
    InstrumentTranslationError,
    _choice_list_counts,
    accept_machine_translation,
    get_locale,
    locale_status,
    reference_items,
    update_string,
)
from app.services.translation_proposal_service import (
    compute_source_hash,
    deduplicate_proposals,
    proposal_model_specs,
)
from app.services.ui_string_screens import list_ui_screens
from app.services.ui_string_service import (
    _PLACEHOLDER_RE,
    STATUS_MACHINE,
    UiStringError,
    _ui_dir,
    reviewable_locales,
    ui_languages_for_admin,
)
from app.services.ui_string_service import (
    accept as ui_accept,
)
from app.services.ui_string_service import (
    revert as ui_revert,
)
from app.services.ui_string_service import (
    set_override as ui_set_override,
)

TRACK_WHO = "who"
TRACK_SOCIAL_AUTOPSY = "social_autopsy"
TRACK_DIGITVA_LAYERS = "digitva_layers"
TRACK_APP_SCREENS = "app_screens"

INSTRUMENT_TRACKS = (TRACK_WHO, TRACK_SOCIAL_AUTOPSY, TRACK_DIGITVA_LAYERS)
ALL_TRACKS = (TRACK_WHO, TRACK_SOCIAL_AUTOPSY, TRACK_DIGITVA_LAYERS, TRACK_APP_SCREENS)

TRACK_TITLES = {
    TRACK_WHO: "WHO 2022 VA",
    TRACK_SOCIAL_AUTOPSY: "Social Autopsy",
    TRACK_DIGITVA_LAYERS: "DigitVA Layers",
    TRACK_APP_SCREENS: "Home, Interview & Coding Screens",
}

GOOGLE_TRANSLATE_URL = "https://translate.google.com/?sl=en&tl={tl}&text={text}&op=translate"
_MAX_GT_CHARS = 1500
_NOTE_MAX_CHARS = 500

_PROVIDER_DISPLAY_NAMES = {
    "openai": "OpenAI",
    "vertex": "Vertex AI",
    "anthropic": "Anthropic",
    "azure": "Azure",
}

_LOCALE_CACHE_MAX = 40
_LOCALE_DATASET_CACHE: OrderedDict[tuple, list[_IndexedItem]] = OrderedDict()
_LOCALE_CACHE_LOCK = threading.Lock()


def clear_workbench_cache() -> None:
    """Drop all cached locale datasets (useful in tests)."""
    with _LOCALE_CACHE_LOCK:
        _LOCALE_DATASET_CACHE.clear()


def _invalidate_locale_cache(instrument_code: str, locale_code: str) -> None:
    norm_inst = (instrument_code or BASE_INSTRUMENT_CODE).strip().upper()
    norm_loc = (locale_code or "").strip()
    with _LOCALE_CACHE_LOCK:
        stale_keys = [k for k in _LOCALE_DATASET_CACHE if k[0] == norm_inst and k[1] == norm_loc]
        for k in stale_keys:
            _LOCALE_DATASET_CACHE.pop(k, None)


def _ui_dist_mtimes(locale_code: str) -> tuple[int, ...]:
    try:
        ui_dir = _ui_dir()
    except Exception:  # noqa: BLE001
        return ()
    names = (
        "en.json",
        "theme-en.json",
        "form-en.json",
        f"{locale_code}.json",
        f"theme-{locale_code}.json",
        f"form-{locale_code}.json",
    )
    return tuple((ui_dir / n).stat().st_mtime_ns if (ui_dir / n).is_file() else 0 for n in names)


def _single_locale_fingerprints(instrument_code: str, locale_code: str) -> tuple[tuple, tuple, tuple]:
    inst_cnt, inst_max, inst_tlen, inst_slen = db.session.execute(
        sa.select(
            sa.func.count(),
            sa.func.max(MapInstrumentTranslations.updated_at),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MapInstrumentTranslations.text)), 0),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MapInstrumentTranslations.source)), 0),
        ).where(
            MapInstrumentTranslations.instrument_code == instrument_code,
            MapInstrumentTranslations.locale_code == locale_code,
        )
    ).one()
    rev_cnt, rev_max, rev_slen, rev_hlen = db.session.execute(
        sa.select(
            sa.func.count(),
            sa.func.max(MapTranslationReview.reviewed_at),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MapTranslationReview.status)), 0),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MapTranslationReview.content_hash)), 0),
        ).where(MapTranslationReview.locale_code == locale_code)
    ).one()
    ui_cnt, ui_max, ui_tlen, ui_slen = db.session.execute(
        sa.select(
            sa.func.count(),
            sa.func.max(MasUiStringOverride.updated_at),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MasUiStringOverride.text)), 0),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MasUiStringOverride.source)), 0),
        ).where(MasUiStringOverride.locale_code == locale_code)
    ).one()
    return (
        (int(inst_cnt or 0), inst_max.isoformat() if inst_max else "", int(inst_tlen or 0), int(inst_slen or 0)),
        (int(rev_cnt or 0), rev_max.isoformat() if rev_max else "", int(rev_slen or 0), int(rev_hlen or 0)),
        (int(ui_cnt or 0), ui_max.isoformat() if ui_max else "", int(ui_tlen or 0), int(ui_slen or 0)),
    )


def _bulk_locale_fingerprints(
    instrument_code: str, locale_codes: list[str]
) -> dict[str, tuple[tuple, tuple, tuple]]:
    if not locale_codes:
        return {}
    zero_fp = (0, "", 0, 0)
    inst_map: dict[str, tuple] = {}
    for lc, cnt, mx, tlen, slen in db.session.execute(
        sa.select(
            MapInstrumentTranslations.locale_code,
            sa.func.count(),
            sa.func.max(MapInstrumentTranslations.updated_at),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MapInstrumentTranslations.text)), 0),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MapInstrumentTranslations.source)), 0),
        )
        .where(
            MapInstrumentTranslations.instrument_code == instrument_code,
            MapInstrumentTranslations.locale_code.in_(locale_codes),
        )
        .group_by(MapInstrumentTranslations.locale_code)
    ).all():
        inst_map[lc] = (int(cnt or 0), mx.isoformat() if mx else "", int(tlen or 0), int(slen or 0))

    rev_map: dict[str, tuple] = {}
    for lc, cnt, mx, slen, hlen in db.session.execute(
        sa.select(
            MapTranslationReview.locale_code,
            sa.func.count(),
            sa.func.max(MapTranslationReview.reviewed_at),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MapTranslationReview.status)), 0),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MapTranslationReview.content_hash)), 0),
        )
        .where(MapTranslationReview.locale_code.in_(locale_codes))
        .group_by(MapTranslationReview.locale_code)
    ).all():
        rev_map[lc] = (int(cnt or 0), mx.isoformat() if mx else "", int(slen or 0), int(hlen or 0))

    ui_map: dict[str, tuple] = {}
    for lc, cnt, mx, tlen, slen in db.session.execute(
        sa.select(
            MasUiStringOverride.locale_code,
            sa.func.count(),
            sa.func.max(MasUiStringOverride.updated_at),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MasUiStringOverride.text)), 0),
            sa.func.coalesce(sa.func.sum(sa.func.octet_length(MasUiStringOverride.source)), 0),
        )
        .where(MasUiStringOverride.locale_code.in_(locale_codes))
        .group_by(MasUiStringOverride.locale_code)
    ).all():
        ui_map[lc] = (int(cnt or 0), mx.isoformat() if mx else "", int(tlen or 0), int(slen or 0))

    return {
        lc: (inst_map.get(lc, zero_fp), rev_map.get(lc, zero_fp), ui_map.get(lc, zero_fp))
        for lc in locale_codes
    }


def _format_provider_name(provider: str | None) -> str:
    clean = (provider or "").strip().lower()
    if not clean:
        return ""
    return _PROVIDER_DISPLAY_NAMES.get(clean, clean.capitalize())


def _format_draft_origin(prov: dict) -> str | None:
    provider = _format_provider_name(prov.get("draft_provider"))
    model = (prov.get("draft_model") or "").strip()
    if provider and model:
        return f"{provider} · {model}"
    return model or provider or None


def _google_translate_url(locale_code: str, english: str) -> str | None:
    plain = _display_text(english)
    if not plain:
        return None
    if len(plain) > _MAX_GT_CHARS:
        plain = plain[:_MAX_GT_CHARS] + "…"
    tl = urllib.parse.quote(locale_code.split("-")[0], safe="")
    txt = urllib.parse.quote(plain, safe="")
    return GOOGLE_TRANSLATE_URL.format(tl=tl, text=txt)


def _question_field_key(item_kind: str, item_key: str, field: str) -> str:
    return f"{item_kind}:{item_key}:{field}"


def _block_raw_fields(
    block,
    reference: dict[tuple[str, str, str], str],
    stored_map: dict[tuple[str, str, str], MapInstrumentTranslations],
) -> list[dict]:
    """Build ordered raw field descriptors for one QuestionBlock."""
    fields: list[dict] = []

    def _add_q_field(fld: str, fr, title: str, *, row_kind: str):
        if fr is None:
            return
        k = (ITEM_KIND_QUESTION, block.item_key, fld)
        en_raw = reference.get(k, fr.english or "")
        st = stored_map.get(k)
        pub_raw = st.text if (st and st.source in (SOURCE_IMPORTED, SOURCE_EDITED)) else None
        mach_raw = st.text if (st and st.source == SOURCE_MACHINE) else None
        fields.append({
            "field_key": _question_field_key(ITEM_KIND_QUESTION, block.item_key, fld),
            "item_kind": ITEM_KIND_QUESTION,
            "item_key": block.item_key,
            "field": fld,
            "row_kind": row_kind,
            "title": title,
            "code": None,
            "english": en_raw,
            "english_display": fr.english,
            "published": pub_raw,
            "machine": mach_raw,
            "source": st.source if st else None,
            "awaiting": fr.awaiting,
            "awaiting_badge": fr.awaiting_badge,
            "awaiting_source": fr.awaiting_source,
            "published_severity": fr.published_severity,
            "published_issues": list(fr.published_issues or ()),
            "awaiting_severity": fr.awaiting_severity,
            "awaiting_issues": list(fr.awaiting_issues or ()),
            "severity": fr.severity,
            "issues": list(fr.issues or ()),
            "is_shared_choice": False,
        })

    if not block.is_choice_list:
        _add_q_field(
            FIELD_LABEL,
            block.label,
            "Section Heading" if block.is_section else "Question Prompt",
            row_kind="section_label" if block.is_section else "prompt",
        )
        _add_q_field(FIELD_HINT, block.hint, "Hint / Interviewer Note", row_kind="hint")
        _add_q_field(
            FIELD_CONSTRAINT_MESSAGE,
            block.constraint_message,
            "Validation Error Message",
            row_kind="validation",
        )
        _add_q_field(FIELD_GUIDANCE, block.guidance, "Guidance Note", row_kind="guidance")

    if block.list_name:
        opt_idx = 0
        for left, right in block.option_pairs or ():
            for opt in (left, right):
                if opt is None:
                    continue
                opt_idx += 1
                ck = (ITEM_KIND_CHOICE, f"{block.list_name}/{opt.value}", FIELD_LABEL)
                en_raw = reference.get(ck, opt.english or "")
                st = stored_map.get(ck)
                pub_raw = st.text if (st and st.source in (SOURCE_IMPORTED, SOURCE_EDITED)) else None
                mach_raw = st.text if (st and st.source == SOURCE_MACHINE) else None
                fields.append({
                    "field_key": _question_field_key(ITEM_KIND_CHOICE, ck[1], FIELD_LABEL),
                    "item_kind": ITEM_KIND_CHOICE,
                    "item_key": ck[1],
                    "field": FIELD_LABEL,
                    "row_kind": "option",
                    "title": f"Option {opt_idx}",
                    "code": opt.value,
                    "english": en_raw,
                    "english_display": opt.english,
                    "published": pub_raw,
                    "machine": mach_raw,
                    "source": st.source if st else None,
                    "awaiting": opt.awaiting,
                    "awaiting_badge": opt.awaiting_badge,
                    "awaiting_source": opt.awaiting_source,
                    "published_severity": opt.published_severity,
                    "published_issues": list(opt.published_issues or ()),
                    "awaiting_severity": opt.awaiting_severity,
                    "awaiting_issues": list(opt.awaiting_issues or ()),
                    "severity": opt.severity,
                    "issues": list(opt.issues or ()),
                    "is_shared_choice": True,
                })
    return fields


def compute_question_hash(fields: list[dict]) -> str:
    """Hash current stored texts + sources of a question's editable fields."""
    payload = [
        [f["field_key"], f.get("source") or "", f.get("published") or "", f.get("machine") or ""]
        for f in sorted(fields, key=lambda item: item["field_key"])
    ]
    return hashlib.sha256(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


def compute_screen_hash(rows: list[dict]) -> str:
    """Hash current stored/bundled texts + sources of a Track 4 screen's strings."""
    payload = [
        [r["key"], r.get("status") or "", r.get("live") or "", r.get("machine") or ""]
        for r in sorted(rows, key=lambda item: item["key"])
    ]
    return hashlib.sha256(
        json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


@dataclass
class _IndexedItem:
    track: str
    scope_type: str
    scope_code: str
    section_code: str
    section_title: str
    section_collapsible: bool
    item_key: str
    title: str
    content_hash: str
    review_status: str  # confirmed | corrected | flagged | pending | stale
    raw_review_status: str | None
    is_stale: bool
    note: str | None
    reviewed_at: str | None
    max_severity: str | None
    issue_count: int
    has_proposed: bool
    has_machine: bool
    block: object | None = None
    fields: list[dict] | None = None
    screen: dict | None = None


def _effective_review_state(
    review: MapTranslationReview | None, live_hash: str
) -> tuple[str, str | None, bool]:
    if review is None:
        return "pending", None, False
    if review.status in (REVIEW_CONFIRMED, REVIEW_CORRECTED) and review.content_hash != live_hash:
        return "stale", review.status, True
    return review.status, review.status, False


def _load_locale_dataset(
    instrument_code: str,
    locale_code: str,
    *,
    precomputed_fp: tuple[tuple, tuple, tuple] | None = None,
    precomputed_has_instrument: bool | None = None,
):
    """Build (or return cached) ordered Tracks 1–4 items and review status for one locale."""
    instrument_code = (instrument_code or BASE_INSTRUMENT_CODE).strip().upper()
    locale_code = (locale_code or "").strip()
    if locale_code == BASE_LOCALE:
        raise InstrumentTranslationError(f"{BASE_LOCALE!r} is the base English reference.")

    if precomputed_has_instrument is None:
        loc_row = get_locale(instrument_code, locale_code)
        has_instrument = loc_row is not None
    else:
        loc_row = None
        has_instrument = precomputed_has_instrument

    inst_fp, rev_fp, ui_fp = (
        precomputed_fp
        if precomputed_fp is not None
        else _single_locale_fingerprints(instrument_code, locale_code)
    )
    try:
        is_ui_reviewable = locale_code in set(reviewable_locales())
    except Exception:  # noqa: BLE001
        is_ui_reviewable = False
    cache_key = (
        instrument_code,
        locale_code,
        has_instrument,
        is_ui_reviewable,
        inst_fp,
        rev_fp,
        ui_fp,
        str(current_app.config.get("SQLALCHEMY_DATABASE_URI") or ""),
        str(current_app.config.get("EXPO_CLIENT_DIST") or ""),
        _ui_dist_mtimes(locale_code),
        str(pdf_svc.LINGUISTIC_VALIDATION_DIR),
        str(pdf_svc.PROVENANCE_PATH),
        str(pdf_svc.SITE_CORRECTIONS_PATH),
        pdf_svc._audit_file_mtimes(locale_code),
    )

    with _LOCALE_CACHE_LOCK:
        cached = _LOCALE_DATASET_CACHE.get(cache_key)
        if cached is not None:
            _LOCALE_DATASET_CACHE.move_to_end(cache_key)
            return loc_row, cached

    reviews: dict[tuple[str, str, str], MapTranslationReview] = {
        (r.scope_type, r.scope_code, r.item_key): r
        for r in db.session.scalars(
            sa.select(MapTranslationReview).where(MapTranslationReview.locale_code == locale_code)
        )
    }

    items: list[_IndexedItem] = []

    if has_instrument:
        reference = reference_items(instrument_code)
        stored_map: dict[tuple[str, str, str], MapInstrumentTranslations] = {
            (r.item_kind, r.item_key, r.field): r
            for r in db.session.scalars(
                sa.select(MapInstrumentTranslations).where(
                    MapInstrumentTranslations.instrument_code == instrument_code,
                    MapInstrumentTranslations.locale_code == locale_code,
                )
            )
        }
        ctx = build_pdf_context(
            instrument_code,
            locale_code,
            version="review",
            include_guidance=True,
            highlight_issues=True,
            include_suggestions=False,
            stored_map=stored_map,
        )
        for part in ctx["parts"]:
            for sg in part.sections:
                for blk in sg.blocks:
                    fields = _block_raw_fields(blk, reference, stored_map)
                    if not fields:
                        continue
                    live_hash = compute_question_hash(fields)
                    rev = reviews.get((SCOPE_INSTRUMENT, instrument_code, blk.item_key))
                    eff_status, raw_status, is_stale = _effective_review_state(rev, live_hash)
                    issue_count = sum(1 for f in fields if f["severity"] or f["published_issues"])
                    has_proposed = any(f["awaiting_badge"] == "AUDIT" for f in fields)
                    has_machine = any(f["source"] == SOURCE_MACHINE for f in fields)
                    en_short = (
                        (blk.label.english if blk.label else "")
                        or (f"{blk.item_key} choice list")
                    )
                    items.append(
                        _IndexedItem(
                            track=part.code,
                            scope_type=SCOPE_INSTRUMENT,
                            scope_code=instrument_code,
                            section_code=sg.code,
                            section_title=sg.title,
                            section_collapsible=False,
                            item_key=blk.item_key,
                            title=en_short,
                            content_hash=live_hash,
                            review_status=eff_status,
                            raw_review_status=raw_status,
                            is_stale=is_stale,
                            note=rev.note if rev else None,
                            reviewed_at=rev.reviewed_at.isoformat() if (rev and rev.reviewed_at) else None,
                            max_severity=blk.max_severity,
                            issue_count=issue_count,
                            has_proposed=has_proposed,
                            has_machine=has_machine,
                            block=blk,
                            fields=fields,
                        )
                    )

    ui_screens = list_ui_screens(locale_code)
    for screen in ui_screens:
        rows = screen["rows"]
        live_hash = compute_screen_hash(rows)
        rev = reviews.get((SCOPE_UI_SCREEN, "expo", screen["screen_id"]))
        eff_status, raw_status, is_stale = _effective_review_state(rev, live_hash)
        missing_n = sum(1 for r in rows if r["status"] in ("missing", STATUS_MACHINE))
        has_machine = any(r["status"] == STATUS_MACHINE for r in rows)
        items.append(
            _IndexedItem(
                track=TRACK_APP_SCREENS,
                scope_type=SCOPE_UI_SCREEN,
                scope_code="expo",
                section_code=screen["group_id"],
                section_title=screen["group_title"],
                section_collapsible=bool(screen["collapsible"]),
                item_key=screen["screen_id"],
                title=screen["title"],
                content_hash=live_hash,
                review_status=eff_status,
                raw_review_status=raw_status,
                is_stale=is_stale,
                note=rev.note if rev else None,
                reviewed_at=rev.reviewed_at.isoformat() if (rev and rev.reviewed_at) else None,
                max_severity="high" if missing_n else None,
                issue_count=missing_n,
                has_proposed=False,
                has_machine=has_machine,
                screen=screen,
            )
        )

    if not has_instrument and not ui_screens:
        raise InstrumentTranslationError(
            f"No questionnaire or UI strings exist for {locale_code!r}."
        )

    with _LOCALE_CACHE_LOCK:
        _LOCALE_DATASET_CACHE[cache_key] = items
        _LOCALE_DATASET_CACHE.move_to_end(cache_key)
        while len(_LOCALE_DATASET_CACHE) > _LOCALE_CACHE_MAX:
            _LOCALE_DATASET_CACHE.popitem(last=False)

    return loc_row, items


def build_item_fields_for_proposals(
    instrument_code: str, locale_code: str, item_key: str
) -> list[dict]:
    """Return raw field list of a single instrument item for AI proposal generation."""
    _ = _choice_list_counts(instrument_code)
    _, items = _load_locale_dataset(instrument_code, locale_code)
    for it in items:
        if it.scope_type == SCOPE_INSTRUMENT and it.item_key == item_key and it.fields:
            return [dict(f) for f in it.fields]
    return []


def _summarize_items(items: list[_IndexedItem]) -> dict:
    total = len(items)
    confirmed = sum(1 for i in items if i.review_status == REVIEW_CONFIRMED)
    corrected = sum(1 for i in items if i.review_status == REVIEW_CORRECTED)
    flagged = sum(1 for i in items if i.review_status == REVIEW_FLAGGED)
    stale = sum(1 for i in items if i.review_status == "stale")
    reviewed = confirmed + corrected
    pending = total - reviewed - flagged
    issues = sum(1 for i in items if i.issue_count > 0 or i.has_proposed or i.has_machine)
    next_pending = next(
        ({"track": i.track, "item_key": i.item_key} for i in items if i.review_status in ("pending", "stale")),
        None,
    )
    next_issue = next(
        (
            {"track": i.track, "item_key": i.item_key}
            for i in items
            if (i.issue_count > 0 or i.has_proposed or i.has_machine)
            and i.review_status not in (REVIEW_CONFIRMED, REVIEW_CORRECTED)
        ),
        None,
    )
    return {
        "total": total,
        "reviewed": reviewed,
        "confirmed": confirmed,
        "corrected": corrected,
        "flagged": flagged,
        "stale": stale,
        "pending": pending,
        "issues": issues,
        "next_pending": next_pending,
        "next_issue": next_issue or next_pending,
    }


def workbench_hub_summary(user, instrument_code: str = BASE_INSTRUMENT_CODE) -> dict:
    """Return progress cards across all locales this user may translate."""
    instrument_code = (instrument_code or BASE_INSTRUMENT_CODE).strip().upper()
    is_admin = bool(user.is_admin())
    assigned = None if is_admin else set(translator_locales(user))

    inst_by_code = {
        row["locale_code"]: row
        for row in locale_status(instrument_code)
    }
    ui_by_code = {row["locale"]: row for row in ui_languages_for_admin()}
    try:
        ui_available = set(reviewable_locales())
    except Exception:  # noqa: BLE001
        ui_available = set()

    all_codes = sorted((set(inst_by_code) | ui_available | set(ui_by_code)) - {BASE_LOCALE})
    if assigned is not None:
        all_codes = [c for c in all_codes if c in assigned]

    fp_by_code = _bulk_locale_fingerprints(instrument_code, all_codes)

    cards = []
    for code in all_codes:
        inst = inst_by_code.get(code)
        ui_lang = ui_by_code.get(code)
        try:
            _, items = _load_locale_dataset(
                instrument_code,
                code,
                precomputed_fp=fp_by_code.get(code),
                precomputed_has_instrument=(inst is not None),
            )
        except InstrumentTranslationError:
            continue
        overall = _summarize_items(items)
        tracks = {}
        for trk in ALL_TRACKS:
            trk_items = [i for i in items if i.track == trk]
            if trk_items:
                tracks[trk] = {**_summarize_items(trk_items), "title": TRACK_TITLES[trk]}

        cards.append({
            "locale_code": code,
            "language_name": (
                (inst or {}).get("language_name")
                or (ui_lang or {}).get("native_name")
                or code
            ),
            "direction": "rtl" if (is_rtl_locale(code) or (ui_lang or {}).get("direction") == "rtl") else "ltr",
            "instrument": inst,
            "ui_language": ui_lang,
            "has_ui_strings": TRACK_APP_SCREENS in tracks,
            "overall": overall,
            "tracks": tracks,
        })

    return {
        "instrument_code": instrument_code,
        "is_admin": is_admin,
        "locales": cards,
    }


def locale_outline(instrument_code: str, locale_code: str) -> dict:
    """Return lightweight 4-track navigation tree + counts for the sidebar."""
    loc_row, items = _load_locale_dataset(instrument_code, locale_code)
    ui_by_code = {row["locale"]: row for row in ui_languages_for_admin()}
    ui_lang = ui_by_code.get(locale_code)

    tracks_out = []
    for trk in ALL_TRACKS:
        trk_items = [i for i in items if i.track == trk]
        if not trk_items:
            continue
        sections_map: dict[str, dict] = {}
        for item in trk_items:
            sec = sections_map.get(item.section_code)
            if sec is None:
                sec = {
                    "code": item.section_code,
                    "title": item.section_title,
                    "collapsible": item.section_collapsible,
                    "items": [],
                    "reviewed": 0,
                    "pending": 0,
                    "flagged": 0,
                    "issues": 0,
                }
                sections_map[item.section_code] = sec
            sec["items"].append({
                "item_key": item.item_key,
                "title": item.title[:90],
                "review_status": item.review_status,
                "max_severity": item.max_severity,
                "issue_count": item.issue_count,
                "has_proposed": item.has_proposed,
                "has_machine": item.has_machine,
            })
            if item.review_status in (REVIEW_CONFIRMED, REVIEW_CORRECTED):
                sec["reviewed"] += 1
            elif item.review_status == REVIEW_FLAGGED:
                sec["flagged"] += 1
            else:
                sec["pending"] += 1
            if item.issue_count or item.has_proposed or item.has_machine:
                sec["issues"] += 1
        tracks_out.append({
            "track": trk,
            "title": TRACK_TITLES[trk],
            "summary": _summarize_items(trk_items),
            "sections": list(sections_map.values()),
        })

    return {
        "instrument_code": instrument_code,
        "locale_code": locale_code,
        "language_name": (
            (loc_row.language_name if loc_row else None)
            or (ui_lang or {}).get("native_name")
            or locale_code
        ),
        "direction": "rtl" if (is_rtl_locale(locale_code) or (ui_lang or {}).get("direction") == "rtl") else "ltr",
        "lifecycle_state": loc_row.lifecycle_state if loc_row else None,
        "is_active": bool(loc_row.is_active) if loc_row else False,
        "version": loc_row.version if loc_row else None,
        "overall": _summarize_items(items),
        "tracks": tracks_out,
        "models": proposal_model_specs(),
    }


def _cached_proposals_map(
    scope_type: str,
    scope_code: str,
    locale_code: str,
    item_key: str,
    expected_source_hash: str,
) -> dict[str, list[dict]]:
    specs = proposal_model_specs()
    specs_by_key = {s["model_key"]: s for s in specs}
    order_index = {s["model_key"]: idx for idx, s in enumerate(specs)}
    rows = db.session.scalars(
        sa.select(MapTranslationProposal).where(
            MapTranslationProposal.scope_type == scope_type,
            MapTranslationProposal.scope_code == scope_code,
            MapTranslationProposal.locale_code == locale_code,
            MapTranslationProposal.item_key == item_key,
            MapTranslationProposal.source_hash == expected_source_hash,
        )
    ).all()
    rows = sorted(rows, key=lambda r: (order_index.get(r.model_key, 999), r.model_key))
    out: dict[str, list[dict]] = {}
    for row in rows:
        spec = specs_by_key.get(row.model_key)
        label = spec["label"] if spec else row.model_key.capitalize()
        prov_name = _format_provider_name(row.provider)
        model_id = (row.model_id or "").strip() or None
        detail_parts = [p for p in (prov_name, model_id, "Unvalidated") if p]
        out.setdefault(row.field_key, []).append({
            "model_key": row.model_key,
            "label": label,
            "kind": "ai",
            "text": row.proposed_text,
            "provider": row.provider,
            "model_id": model_id,
            "validated": False,
            "stage_label": "Unvalidated AI Proposal",
            "provenance_detail": " · ".join(detail_parts),
        })
    return out


def get_workbench_item(
    instrument_code: str,
    locale_code: str,
    *,
    track: str | None = None,
    item_key: str | None = None,
) -> dict:
    """Build the full 3-column payload for one question or Track 4 screen."""
    loc_row, items = _load_locale_dataset(instrument_code, locale_code)
    if not items:
        raise InstrumentTranslationError("No items available to review.")

    chosen_idx = None
    if item_key:
        for idx, it in enumerate(items):
            if it.item_key == item_key and (not track or it.track == track):
                chosen_idx = idx
                break
    if chosen_idx is None and track:
        for idx, it in enumerate(items):
            if it.track == track and it.review_status in ("pending", "stale"):
                chosen_idx = idx
                break
        if chosen_idx is None:
            for idx, it in enumerate(items):
                if it.track == track:
                    chosen_idx = idx
                    break
    if chosen_idx is None:
        chosen_idx = next(
            (idx for idx, it in enumerate(items) if it.review_status in ("pending", "stale")),
            0,
        )

    item = items[chosen_idx]
    prev_ref = (
        {"track": items[chosen_idx - 1].track, "item_key": items[chosen_idx - 1].item_key}
        if chosen_idx > 0
        else None
    )
    next_ref = (
        {"track": items[chosen_idx + 1].track, "item_key": items[chosen_idx + 1].item_key}
        if chosen_idx + 1 < len(items)
        else None
    )
    next_pending = next(
        (
            {"track": it.track, "item_key": it.item_key}
            for it in items[chosen_idx + 1 :]
            if it.review_status in ("pending", "stale")
        ),
        None,
    ) or next(
        (
            {"track": it.track, "item_key": it.item_key}
            for it in items[:chosen_idx]
            if it.review_status in ("pending", "stale")
        ),
        None,
    )

    if item.scope_type == SCOPE_INSTRUMENT:
        src_hash = compute_source_hash(
            [(f["field_key"], f["english"]) for f in item.fields if f["english"].strip()]
        )
        ai_by_field = _cached_proposals_map(
            SCOPE_INSTRUMENT, instrument_code, locale_code, item.item_key, src_hash
        )
        list_counts: dict[str, int] = {}
        for it in items:
            if (
                it.scope_type == SCOPE_INSTRUMENT
                and it.block is not None
                and it.block.list_name
                and not it.block.is_choice_list
            ):
                ln = it.block.list_name
                list_counts[ln] = list_counts.get(ln, 0) + 1
        blk = item.block
        shared_count = list_counts.get(blk.list_name, 0) if (blk and blk.list_name) else 0
        shared_info = None
        if blk and blk.list_name and not blk.is_choice_list and shared_count > 1:
            shared_info = {
                "list_name": blk.list_name,
                "shared_with": shared_count,
                "collapsed_by_default": True,
            }

        prov = load_locale_provenance(locale_code)
        draft_origin = _format_draft_origin(prov)
        val_models = (prov.get("validation_models") or "").strip() or None
        rows_out = []
        has_unreviewed_machine = False
        has_missing_label = False
        for f in item.fields:
            fkey = f["field_key"]
            live_text = f["published"]
            if f["source"] == SOURCE_MACHINE:
                has_unreviewed_machine = True
            if f["row_kind"] in ("prompt", "section_label") and not (live_text or f["machine"] or "").strip():
                has_missing_label = True

            candidates = []
            if f["awaiting_badge"] in ("AUDIT", "MACHINE·FIX") and f["awaiting"]:
                if f.get("awaiting_source") == "site_correction":
                    candidates.append({
                        "model_key": "audit",
                        "label": "PROPOSED",
                        "kind": "audit",
                        "text": f["awaiting"],
                        "provider": "site",
                        "model_id": None,
                        "validated": True,
                        "stage_label": "Site Review Correction",
                        "provenance_detail": "Site Review Workbook (Human)",
                    })
                else:
                    audit_label = "PROPOSED" if f["awaiting_badge"] == "AUDIT" else "4-Stage Fix"
                    candidates.append({
                        "model_key": "audit",
                        "label": audit_label,
                        "kind": "audit",
                        "text": f["awaiting"],
                        "provider": "4stage",
                        "model_id": val_models,
                        "validated": True,
                        "stage_label": "4-Stage Blind BT Fix",
                        "provenance_detail": (
                            f"4-Stage Blind BT · {val_models}" if val_models else "4-Stage Blind BT Validated"
                        ),
                    })
            candidates.extend(ai_by_field.get(fkey, ()))
            machine_validated = False
            machine_prov_detail = None
            if f["machine"]:
                is_fixed_verified = f["awaiting_badge"] == "MACHINE·VERIFIED"
                is_pass_verified = f["awaiting_badge"] == "MACHINE" and bool(prov.get("validated_4stage"))
                machine_validated = bool(is_fixed_verified or is_pass_verified)
                if machine_validated:
                    m_label = "4-Stage Validated (Fixed)" if is_fixed_verified else "4-Stage Validated (Passed)"
                    m_stage = (
                        "4-Stage Blind BT Validated (Fixed)"
                        if is_fixed_verified
                        else "4-Stage Blind BT Validated (Passed)"
                    )
                    parts = []
                    if draft_origin:
                        parts.append(f"Drafted: {draft_origin}")
                    if val_models:
                        parts.append(f"Validated: {val_models}")
                    machine_prov_detail = " · ".join(parts) or m_stage
                    candidates.append({
                        "model_key": "machine_verified",
                        "label": m_label,
                        "kind": "machine_verified",
                        "text": f["machine"],
                        "provider": prov.get("draft_provider"),
                        "model_id": val_models or prov.get("draft_model"),
                        "validated": True,
                        "stage_label": m_stage,
                        "provenance_detail": machine_prov_detail,
                    })
                else:
                    machine_prov_detail = (
                        f"Drafted: {draft_origin} · Unvalidated" if draft_origin else "Unvalidated machine draft"
                    )
                    candidates.append({
                        "model_key": "machine",
                        "label": "Raw Machine Draft",
                        "kind": "machine",
                        "text": f["machine"],
                        "provider": prov.get("draft_provider"),
                        "model_id": prov.get("draft_model"),
                        "validated": False,
                        "stage_label": "Unvalidated Machine Draft",
                        "provenance_detail": machine_prov_detail,
                    })
            initial_final = f["published"] if f["published"] is not None else (f["machine"] or "")
            rows_out.append({
                "field_key": fkey,
                "row_kind": f["row_kind"],
                "title": f["title"],
                "code": f["code"],
                "english": f["english"],
                "english_display": f["english_display"],
                "live": live_text,
                "machine": f["machine"],
                "machine_validated": machine_validated,
                "machine_provenance": machine_prov_detail,
                "source": f["source"],
                "initial_final": initial_final,
                "published_severity": f["published_severity"],
                "published_issues": f["published_issues"],
                "awaiting_severity": f["awaiting_severity"],
                "awaiting_issues": f["awaiting_issues"],
                "proposals": deduplicate_proposals(candidates, live_text),
                "placeholders": [],
                "google_translate_url": _google_translate_url(locale_code, f["english"]),
                "is_shared_choice": f["is_shared_choice"],
                "revertable": False,
            })

        ui_by_code = {row["locale"]: row for row in ui_languages_for_admin()}
        ui_lang = ui_by_code.get(locale_code)
        return {
            "instrument_code": instrument_code,
            "locale_code": locale_code,
            "locale_provenance": prov,
            "direction": "rtl" if (is_rtl_locale(locale_code) or (ui_lang or {}).get("direction") == "rtl") else "ltr",
            "track": item.track,
            "track_title": TRACK_TITLES[item.track],
            "scope_type": item.scope_type,
            "scope_code": item.scope_code,
            "section_code": item.section_code,
            "section_title": item.section_title,
            "section_path": list(blk.section_path) if blk else [],
            "extensions": list(blk.extensions) if blk else [],
            "item_key": item.item_key,
            "title": item.title,
            "subtitle": None,
            "index": chosen_idx + 1,
            "total_in_locale": len(items),
            "review_status": item.review_status,
            "raw_review_status": item.raw_review_status,
            "is_stale": item.is_stale,
            "note": item.note or "",
            "reviewed_at": item.reviewed_at,
            "can_confirm_ok": not (has_unreviewed_machine or has_missing_label),
            "confirm_block_reason": (
                "Accept or edit the machine draft before confirming OK."
                if has_unreviewed_machine
                else ("Enter a translation for the question prompt first." if has_missing_label else None)
            ),
            "shared_list": shared_info,
            "rows": rows_out,
            "prev_item": prev_ref,
            "next_item": next_ref,
            "next_pending_item": next_pending,
            "models": proposal_model_specs(),
            "overall": _summarize_items(items),
        }

    # Track 4: UI Screen
    screen = item.screen
    src_hash = compute_source_hash(
        [(r["key"], r["english"]) for r in screen["rows"] if str(r["english"]).strip()]
    )
    ai_by_field = _cached_proposals_map(
        SCOPE_UI_SCREEN, "expo", locale_code, item.item_key, src_hash
    )
    rows_out = []
    has_unreviewed_machine = False
    for r in screen["rows"]:
        key = r["key"]
        live_text = r["live"]
        if r["status"] == STATUS_MACHINE:
            has_unreviewed_machine = True
        candidates = list(ai_by_field.get(key, ()))
        if r["machine"]:
            candidates.append({
                "model_key": "machine",
                "label": "Raw Machine Draft",
                "kind": "machine",
                "text": r["machine"],
                "provider": None,
                "model_id": None,
                "validated": False,
                "stage_label": "Unvalidated Machine Draft",
                "provenance_detail": "Unvalidated UI machine draft",
            })
        initial_final = (
            r["corrected"]
            if r["corrected"] is not None
            else (r["machine"] if r["status"] == STATUS_MACHINE else (r["bundled"] or ""))
        )
        rows_out.append({
            "field_key": key,
            "row_kind": "ui_string",
            "title": key,
            "code": key,
            "english": r["english"],
            "english_display": r["english"],
            "live": live_text,
            "machine": r["machine"],
            "machine_validated": False,
            "machine_provenance": "Unvalidated UI machine draft" if r["machine"] else None,
            "source": r["source"],
            "status": r["status"],
            "initial_final": initial_final,
            "published_severity": "missing" if r["status"] == "missing" else ("draft" if r["status"] == STATUS_MACHINE else None),
            "published_issues": (
                ["[MISSING] Not translated yet"] if r["status"] == "missing"
                else (["[MACHINE_DRAFT] Awaiting acceptance"] if r["status"] == STATUS_MACHINE else [])
            ),
            "awaiting_severity": None,
            "awaiting_issues": [],
            "proposals": deduplicate_proposals(candidates, live_text),
            "placeholders": sorted(_PLACEHOLDER_RE.findall(r["english"])),
            "google_translate_url": _google_translate_url(locale_code, r["english"]),
            "is_shared_choice": False,
            "revertable": r["corrected"] is not None,
        })

    ui_by_code = {row["locale"]: row for row in ui_languages_for_admin()}
    ui_lang = ui_by_code.get(locale_code)
    direction = "rtl" if (is_rtl_locale(locale_code) or (ui_lang or {}).get("direction") == "rtl") else "ltr"

    return {
        "instrument_code": instrument_code,
        "locale_code": locale_code,
        "direction": direction,
        "track": TRACK_APP_SCREENS,
        "track_title": TRACK_TITLES[TRACK_APP_SCREENS],
        "scope_type": SCOPE_UI_SCREEN,
        "scope_code": "expo",
        "section_code": screen["group_id"],
        "section_title": screen["group_title"],
        "section_path": [screen["group_title"], screen["title"]],
        "extensions": [],
        "item_key": screen["screen_id"],
        "title": screen["title"],
        "subtitle": screen["subtitle"],
        "index": chosen_idx + 1,
        "total_in_locale": len(items),
        "review_status": item.review_status,
        "raw_review_status": item.raw_review_status,
        "is_stale": item.is_stale,
        "note": item.note or "",
        "reviewed_at": item.reviewed_at,
        "can_confirm_ok": not has_unreviewed_machine,
        "confirm_block_reason": (
            "Save or accept remaining machine drafts on this screen before confirming OK."
            if has_unreviewed_machine
            else None
        ),
        "shared_list": None,
        "rows": rows_out,
        "prev_item": prev_ref,
        "next_item": next_ref,
        "next_pending_item": next_pending,
        "models": proposal_model_specs(),
        "overall": _summarize_items(items),
    }


def _upsert_review(
    *,
    scope_type: str,
    scope_code: str,
    locale_code: str,
    item_key: str,
    status: str,
    content_hash: str,
    note: str | None,
    actor_id,
) -> None:
    rev = db.session.get(
        MapTranslationReview,
        (scope_type, scope_code, locale_code, item_key),
    )
    if rev is None:
        rev = MapTranslationReview(
            scope_type=scope_type,
            scope_code=scope_code,
            locale_code=locale_code,
            item_key=item_key,
        )
        db.session.add(rev)
    rev.status = status
    rev.content_hash = content_hash
    rev.note = (note or "").strip()[:_NOTE_MAX_CHARS] or None
    rev.reviewed_by_user_id = actor_id
    rev.reviewed_at = datetime.now(UTC)


def submit_workbench_review(
    instrument_code: str,
    locale_code: str,
    *,
    track: str,
    item_key: str,
    action: str,
    edits: dict[str, str] | None = None,
    accept_fields: list[str] | None = None,
    revert_fields: list[str] | None = None,
    note: str | None = None,
    actor_id=None,
) -> dict:
    """Record ``confirm``, ``save`` (atomic multi-field save), or ``flag`` on an item."""
    if action not in ("confirm", "save", "flag"):
        raise InstrumentTranslationError("action must be 'confirm', 'save', or 'flag'.")

    _, items = _load_locale_dataset(instrument_code, locale_code)
    target = next((it for it in items if it.track == track and it.item_key == item_key), None)
    if target is None:
        raise InstrumentTranslationError(f"Unknown item {item_key!r} in track {track!r}.")

    now_edits = edits or {}
    now_accept = set(accept_fields or ())
    now_revert = set(revert_fields or ())

    if action == "confirm":
        if target.scope_type == SCOPE_INSTRUMENT:
            unreviewed_machine = any(
                f["source"] == SOURCE_MACHINE
                for f in target.fields
            )
            missing_label = any(
                f["row_kind"] in ("prompt", "section_label")
                and not (f["published"] or f["machine"] or "").strip()
                for f in target.fields
            )
            if unreviewed_machine or missing_label:
                raise InstrumentTranslationError(
                    "Accept or edit pending machine drafts and ensure the prompt is translated before confirming OK."
                )
        else:
            if any(r["status"] == STATUS_MACHINE for r in target.screen["rows"]):
                raise InstrumentTranslationError(
                    "Accept or save pending machine drafts on this screen before confirming OK."
                )
        _upsert_review(
            scope_type=target.scope_type,
            scope_code=target.scope_code,
            locale_code=locale_code,
            item_key=target.item_key,
            status=REVIEW_CONFIRMED,
            content_hash=target.content_hash,
            note=note,
            actor_id=actor_id,
        )
        db.session.flush()
        return {"status": REVIEW_CONFIRMED, "item_key": item_key}

    if action == "flag":
        _upsert_review(
            scope_type=target.scope_type,
            scope_code=target.scope_code,
            locale_code=locale_code,
            item_key=target.item_key,
            status=REVIEW_FLAGGED,
            content_hash=target.content_hash,
            note=note,
            actor_id=actor_id,
        )
        db.session.flush()
        return {"status": REVIEW_FLAGGED, "item_key": item_key}

    # action == "save": apply all edits / accepts / reverts atomically, then mark corrected.
    changed = 0
    if target.scope_type == SCOPE_INSTRUMENT:
        allowed_keys = {f["field_key"]: f for f in target.fields}
        for fkey, text in now_edits.items():
            f = allowed_keys.get(fkey)
            if f is None:
                raise InstrumentTranslationError(f"Unknown field {fkey!r} for {item_key!r}.")
            if not isinstance(text, str):
                raise InstrumentTranslationError(f"Text for {fkey!r} must be a string.")
            existing_pub = f["published"] if f["published"] is not None else ""
            if text.strip() == (existing_pub or "").strip() and f["source"] != SOURCE_MACHINE:
                continue
            update_string(
                instrument_code,
                locale_code,
                item_kind=f["item_kind"],
                item_key=f["item_key"],
                field=f["field"],
                text=text,
                actor_id=actor_id,
            )
            changed += 1
        for fkey in sorted(now_accept):
            if fkey in now_edits:
                continue
            f = allowed_keys.get(fkey)
            if f is None:
                raise InstrumentTranslationError(f"Unknown field {fkey!r} for {item_key!r}.")
            if f["source"] == SOURCE_MACHINE:
                accept_machine_translation(
                    instrument_code,
                    locale_code,
                    item_kind=f["item_kind"],
                    item_key=f["item_key"],
                    field=f["field"],
                    actor_id=actor_id,
                )
                changed += 1
    else:
        allowed_keys = {r["key"]: r for r in target.screen["rows"]}
        for key in sorted(now_revert):
            if key not in allowed_keys:
                raise UiStringError(f"Unknown UI string key {key!r} for screen {item_key!r}.")
            ui_revert(locale_code, key, actor_id)
            changed += 1
        for key, text in now_edits.items():
            if key in now_revert:
                continue
            r = allowed_keys.get(key)
            if r is None:
                raise UiStringError(f"Unknown UI string key {key!r} for screen {item_key!r}.")
            if not isinstance(text, str):
                raise UiStringError(f"Text for {key!r} must be a string.")
            baseline = r["corrected"] if r["corrected"] is not None else (r["bundled"] or "")
            if text.strip() == baseline.strip() and r["status"] != STATUS_MACHINE:
                continue
            ui_set_override(locale_code, key, text, actor_id)
            changed += 1
        for key in sorted(now_accept):
            if key in now_edits or key in now_revert:
                continue
            r = allowed_keys.get(key)
            if r is None:
                raise UiStringError(f"Unknown UI string key {key!r} for screen {item_key!r}.")
            if r["status"] == STATUS_MACHINE:
                ui_accept(locale_code, key, actor_id)
                changed += 1

    db.session.flush()
    _invalidate_locale_cache(instrument_code, locale_code)
    # Recompute content_hash after all updates so the review stays fresh.
    _, updated_items = _load_locale_dataset(instrument_code, locale_code)
    updated_target = next(it for it in updated_items if it.track == track and it.item_key == item_key)
    final_status = REVIEW_CORRECTED if changed else REVIEW_CONFIRMED
    if final_status == REVIEW_CONFIRMED:
        # Ensure confirming preconditions still hold if nothing changed.
        if target.scope_type == SCOPE_INSTRUMENT:
            unreviewed_machine = any(
                f["source"] == SOURCE_MACHINE
                for f in updated_target.fields
            )
            missing_label = any(
                f["row_kind"] in ("prompt", "section_label")
                and not (f["published"] or f["machine"] or "").strip()
                for f in updated_target.fields
            )
            if unreviewed_machine or missing_label:
                raise InstrumentTranslationError(
                    "Accept or edit pending machine drafts and ensure the prompt is translated before confirming OK."
                )
        elif any(r["status"] == STATUS_MACHINE for r in updated_target.screen["rows"]):
            raise UiStringError("Accept or save pending machine drafts before confirming OK.")

    _upsert_review(
        scope_type=updated_target.scope_type,
        scope_code=updated_target.scope_code,
        locale_code=locale_code,
        item_key=updated_target.item_key,
        status=final_status,
        content_hash=updated_target.content_hash,
        note=note,
        actor_id=actor_id,
    )
    db.session.flush()
    _invalidate_locale_cache(instrument_code, locale_code)
    return {"status": final_status, "item_key": item_key, "changed": changed}


def workbench_review_deltas(
    instrument_code: str,
    locale_code: str,
    *,
    track: str,
    item_key: str,
) -> tuple[dict | None, dict | None]:
    """Return ``(outline_item, track_summary)`` for one item from the warm dataset cache."""
    _, items = _load_locale_dataset(instrument_code, locale_code)
    trk_items = [it for it in items if it.track == track]
    if not trk_items:
        return None, None
    target = next((it for it in trk_items if it.item_key == item_key), None)
    outline_item = (
        {
            "item_key": target.item_key,
            "title": target.title[:90],
            "review_status": target.review_status,
            "max_severity": target.max_severity,
            "issue_count": target.issue_count,
            "has_proposed": target.has_proposed,
            "has_machine": target.has_machine,
        }
        if target is not None
        else None
    )
    return outline_item, _summarize_items(trk_items)
