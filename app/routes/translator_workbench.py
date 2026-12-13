"""Translator Question-by-Question Revalidation Workbench routes (digitva-gqp5t).

Mounted on the ``admin`` blueprint under:
- Pages:
  * ``GET /admin/translator-workbench``
  * ``GET /admin/translator-workbench/<locale>``
- APIs:
  * ``GET  /admin/api/translator-workbench/hub``
  * ``GET  /admin/api/translator-workbench/<locale>/outline``
  * ``GET  /admin/api/translator-workbench/<locale>/item``
  * ``POST /admin/api/translator-workbench/<locale>/review``
  * ``POST /admin/api/translator-workbench/<locale>/proposals``
  * ``GET  /admin/api/translator-workbench/<locale>/proposals/<job_id>``

Every route enforces ``@role_required("admin", "translator")`` and checks
per-locale assignment via :func:`app.services.authz.translators.can_translate`.
Pending district-staff suggestions remain admin-only and are never loaded or
exposed here.
"""

from __future__ import annotations

import logging
import re
import uuid

from flask import jsonify, make_response, render_template, request
from flask_login import current_user

from app import db, limiter
from app.decorators import role_required
from app.models.map_translation_reviews import SCOPE_INSTRUMENT, SCOPE_UI_SCREEN
from app.routes._json import _json_dict, _json_error
from app.routes.admin import admin
from app.services.authz.translators import can_translate
from app.services.instrument_translation_service import (
    BASE_INSTRUMENT_CODE,
    InstrumentTranslationError,
    InvalidTranslationText,
)
from app.services.translation_proposal_service import (
    proposal_model_specs,
    read_job_state,
    write_job_state,
)
from app.services.translator_workbench_service import (
    ALL_TRACKS,
    TRACK_APP_SCREENS,
    get_workbench_item,
    locale_outline,
    submit_workbench_review,
    workbench_hub_summary,
    workbench_review_deltas,
)
from app.services.ui_string_service import InvalidUiStringText, UiStringError
from app.utils.va_permission.va_permission_01_abortwithflash import (
    va_permission_abortwithflash,
)

log = logging.getLogger(__name__)

_API = "/api/translator-workbench"
_JOB_ID_RE = re.compile(r"^[0-9a-f]{32}$")


def _guard(locale: str | None = None):
    if current_user.is_admin():
        return None
    if locale is None or not can_translate(current_user, locale):
        return _json_error("You are not a translator for this language.", 403)
    return None


def _instrument(raw: str | None) -> str:
    if not isinstance(raw, str):
        return BASE_INSTRUMENT_CODE
    return (raw or BASE_INSTRUMENT_CODE).strip().upper()


def _no_store(payload, status_code: int = 200):
    resp = make_response(jsonify(payload), status_code)
    resp.headers["Cache-Control"] = "private, no-store"
    return resp


# ---------------------------------------------------------------------------
# HTML Pages
# ---------------------------------------------------------------------------


@admin.get("/translator-workbench")
@role_required("admin", "translator")
def admin_translator_workbench_hub():
    """Assigned-locales workbench hub with per-track review progress."""
    return render_template(
        "admin/translator_workbench_hub.html",
        instrument_code=_instrument(request.args.get("instrument_code")),
        is_admin=current_user.is_admin(),
    )


@admin.get("/translator-workbench/<locale>")
@role_required("admin", "translator")
def admin_translator_workbench(locale):
    """3-column question-by-question and screen-by-screen translator workbench."""
    clean_locale = (locale or "").strip()
    if not current_user.is_admin() and not can_translate(current_user, clean_locale):
        va_permission_abortwithflash("You are not a translator for this language.", 403)
    return render_template(
        "admin/translator_workbench.html",
        instrument_code=_instrument(request.args.get("instrument_code")),
        locale=clean_locale,
        is_admin=current_user.is_admin(),
    )


# ---------------------------------------------------------------------------
# JSON APIs
# ---------------------------------------------------------------------------


@admin.get(f"{_API}/hub")
@role_required("admin", "translator")
def admin_translator_workbench_hub_api():
    """Return locale cards with Overall + 4-track reviewed/pending/flagged counts."""
    instrument_code = _instrument(request.args.get("instrument_code"))
    try:
        data = workbench_hub_summary(current_user, instrument_code=instrument_code)
    except InstrumentTranslationError as exc:
        return _json_error(str(exc), 400)
    return _no_store(data)


@admin.get(f"{_API}/<locale>/outline")
@role_required("admin", "translator")
def admin_translator_workbench_outline(locale):
    """Return the 4-track section & question/screen outline for *locale*."""
    clean_locale = (locale or "").strip()
    if err := _guard(clean_locale):
        return err
    instrument_code = _instrument(request.args.get("instrument_code"))
    try:
        data = locale_outline(instrument_code, clean_locale)
    except InstrumentTranslationError as exc:
        return _json_error(str(exc), 404)
    return _no_store(data)


@admin.get(f"{_API}/<locale>/item")
@role_required("admin", "translator")
def admin_translator_workbench_item(locale):
    """Return full 3-column payload for one question or Track 4 screen."""
    clean_locale = (locale or "").strip()
    if err := _guard(clean_locale):
        return err
    instrument_code = _instrument(request.args.get("instrument_code"))
    track = (request.args.get("track") or "").strip() or None
    item_key = (request.args.get("item_key") or "").strip() or None
    if track is not None and track not in ALL_TRACKS:
        return _json_error(f"track must be one of {', '.join(ALL_TRACKS)}.", 400)
    try:
        data = get_workbench_item(
            instrument_code,
            clean_locale,
            track=track,
            item_key=item_key,
        )
    except InstrumentTranslationError as exc:
        return _json_error(str(exc), 404)
    return _no_store(data)


@admin.post(f"{_API}/<locale>/review")
@role_required("admin", "translator")
def admin_translator_workbench_review(locale):
    """Save edits or confirm/flag a single question or UI screen."""
    clean_locale = (locale or "").strip()
    if err := _guard(clean_locale):
        return err
    payload, err = _json_dict(request)
    if err is not None:
        return err
    raw_inst = payload.get("instrument_code")
    if raw_inst is not None and not isinstance(raw_inst, str):
        return _json_error("instrument_code must be a string.", 400)
    instrument_code = _instrument(raw_inst)
    track = payload.get("track")
    item_key = payload.get("item_key")
    action = payload.get("action")
    edits = payload.get("edits")
    accept_fields = payload.get("accept_fields")
    revert_fields = payload.get("revert_fields")
    note = payload.get("note")

    if not isinstance(track, str) or track not in ALL_TRACKS:
        return _json_error(f"track must be one of {', '.join(ALL_TRACKS)}.", 400)
    if not isinstance(item_key, str) or not item_key.strip():
        return _json_error("item_key is required.", 400)
    if not isinstance(action, str) or action not in ("confirm", "save", "flag"):
        return _json_error("action must be 'confirm', 'save', or 'flag'.", 400)
    if edits is not None and not isinstance(edits, dict):
        return _json_error("edits must be an object.", 400)
    if accept_fields is not None and (
        not isinstance(accept_fields, list) or any(not isinstance(x, str) for x in accept_fields)
    ):
        return _json_error("accept_fields must be a list of strings.", 400)
    if revert_fields is not None and (
        not isinstance(revert_fields, list) or any(not isinstance(x, str) for x in revert_fields)
    ):
        return _json_error("revert_fields must be a list of strings.", 400)
    if note is not None and not isinstance(note, str):
        return _json_error("note must be a string.", 400)

    try:
        outcome = submit_workbench_review(
            instrument_code,
            clean_locale,
            track=track,
            item_key=item_key.strip(),
            action=action,
            edits=edits,
            accept_fields=accept_fields,
            revert_fields=revert_fields,
            note=note,
            actor_id=current_user.user_id,
        )
    except (InvalidTranslationText, InvalidUiStringText) as exc:
        db.session.rollback()
        return _no_store({"error": str(exc), "code": "invalid_translation"}, 422)
    except (InstrumentTranslationError, UiStringError) as exc:
        db.session.rollback()
        return _no_store({"error": str(exc)}, 422)
    db.session.commit()

    refreshed = get_workbench_item(
        instrument_code,
        clean_locale,
        track=track,
        item_key=item_key.strip(),
    )
    outline_item, track_summary = workbench_review_deltas(
        instrument_code,
        clean_locale,
        track=track,
        item_key=item_key.strip(),
    )
    return _no_store({
        "review": outcome,
        "item": refreshed,
        "outline_item": outline_item,
        "track_summary": track_summary,
    })


@admin.post(f"{_API}/<locale>/proposals")
@role_required("admin", "translator")
@limiter.limit("30 per hour")
def admin_translator_workbench_proposals_create(locale):
    """Queue single-question or single-screen AI proposal regeneration."""
    clean_locale = (locale or "").strip()
    if err := _guard(clean_locale):
        return err

    payload, err = _json_dict(request)
    if err is not None:
        return err
    raw_inst = payload.get("instrument_code")
    if raw_inst is not None and not isinstance(raw_inst, str):
        return _json_error("instrument_code must be a string.", 400)
    instrument_code = _instrument(raw_inst)
    track = payload.get("track")
    item_key = payload.get("item_key")
    requested_models = payload.get("models")

    if not isinstance(track, str) or track not in ALL_TRACKS:
        return _json_error(f"track must be one of {', '.join(ALL_TRACKS)}.", 400)
    if not isinstance(item_key, str) or not item_key.strip():
        return _json_error("item_key is required.", 400)

    specs = proposal_model_specs()
    valid_keys = {s["model_key"] for s in specs}
    if requested_models is not None:
        if not isinstance(requested_models, list) or any(
            not isinstance(m, str) or m not in valid_keys for m in requested_models
        ):
            return _json_error("models must be a list of valid model keys.", 400)
        selected = [s for s in specs if s["configured"] and (not requested_models or s["model_key"] in requested_models)]
    else:
        selected = [s for s in specs if s["configured"]]

    if not selected:
        return _json_error("No AI proposal providers are configured on this server.", 409)

    try:
        item = get_workbench_item(
            instrument_code,
            clean_locale,
            track=track,
            item_key=item_key.strip(),
        )
    except InstrumentTranslationError as exc:
        return _json_error(str(exc), 404)
    if item["item_key"] != item_key.strip() or item["track"] != track:
        return _json_error(f"Unknown item {item_key!r} in track {track!r}.", 404)

    scope_type = SCOPE_UI_SCREEN if track == TRACK_APP_SCREENS else SCOPE_INSTRUMENT
    scope_code = "expo" if scope_type == SCOPE_UI_SCREEN else instrument_code
    job_id = uuid.uuid4().hex
    chosen_keys = [s["model_key"] for s in selected]

    initial_state = {
        "job_id": job_id,
        "scope_type": scope_type,
        "scope_code": scope_code,
        "locale_code": clean_locale,
        "track": track,
        "item_key": item_key.strip(),
        "state": "queued",
        "models": {
            s["model_key"]: {
                "model_key": s["model_key"],
                "label": s["label"],
                "provider": s["provider"],
                "status": "pending",
                "saved": 0,
                "error": None,
            }
            for s in selected
        },
    }
    write_job_state(job_id, initial_state)

    from app.tasks.instrument_translation_tasks import generate_translation_proposals

    generate_translation_proposals.delay(
        scope_type,
        scope_code,
        clean_locale,
        item_key.strip(),
        model_keys=chosen_keys,
        actor_id=str(current_user.user_id),
        job_id=job_id,
        track=track,
    )
    log.info(
        "workbench proposals queued | by=%s | locale=%s | scope=%s/%s | models=%s",
        current_user.user_id,
        clean_locale,
        scope_type,
        item_key.strip(),
        chosen_keys,
    )
    return _no_store(initial_state, 202)


@admin.get(f"{_API}/<locale>/proposals/<job_id>")
@role_required("admin", "translator")
def admin_translator_workbench_proposals_status(locale, job_id):
    """Poll single-item AI proposal job status and return fresh deduplicated item proposals."""
    clean_locale = (locale or "").strip()
    if err := _guard(clean_locale):
        return err
    if not _JOB_ID_RE.fullmatch(job_id or ""):
        return _json_error("Invalid proposal job id.", 400)
    state = read_job_state(job_id)
    if state is None or state.get("locale_code") != clean_locale:
        return _json_error("Proposal job not found or expired.", 404)

    instrument_code = (
        BASE_INSTRUMENT_CODE
        if state.get("scope_type") == SCOPE_UI_SCREEN
        else (state.get("scope_code") or BASE_INSTRUMENT_CODE)
    )
    track = (
        TRACK_APP_SCREENS
        if state.get("scope_type") == SCOPE_UI_SCREEN
        else (state.get("track") or None)
    )
    try:
        item = get_workbench_item(
            instrument_code,
            clean_locale,
            track=track,
            item_key=state.get("item_key"),
        )
    except InstrumentTranslationError:
        item = None

    return _no_store({"job": state, "item": item})
