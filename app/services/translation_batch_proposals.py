"""OpenAI & Anthropic Batch API pre-population for Workbench proposals (digitva-gqp5t).

Builds asynchronous Batch API payloads (50% off Standard token rates) for:
- **OpenAI** (``gpt-6.2-sol`` default, or ``gpt-6.2-sol-healthcare``)
- **Anthropic Message Batches API** (``claude-sonnet-5-5`` default, or ``claude-opus-5-5``)

Sends only English source text and English context — never PII — and imports
completed batch outputs into ``map_translation_proposals`` without altering live
translations.

Shared choice lists used by many questions (such as ``YES_NO_DK_REF``) are
requested once on their first owning question and fanned out via the batch
manifest to every question using that choice list with each question's exact
``source_hash``, avoiding 200+ redundant requests per language.
"""

from __future__ import annotations

import hashlib
import json
import logging
import re
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path

import anthropic
import httpx
import sqlalchemy as sa
from flask import current_app

from app import db
from app.models.map_translation_reviews import (
    SCOPE_INSTRUMENT,
    SCOPE_UI_SCREEN,
    MapTranslationProposal,
)
from app.models.mas_instrument_locales import MapInstrumentTranslations
from app.services.anthropic_translation_service import (
    _SYSTEM_INSTRUCTION as _ANTHROPIC_SYSTEM_INSTRUCTION,
)
from app.services.instrument_translation_service import (
    BASE_INSTRUMENT_CODE,
    BASE_LOCALE,
    InstrumentTranslationError,
    reference_items,
)
from app.services.machine_translation_context import instrument_contexts, ui_contexts
from app.services.machine_translation_service import (
    MachineTranslationError,
    NotConfigured,
    mask,
    unmask,
)
from app.services.openai_translation_service import (
    _SYSTEM_INSTRUCTION as _OPENAI_SYSTEM_INSTRUCTION,
)
from app.services.openai_translation_service import (
    _as_text,
    _strip_fences,
)
from app.services.translation_proposal_service import (
    _valid_proposal,
    compute_source_hash,
)
from app.services.translator_workbench_service import _load_locale_dataset
from app.services.ui_string_screens import list_ui_screens
from app.services.ui_string_service import _bundle
from app.services.vertex_translation_service import (
    _PROMPT,
    LANGUAGE_NAMES,
    _glossary,
    _glossary_block,
)

log = logging.getLogger(__name__)

BATCH_PROVIDERS = ("openai", "anthropic")
PROVIDER_DEFAULTS = {
    "openai": {"model": "gpt-6.2-sol", "model_key": "gpt"},
    "anthropic": {"model": "claude-sonnet-5-5", "model_key": "sonnet"},
}
CLI_PROVIDERS = ("claude", "codex", "agy")
CLI_PROVIDER_DEFAULTS = {
    "claude": {"provider": "anthropic", "model": "sonnet", "model_key": "sonnet"},
    "codex": {"provider": "openai", "model": "gpt-6.2-sol", "model_key": "gpt"},
    "agy": {"provider": "vertex", "model": "gemini-4-carbon-low", "model_key": "argon"},
}
DEFAULT_BATCH_MODEL = "gpt-6.2-sol"
DEFAULT_BATCH_MODEL_KEY = "gpt"
DEFAULT_BATCH_OUT_DIR = "output/batch_proposals"
DEFAULT_CLI_OUT_DIR = "output/cli_proposals"
BATCH_SCOPES = ("instrument", "ui_screens", "all")
_DEFAULT_CLI_CHUNK_ITEMS = 25
_DEFAULT_CLI_CHUNK_CHARS = 3500

# Batch API rates per 1M tokens (50% off Standard).
# OpenAI gpt-6.2-sol(-healthcare): $1.00 in / $0.05 cached / $5.00 out
# Anthropic claude-sonnet-5-5:     $1.00 in / $0.10 cached / $5.00 out
# Anthropic claude-opus-5-5:       $2.00 in / $0.20 cached / $10.00 out
BATCH_INPUT_USD_PER_1M = 1.00
BATCH_OUTPUT_USD_PER_1M = 5.00
BATCH_CACHED_INPUT_USD_PER_1M = 0.05

_OPENAI_FILES_URL = "https://api.openai.com/v1/files"
_OPENAI_BATCHES_URL = "https://api.openai.com/v1/batches"
_MAX_COMPLETION_TOKENS = 16384
_UI_CHUNK_ITEMS = 25
_BATCH_ID_RE = re.compile(r"^[A-Za-z0-9_-]{4,100}$")
_CUSTOM_ID_SAFE_RE = re.compile(r"[^A-Za-z0-9_.:-]")


def _batch_rates_for(provider: str, model: str | None) -> tuple[float, float, float]:
    """Return ``(in_usd_per_1M, cached_in_usd_per_1M, out_usd_per_1M)``."""
    m = (model or "").lower()
    if provider == "anthropic":
        if "opus" in m:
            return (2.00, 0.20, 10.00)
        return (1.00, 0.10, 5.00)
    return (BATCH_INPUT_USD_PER_1M, BATCH_CACHED_INPUT_USD_PER_1M, BATCH_OUTPUT_USD_PER_1M)


def _estimate_tokens(text: str, *, chars_per_token: float = 3.5) -> int:
    return max(1, int(len(text or "") / chars_per_token))


def _custom_id(*parts: str) -> str:
    return _CUSTOM_ID_SAFE_RE.sub("_", "|".join(parts))[:64]


def _make_prompt(locale_code: str, texts: list[str], notes: list[str]) -> str:
    language = LANGUAGE_NAMES.get((locale_code or "").split("-")[0], locale_code)
    masked = [mask(t) for t in texts]
    items_json = json.dumps(
        [{"text": t, "context": c or ""} for t, c in zip(masked, notes)],
        ensure_ascii=False,
        indent=1,
    )
    glossary = _glossary_block(locale_code, masked, notes)
    return _PROMPT.format(
        language=language,
        count=len(masked),
        items=items_json,
        glossary=glossary,
    )


def _make_request_item(
    *,
    provider: str,
    custom_id: str,
    model: str,
    locale_code: str,
    texts: list[str],
    notes: list[str],
) -> tuple[str | dict, int, int]:
    user_prompt = _make_prompt(locale_code, texts, notes)
    if provider == "anthropic":
        obj = {
            "custom_id": custom_id,
            "params": {
                "model": model,
                "max_tokens": _MAX_COMPLETION_TOKENS,
                "system": [
                    {
                        "type": "text",
                        "text": _ANTHROPIC_SYSTEM_INSTRUCTION,
                        "cache_control": {"type": "ephemeral"},
                    }
                ],
                "messages": [{"role": "user", "content": user_prompt}],
            },
        }
        # Anthropic Indic BPE tokenizes ~2.3 chars/token on English/prompt mix & ~3.2x chars/token output
        est_in = _estimate_tokens(_ANTHROPIC_SYSTEM_INSTRUCTION + user_prompt, chars_per_token=2.4)
        est_out = max(40, sum(max(25, int(len(t) * 1.9)) for t in texts))
        return obj, est_in, est_out

    body = {
        "model": model,
        "max_completion_tokens": _MAX_COMPLETION_TOKENS,
        "messages": [
            {"role": "system", "content": _OPENAI_SYSTEM_INSTRUCTION},
            {"role": "user", "content": user_prompt},
        ],
    }
    line = json.dumps(
        {
            "custom_id": custom_id,
            "method": "POST",
            "url": "/v1/chat/completions",
            "body": body,
        },
        ensure_ascii=False,
    )
    est_in = _estimate_tokens(_OPENAI_SYSTEM_INSTRUCTION + user_prompt, chars_per_token=3.5)
    est_out = max(25, sum(max(12, int(len(t) * 0.55)) for t in texts))
    return line, est_in, est_out


def build_batch_requests(
    instrument_code: str,
    locale_code: str,
    *,
    provider: str = "openai",
    scope: str = "instrument",
    model: str | None = None,
    model_key: str | None = None,
    force: bool = False,
) -> tuple[list[str | dict], dict, dict]:
    """Assemble OpenAI JSONL lines or Anthropic batch request dicts + manifest + cost estimate."""
    provider = (provider or "openai").strip().lower()
    if provider not in BATCH_PROVIDERS:
        raise InstrumentTranslationError(f"provider must be one of {', '.join(BATCH_PROVIDERS)}.")
    defaults = PROVIDER_DEFAULTS[provider]
    resolved_model = (model or defaults["model"]).strip()
    resolved_model_key = (model_key or defaults["model_key"]).strip()

    instrument_code, locale_code, inst_groups, ui_groups, fanout, skipped_cached = (
        _collect_pending_groups(
            instrument_code,
            locale_code,
            scope=scope,
            model_key=resolved_model_key,
            force=force,
        )
    )

    request_items: list[str | dict] = []
    manifest_requests: dict[str, dict] = {}
    est_input_tokens = 0
    est_output_tokens = 0
    total_fields = 0

    for idx, it_key, pending_fields in inst_groups:
        cid = _custom_id("inst", str(idx), it_key)
        texts = [pf["english"] for pf in pending_fields]
        notes = [pf["context"] for pf in pending_fields]
        req_item, in_tok, out_tok = _make_request_item(
            provider=provider,
            custom_id=cid,
            model=resolved_model,
            locale_code=locale_code,
            texts=texts,
            notes=notes,
        )
        request_items.append(req_item)
        manifest_requests[cid] = {"fields": [_manifest_field(pf) for pf in pending_fields]}
        est_input_tokens += in_tok
        est_output_tokens += out_tok
        total_fields += len(pending_fields)

    for screen_id, pending_rows in ui_groups:
        for chunk_idx in range(0, len(pending_rows), _UI_CHUNK_ITEMS):
            chunk = pending_rows[chunk_idx : chunk_idx + _UI_CHUNK_ITEMS]
            cid = _custom_id("ui", screen_id, str(chunk_idx // _UI_CHUNK_ITEMS))
            texts = [pf["english"] for pf in chunk]
            notes = [pf["context"] for pf in chunk]
            req_item, in_tok, out_tok = _make_request_item(
                provider=provider,
                custom_id=cid,
                model=resolved_model,
                locale_code=locale_code,
                texts=texts,
                notes=notes,
            )
            request_items.append(req_item)
            manifest_requests[cid] = {"fields": [_manifest_field(pf) for pf in chunk]}
            est_input_tokens += in_tok
            est_output_tokens += out_tok
            total_fields += len(chunk)

    in_rate, _cache_rate, out_rate = _batch_rates_for(provider, resolved_model)
    est_cost_usd = round((est_input_tokens * in_rate + est_output_tokens * out_rate) / 1_000_000, 4)

    manifest = {
        "provider": provider,
        "instrument_code": instrument_code,
        "locale_code": locale_code,
        "scope": scope,
        "model": resolved_model,
        "model_key": resolved_model_key,
        "created_at": datetime.now(UTC).isoformat(),
        "requests": manifest_requests,
        "fanout": fanout,
    }
    stats = {
        "provider": provider,
        "instrument_code": instrument_code,
        "locale_code": locale_code,
        "scope": scope,
        "model": resolved_model,
        "model_key": resolved_model_key,
        "request_count": len(request_items),
        "field_count": total_fields,
        "skipped_cached": skipped_cached,
        "estimated_input_tokens": est_input_tokens,
        "estimated_output_tokens": est_output_tokens,
        "estimated_batch_cost_usd": est_cost_usd,
    }
    return request_items, manifest, stats


def _manifest_field(pf: dict) -> dict:
    return {
        "scope_type": pf["scope_type"],
        "scope_code": pf["scope_code"],
        "item_key": pf["item_key"],
        "field_key": pf["field_key"],
        "source_hash": pf["source_hash"],
        "english": pf["english"],
        "is_ui": bool(pf["is_ui"]),
    }


def _collect_pending_groups(
    instrument_code: str,
    locale_code: str,
    *,
    scope: str,
    model_key: str,
    force: bool,
) -> tuple[str, str, list[tuple[int, str, list[dict]]], list[tuple[str, list[dict]]], dict[str, list[dict]], int]:
    """Gather pending instrument & UI screen field groups with shared-choice deduplication."""
    instrument_code = (instrument_code or BASE_INSTRUMENT_CODE).strip().upper()
    locale_code = (locale_code or "").strip()
    if scope not in BATCH_SCOPES:
        raise InstrumentTranslationError(f"scope must be one of {', '.join(BATCH_SCOPES)}.")
    if locale_code == BASE_LOCALE:
        raise InstrumentTranslationError(f"{BASE_LOCALE!r} is the English reference; choose a target locale.")

    _, items = _load_locale_dataset(instrument_code, locale_code)

    existing_keys: set[tuple[str, str, str, str, str]] = set()
    if not force:
        for row in db.session.execute(
            sa.select(
                MapTranslationProposal.scope_type,
                MapTranslationProposal.scope_code,
                MapTranslationProposal.item_key,
                MapTranslationProposal.field_key,
                MapTranslationProposal.source_hash,
            ).where(
                MapTranslationProposal.locale_code == locale_code,
                MapTranslationProposal.model_key == model_key,
            )
        ).all():
            existing_keys.add(tuple(row))

    inst_groups: list[tuple[int, str, list[dict]]] = []
    ui_groups: list[tuple[str, list[dict]]] = []
    fanout: dict[str, list[dict]] = {}
    skipped_cached = 0

    if scope in ("instrument", "all"):
        inst_items = [it for it in items if it.scope_type == SCOPE_INSTRUMENT]
        if inst_items:
            ref = reference_items(instrument_code)
            human_rows = db.session.execute(
                sa.select(
                    MapInstrumentTranslations.item_kind,
                    MapInstrumentTranslations.item_key,
                    MapInstrumentTranslations.field,
                    MapInstrumentTranslations.text,
                ).where(
                    MapInstrumentTranslations.instrument_code == instrument_code,
                    MapInstrumentTranslations.locale_code == locale_code,
                    MapInstrumentTranslations.source.in_(("imported", "edited")),
                )
            ).all()
            translated = {(k, ik, f): t for k, ik, f, t in human_rows}
            note_fn = instrument_contexts(ref, translated=translated)

            seen_shared_choices: set[str] = set()
            for idx, it in enumerate(inst_items):
                hash_pairs = [
                    (f["field_key"], f["english"])
                    for f in it.fields
                    if (f["english"] or "").strip()
                ]
                if not hash_pairs:
                    continue
                src_hash = compute_source_hash(hash_pairs)

                pending_fields = []
                for f in it.fields:
                    en = f["english"]
                    if not (en or "").strip():
                        continue
                    fkey = f["field_key"]
                    if (SCOPE_INSTRUMENT, instrument_code, it.item_key, fkey, src_hash) in existing_keys:
                        skipped_cached += 1
                        continue
                    if f["is_shared_choice"]:
                        fanout.setdefault(fkey, []).append({
                            "scope_type": SCOPE_INSTRUMENT,
                            "scope_code": instrument_code,
                            "item_key": it.item_key,
                            "source_hash": src_hash,
                            "english": en,
                            "is_ui": False,
                        })
                        if fkey in seen_shared_choices:
                            continue
                        seen_shared_choices.add(fkey)
                    pending_fields.append({
                        "scope_type": SCOPE_INSTRUMENT,
                        "scope_code": instrument_code,
                        "item_key": it.item_key,
                        "field_key": fkey,
                        "source_hash": src_hash,
                        "english": en,
                        "context": note_fn((f["item_kind"], f["item_key"], f["field"])),
                        "is_ui": False,
                    })

                if pending_fields:
                    inst_groups.append((idx, it.item_key, pending_fields))

    if scope in ("ui_screens", "all"):
        screens = list_ui_screens(locale_code)
        if screens:
            ref_ui = _bundle(BASE_LOCALE)
            ui_note_fn = ui_contexts(ref_ui)
            for screen in screens:
                rows = [r for r in screen["rows"] if str(r["english"]).strip()]
                if not rows:
                    continue
                src_hash = compute_source_hash([(r["key"], r["english"]) for r in rows])
                pending_rows = []
                for r in rows:
                    key = r["key"]
                    if (SCOPE_UI_SCREEN, "expo", screen["screen_id"], key, src_hash) in existing_keys:
                        skipped_cached += 1
                        continue
                    pending_rows.append({
                        "scope_type": SCOPE_UI_SCREEN,
                        "scope_code": "expo",
                        "item_key": screen["screen_id"],
                        "field_key": key,
                        "source_hash": src_hash,
                        "english": r["english"],
                        "context": f"Screen: {screen['title']}. {ui_note_fn(key)}",
                        "is_ui": True,
                    })
                if pending_rows:
                    ui_groups.append((screen["screen_id"], pending_rows))

    return instrument_code, locale_code, inst_groups, ui_groups, fanout, skipped_cached


def build_openai_batch_requests(
    instrument_code: str,
    locale_code: str,
    *,
    scope: str = "instrument",
    model: str = DEFAULT_BATCH_MODEL,
    model_key: str = DEFAULT_BATCH_MODEL_KEY,
    force: bool = False,
) -> tuple[list[str], dict, dict]:
    """Backwards-compatible OpenAI batch request builder."""
    items, manifest, stats = build_batch_requests(
        instrument_code,
        locale_code,
        provider="openai",
        scope=scope,
        model=model,
        model_key=model_key,
        force=force,
    )
    return [str(line) for line in items], manifest, stats


def _openai_client() -> httpx.Client:
    api_key = (current_app.config.get("OPENAI_API_KEY") or "").strip()
    if not api_key:
        raise NotConfigured("OPENAI_API_KEY is not configured.")
    return httpx.Client(timeout=120.0, headers={"Authorization": f"Bearer {api_key}"})


def _anthropic_client() -> anthropic.Anthropic:
    api_key = (current_app.config.get("ANTHROPIC_API_KEY") or "").strip()
    if not api_key:
        raise NotConfigured("ANTHROPIC_API_KEY is not configured.")
    return anthropic.Anthropic(api_key=api_key, timeout=120.0, max_retries=0)


def submit_batch(
    instrument_code: str,
    locale_code: str,
    *,
    provider: str = "openai",
    scope: str = "instrument",
    model: str | None = None,
    model_key: str | None = None,
    force: bool = False,
    dry_run: bool = False,
    out_dir: str | Path = DEFAULT_BATCH_OUT_DIR,
) -> dict:
    """Build and optionally submit an OpenAI or Anthropic Batch API proposal job."""
    request_items, manifest, stats = build_batch_requests(
        instrument_code,
        locale_code,
        provider=provider,
        scope=scope,
        model=model,
        model_key=model_key,
        force=force,
    )
    if dry_run or stats["request_count"] == 0:
        return {
            **stats,
            "dry_run": dry_run,
            "submitted": False,
            "batch_id": None,
            "input_file_id": None,
            "manifest_path": None,
        }

    # Release the read transaction before external API uploads.
    db.session.commit()

    dest_dir = Path(out_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    prov = stats["provider"]
    mkey = stats["model_key"]

    if prov == "anthropic":
        with closing(_anthropic_client()) as client:
            try:
                batch = client.messages.batches.create(requests=request_items)
            except Exception as exc:  # noqa: BLE001 - wrap SDK error safely without key leakage
                raise MachineTranslationError(
                    f"Anthropic batch creation failed ({type(exc).__name__})."
                ) from None
        batch_id = getattr(batch, "id", None)
        if not batch_id or not _BATCH_ID_RE.fullmatch(batch_id):
            raise MachineTranslationError("Anthropic batch response carried an invalid batch id.")
        manifest["batch_id"] = batch_id
        manifest_path = dest_dir / f"{batch_id}_manifest.json"
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        return {
            **stats,
            "dry_run": False,
            "submitted": True,
            "batch_id": batch_id,
            "status": getattr(batch, "processing_status", None),
            "input_file_id": None,
            "manifest_path": str(manifest_path),
        }

    jsonl_bytes = ("\n".join(str(line) for line in request_items) + "\n").encode("utf-8")
    with _openai_client() as client:
        upload_resp = client.post(
            _OPENAI_FILES_URL,
            data={"purpose": "batch"},
            files={"file": (f"{stats['instrument_code']}_{stats['locale_code']}_{mkey}.jsonl", jsonl_bytes, "application/jsonl")},
        )
        if upload_resp.status_code >= 400:
            raise MachineTranslationError(
                f"OpenAI file upload failed (status {upload_resp.status_code})."
            )
        file_id = upload_resp.json().get("id")
        if not file_id:
            raise MachineTranslationError("OpenAI file upload did not return an id.")

        batch_resp = client.post(
            _OPENAI_BATCHES_URL,
            json={
                "input_file_id": file_id,
                "endpoint": "/v1/chat/completions",
                "completion_window": "24h",
                "metadata": {
                    "instrument_code": stats["instrument_code"],
                    "locale_code": stats["locale_code"],
                    "scope": scope,
                    "model_key": mkey,
                },
            },
        )
        if batch_resp.status_code >= 400:
            raise MachineTranslationError(
                f"OpenAI batch creation failed (status {batch_resp.status_code})."
            )
        batch_data = batch_resp.json()

    batch_id = batch_data.get("id")
    if not batch_id or not _BATCH_ID_RE.fullmatch(batch_id):
        raise MachineTranslationError("OpenAI batch response carried an invalid batch id.")

    manifest["batch_id"] = batch_id
    manifest["input_file_id"] = file_id
    manifest_path = dest_dir / f"{batch_id}_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    return {
        **stats,
        "dry_run": False,
        "submitted": True,
        "batch_id": batch_id,
        "status": batch_data.get("status"),
        "input_file_id": file_id,
        "manifest_path": str(manifest_path),
    }


def submit_openai_batch(
    instrument_code: str,
    locale_code: str,
    *,
    scope: str = "instrument",
    model: str = DEFAULT_BATCH_MODEL,
    model_key: str = DEFAULT_BATCH_MODEL_KEY,
    force: bool = False,
    dry_run: bool = False,
    out_dir: str | Path = DEFAULT_BATCH_OUT_DIR,
) -> dict:
    """Backwards-compatible OpenAI batch submission wrapper."""
    return submit_batch(
        instrument_code,
        locale_code,
        provider="openai",
        scope=scope,
        model=model,
        model_key=model_key,
        force=force,
        dry_run=dry_run,
        out_dir=out_dir,
    )


def _upsert_proposal(
    *,
    provider: str,
    scope_type: str,
    scope_code: str,
    locale_code: str,
    item_key: str,
    field_key: str,
    model_key: str,
    model_id: str,
    proposed_text: str,
    source_hash: str,
    actor_id,
    now: datetime,
) -> None:
    row = db.session.get(
        MapTranslationProposal,
        (scope_type, scope_code, locale_code, item_key, field_key, model_key),
    )
    if row is None:
        row = MapTranslationProposal(
            scope_type=scope_type,
            scope_code=scope_code,
            locale_code=locale_code,
            item_key=item_key,
            field_key=field_key,
            model_key=model_key,
        )
        db.session.add(row)
    row.provider = provider
    row.model_id = model_id
    row.proposed_text = proposed_text
    row.source_hash = source_hash
    row.generated_by_user_id = actor_id
    row.generated_at = now


def _store_validated_reply(
    *,
    provider: str,
    locale_code: str,
    model_id: str,
    model_key: str,
    expected_fields: list[dict],
    content: str,
    fanout: dict,
    actor_id,
    now: datetime,
) -> tuple[bool, int, int]:
    cleaned = _strip_fences(content)
    try:
        parsed = json.loads(cleaned)
    except ValueError:
        parsed = None
    if isinstance(parsed, list):
        parsed = [_as_text(item) for item in parsed]

    if (
        not isinstance(parsed, list)
        or len(parsed) != len(expected_fields)
        or not all(isinstance(s, str) for s in parsed)
    ):
        return False, 0, len(expected_fields)

    saved = 0
    rejected = 0
    for fmeta, raw_translated in zip(expected_fields, parsed):
        candidate = unmask(raw_translated).strip()
        if not _valid_proposal(candidate, fmeta["english"], locale_code, is_ui=bool(fmeta["is_ui"])):
            rejected += 1
            continue

        fkey = fmeta["field_key"]
        targets = fanout.get(fkey)
        if targets:
            for tgt in targets:
                _upsert_proposal(
                    provider=provider,
                    scope_type=tgt["scope_type"],
                    scope_code=tgt["scope_code"],
                    locale_code=locale_code,
                    item_key=tgt["item_key"],
                    field_key=fkey,
                    model_key=model_key,
                    model_id=model_id,
                    proposed_text=candidate,
                    source_hash=tgt["source_hash"],
                    actor_id=actor_id,
                    now=now,
                )
                saved += 1
        else:
            _upsert_proposal(
                provider=provider,
                scope_type=fmeta["scope_type"],
                scope_code=fmeta["scope_code"],
                locale_code=locale_code,
                item_key=fmeta["item_key"],
                field_key=fkey,
                model_key=model_key,
                model_id=model_id,
                proposed_text=candidate,
                source_hash=fmeta["source_hash"],
                actor_id=actor_id,
                now=now,
            )
            saved += 1

    return True, saved, rejected


def import_batch(
    batch_id: str,
    *,
    manifest_path: str | Path | None = None,
    out_dir: str | Path = DEFAULT_BATCH_OUT_DIR,
    actor_id=None,
) -> dict:
    """Poll OpenAI or Anthropic batch *batch_id* and import completed outputs into the cache."""
    clean_id = (batch_id or "").strip()
    if not _BATCH_ID_RE.fullmatch(clean_id):
        raise InstrumentTranslationError("Invalid batch_id format.")

    mpath = Path(manifest_path) if manifest_path else (Path(out_dir) / f"{clean_id}_manifest.json")
    if not mpath.is_file():
        raise InstrumentTranslationError(f"Manifest file not found: {mpath}")
    manifest = json.loads(mpath.read_text(encoding="utf-8"))

    provider = (manifest.get("provider") or "openai").strip().lower()
    if provider not in BATCH_PROVIDERS:
        raise InstrumentTranslationError(f"Unsupported batch provider in manifest: {provider!r}.")

    locale_code = manifest["locale_code"]
    defaults = PROVIDER_DEFAULTS[provider]
    model_id = manifest.get("model") or defaults["model"]
    model_key = manifest.get("model_key") or defaults["model_key"]
    requests_map = manifest.get("requests") or {}
    fanout = manifest.get("fanout") or {}

    requests_ok = 0
    requests_failed = 0
    proposals_saved = 0
    proposals_rejected = 0
    prompt_tokens = 0
    cached_tokens = 0
    completion_tokens = 0
    now = datetime.now(UTC)

    if provider == "anthropic":
        with closing(_anthropic_client()) as client:
            batch = client.messages.batches.retrieve(clean_id)
            status = getattr(batch, "processing_status", None)
            if status != "ended":
                rc = getattr(batch, "request_counts", None)
                rc_dict = rc.model_dump() if hasattr(rc, "model_dump") else (rc or {})
                return {
                    "batch_id": clean_id,
                    "provider": provider,
                    "status": status,
                    "request_counts": rc_dict,
                    "imported": False,
                }

            for item in client.messages.batches.results(clean_id):
                cid = getattr(item, "custom_id", None)
                meta = requests_map.get(cid)
                if meta is None:
                    continue
                res = getattr(item, "result", None)
                if getattr(res, "type", None) != "succeeded":
                    requests_failed += 1
                    continue
                msg = getattr(res, "message", None)
                usage = getattr(msg, "usage", None)
                prompt_tokens += int(getattr(usage, "input_tokens", 0) or 0)
                cached_tokens += int(getattr(usage, "cache_read_input_tokens", 0) or 0)
                completion_tokens += int(getattr(usage, "output_tokens", 0) or 0)

                content = "".join(
                    block.text
                    for block in (getattr(msg, "content", ()) or ())
                    if getattr(block, "type", None) == "text" and isinstance(getattr(block, "text", None), str)
                )
                ok, saved, rej = _store_validated_reply(
                    provider=provider,
                    locale_code=locale_code,
                    model_id=model_id,
                    model_key=model_key,
                    expected_fields=meta.get("fields") or [],
                    content=content,
                    fanout=fanout,
                    actor_id=actor_id,
                    now=now,
                )
                if ok:
                    requests_ok += 1
                else:
                    requests_failed += 1
                proposals_saved += saved
                proposals_rejected += rej
    else:
        with _openai_client() as client:
            status_resp = client.get(f"{_OPENAI_BATCHES_URL}/{clean_id}")
            if status_resp.status_code >= 400:
                raise MachineTranslationError(
                    f"OpenAI batch status failed (status {status_resp.status_code})."
                )
            batch_data = status_resp.json()
            status = batch_data.get("status")
            if status != "completed":
                return {
                    "batch_id": clean_id,
                    "provider": provider,
                    "status": status,
                    "request_counts": batch_data.get("request_counts") or {},
                    "imported": False,
                }

            output_file_id = batch_data.get("output_file_id")
            if not output_file_id or not _BATCH_ID_RE.fullmatch(output_file_id):
                raise MachineTranslationError("Completed batch has no valid output_file_id.")

            content_resp = client.get(f"{_OPENAI_FILES_URL}/{output_file_id}/content")
            if content_resp.status_code >= 400:
                raise MachineTranslationError(
                    f"OpenAI batch output download failed (status {content_resp.status_code})."
                )
            raw_jsonl = content_resp.text

        for raw_line in raw_jsonl.splitlines():
            if not raw_line.strip():
                continue
            rec = json.loads(raw_line)
            cid = rec.get("custom_id")
            meta = requests_map.get(cid)
            if meta is None:
                continue
            resp_obj = rec.get("response") or {}
            if rec.get("error") or resp_obj.get("status_code") != 200:
                requests_failed += 1
                continue
            body = resp_obj.get("body") or {}
            usage = body.get("usage") or {}
            prompt_tokens += int(usage.get("prompt_tokens") or 0)
            cached_tokens += int((usage.get("prompt_tokens_details") or {}).get("cached_tokens") or 0)
            completion_tokens += int(usage.get("completion_tokens") or 0)

            choices = body.get("choices") or []
            content = ((choices[0].get("message") or {}).get("content") or "") if choices else ""
            ok, saved, rej = _store_validated_reply(
                provider=provider,
                locale_code=locale_code,
                model_id=model_id,
                model_key=model_key,
                expected_fields=meta.get("fields") or [],
                content=content,
                fanout=fanout,
                actor_id=actor_id,
                now=now,
            )
            if ok:
                requests_ok += 1
            else:
                requests_failed += 1
            proposals_saved += saved
            proposals_rejected += rej

    db.session.commit()
    in_rate, cache_rate, out_rate = _batch_rates_for(provider, model_id)
    uncached_in = prompt_tokens if provider == "anthropic" else max(0, prompt_tokens - cached_tokens)
    actual_cost_usd = round(
        (uncached_in * in_rate + cached_tokens * cache_rate + completion_tokens * out_rate)
        / 1_000_000,
        4,
    )
    return {
        "batch_id": clean_id,
        "provider": provider,
        "status": "completed",
        "imported": True,
        "locale_code": locale_code,
        "model": model_id,
        "requests_ok": requests_ok,
        "requests_failed": requests_failed,
        "proposals_saved": proposals_saved,
        "proposals_rejected": proposals_rejected,
        "prompt_tokens": prompt_tokens,
        "cached_tokens": cached_tokens,
        "completion_tokens": completion_tokens,
        "actual_cost_usd": actual_cost_usd,
    }


def import_openai_batch(
    batch_id: str,
    *,
    manifest_path: str | Path | None = None,
    out_dir: str | Path = DEFAULT_BATCH_OUT_DIR,
    actor_id=None,
) -> dict:
    """Backwards-compatible OpenAI batch import wrapper."""
    return import_batch(
        batch_id,
        manifest_path=manifest_path,
        out_dir=out_dir,
        actor_id=actor_id,
    )


def _static_cli_system_prompt(locale_code: str) -> str:
    """Deterministic locale-level system prompt shared byte-for-byte across all chunks.

    Combines the VA clinical Say-It-Aloud rules with the full sorted locale glossary
    so every chunk after the first hits provider prompt/prefix caching (>=1,024 tokens).
    """
    lang_code = (locale_code or "").split("-")[0]
    language = LANGUAGE_NAMES.get(lang_code, locale_code)
    terms = _glossary().get(lang_code, {})
    if terms:
        glossary_lines = "\n".join(f"- {en} = {word}" for en, word in sorted(terms.items()))
        glossary_block = (
            "\nBounded glossary (use these exact words for these terms, changing only grammatical inflection; "
            "do not substitute formal or Sanskritised synonyms):\n" + glossary_lines + "\n"
        )
    else:
        glossary_block = ""

    # Reuse the shared _PROMPT rules header cleanly, keeping only variable-free rules + full glossary
    # before any per-chunk JSON items so the entire system prompt stays byte-identical across chunks.
    rules_body = _PROMPT.split("\nItems:\n", 1)[0].format(
        language=language,
        count="N",
        items="",
        glossary="",
    )
    rules_body = rules_body.replace(
        "Reply with only a JSON array of N strings: the translations, in the same order.",
        'Reply ONLY with a JSON object matching {"translations": ["..."]} where "translations" has one translated string per input item in the exact same order, with zero prose, markdown fences, or extra keys.',
    )
    return (
        "You are a careful medical questionnaire translator and an automated JSON translation step.\n"
        "Do not run shell commands or inspect workspace files; translate strictly from the JSON items provided in the user message.\n\n"
        f"{rules_body.strip()}\n{glossary_block}"
    ).strip()


def _chunk_hash(system_prompt: str, items: list[dict]) -> str:
    payload = {"system_prompt": system_prompt, "items": items}
    raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _pack_groups_into_chunks(
    groups: list[tuple[str, list[dict]]],
    *,
    prefix: str,
    chunk_items: int,
    chunk_chars: int,
    static_prompt: str,
) -> list[dict]:
    """Greedily pack contiguous field groups into bounded chunks without splitting small questions."""
    chunks: list[dict] = []
    cur_fields: list[dict] = []
    cur_chars = 0

    def _flush():
        nonlocal cur_fields, cur_chars
        if not cur_fields:
            return
        idx = len(chunks)
        cid = _custom_id(prefix, str(idx), cur_fields[0]["item_key"])
        items = [{"text": mask(pf["english"]), "context": pf["context"] or ""} for pf in cur_fields]
        chunks.append({
            "chunk_id": cid,
            "chunk_hash": _chunk_hash(static_prompt, items),
            "items": items,
            "fields": [_manifest_field(pf) for pf in cur_fields],
        })
        cur_fields = []
        cur_chars = 0

    for _group_id, fields in groups:
        # Split only if a single question/screen on its own exceeds chunk limits.
        slices = (
            [fields[i : i + chunk_items] for i in range(0, len(fields), chunk_items)]
            if len(fields) > chunk_items
            else [fields]
        )
        for sl in slices:
            sl_chars = sum(len(pf["english"]) + len(pf["context"] or "") for pf in sl)
            if cur_fields and (len(cur_fields) + len(sl) > chunk_items or cur_chars + sl_chars > chunk_chars):
                _flush()
            cur_fields.extend(sl)
            cur_chars += sl_chars
            if len(cur_fields) >= chunk_items or cur_chars >= chunk_chars:
                _flush()
    _flush()
    return chunks


def export_cli_proposal_pack(
    instrument_code: str,
    locale_code: str,
    *,
    cli: str = "codex",
    scope: str = "all",
    model: str | None = None,
    model_key: str | None = None,
    chunk_items: int = _DEFAULT_CLI_CHUNK_ITEMS,
    chunk_chars: int = _DEFAULT_CLI_CHUNK_CHARS,
    force: bool = False,
    out_dir: str | Path = DEFAULT_CLI_OUT_DIR,
) -> dict:
    """Export a cached host-CLI translation pack JSON (English source + context only, zero PII)."""
    clean_cli = (cli or "codex").strip().lower()
    if clean_cli not in CLI_PROVIDERS:
        raise InstrumentTranslationError(f"cli must be one of {', '.join(CLI_PROVIDERS)}.")
    defaults = CLI_PROVIDER_DEFAULTS[clean_cli]
    resolved_model = (model or defaults["model"]).strip()
    resolved_model_key = (model_key or defaults["model_key"]).strip()
    safe_items = max(1, int(chunk_items or _DEFAULT_CLI_CHUNK_ITEMS))
    safe_chars = max(500, int(chunk_chars or _DEFAULT_CLI_CHUNK_CHARS))

    instrument_code, locale_code, inst_groups, ui_groups, fanout, skipped_cached = (
        _collect_pending_groups(
            instrument_code,
            locale_code,
            scope=scope,
            model_key=resolved_model_key,
            force=force,
        )
    )

    static_prompt = _static_cli_system_prompt(locale_code)
    static_prompt_hash = hashlib.sha256(static_prompt.encode("utf-8")).hexdigest()

    inst_chunks = _pack_groups_into_chunks(
        [(it_key, pfs) for _idx, it_key, pfs in inst_groups],
        prefix="inst",
        chunk_items=safe_items,
        chunk_chars=safe_chars,
        static_prompt=static_prompt,
    )
    ui_chunks = _pack_groups_into_chunks(
        ui_groups,
        prefix="ui",
        chunk_items=safe_items,
        chunk_chars=safe_chars,
        static_prompt=static_prompt,
    )
    chunks = inst_chunks + ui_chunks

    dest_dir = Path(out_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    safe_loc = _CUSTOM_ID_SAFE_RE.sub("_", locale_code)
    pack_path = dest_dir / f"{instrument_code}_{safe_loc}_{clean_cli}_{resolved_model_key}_pack.json"

    pack = {
        "format_version": 1,
        "cli": clean_cli,
        "provider": defaults["provider"],
        "model": resolved_model,
        "model_key": resolved_model_key,
        "instrument_code": instrument_code,
        "locale_code": locale_code,
        "scope": scope,
        "created_at": datetime.now(UTC).isoformat(),
        "static_system_prompt": static_prompt,
        "static_system_prompt_hash": static_prompt_hash,
        "chunks": chunks,
        "fanout": fanout,
    }
    pack_path.write_text(json.dumps(pack, ensure_ascii=False, indent=2), encoding="utf-8")

    field_count = sum(len(c["fields"]) for c in chunks)
    return {
        "pack_path": str(pack_path),
        "cli": clean_cli,
        "provider": defaults["provider"],
        "model": resolved_model,
        "model_key": resolved_model_key,
        "instrument_code": instrument_code,
        "locale_code": locale_code,
        "scope": scope,
        "chunk_count": len(chunks),
        "field_count": field_count,
        "skipped_cached": skipped_cached,
        "static_system_prompt_chars": len(static_prompt),
    }


def _default_cli_results_path(pack_path: Path) -> Path:
    name = pack_path.name
    stem = name[:-len("_pack.json")] if name.endswith("_pack.json") else pack_path.stem
    return pack_path.with_name(f"{stem}.results.jsonl")


def import_cli_proposal_pack(
    pack_path: str | Path,
    *,
    results_path: str | Path | None = None,
    actor_id=None,
) -> dict:
    """Import completed (or partial) host-CLI JSONL results into ``map_translation_proposals``."""
    ppath = Path(pack_path)
    if not ppath.is_file():
        raise InstrumentTranslationError(f"Pack file not found: {ppath}")
    pack = json.loads(ppath.read_text(encoding="utf-8"))
    if int(pack.get("format_version") or 0) != 1:
        raise InstrumentTranslationError("Unsupported CLI proposal pack format_version.")

    rpath = Path(results_path) if results_path else _default_cli_results_path(ppath)
    if not rpath.is_file():
        raise InstrumentTranslationError(f"Results file not found: {rpath}")

    provider = (pack.get("provider") or "openai").strip().lower()
    cli = (pack.get("cli") or "").strip().lower()
    locale_code = pack["locale_code"]
    model_id = pack["model"]
    model_key = pack["model_key"]
    fanout = pack.get("fanout") or {}
    chunks = pack.get("chunks") or []

    latest_results: dict[str, dict] = {}
    for line_no, raw in enumerate(rpath.read_text(encoding="utf-8").splitlines(), start=1):
        if not raw.strip():
            continue
        try:
            rec = json.loads(raw)
        except ValueError as exc:
            raise InstrumentTranslationError(f"Invalid JSON in results line {line_no}.") from exc
        cid = rec.get("chunk_id")
        if cid:
            latest_results[str(cid)] = rec

    chunks_ok = 0
    chunks_failed = 0
    chunks_missing = 0
    proposals_saved = 0
    proposals_rejected = 0
    input_tokens = 0
    cached_tokens = 0
    cache_write_tokens = 0
    output_tokens = 0
    now = datetime.now(UTC)

    for chunk in chunks:
        cid = chunk["chunk_id"]
        rec = latest_results.get(cid)
        if rec is None:
            chunks_missing += 1
            continue

        rec_hash = rec.get("chunk_hash")
        if rec_hash != chunk.get("chunk_hash"):
            chunks_failed += 1
            continue

        usage = rec.get("usage") or {}
        input_tokens += int(usage.get("input_tokens") or 0)
        cached_tokens += int(usage.get("cached_tokens") or 0)
        cache_write_tokens += int(usage.get("cache_write_tokens") or 0)
        output_tokens += int(usage.get("output_tokens") or 0)

        translations = rec.get("translations")
        if not isinstance(translations, list):
            chunks_failed += 1
            continue

        ok, saved, rej = _store_validated_reply(
            provider=str(rec.get("provider") or provider).strip()[:32],
            locale_code=locale_code,
            model_id=str(rec.get("model") or model_id).strip()[:80],
            model_key=model_key,
            expected_fields=chunk.get("fields") or [],
            content=json.dumps(translations, ensure_ascii=False),
            fanout=fanout,
            actor_id=actor_id,
            now=now,
        )
        if ok:
            chunks_ok += 1
        else:
            chunks_failed += 1
        proposals_saved += saved
        proposals_rejected += rej

    db.session.commit()
    return {
        "imported": True,
        "pack_path": str(ppath),
        "results_path": str(rpath),
        "cli": cli,
        "provider": provider,
        "locale_code": locale_code,
        "model": model_id,
        "model_key": model_key,
        "chunks_total": len(chunks),
        "chunks_ok": chunks_ok,
        "chunks_failed": chunks_failed,
        "chunks_missing": chunks_missing,
        "proposals_saved": proposals_saved,
        "proposals_rejected": proposals_rejected,
        "input_tokens": input_tokens,
        "cached_tokens": cached_tokens,
        "cache_write_tokens": cache_write_tokens,
        "output_tokens": output_tokens,
    }
