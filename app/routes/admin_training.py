"""Training sessions API and panel (Training & demo project, TRN01).

Thin HTTP layer over ``app.services.training_demo_service``; routes hang off
the ``admin`` blueprint (``/admin/api/training/...``). Admin only, every write
a POST with the X-CSRFToken header (the app-wide CSRF check). Policy:
docs/policy/training-demo-project.md.
"""
import logging
from datetime import UTC

import sqlalchemy as sa
from flask import Response, jsonify, render_template, request
from flask_login import current_user

from app import db, limiter
from app.decorators import role_required
from app.models.mas_training import PARTICIPANT_ROLES, SESSION_TYPES
from app.routes._json import _json_error
from app.routes.admin import admin
from app.services import training_demo_service as service

log = logging.getLogger(__name__)

_API = "/api/training"
_STATUS = {
    "session_not_found": 404,
    "participant_not_found": 404,
    "unknown_user": 404,
    "project_missing": 409,
    "target_not_configured": 409,
    "already_participant": 409,
    "session_closed": 409,
    "no_free_coder_slot": 409,
    "coder_language_missing": 409,
    "session_unit_conflict": 409,
    "not_enough_source_cases": 409,
    "source_form_missing": 409,
    "report_forbidden": 403,
    "bulk_refused": 409,
    "corpus_missing": 409,
    "corpus_cases_ineligible": 409,
    "target_not_allowed": 409,
    "role_not_in_session_type": 409,
    "import_refused": 400,
}


def _fail(exc: service.TrainingDemoError):
    return _json_error(exc.message, _STATUS.get(exc.code, 400))


def _body() -> dict:
    payload = request.get_json(silent=True)
    return payload if isinstance(payload, dict) else {}


def _text(payload: dict, key: str, limit: int) -> str:
    value = payload.get(key)
    return value.strip()[:limit] if isinstance(value, str) else ""


def _roles(payload: dict) -> list:
    """``roles`` (a list) or the legacy single ``role``; the service validates the names."""
    roles = payload.get("roles")
    if isinstance(roles, list):
        return [r.strip()[:32] if isinstance(r, str) else "" for r in roles[:len(PARTICIPANT_ROLES) * 2]]
    return [_text(payload, "role", 32)]


@admin.get("/panels/training-sessions")
@role_required("admin")
def admin_panel_training_sessions():
    return render_template(
        "admin/panels/training_sessions.html",
        roles=PARTICIPANT_ROLES,
        type_roles={t: sorted(r) for t, r in service._TYPE_ROLES.items()},
        configured=service.training_configured(),
    )


@admin.get(f"{_API}/sessions")
@role_required("admin")
def training_sessions_list():
    return jsonify({
        "configured": service.training_configured(),
        "sessions": service.list_training_sessions(),
    })


@admin.post(f"{_API}/sessions")
@role_required("admin")
@limiter.limit("10 per hour")
def training_sessions_create():
    """Create a session. ``session_type`` (interviewer, coder, self_coding) is
    required here (400 ``type_required``); ``coder_slots`` defaults per type
    (0 for interviewer, else 20) and is checked by the service; anything else
    is a 400. A typed session copies nothing at creation."""
    payload = _body()
    session_type = payload.get("session_type")
    try:
        if session_type not in SESSION_TYPES:
            raise service.TrainingDemoError("type_required")
        summary = service.create_training_session(
            payload.get("name"), current_user._get_current_object(),
            coder_slots=payload.get("coder_slots", service.default_coder_slots(session_type)),
            session_type=session_type,
        )
    except service.TrainingDemoError as exc:
        return _fail(exc)
    return jsonify(summary), 201


@admin.get(f"{_API}/sessions/<ref>")
@role_required("admin")
def training_session_detail(ref):
    try:
        return jsonify(service.get_training_session(ref))
    except service.TrainingDemoError as exc:
        return _fail(exc)


@admin.post(f"{_API}/sessions/<ref>/participants")
@role_required("admin")
def training_participant_add(ref):
    payload = _body()
    try:
        participant = service.add_participant(
            ref, _text(payload, "email", 254), _roles(payload), current_user._get_current_object()
        )
    except service.TrainingDemoError as exc:
        return _fail(exc)
    return jsonify(participant), 201


@admin.post(f"{_API}/sessions/<ref>/participants/remove")
@role_required("admin")
def training_participant_remove(ref):
    payload = _body()
    try:
        participant = service.remove_participant(
            ref, _text(payload, "user_id", 64), _text(payload, "role", 32), current_user._get_current_object()
        )
    except service.TrainingDemoError as exc:
        return _fail(exc)
    return jsonify(participant)


@admin.get(f"{_API}/sessions/<ref>/candidates")
@role_required("admin")
def training_candidates(ref):
    """Users who could be added: filtered by creation date and creator, bounded."""
    args = request.args
    try:
        limit = int(args.get("limit", "50"))
    except ValueError:
        return _json_error("A filter value is not valid.", 400)
    try:
        return jsonify(service.training_candidates(
            ref, current_user._get_current_object(),
            created_since=args.get("created_since", "")[:10], created_by=args.get("created_by", "me"),
            query=args.get("query", ""), limit=limit, tz_name=getattr(current_user, "timezone", None),
        ))
    except service.TrainingDemoError as exc:
        return _fail(exc)


@admin.get(f"{_API}/user-suggestions")
@role_required("admin")
@limiter.limit("60 per minute")
def training_user_suggestions():
    """Up to 8 active accounts whose name, email or mobile contains ``q``,
    for the add-participant box (the Add worker lookup, admin channel), each
    with when the account was added and whether it is activated (knows a
    working password, as the People grid's "Activated"); one extra query."""
    from app.models import VaUsers
    from app.services.organization_service import suggest_existing_users
    from app.services.user_account_service import has_usable_password

    suggestions = suggest_existing_users(request.args.get("q"), is_admin=True)
    users = {
        str(user.user_id): user
        for user in db.session.scalars(
            sa.select(VaUsers).where(VaUsers.user_id.in_([s["user_id"] for s in suggestions]))
        )
    } if suggestions else {}
    for suggestion in suggestions:
        user = users.get(suggestion["user_id"])
        created = user.user_created_at if user else None
        if created is not None and created.tzinfo is None:
            created = created.replace(tzinfo=UTC)  # stored naive UTC, as the People grid reads it
        suggestion["added_at"] = created.isoformat() if created else None
        suggestion["activated"] = bool(user and has_usable_password(user))
    return jsonify({"suggestions": suggestions})


@admin.post(f"{_API}/sessions/<ref>/participants/bulk")
@role_required("admin")
def training_participants_bulk(ref):
    """Preview (``dry_run``, the default) or apply adding many users in one or more roles."""
    payload = _body()
    user_ids = payload.get("user_ids")
    try:
        result = service.bulk_add_participants(
            ref, user_ids if isinstance(user_ids, list) else [], _roles(payload),
            current_user._get_current_object(), dry_run=payload.get("dry_run", True) is not False,
        )
    except service.TrainingDemoError as exc:
        return _fail(exc)
    if result.get("applied") is False:
        return jsonify({"error": service.MESSAGES["bulk_refused"], **result}), 409
    return jsonify(result)


@admin.post(f"{_API}/sessions/<ref>/import")
@role_required("admin")
@limiter.limit("30 per hour")
def training_import(ref):
    """Create missing accounts and enrol them in one step (multipart: ``file``
    CSV or XLSX with ``email,name,phone``; ``kind`` interviewer, coder or both,
    as the session type allows; ``dry_run`` "1" by default). The apply's
    one-time sign-in codes are only in this no-store response, never logged."""
    from werkzeug.exceptions import RequestEntityTooLarge

    from app.services.tabular_import_service import TabularImportError, parse_table

    request.max_content_length = service.IMPORT_MAX_BYTES + 64 * 1024
    try:
        uploaded = request.files.get("file")
    except RequestEntityTooLarge:
        return _json_error("The upload exceeds the 1 MB limit.", 413)
    if uploaded is None or not uploaded.filename or not uploaded.filename.lower().endswith((".csv", ".xlsx")):
        return _json_error("Upload a CSV or XLSX with the columns email, name, phone as 'file'.", 400)
    dry_run = request.form.get("dry_run", "1") != "0"
    try:
        rows = parse_table(uploaded.stream, uploaded.filename, service.IMPORT_HEADERS,
                           max_bytes=service.IMPORT_MAX_BYTES, max_rows=service.BULK_MAX)
    except TabularImportError as exc:
        return _json_error(str(exc), 400)
    for row in rows:
        for header in service.IMPORT_HEADERS:
            row[header] = str(row.get(header) or "")
    try:
        result = service.import_trainees(
            ref, rows, (request.form.get("kind") or "")[:16], current_user._get_current_object(), dry_run=dry_run,
        )
    except service.TrainingDemoError as exc:
        return _fail(exc)
    if result.get("applied") is False:
        response = jsonify({"error": service.MESSAGES["bulk_refused"], **result})
        response.status_code = 409
    else:
        response = jsonify(result)
    response.headers["Cache-Control"] = "no-store"
    return response


@admin.get(f"{_API}/sessions/<ref>/trainees")
@role_required("admin")
def training_trainees(ref):
    """Trainees with their graduation role and the close checklist's sync state."""
    try:
        return jsonify(service.graduation_trainees(ref, current_user._get_current_object()))
    except service.TrainingDemoError as exc:
        return _fail(exc)


@admin.post(f"{_API}/sessions/<ref>/graduate")
@role_required("admin")
def training_graduate(ref):
    """Preview (``dry_run``, the default) or save real grants for trainees:
    ``{project_id, rows: [{user_id, org_unit_code, cadre_code, language_codes}],
    confirm: [user_id]}``. Per-row refusals are in ``rows``."""
    payload = _body()
    try:
        result = service.graduate(
            ref, _text(payload, "project_id", 6), payload.get("rows"), current_user._get_current_object(),
            dry_run=payload.get("dry_run", True) is not False,
            confirm=payload.get("confirm") if isinstance(payload.get("confirm"), list) else [],
        )
    except service.TrainingDemoError as exc:
        return _fail(exc)
    return jsonify(result)


@admin.get(f"{_API}/sessions/<ref>/graduation.csv")
@role_required("admin")
def training_graduation_csv(ref):
    """The session's participants as an organization users import CSV."""
    args = request.args
    try:
        body = service.graduation_csv(
            ref, current_user._get_current_object(), role=args.get("role", "")[:32],
            org_unit_code=args.get("org_unit_code", "")[:40], cadre_code=args.get("cadre_code", "")[:40],
        )
    except service.TrainingDemoError as exc:
        return _fail(exc)
    return Response(body, mimetype="text/csv", headers={
        "Content-Disposition": 'attachment; filename="training_graduation.csv"',
        "Cache-Control": "no-store",
    })


@admin.post(f"{_API}/sessions/<ref>/close")
@role_required("admin")
def training_session_close(ref):
    try:
        return jsonify(service.close_training_session(ref, current_user._get_current_object()))
    except service.TrainingDemoError as exc:
        return _fail(exc)


@admin.post(f"{_API}/sessions/<ref>/reopen")
@role_required("admin")
def training_session_reopen(ref):
    try:
        return jsonify(service.reopen_training_session(ref, current_user._get_current_object()))
    except service.TrainingDemoError as exc:
        return _fail(exc)
