"""Multi-model translation proposal generation, caching, and deduplication (digitva-gqp5t).

Runs single-question or single-screen AI translation proposals across the
configured Vertex AI (Flash, Argon) and Anthropic Claude (Sonnet) models using
the same context-aware clinical rules as bulk machine translation — sending
only English source text and English context, never PII.

Results from each model are validated (placeholders, markup, target script),
cached per ``(scope_type, scope_code, locale_code, item_key, field_key,
model_key)`` in ``map_translation_proposals``, and published to a Redis status
key as each model finishes so fast models stream into the UI while deeper
models complete.
"""

from __future__ import annotations

import hashlib
import json
import logging
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import UTC, datetime

import sqlalchemy as sa
from flask import current_app

from app import db
from app.models.map_translation_reviews import (
    SCOPE_INSTRUMENT,
    SCOPE_UI_SCREEN,
    MapTranslationProposal,
)
from app.models.mas_instrument_locales import (
    MapInstrumentTranslations,
)
from app.services import anthropic_translation_service as anthropic_svc
from app.services import openai_translation_service as openai_svc
from app.services import vertex_translation_service as vertex_svc
from app.services.instrument_translation_service import (
    _REFERENCE_RE,
    _TAG_RE,
    BASE_LOCALE,
    MAX_TRANSLATION_TEXT_CHARS,
    InvalidTranslationText,
    reference_items,
    validate_translation_text,
)
from app.services.machine_translation_context import instrument_contexts, ui_contexts
from app.services.machine_translation_service import script_ok
from app.services.ui_string_screens import list_ui_screens
from app.services.ui_string_service import _bundle, _placeholders

log = logging.getLogger(__name__)

# Default multi-model roster (owner 2026-12-13): Vertex Flash + Argon, Anthropic Sonnet, OpenAI GPT.
DEFAULT_PROPOSAL_MODELS: tuple[dict, ...] = (
    {
        "model_key": "flash",
        "label": "Flash",
        "provider": "vertex",
        "model_id": "gemini-3.7-flash",
        "location": "global",
    },
    {
        "model_key": "argon",
        "label": "Argon",
        "provider": "vertex",
        "model_id": "gemini-4-argon",
        "location": "global",
    },
    {
        "model_key": "sonnet",
        "label": "Sonnet",
        "provider": "anthropic",
        "model_id": "claude-sonnet-5-5",
        "location": None,
    },
    {
        "model_key": "gpt",
        "label": "GPT",
        "provider": "openai",
        "model_id": "gpt-6.2-sol",
        "location": None,
    },
)

_PROVIDER_MODULES = {
    "vertex": vertex_svc,
    "anthropic": anthropic_svc,
    "openai": openai_svc,
}

_JOB_KEY_PREFIX = "translation_proposals:job:"
_JOB_TTL_SECONDS = 600
# A job not finished this long after its last update is reported as failed: the task's hard
# time_limit (300 s) plus a margin. A "running" job has died; a "queued" one never started (a busy
# or down worker, stale worker code, a lost message) and may still run later.
_JOB_STALE_SECONDS = 360
_LOCAL_JOB_CACHE: dict[str, dict] = {}


def _ws_norm(text: str | None) -> str:
    return " ".join((text or "").split())


def compute_source_hash(fields: list[tuple[str, str]]) -> str:
    """Stable hash of ``[(field_key, english_text), ...]`` for proposal cache keys."""
    payload = [[k, text] for k, text in sorted(fields)]
    raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def proposal_model_specs() -> list[dict]:
    """Return configured proposal model definitions with live availability flags."""
    raw = (current_app.config.get("TRANSLATION_PROPOSAL_MODELS") or "").strip()
    specs = list(DEFAULT_PROPOSAL_MODELS)
    if raw:
        try:
            parsed = json.loads(raw)
        except ValueError:
            log.warning("TRANSLATION_PROPOSAL_MODELS is not valid JSON; using defaults")
            parsed = None
        if isinstance(parsed, list) and parsed:
            validated = []
            for entry in parsed:
                if not isinstance(entry, dict):
                    continue
                provider = str(entry.get("provider") or "").strip().lower()
                model_key = str(entry.get("model_key") or "").strip().lower()
                model_id = str(entry.get("model_id") or "").strip()
                label = str(entry.get("label") or model_key).strip()
                if provider not in _PROVIDER_MODULES or not model_key or not model_id:
                    continue
                validated.append({
                    "model_key": model_key[:32],
                    "label": label[:32],
                    "provider": provider,
                    "model_id": model_id[:80],
                    "location": entry.get("location") or None,
                })
            if validated:
                specs = validated

    vertex_ok = vertex_svc.is_configured()
    anthropic_ok = anthropic_svc.is_configured()
    openai_ok = openai_svc.is_configured()
    out = []
    for s in specs:
        if s["provider"] == "vertex":
            configured = vertex_ok
        elif s["provider"] == "anthropic":
            configured = anthropic_ok
        else:
            configured = openai_ok
        out.append({**s, "configured": bool(configured)})
    return out


def deduplicate_proposals(candidates: list[dict], live_text: str | None) -> list[dict]:
    """Merge identical proposals (whitespace-normalized) and tag matches to live text.

    Each candidate dict contains ``model_key``, ``label``, ``kind``
    (``"audit"``, ``"machine_verified"``, ``"ai"``, ``"machine"``), ``text``,
    and optional provenance keys (``provider``, ``model_id``, ``validated``,
    ``stage_label``, ``provenance_detail``).
    """
    live_norm = _ws_norm(live_text)
    grouped: dict[str, dict] = {}
    kind_priority = {"audit": 0, "machine_verified": 1, "ai": 2, "machine": 3}
    for item in candidates:
        text = (item.get("text") or "").strip()
        if not text:
            continue
        norm = _ws_norm(text)
        if not norm:
            continue
        label = item.get("label") or item.get("model_key") or "Proposal"
        kind = item.get("kind") or "ai"
        validated = bool(item.get("validated", kind in ("audit", "machine_verified")))
        badge = {
            "label": label,
            "kind": kind,
            "model_key": item.get("model_key"),
            "provider": item.get("provider"),
            "model_id": item.get("model_id"),
            "validated": validated,
            "stage_label": item.get("stage_label"),
            "provenance_detail": item.get("provenance_detail"),
        }
        badge_key = (label, item.get("model_id"))
        entry = grouped.get(norm)
        if entry is None:
            grouped[norm] = {
                "text": text,
                "kind": kind,
                "validated": validated,
                "badges": [badge],
                "_seen_badges": {badge_key},
                "matches_live": bool(live_norm and norm == live_norm),
            }
        else:
            if kind_priority.get(kind, 9) < kind_priority.get(entry["kind"], 9):
                entry["kind"] = kind
                entry["text"] = text
            entry["validated"] = bool(entry["validated"] or validated)
            if badge_key not in entry["_seen_badges"]:
                entry["_seen_badges"].add(badge_key)
                entry["badges"].append(badge)

    entries = list(grouped.values())
    for e in entries:
        e.pop("_seen_badges", None)
    entries.sort(key=lambda e: (kind_priority.get(e["kind"], 9), 1 if e["matches_live"] else 0))
    return entries


def _redis_client():
    url = current_app.config.get("REDIS_URL")
    if not url:
        return None
    try:
        import redis

        return redis.Redis.from_url(url, decode_responses=True, socket_connect_timeout=2, socket_timeout=2)
    except Exception:  # noqa: BLE001
        return None


def write_job_state(job_id: str, state: dict) -> None:
    state = {**state, "updated_at": time.time()}
    _LOCAL_JOB_CACHE[job_id] = state
    if len(_LOCAL_JOB_CACHE) > 200:
        oldest = next(iter(_LOCAL_JOB_CACHE))
        _LOCAL_JOB_CACHE.pop(oldest, None)
    client = _redis_client()
    if client is None:
        return
    try:
        client.setex(_JOB_KEY_PREFIX + job_id, _JOB_TTL_SECONDS, json.dumps(state, ensure_ascii=False))
    except Exception:  # noqa: BLE001 - best-effort status cache
        log.debug("redis write_job_state failed for %s", job_id, exc_info=True)
    finally:
        try:
            client.close()
        except Exception:  # noqa: BLE001
            pass


def _expire_stale_job(state: dict | None) -> dict | None:
    """Report a job that stopped updating before it finished as failed, so the page stops waiting."""
    if not state or state.get("state") in ("done", "failed"):
        return state
    if time.time() - state.get("updated_at", time.time()) <= _JOB_STALE_SECONDS:
        return state
    models = {
        key: ({**m, "status": "error", "error": "Did not run."} if m.get("status") == "pending" else m)
        for key, m in (state.get("models") or {}).items()
    }
    error = (
        "The job has not started: the server may be busy or its worker down. Proposals may still"
        " appear later; reload the item before trying again."
        if state.get("state") == "queued"
        else "The job stopped before it finished. Try again."
    )
    return {**state, "state": "failed", "error": error, "models": models}


def read_job_state(job_id: str) -> dict | None:
    client = _redis_client()
    if client is not None:
        try:
            raw = client.get(_JOB_KEY_PREFIX + job_id)
            if raw:
                return _expire_stale_job(json.loads(raw))
        except Exception:  # noqa: BLE001
            log.debug("redis read_job_state failed for %s", job_id, exc_info=True)
        finally:
            try:
                client.close()
            except Exception:  # noqa: BLE001
                pass
    return _expire_stale_job(_LOCAL_JOB_CACHE.get(job_id))


def _extract_instrument_fields(instrument_code: str, locale_code: str, item_key: str) -> tuple[list[dict], str]:
    """Extract English translatable fields + English contexts for one question/choice list."""
    from app.services.translator_workbench_service import build_item_fields_for_proposals

    fields = build_item_fields_for_proposals(instrument_code, locale_code, item_key)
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
    out = []
    hash_pairs = []
    for f in fields:
        en = f["english"]
        if not en or not en.strip():
            continue
        ctx = note_fn((f["item_kind"], f["item_key"], f["field"]))
        out.append({
            "field_key": f["field_key"],
            "english": en,
            "context": ctx,
            "is_ui": False,
        })
        hash_pairs.append((f["field_key"], en))
    return out, compute_source_hash(hash_pairs)


def _extract_ui_screen_fields(locale_code: str, screen_id: str) -> tuple[list[dict], str]:
    screens = list_ui_screens(locale_code)
    target = next((s for s in screens if s["screen_id"] == screen_id), None)
    if target is None:
        return [], ""
    ref = _bundle(BASE_LOCALE)
    note_fn = ui_contexts(ref)
    out = []
    hash_pairs = []
    for row in target["rows"]:
        key = row["key"]
        en = row["english"]
        if not en or not str(en).strip():
            continue
        ctx = f"Screen: {target['title']}. {note_fn(key)}"
        out.append({
            "field_key": key,
            "english": en,
            "context": ctx,
            "is_ui": True,
        })
        hash_pairs.append((key, en))
    return out, compute_source_hash(hash_pairs)


def _valid_proposal(text: str, english: str, locale_code: str, *, is_ui: bool) -> bool:
    cleaned = (text or "").strip()
    if not cleaned or len(cleaned) > MAX_TRANSLATION_TEXT_CHARS:
        return False
    try:
        validate_translation_text(cleaned, english)
    except InvalidTranslationText:
        return False
    if sorted(_REFERENCE_RE.findall(cleaned)) != sorted(_REFERENCE_RE.findall(english)):
        return False
    if sorted(_TAG_RE.findall(cleaned)) != sorted(_TAG_RE.findall(english)):
        return False
    if is_ui and _placeholders(cleaned) != _placeholders(english):
        return False
    return script_ok(locale_code, cleaned)


def _call_single_model(app, spec: dict, locale_code: str, texts: list[str], contexts: list[str]) -> list[str]:
    mod = _PROVIDER_MODULES[spec["provider"]]
    settings = {"model": spec["model_id"]}
    if spec.get("location"):
        settings["location"] = spec["location"]
    with app.app_context():
        return mod.translate_batch(
            texts,
            locale_code,
            contexts=contexts,
            settings=settings,
        )


def generate_item_proposals(
    scope_type: str,
    scope_code: str,
    locale_code: str,
    item_key: str,
    *,
    model_keys: list[str] | None = None,
    actor_id=None,
    job_id: str | None = None,
    track: str | None = None,
) -> dict:
    """Generate and cache multi-model proposals for one question or UI screen."""
    if scope_type == SCOPE_INSTRUMENT:
        fields, source_hash = _extract_instrument_fields(scope_code, locale_code, item_key)
    elif scope_type == SCOPE_UI_SCREEN:
        fields, source_hash = _extract_ui_screen_fields(locale_code, item_key)
    else:
        raise ValueError(f"Unsupported scope_type: {scope_type!r}")

    all_specs = proposal_model_specs()
    selected = [
        s for s in all_specs
        if s["configured"] and (not model_keys or s["model_key"] in model_keys)
    ]

    model_status = {
        s["model_key"]: {
            "model_key": s["model_key"],
            "label": s["label"],
            "provider": s["provider"],
            "status": "pending",
            "saved": 0,
            "error": None,
        }
        for s in selected
    }

    job_state = {
        "job_id": job_id,
        "scope_type": scope_type,
        "scope_code": scope_code,
        "locale_code": locale_code,
        "track": track,
        "item_key": item_key,
        "state": "running" if selected and fields else "done",
        "models": model_status,
    }
    if job_id:
        write_job_state(job_id, job_state)

    if not selected or not fields:
        job_state["state"] = "done"
        if job_id:
            write_job_state(job_id, job_state)
        return job_state

    # Close any open read transaction before multi-minute external LLM calls so
    # PostgreSQL idle_in_transaction_session_timeout cannot kill the connection.
    db.session.commit()

    texts = [f["english"] for f in fields]
    contexts = [f["context"] for f in fields]
    app = current_app._get_current_object()

    with ThreadPoolExecutor(max_workers=min(len(selected), 5)) as pool:
        futures = {
            pool.submit(_call_single_model, app, spec, locale_code, texts, contexts): spec
            for spec in selected
        }
        for future in as_completed(futures):
            spec = futures[future]
            mkey = spec["model_key"]
            try:
                translated_list = future.result()
                if not isinstance(translated_list, list) or len(translated_list) != len(fields):
                    raise ValueError("unexpected reply length")
                saved_count = 0
                now = datetime.now(UTC)
                for f, candidate_text in zip(fields, translated_list):
                    if not _valid_proposal(candidate_text, f["english"], locale_code, is_ui=f["is_ui"]):
                        continue
                    cleaned = candidate_text.strip()
                    existing = db.session.get(
                        MapTranslationProposal,
                        (scope_type, scope_code, locale_code, item_key, f["field_key"], mkey),
                    )
                    if existing is None:
                        existing = MapTranslationProposal(
                            scope_type=scope_type,
                            scope_code=scope_code,
                            locale_code=locale_code,
                            item_key=item_key,
                            field_key=f["field_key"],
                            model_key=mkey,
                        )
                        db.session.add(existing)
                    existing.provider = spec["provider"]
                    existing.model_id = spec["model_id"]
                    existing.proposed_text = cleaned
                    existing.source_hash = source_hash
                    existing.generated_by_user_id = actor_id
                    existing.generated_at = now
                    saved_count += 1
                db.session.commit()
                model_status[mkey]["status"] = "done"
                model_status[mkey]["saved"] = saved_count
                if saved_count == 0:
                    model_status[mkey]["error"] = "No reply passed placeholder/script checks."
            except Exception as exc:  # noqa: BLE001 - isolate model failures per card
                db.session.rollback()
                log.warning(
                    "proposal generation failed | scope=%s/%s | locale=%s | model=%s | err=%s",
                    scope_type,
                    item_key,
                    locale_code,
                    mkey,
                    type(exc).__name__,
                )
                model_status[mkey]["status"] = "error"
                model_status[mkey]["error"] = f"{spec['label']} could not generate a proposal."

            if job_id:
                write_job_state(job_id, job_state)

    job_state["state"] = "done"
    if job_id:
        write_job_state(job_id, job_state)
    return job_state
