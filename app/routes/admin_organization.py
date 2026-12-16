"""Admin JSON API and panel for the health-system organization master data.

Thin HTTP layer over ``app.services.organization_service``; every rule lives
there. Routes hang off the ``admin`` blueprint (``/admin/api/organization/...``).
Plan: docs/planning/health-system-organization-model-plan.md
"""
import csv
import io
import logging
import re
import uuid
from datetime import UTC, datetime, timedelta

import sqlalchemy as sa
from flask import abort, current_app, jsonify, render_template, request, url_for
from flask_login import current_user
from werkzeug.exceptions import RequestEntityTooLarge

from app import db, limiter
from app.decorators import export_required, role_required
from app.models import (
    MapOrgLevelCadre,
    MasCadre,
    MasOrgUnit,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaProjectMaster,
    VaStatuses,
    VaUserAccessGrants,
    VaUsers,
)
from app.models.mas_organization import RETIRED_LEVEL_CADRE_FLAGS
from app.models.va_background_jobs import JOB_DONE, JOB_FAILED, JOB_KIND_MEMBERS_IMPORT
from app.routes._json import _json_error
from app.routes.admin import _current_user_can_manage_project, admin
from app.services import authz, collection_hold, org_grant_service
from app.services import background_job_service as background_jobs
from app.services import organization_service as org
from app.services import project_user_import_service as user_import
from app.services import worker_enrolment_service as enrolment
from app.services.user_account_service import canonical_mobile

log = logging.getLogger(__name__)

_API = "/api/organization/<project_id>"


def _guard(project_id, *, roster=False):
    """Return an error response when the user may not manage this project.

    Every route here calls this first, so it is also the one place that
    refuses writes (any non-GET: seed, levels, units, cadres, level-cadre grid,
    workers, coding gates, import including its dry run) to a project not in
    'organization' structure mode. Reads stay open so an existing tree can
    still be inspected and exported. Policy: docs/policy/organization-model.md
    ("Project structure mode").

    *roster*: the route also serves the project's People roster, so a
    project-scope data manager of it passes too (``_may_use_roster``); the
    route then applies the data-manager limits itself (``_roster_dm``).
    """
    if not (_current_user_can_manage_project(project_id) or (roster and _may_use_roster(project_id))):
        return _json_error("You do not have access to that project.", 403)
    if request.method != "GET":
        try:
            org.require_organization_mode(project_id)
        except org.OrganizationError as exc:
            return _json_error(str(exc), 409)
    return None


def _payload():
    return request.get_json(silent=True) or {}


def _roster_dm(project_id):
    """Whether the caller passed ``_guard(..., roster=True)`` only as the
    project's data manager (not an admin or its PI)."""
    return not _current_user_can_manage_project(project_id)


def _include_inactive():
    return request.args.get("include_inactive") == "1"


def _commit_and_log(action, project_id, detail):
    db.session.commit()
    log.info(
        "organization %s | project=%s | by=%s | %s",
        action, project_id, getattr(current_user, "user_id", None), detail,
    )


# ---------------------------------------------------------------------------
# Panel
# ---------------------------------------------------------------------------


@admin.get("/panels/organization")
@role_required("admin", "project_pi")
def admin_panel_organization():
    return render_template(
        "admin/panels/organization.html", project_id=request.args.get("project_id")
    )


# ---------------------------------------------------------------------------
# Summary and template
# ---------------------------------------------------------------------------


@admin.get(_API)
@role_required("admin", "project_pi")
def admin_org_summary(project_id):
    if err := _guard(project_id):
        return err
    try:
        return jsonify(
            {
                "levels": [org.serialize_level(lv) for lv in org.list_levels(project_id, include_inactive=_include_inactive())],
                "cadres": [org.serialize_cadre(c) for c in org.list_cadres(project_id, include_inactive=_include_inactive())],
                "level_cadres": org.list_level_cadres(project_id),
                "units": org.get_unit_tree(project_id, include_inactive=_include_inactive()),
                "workers": org.list_workers(project_id, include_inactive=_include_inactive()),
            }
        )
    except org.OrganizationError as exc:
        return _json_error(str(exc), 400)


@admin.post(f"{_API}/seed-template")
@role_required("admin", "project_pi")
def admin_org_seed_template(project_id):
    if err := _guard(project_id):
        return err
    try:
        counts = org.seed_default_organization(project_id, include_cadres=bool(_payload().get("include_cadres", True)))
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("seed-template", project_id, counts)
    return jsonify({"seeded": counts})


# ---------------------------------------------------------------------------
# Levels
# ---------------------------------------------------------------------------


@admin.get(f"{_API}/levels")
@role_required("admin", "project_pi")
def admin_org_levels(project_id):
    if err := _guard(project_id):
        return err
    return jsonify({"levels": [org.serialize_level(lv) for lv in org.list_levels(project_id, include_inactive=_include_inactive())]})


@admin.post(f"{_API}/levels")
@role_required("admin", "project_pi")
def admin_org_create_level(project_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    try:
        level = org.create_level(
            project_id,
            level_code=p.get("level_code"),
            level_name=p.get("level_name"),
            depth=p.get("depth"),
            is_optional=bool(p.get("is_optional", False)),
        )
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("level-create", project_id, level.level_code)
    return jsonify({"level": org.serialize_level(level)}), 201


@admin.patch(f"{_API}/levels/<org_level_id>")
@role_required("admin", "project_pi")
def admin_org_update_level(project_id, org_level_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    allowed = {k: p[k] for k in ("level_code", "level_name", "depth", "is_optional", "is_active") if k in p}
    try:
        level = org.update_level(project_id, org_level_id, **allowed)
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("level-update", project_id, level.level_code)
    return jsonify({"level": org.serialize_level(level)})


# ---------------------------------------------------------------------------
# Units
# ---------------------------------------------------------------------------

_UNIT_FIELDS = (
    "org_level_id", "parent_org_unit_id", "unit_code", "unit_name", "address", "phone",
    "latitude", "longitude", "google_maps_url", "remarks",
)


@admin.get(f"{_API}/units")
@role_required("admin", "project_pi")
def admin_org_units(project_id):
    if err := _guard(project_id):
        return err
    if request.args.get("tree") == "1":
        return jsonify({"units": org.get_unit_tree(project_id, include_inactive=_include_inactive())})
    return jsonify({"units": org.list_units(project_id, include_inactive=_include_inactive())})


@admin.post(f"{_API}/units")
@role_required("admin", "project_pi")
def admin_org_create_unit(project_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    try:
        unit = org.create_unit(project_id, **{k: p.get(k) for k in _UNIT_FIELDS})
        serialized = org.serialize_unit(unit, parent_code=unit.parent.unit_code if unit.parent else None)
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("unit-create", project_id, unit.unit_code)
    return jsonify({"unit": serialized}), 201


@admin.patch(f"{_API}/units/<org_unit_id>")
@role_required("admin", "project_pi")
def admin_org_update_unit(project_id, org_unit_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    allowed = {
        k: p[k]
        for k in _UNIT_FIELDS
        + ("is_active", "reparent_children_to_org_unit_id", "cascade_deactivate_children")
        if k in p
    }
    try:
        unit = org.update_unit(project_id, org_unit_id, **allowed)
        serialized = org.serialize_unit(unit, parent_code=unit.parent.unit_code if unit.parent else None)
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("unit-update", project_id, unit.unit_code)
    return jsonify({"unit": serialized})


@admin.post(f"{_API}/units/place")
@role_required("admin", "project_pi")
def admin_org_place_units(project_id):
    """Set parents for several units in one transaction (Map parents, drag-and-drop).

    Body: ``{"placements": [{"org_unit_id", "parent_org_unit_id"}, ...]}``.
    All or nothing; see ``organization_service.place_units``.
    """
    if err := _guard(project_id):
        return err
    try:
        units = org.place_units(project_id, _payload().get("placements"))
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    codes = [unit.unit_code for unit in units]
    _commit_and_log("unit-place", project_id, f"placed={len(codes)} units={','.join(codes)}")
    return jsonify({"placed": len(codes), "unit_codes": codes})


@admin.post(f"{_API}/units/<org_unit_id>/toggle")
@role_required("admin", "project_pi")
def admin_org_toggle_unit(project_id, org_unit_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    raw_active = p.get("is_active")
    if not isinstance(raw_active, bool):
        return _json_error("is_active (true/false) is required.", 400)
    active = raw_active
    reparent_to = p.get("reparent_children_to_org_unit_id")
    cascade = bool(p.get("cascade_deactivate_children", False))
    if not active and not reparent_to and not cascade:
        try:
            preview = org.unit_deactivation_preview(project_id, org_unit_id)
        except org.OrganizationError as exc:
            return _json_error(str(exc), 400)
        if preview["requires_child_action"]:
            return (
                jsonify(
                    {
                        "error": (
                            f"Unit {preview['unit_code']!r} has {preview['active_children_count']} active child "
                            "unit(s). Choose whether to move child units under another parent unit or deactivate "
                            "all child units."
                        ),
                        **preview,
                    }
                ),
                409,
            )
    try:
        changed = org.set_unit_active(
            project_id,
            org_unit_id,
            active,
            reparent_children_to_org_unit_id=reparent_to,
            cascade_deactivate_children=cascade,
        )
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log(
        "unit-toggle",
        project_id,
        f"unit={org_unit_id} active={active} changed={changed} reparent_to={reparent_to} cascade={cascade}",
    )
    return jsonify({"changed": changed, "is_active": active})


# ---------------------------------------------------------------------------
# Per-unit coding gate
#
# A unit's own gate row narrows the site coding gate for its subtree; a unit
# with no row is not gated. See docs/policy/organization-model.md
# ("Coding scope") and .tasks/org-per-unit-coding-gates.md.
# ---------------------------------------------------------------------------


@admin.get(f"{_API}/units/<org_unit_id>/coding-gate")
@role_required("admin", "project_pi")
def admin_org_get_unit_coding_gate(project_id, org_unit_id):
    if err := _guard(project_id):
        return err
    try:
        gate = org.get_unit_coding_gate(project_id, org_unit_id)
    except org.OrganizationError as exc:
        return _json_error(str(exc), 400)
    return jsonify({"coding_gate": org.serialize_unit_coding_gate(gate)})


@admin.put(f"{_API}/units/<org_unit_id>/coding-gate")
@role_required("admin", "project_pi")
def admin_org_set_unit_coding_gate(project_id, org_unit_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    try:
        gate = org.set_unit_coding_gate(
            project_id,
            org_unit_id,
            coding_enabled=p.get("coding_enabled"),
            coding_start_date=p.get("coding_start_date"),
            coding_end_date=p.get("coding_end_date"),
            daily_coder_limit=p.get("daily_coder_limit"),
        )
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("unit-coding-gate-set", project_id, f"unit={org_unit_id}")
    return jsonify({"coding_gate": org.serialize_unit_coding_gate(gate)})


@admin.delete(f"{_API}/units/<org_unit_id>/coding-gate")
@role_required("admin", "project_pi")
def admin_org_clear_unit_coding_gate(project_id, org_unit_id):
    if err := _guard(project_id):
        return err
    try:
        cleared = org.clear_unit_coding_gate(project_id, org_unit_id)
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("unit-coding-gate-clear", project_id, f"unit={org_unit_id} cleared={cleared}")
    return jsonify({"cleared": cleared})


@admin.get(f"{_API}/units/<org_unit_id>/collection-gate")
@role_required("admin", "project_pi")
def admin_org_get_unit_collection_gate(project_id, org_unit_id):
    """This unit's own data-collection gate (docs/policy/project-clock-and-gates.md)."""
    if err := _guard(project_id):
        return err
    try:
        gate = org.get_unit_collection_gate(project_id, org_unit_id)
    except org.OrganizationError as exc:
        return _json_error(str(exc), 400)
    return jsonify({"collection_gate": org.serialize_unit_collection_gate(gate)})


@admin.put(f"{_API}/units/<org_unit_id>/collection-gate")
@role_required("admin", "project_pi")
def admin_org_set_unit_collection_gate(project_id, org_unit_id):
    if err := _guard(project_id):
        return err
    try:
        gate = org.set_unit_collection_gate(project_id, org_unit_id, _payload())
        # Held interviews in this subtree that the gates now cover clear by themselves.
        collection_hold.clear_covered(current_user, project_id, org_unit_id=org_unit_id)
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("unit-collection-gate-set", project_id, f"unit={org_unit_id}")
    return jsonify({"collection_gate": org.serialize_unit_collection_gate(gate)})


@admin.delete(f"{_API}/units/<org_unit_id>/collection-gate")
@role_required("admin", "project_pi")
def admin_org_clear_unit_collection_gate(project_id, org_unit_id):
    if err := _guard(project_id):
        return err
    try:
        cleared = org.clear_unit_collection_gate(project_id, org_unit_id)
        # Held interviews in this subtree that the gates now cover clear by themselves.
        collection_hold.clear_covered(current_user, project_id, org_unit_id=org_unit_id)
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("unit-collection-gate-clear", project_id, f"unit={org_unit_id} cleared={cleared}")
    return jsonify({"cleared": cleared})


# ---------------------------------------------------------------------------
# Per-unit VA question presets (Id10002/Id10003)
#
# A unit's own row sets the HIV/AIDS and malaria mortality area presets for
# its subtree; a unit with no row (or a null field) inherits its nearest
# ancestor's value. See docs/policy/web-intake.md ("Area VA presets") and
# app.services.org_grant_service.resolve_unit_va_presets.
# ---------------------------------------------------------------------------


@admin.get(f"{_API}/units/<org_unit_id>/va-presets")
@role_required("admin", "project_pi")
def admin_org_get_unit_va_presets(project_id, org_unit_id):
    if err := _guard(project_id):
        return err
    try:
        presets = org.get_unit_va_presets(project_id, org_unit_id)
        unit_id = uuid.UUID(str(org_unit_id))
        inherited = org_grant_service.resolve_unit_va_presets([unit_id]).get(unit_id, {})
    except org.OrganizationError as exc:
        return _json_error(str(exc), 400)
    return jsonify({
        "va_presets": org.serialize_unit_va_presets(presets),
        "inherited": {
            field: {"value": entry["value"], "source_unit_name": entry["source_unit_name"]}
            for field, entry in inherited.items()
        },
    })


@admin.put(f"{_API}/units/<org_unit_id>/va-presets")
@role_required("admin", "project_pi")
def admin_org_set_unit_va_presets(project_id, org_unit_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    try:
        presets = org.set_unit_va_presets(
            project_id,
            org_unit_id,
            hiv_mortality=p.get("hiv_mortality"),
            malaria_mortality=p.get("malaria_mortality"),
            actor_id=getattr(current_user, "user_id", None),
        )
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("unit-va-presets-set", project_id, f"unit={org_unit_id}")
    return jsonify({"va_presets": org.serialize_unit_va_presets(presets)})


@admin.delete(f"{_API}/units/<org_unit_id>/va-presets")
@role_required("admin", "project_pi")
def admin_org_clear_unit_va_presets(project_id, org_unit_id):
    if err := _guard(project_id):
        return err
    try:
        cleared = org.clear_unit_va_presets(project_id, org_unit_id)
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("unit-va-presets-clear", project_id, f"unit={org_unit_id} cleared={cleared}")
    return jsonify({"cleared": cleared})


# ---------------------------------------------------------------------------
# Cadres and level permissions
# ---------------------------------------------------------------------------


@admin.get(f"{_API}/cadres")
@role_required("admin", "project_pi")
def admin_org_cadres(project_id):
    if err := _guard(project_id):
        return err
    return jsonify({"cadres": [org.serialize_cadre(c) for c in org.list_cadres(project_id, include_inactive=_include_inactive())]})


@admin.post(f"{_API}/cadres")
@role_required("admin", "project_pi")
def admin_org_create_cadre(project_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    try:
        cadre = org.create_cadre(project_id, cadre_code=p.get("cadre_code"), cadre_name=p.get("cadre_name"))
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("cadre-create", project_id, cadre.cadre_code)
    return jsonify({"cadre": org.serialize_cadre(cadre)}), 201


@admin.patch(f"{_API}/cadres/<cadre_id>")
@role_required("admin", "project_pi")
def admin_org_update_cadre(project_id, cadre_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    allowed = {k: p[k] for k in ("cadre_code", "cadre_name", "is_active") if k in p}
    try:
        cadre = org.update_cadre(project_id, cadre_id, **allowed)
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("cadre-update", project_id, cadre.cadre_code)
    return jsonify({"cadre": org.serialize_cadre(cadre)})


@admin.get(f"{_API}/level-cadres")
@role_required("admin", "project_pi")
def admin_org_level_cadres(project_id):
    if err := _guard(project_id):
        return err
    return jsonify({"level_cadres": org.list_level_cadres(project_id)})


@admin.put(f"{_API}/level-cadres")
@role_required("admin", "project_pi")
def admin_org_upsert_level_cadre(project_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    # digitva-4650: an old client's flags would otherwise be ignored silently.
    if retired := sorted(set(p) & set(RETIRED_LEVEL_CADRE_FLAGS)):
        return _json_error(
            f"{', '.join(retired)} no longer exist; send allowed_roles (a list of role names) instead.",
            400,
        )
    for key in ("allowed_roles", "default_roles"):
        if p.get(key) is not None and not isinstance(p[key], list):
            return _json_error(f"{key} must be a list of role names.", 400)
    try:
        row = org.upsert_level_cadre(
            project_id,
            org_level_id=p.get("org_level_id"),
            cadre_id=p.get("cadre_id"),
            # Absent keeps the current value.
            allowed_roles=p.get("allowed_roles"),
            default_roles=p.get("default_roles"),
            is_active=bool(p.get("is_active", True)),
        )
        serialized = org.serialize_level_cadre(row, level=row.level, cadre=row.cadre)
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("level-cadre-upsert", project_id, f"{serialized['level_code']}/{serialized['cadre_code']}")
    return jsonify({"level_cadre": serialized})


# ---------------------------------------------------------------------------
# Workers
# ---------------------------------------------------------------------------

_WORKER_FIELDS = ("org_unit_id", "cadre_id", "worker_code", "worker_name", "phone", "user", "remarks")


#: A non-admin's refusal for an unknown, inactive or off-roster account alike
#: (``org.require_on_project_roster`` words it so).
_USER_NOT_FOUND = "One or more selected users were not found."


def _resolve_worker_user(raw, *, require_active=True):
    """``org.resolve_user``, except that a non-admin gets ``_USER_NOT_FOUND``
    for an unknown or inactive account, the message an off-roster one gets,
    so the refusal never says which accounts exist."""
    try:
        return org.resolve_user(raw, require_active=require_active)
    except org.OrganizationError:
        if current_user.is_admin():
            raise
        raise org.OrganizationError(_USER_NOT_FOUND) from None


def _worker_identity(payload):
    """Resolve identity fields without ever changing an existing profile."""
    raw_user = str(payload.get("user") or "").strip()
    linked = _resolve_worker_user(raw_user) if raw_user else None
    email = str(payload.get("email") or "").strip().lower()
    if email and (len(email) > 128 or not user_import.EMAIL_RE.fullmatch(email)):
        raise org.OrganizationError("invalid email")
    phone = str(payload.get("phone") or "").strip()
    mobile = canonical_mobile(phone)
    email_user = db.session.scalar(
        sa.select(VaUsers).where(sa.func.lower(VaUsers.email) == email)
    ) if email else None
    mobile_user = db.session.scalar(
        sa.select(VaUsers).where(VaUsers.mobile_login == mobile)
    ) if mobile else None
    # Email/mobile lookups include inactive rows so an existing account cannot
    # be silently treated as an unlinked roster-only worker.
    # By email or mobile an unknown account means a new one, so these keep
    # the "inactive" refusal: it tells nothing creating one would not.
    if email_user:
        org.resolve_user(email_user)
    if mobile_user:
        org.resolve_user(mobile_user)
    candidates = [user for user in (linked, email_user, mobile_user) if user is not None]
    if candidates and any(user.user_id != candidates[0].user_id for user in candidates[1:]):
        raise org.OrganizationError("Email, mobile and linked user identify different accounts.")
    if linked and email and (not linked.email or linked.email.lower() != email):
        raise org.OrganizationError("Email does not match the linked user.")
    if linked and mobile and linked.mobile_login and linked.mobile_login != mobile:
        raise org.OrganizationError("Mobile number does not match the linked user.")
    return linked or email_user or mobile_user, email, phone, mobile


def _validate_worker_account(payload, email):
    """Validate confirmed contact fields before creating a new account.

    Existing account links bypass this form-only confirmation contract.
    Raises OrganizationError without writing account, grant or worker rows.
    """
    no_email = payload.get("no_email", False)
    if not isinstance(no_email, bool):
        raise org.OrganizationError("No email must be true or false.")
    phone = payload.get("phone") or ""
    if no_email:
        if email or str(payload.get("email_confirm") or "").strip():
            raise org.OrganizationError("Remove the email and confirmation when choosing No email.")
        if not phone:
            raise org.OrganizationError("A 10-digit mobile number is required without email.")
        if payload.get("phone_confirm") != phone:
            raise org.OrganizationError("Mobile numbers must match.")
    elif not email or str(payload.get("email_confirm") or "").strip().lower() != email:
        raise org.OrganizationError("Enter and confirm the same email address, or choose No email.")
    year = payload.get("year_of_birth")
    if year not in (None, "") and not re.fullmatch(r"[0-9]{4}", str(year)):
        raise org.OrganizationError("Year of birth must be a whole number.")
    sex = payload.get("sex")
    if sex is not None and not isinstance(sex, str):
        raise org.OrganizationError("Sex must be a valid choice.")


def _worker_default_roles(project_id, payload):
    """Return configured defaults for a valid unit/cadre pair, if any."""
    try:
        unit_id = uuid.UUID(str(payload.get("org_unit_id")))
        cadre_id = uuid.UUID(str(payload.get("cadre_id")))
    except (TypeError, ValueError, AttributeError):
        return []
    unit = db.session.get(MasOrgUnit, unit_id)
    cadre = db.session.get(MasCadre, cadre_id)
    if unit is None or cadre is None or unit.project_id != project_id or cadre.project_id != project_id:
        return []
    permission = db.session.scalar(sa.select(MapOrgLevelCadre).where(
        MapOrgLevelCadre.org_level_id == unit.org_level_id,
        MapOrgLevelCadre.cadre_id == cadre.cadre_id,
    ))
    return list(permission.default_roles or []) if permission and permission.is_active else []


@admin.get(f"{_API}/workers")
@role_required("admin", "project_pi")
def admin_org_workers(project_id):
    if err := _guard(project_id):
        return err
    try:
        workers = org.list_workers(
            project_id, include_inactive=_include_inactive(), org_unit_id=request.args.get("org_unit_id")
        )
    except org.OrganizationError as exc:
        return _json_error(str(exc), 400)
    return jsonify({"workers": workers})


# What a data manager may send when placing or moving someone from the roster
# (the roster's own requests); account fields and extra unit scopes stay with
# the admin and the PI.
_DM_PLACE_FIELDS = frozenset({"org_unit_id", "cadre_id", "worker_name", "user"})
_DM_MOVE_FIELDS = frozenset({"org_unit_id", "cadre_id", "is_active"})
_UNIT_CHANGE_KEYS = frozenset({"coding_unit_changes", "supervision_unit_changes"})
_OLD_UNIT_KEYS = frozenset({"coding_unit_ids", "supervision_unit_ids"})
_STALE_PAGE = "This page is out of date; reload it."


def _is_self(user_id):
    """Whether a non-admin caller is acting on their own account: nobody but
    an admin places or grants themself (owner 2026-11-30, digitva-yg9j;
    access-control-model.md, "No self-placement")."""
    return user_id is not None and user_id == current_user.user_id and not current_user.is_admin()


def _may_place_at(raw_unit_id):
    """Whether the caller may grant at this unit, the data-manager Place and
    move check: ``authz.can_grant`` of ``interviewer`` there, a role every
    data manager writes throughout their subtree (DM_TREE_ASSIGNABLE), so
    the answer is "is this unit inside their grant-writing scope". The
    cadre's default grants are each checked again when written."""
    try:
        unit_id = uuid.UUID(str(raw_unit_id))
    except (TypeError, ValueError, AttributeError):
        return False
    return bool(authz.can_grant(current_user, authz.GrantTarget(
        role=VaAccessRoles.interviewer, scope_type=VaAccessScopeTypes.org_unit, org_unit_id=unit_id,
    )))



def _existing_placement(project_id, user, p):
    """A repeated submit (double click, a retry after an error) must not place
    one person twice at the same unit with the same cadre: it returns the
    active placement already there, so the repeat answers 201 and changes
    nothing. The account row is locked first, so two concurrent requests
    cannot both miss it."""
    from app.models import MasOrgUnitWorker

    try:
        unit_id, cadre_id = uuid.UUID(str(p.get("org_unit_id"))), uuid.UUID(str(p.get("cadre_id")))
    except ValueError:
        return None  # create_worker refuses a bad unit or cadre with its own message
    db.session.execute(sa.select(VaUsers.user_id).where(VaUsers.user_id == user.user_id).with_for_update())
    W = MasOrgUnitWorker
    return db.session.scalar(sa.select(W).where(
        W.project_id == project_id, W.user_id == user.user_id, W.org_unit_id == unit_id,
        W.cadre_id == cadre_id, W.is_active.is_(True),
    ).limit(1))

@admin.post(f"{_API}/workers")
@role_required("admin", "project_pi", "data_manager")
def admin_org_create_worker(project_id):
    """Create a worker (Place from the roster, or enrol from the Organization
    panel). An admin or the PI as before; a project-scope data manager only
    places an existing account already on the roster, at a unit inside their
    grant-writing scope, never creating an account (they create accounts
    with the members upload). For every non-admin the linked account must
    already be on the project's roster; each cadre default grant passes
    ``can_grant`` in ``user_import.prepare`` or the whole request is refused,
    worker row included. A non-admin never places themself (403,
    ``authz.SELF_REFUSAL``)."""
    if err := _guard(project_id, roster=True):
        return err
    p = _payload()
    if _OLD_UNIT_KEYS & set(p):
        return _json_error(_STALE_PAGE, 400)
    if _roster_dm(project_id):
        if set(p) - _DM_PLACE_FIELDS:
            return _json_error("You are not permitted to set those worker fields.", 403)
        if not str(p.get("user") or "").strip():
            return _json_error("Add the person to the roster first, then place them.", 400)
        # By id and before any lookup by email, so the refusal is the same
        # for an unknown, inactive or off-roster account.
        try:
            org.require_on_project_roster(project_id, [p["user"]], actor=current_user)
        except (org.OrganizationError, ValueError):
            return _json_error(_USER_NOT_FOUND, 400)
        if not _may_place_at(p.get("org_unit_id")):
            return _json_error("You are not permitted to place people at that unit.", 403)
    invitations = []
    changed_grants = []
    sign_in_codes = []
    onboarding = {
        "created_users": 0,
        "changed_grants": 0,
        "invitations_queued": 0,
        "invite_warnings": [],
        "sign_in_codes": [],
    }
    try:
        raw_phone = p.get("phone")
        if raw_phone not in (None, "") and (
            not isinstance(raw_phone, str) or not re.fullmatch(r"[0-9]{10}", raw_phone)
        ):
            raise org.OrganizationError("Phone must contain exactly 10 digits.")
        linked, email, phone, _mobile = _worker_identity(p)
        if linked and _is_self(linked.user_id):
            return _json_error(authz.SELF_REFUSAL, 403)
        if linked:
            org.require_on_project_roster(project_id, [linked.user_id], actor=current_user)
            existing = _existing_placement(project_id, linked, p)
            if existing is not None:
                serialized = next(w for w in org.list_workers(
                    project_id, include_inactive=True, org_unit_id=existing.org_unit_id,
                ) if w["worker_id"] == str(existing.worker_id))
                db.session.commit()
                onboarding["enrolment_email"] = None
                response = jsonify({"worker": serialized, "onboarding": onboarding})
                response.headers["Cache-Control"] = "no-store"
                return response, 201
        defaults = _worker_default_roles(project_id, p)
        # An existing email/mobile resolves to the account even when the
        # roster payload does not carry the internal user UUID.
        worker_user = str(linked.user_id) if linked else p.get("user")
        worker = None
        if linked:
            # The worker record comes first for an existing account: a mentoring
            # institute member may hold a grant with a cadre only when their
            # worker record with that cadre is at the unit, and the default
            # grants below are checked against it. Same transaction, so a
            # refused grant still rolls the worker back.
            worker = org.create_worker(
                project_id,
                **{k: p.get(k) for k in _WORKER_FIELDS if k != "user"},
                user=worker_user,
            )
            db.session.flush()
        if defaults:
            if not linked:
                _validate_worker_account(p, email)
            if linked:
                email = email or (linked.email or "")
                phone = phone or (linked.mobile_login or "")
            row = {
                "_line_number": 1,
                "email": email,
                "name": str(p.get("worker_name") or ""),
                "role": "",
                "org_unit_code": "",
                "cadre_code": "",
                "language_codes": str(p.get("language_codes") or ""),
                "phone": phone,
            }
            # The importer validates the unit/cadre and expands the stored
            # defaults; codes are filled only after those records are found.
            unit = db.session.get(MasOrgUnit, uuid.UUID(str(p.get("org_unit_id"))))
            cadre = db.session.get(MasCadre, uuid.UUID(str(p.get("cadre_id"))))
            row["org_unit_code"] = unit.unit_code if unit else ""
            row["cadre_code"] = cadre.cadre_code if cadre else ""
            plan = user_import.prepare(project_id, [row], actor=current_user)
            invitations, changed_grants, sign_in_codes = user_import.apply(
                project_id, plan, actor_user_id=current_user.user_id
            )
            account = plan[0]["user"]
            if not linked:
                account.set_interviewer_profile(p.get("year_of_birth"), p.get("sex"))
            worker_user = str(account.user_id)
        if worker is None:
            worker = org.create_worker(
                project_id,
                **{k: p.get(k) for k in _WORKER_FIELDS if k != "user"},
                user=worker_user,
            )
        if "coding_unit_changes" in p or "supervision_unit_changes" in p:
            extra_grants = org.sync_worker_unit_scope_grants(
                project_id,
                worker,
                coding_unit_changes=p.get("coding_unit_changes"),
                supervision_unit_changes=p.get("supervision_unit_changes"),
                actor=current_user,
            )
            changed_grants.extend(extra_grants)
        serialized = org.list_workers(project_id, include_inactive=True, org_unit_id=worker.org_unit_id)
        serialized = next(w for w in serialized if w["worker_id"] == str(worker.worker_id))
        db.session.commit()
    except (org.OrganizationError, user_import.ProjectUserImportError, ValueError) as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    if changed_grants or invitations:
        queued, warnings = user_import.finalize_apply(
            project_id,
            actor_user_id=current_user.user_id,
            actor_role=_actor_role(project_id),
            changed_grants=changed_grants,
            invitations=invitations,
            request_ip=request.remote_addr,
        )
        onboarding.update(
            created_users=len(invitations) + len(sign_in_codes),
            changed_grants=len(changed_grants),
            invitations_queued=queued,
            invite_warnings=warnings,
            sign_in_codes=sign_in_codes,
        )
    onboarding["enrolment_email"] = None
    for user_id in enrolment.newly_collecting_user_ids(changed_grants):
        status = enrolment.send_enrolment_email(project_id, db.session.get(VaUsers, user_id), actor=current_user)
        onboarding["enrolment_email"] = status
        if status == "failed":
            onboarding["invite_warnings"].append(enrolment.SEND_FAILED_WARNING)
    response = jsonify({"worker": serialized, "onboarding": onboarding})
    response.headers["Cache-Control"] = "no-store"
    log.info("organization worker-create | project=%s | by=%s | worker=%s", project_id, current_user.user_id, worker.worker_code)
    return response, 201


@admin.patch(f"{_API}/workers/<worker_id>")
@role_required("admin", "project_pi", "data_manager")
def admin_org_update_worker(project_id, worker_id):
    """Edit a worker. Moving an active placement (unit or cadre) or
    deactivating it replaces the linked person's unit roles, all or nothing
    (``organization_service.replace_placement_grants``); the response's
    ``grants`` lists what was revoked and granted. A project-scope data
    manager only moves (unit, cadre, active) and only when both the old and
    the new unit lie inside their grant-writing scope (``_may_place_at``).
    A non-admin relinking the worker must name an account on the roster, and
    never edits their own worker record or links one to themself (403,
    ``authz.SELF_REFUSAL``)."""
    if err := _guard(project_id, roster=True):
        return err
    p = _payload()
    if _OLD_UNIT_KEYS & set(p):
        return _json_error(_STALE_PAGE, 400)
    if _roster_dm(project_id):
        if set(p) - _DM_MOVE_FIELDS:
            return _json_error("You are not permitted to set those worker fields.", 403)
        try:
            current_unit = org._get_worker(project_id, worker_id).org_unit_id
        except org.OrganizationError as exc:
            return _json_error(str(exc), 400)
        if not (_may_place_at(current_unit) and _may_place_at(p.get("org_unit_id") or current_unit)):
            return _json_error("You are not permitted to place people at that unit.", 403)
    try:
        current_link = org._get_worker(project_id, worker_id).user_id
        new_link = (
            _resolve_worker_user(p["user"], require_active=False).user_id
            if str(p.get("user") or "").strip() else None
        )
    except org.OrganizationError as exc:
        return _json_error(str(exc), 400)
    # Neither edit one's own worker record (a move re-grants its holder) nor
    # link a record to oneself.
    if _is_self(current_link) or _is_self(new_link):
        return _json_error(authz.SELF_REFUSAL, 403)
    if str(p.get("user") or "").strip():
        try:
            target = _resolve_worker_user(p["user"], require_active=False)
            org.require_on_project_roster(project_id, [target.user_id], actor=current_user)
        except org.OrganizationError as exc:
            return _json_error(str(exc), 400)
    if "user" in p and set(p) & (_DM_MOVE_FIELDS | _UNIT_CHANGE_KEYS):
        try:
            current_user_id = org._get_worker(project_id, worker_id).user_id
            new_user = _resolve_worker_user(p["user"], require_active=False) if str(p["user"] or "").strip() else None
        except org.OrganizationError as exc:
            return _json_error(str(exc), 400)
        if (new_user.user_id if new_user else None) != current_user_id:
            # Unit roles follow the linked person; one edit cannot say whose.
            return _json_error("Change the linked account and the placement or unit ticks in separate saves.", 400)
    allowed = {k: p[k] for k in _WORKER_FIELDS + ("is_active",) if k in p}
    scope_changed = []
    try:
        before = org._get_worker(project_id, worker_id)
        old_unit_id, old_cadre_id, was_active = before.org_unit_id, before.cadre_id, before.is_active
        worker = org.update_worker(project_id, worker_id, **allowed)
        placement_changed = org.replace_placement_grants(
            project_id, worker, old_unit_id=old_unit_id, old_cadre_id=old_cadre_id,
            was_active=was_active, actor=current_user,
        )
        if "coding_unit_changes" in p or "supervision_unit_changes" in p:
            scope_changed = org.sync_worker_unit_scope_grants(
                project_id,
                worker,
                coding_unit_changes=p.get("coding_unit_changes"),
                supervision_unit_changes=p.get("supervision_unit_changes"),
                actor=current_user,
            )
        serialized = org.list_workers(project_id, include_inactive=True, org_unit_id=worker.org_unit_id)
        serialized = next(w for w in serialized if w["worker_id"] == str(worker.worker_id))
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("worker-update", project_id, worker.worker_code)
    if scope_changed or placement_changed:
        user_import.finalize_apply(
            project_id,
            actor_user_id=current_user.user_id,
            actor_role=_actor_role(project_id),
            changed_grants=placement_changed + scope_changed,
            invitations=[],
            request_ip=request.remote_addr,
        )
    units = {}
    for g, _ in placement_changed:
        if g["org_unit_id"] not in units:
            units[g["org_unit_id"]] = db.session.get(MasOrgUnit, g["org_unit_id"])
    grants = {"revoked": [], "granted": []}
    for g, action in placement_changed:
        unit = units[g["org_unit_id"]]
        grants["revoked" if action == "grant_toggled_inactive" else "granted"].append(
            {"role": g["role"], "unit_code": unit.unit_code, "unit_name": unit.unit_name}
        )
    return jsonify({"worker": serialized, "grants": grants})


@admin.post(f"{_API}/workers/<worker_id>/enrolment-email")
@role_required("admin", "project_pi")
@limiter.limit("10 per minute")
def admin_org_resend_enrolment_email(project_id, worker_id):
    """Email the worker a fresh app enrolment QR (mobile-sign-in.md section 6).
    400 unless the worker's account is active, has an email and holds an
    active interviewer or death_reporter grant in this project."""
    if err := _guard(project_id):
        return err
    try:
        user = org.worker_data_collector_user(project_id, worker_id)
    except org.OrganizationError as exc:
        return _json_error(str(exc), 400)
    status = enrolment.send_enrolment_email(project_id, user, actor=current_user)
    if status != "sent":
        return _json_error(enrolment.SEND_FAILED_WARNING, 502)
    log.info("organization enrolment-email | project=%s | by=%s | worker=%s", project_id, current_user.user_id, worker_id)
    return jsonify({"sent": True})


# ---------------------------------------------------------------------------
# Export and import
# ---------------------------------------------------------------------------


@admin.get(f"{_API}/export.xlsx")
@export_required(placement_scoped=False)  # mentors never export (digitva-yg9j)
@role_required("admin", "project_pi")
def admin_org_export_xlsx(project_id):
    if err := _guard(project_id):
        return err
    try:
        workbook_bytes = org.export_organization_xlsx(project_id)
    except org.OrganizationError as exc:
        return _json_error(str(exc), 400)
    log.info("organization export | project=%s | by=%s", project_id, current_user.user_id)
    return current_app.response_class(
        workbook_bytes,
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="organization_{project_id}.xlsx"'},
    )


@admin.get(f"{_API}/export/<sheet>.csv")
@export_required(placement_scoped=False)  # mentors never export (digitva-yg9j)
@role_required("admin", "project_pi")
def admin_org_export_csv(project_id, sheet):
    if err := _guard(project_id):
        return err
    try:
        body = org.export_organization_csv(project_id, sheet)
    except org.OrganizationError as exc:
        return _json_error(str(exc), 400)
    log.info("organization export csv | project=%s | sheet=%s | by=%s", project_id, sheet, current_user.user_id)
    return current_app.response_class(
        body,
        mimetype="text/csv",
        headers={"Content-Disposition": f'attachment; filename="organization_{project_id}_{sheet}.csv"'},
    )


@admin.get(f"{_API}/templates/units.csv")
@role_required("admin", "project_pi")
def admin_org_units_template(project_id):
    if err := _guard(project_id):
        return err
    # Keep the import column order, excluding the computed ltree path.
    from app.services.organization_service import _UNIT_HEADERS
    return current_app.response_class(
        ",".join(header for header in _UNIT_HEADERS if header != "path") + "\r\n", mimetype="text/csv",
        headers={"Content-Disposition": 'attachment; filename="organization_units_template.csv"'},
    )


@admin.get(f"{_API}/templates/units.xlsx")
@role_required("admin", "project_pi")
def admin_org_units_template_xlsx(project_id):
    if err := _guard(project_id):
        return err
    from app.services.organization_service import _UNIT_HEADERS
    from openpyxl import Workbook
    workbook = Workbook()
    workbook.active.title = "units"
    workbook.active.append([header for header in _UNIT_HEADERS if header != "path"])
    output = io.BytesIO()
    workbook.save(output)
    return current_app.response_class(
        output.getvalue(), mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": 'attachment; filename="organization_units_template.xlsx"'},
    )


@admin.get(f"{_API}/templates/project-users.csv")
@role_required("admin", "project_pi")
def admin_org_users_template(project_id):
    if err := _guard(project_id):
        return err
    return current_app.response_class(
        user_import.template_csv(), mimetype="text/csv",
        headers={"Content-Disposition": 'attachment; filename="project_users_template.csv"'},
    )


@admin.get(f"{_API}/templates/project-users.xlsx")
@role_required("admin", "project_pi")
def admin_org_users_template_xlsx(project_id):
    if err := _guard(project_id):
        return err
    return current_app.response_class(
        user_import.template_xlsx(project_id, actor=current_user),
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": 'attachment; filename="project_users_template.xlsx"'},
    )


@admin.post(f"{_API}/project-users/import")
@role_required("admin", "project_pi")
def admin_org_import_users(project_id):
    if err := _guard(project_id):
        return err
    actor_user_id = current_user.user_id
    actor_role = "admin" if current_user.is_admin() else "project_pi"
    request.max_content_length = 1024 * 1024 + 64 * 1024
    try:
        uploaded = request.files.get("file")
    except RequestEntityTooLarge:
        return _json_error("The upload exceeds the 1 MB limit.", 413)
    if uploaded is None or not uploaded.filename or not uploaded.filename.lower().endswith((".csv", ".xlsx")):
        return _json_error("Upload a project users CSV or XLSX as 'file'.", 400)
    dry_run = request.form.get("dry_run", "1") != "0"
    try:
        rows = user_import.parse_upload(uploaded.stream, uploaded.filename)
        plan = user_import.prepare(project_id, rows, actor=current_user)
        preview = [{"row": item["row"], "email": item["display"],
                    "role": item["role"].value,
                    "scope": item["unit"].unit_code if item["unit"] else "whole project",
                    "action": item["action"]} for item in plan]
        if dry_run:
            return jsonify({"dry_run": True, "rows": preview})
        new_users, changed_grants, sign_in_codes = user_import.apply(
            project_id, plan, actor_user_id=actor_user_id
        )
        db.session.commit()
    except user_import.ProjectUserImportError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    except Exception:
        db.session.rollback()
        log.exception("project users import failed | project=%s", project_id)
        return _json_error("The project users import failed.", 500)

    invitations_queued, invite_warnings = user_import.finalize_apply(
        project_id,
        actor_user_id=actor_user_id,
        actor_role=actor_role,
        changed_grants=changed_grants,
        invitations=new_users,
        request_ip=request.remote_addr,
    )
    log.info("project users import | project=%s by=%s rows=%s new_users=%s",
             project_id, actor_user_id, len(plan), len(new_users) + len(sign_in_codes))
    # New mobile-only accounts' first sign-in codes, shown once (section
    # 5.2): only in this no-store response, never logged.
    response = jsonify({"dry_run": False, "rows": preview,
                        "created_users": len(new_users) + len(sign_in_codes),
                        "changed_grants": len(changed_grants),
                        "invitations_queued": invitations_queued,
                        "invite_warnings": invite_warnings,
                        "sign_in_codes": sign_in_codes})
    response.headers["Cache-Control"] = "no-store"
    return response


@admin.get(f"{_API}/odk-choices.csv")
@role_required("admin", "project_pi")
def admin_org_odk_choices_csv(project_id):
    if err := _guard(project_id):
        return err
    body = org.export_odk_choices_csv(project_id)
    return current_app.response_class(
        body,
        mimetype="text/csv",
        headers={"Content-Disposition": f'attachment; filename="odk_choices_{project_id}.csv"'},
    )


@admin.get(f"{_API}/odk-field-check")
@role_required("admin", "project_pi")
def admin_org_odk_field_check(project_id):
    """Check that a mapped ODK form carries this project's org_<level>_code fields.

    ``site_id`` names the project-site whose mapping to check. The ODK project
    and form come from that mapping, never from the request, so the form
    checked is always the one submissions will actually arrive from. Reads the
    field list from ODK Central live, through the shared connection guard.
    """
    if err := _guard(project_id):
        return err

    from app.models import MapProjectSiteOdk
    from app.services.org_unit_routing_service import check_odk_form_fields

    site_id = (request.args.get("site_id") or "").strip()
    if not site_id:
        return _json_error("site_id is required.", 400)

    mapping = db.session.scalar(
        sa.select(MapProjectSiteOdk).where(
            MapProjectSiteOdk.project_id == project_id,
            MapProjectSiteOdk.site_id == site_id,
        )
    )
    if mapping is None:
        return _json_error("This project-site has no ODK form mapping.", 404)

    try:
        result = check_odk_form_fields(
            project_id, mapping.odk_project_id, mapping.odk_form_id
        )
    except Exception as exc:  # noqa: BLE001 — surfaced verbatim to the operator
        log.warning(
            "organization odk-field-check failed | project=%s site=%s form=%s | %s",
            project_id, site_id, mapping.odk_form_id, exc,
        )
        return _json_error(f"Could not read the ODK form: {exc}", 502)

    result["site_id"] = site_id
    return jsonify(result)


@admin.post(f"{_API}/import")
@role_required("admin", "project_pi")
def admin_org_import(project_id):
    if err := _guard(project_id):
        return err
    request.max_content_length = 5 * 1024 * 1024 + 64 * 1024
    try:
        uploaded = request.files.get("file")
    except RequestEntityTooLarge:
        return _json_error("The upload exceeds the 5 MB limit.", 413)
    if uploaded is None or not uploaded.filename:
        return _json_error("Upload the organization workbook as 'file'.", 400)
    filename = uploaded.filename.lower()
    if not filename.endswith((".xlsx", ".csv")):
        return _json_error("Upload an .xlsx workbook or a .csv of one sheet.", 400)
    dry_run = request.form.get("dry_run", "1") != "0"
    deactivate_missing = request.form.get("deactivate_missing") == "1"
    try:
        if filename.endswith(".csv"):
            # One sheet per CSV, in the per-sheet export layout.
            sheets = org.parse_organization_csv(uploaded.stream, (request.form.get("sheet") or "").strip())
        elif (request.form.get("sheet") or "").strip() == "units":
            sheets = org.parse_units_upload(uploaded.stream, filename)
        else:
            sheets = org.parse_organization_workbook(uploaded.stream)
        plan = org.import_organization(
            project_id, sheets, dry_run=dry_run, deactivate_missing=deactivate_missing,
            self_user=None if current_user.is_admin() else current_user,
        )
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    except Exception:  # malformed workbook
        db.session.rollback()
        log.exception("organization import failed | project=%s", project_id)
        return _json_error("The file could not be read.", 400)
    if plan.applied:
        _commit_and_log("import", project_id, {k: v for k, v in plan.as_dict()["counts"].items()})
    else:
        db.session.rollback()
    status = 400 if plan.errors else 200
    return jsonify({"plan": plan.as_dict(), "dry_run": dry_run}), status


# ---------------------------------------------------------------------------
# Existing user lookup, bulk VA mortality presets, and mentoring institutes
# ---------------------------------------------------------------------------


@admin.get(f"{_API}/users/lookup")
@role_required("admin", "project_pi")
@limiter.limit("60 per minute")
def admin_org_user_lookup(project_id):
    """Exact lookup; with ``suggest=1`` also ``suggestions`` (up to 8 partial
    matches) in the same response, so typing costs one request per pause."""
    if err := _guard(project_id):
        return err
    q, is_admin = request.args.get("q"), current_user.is_admin()
    result = org.lookup_existing_user(q, is_admin=is_admin)
    if request.args.get("suggest") == "1":
        result["suggestions"] = org.suggest_existing_users(q, is_admin=is_admin)
    return jsonify(result)


@admin.get(f"{_API}/va-presets")
@role_required("admin", "project_pi")
def admin_org_list_va_presets(project_id):
    if err := _guard(project_id):
        return err
    try:
        units = org.list_project_va_presets(project_id)
    except org.OrganizationError as exc:
        return _json_error(str(exc), 400)
    return jsonify({"units": units})


@admin.put(f"{_API}/va-presets")
@role_required("admin", "project_pi")
def admin_org_bulk_set_va_presets(project_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    items = p.get("items") if "items" in p else (p.get("presets") or [])
    try:
        updated = org.bulk_set_unit_va_presets(
            project_id,
            items,
            actor_id=current_user.user_id,
        )
        units = org.list_project_va_presets(project_id)
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    _commit_and_log("va-presets-bulk", project_id, {"updated": updated})
    return jsonify({"updated": updated, "units": units})


@admin.get(f"{_API}/mentoring")
@role_required("admin", "project_pi")
def admin_org_mentoring_overview(project_id):
    if err := _guard(project_id):
        return err
    try:
        overview = org.project_mentoring_overview(project_id)
    except org.OrganizationError as exc:
        return _json_error(str(exc), 400)
    return jsonify(overview)


@admin.post(f"{_API}/mentoring/grants")
@role_required("admin", "project_pi")
def admin_org_mentoring_grants(project_id):
    if err := _guard(project_id):
        return err
    p = _payload()
    try:
        target_id = uuid.UUID(str(p.get("user_id")))
    except ValueError:
        target_id = None  # sync_mentor_scientist_unit_grants refuses it
    if _is_self(target_id):
        return _json_error(authz.SELF_REFUSAL, 403)
    try:
        roles = p.get("roles")
        scope = None
        if roles is not None and p.get("unit_ids") is not None:
            if not isinstance(p.get("unit_ids"), list):
                raise org.OrganizationError("unit_ids must be a list of unit ids.")
            scope = {org._uuid(u, what="Unit id") for u in p["unit_ids"]}
        if roles is None:
            roles = {str(p.get("role") or p.get("role_name") or ""): p.get("org_unit_ids") or []}
        elif not isinstance(roles, dict):
            raise org.OrganizationError("roles must be an object of role -> unit ids.")
        changed = []
        # One transaction: any refusal below rolls back every role.
        for role_name, unit_ids in roles.items():
            changed += org.sync_mentor_scientist_unit_grants(
                project_id,
                user_id=p.get("user_id"),
                role_name=str(role_name),
                org_unit_ids=unit_ids or [],
                actor=current_user,
                scope_unit_ids=scope,
            )
        db.session.commit()
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    if changed:
        user_import.finalize_apply(
            project_id,
            actor_user_id=current_user.user_id,
            actor_role="admin" if current_user.is_admin() else "project_pi",
            changed_grants=changed,
            invitations=[],
            request_ip=request.remote_addr,
        )
    overview = org.project_mentoring_overview(project_id)
    return jsonify({"changed": len(changed), "overview": overview, **overview})


@admin.get(f"{_API}/mentoring/history/<uuid:user_id>")
@role_required("admin", "project_pi")
def admin_org_mentoring_history(project_id, user_id):
    """A mentoring institute member's grants in *project_id*, active and
    ended, Non-PII (no cadre) and PII (cadre), newest change first: who
    granted each and when, and when it last changed (an ended grant: when it
    was removed). Read from the grants table; 404 for a non-member so the
    tab cannot probe other accounts."""
    from app.services.grant_queries import _grant_org_unit_columns, _grant_project_id_expression
    from app.services.mentor_institute_service import member_user_ids

    if err := _guard(project_id):
        return err
    if user_id not in member_user_ids([user_id]):
        return _json_error("Not a mentoring institute member.", 404)
    from sqlalchemy.orm import aliased

    from app.models import VaProjectSites

    G, granter = VaUserAccessGrants, aliased(VaUsers)
    project_expr = _grant_project_id_expression()
    rows = db.session.execute(
        sa.select(G.grant_id, G.role, G.grant_status, G.cadre_id, G.grant_created_at, G.grant_updated_at,
                  granter.name.label("granted_by"), *_grant_org_unit_columns())
        .outerjoin(VaProjectSites, VaProjectSites.project_site_id == G.project_site_id)
        .outerjoin(granter, granter.user_id == G.created_by_user_id)
        .where(G.user_id == user_id, project_expr == project_id)
        .order_by(G.grant_updated_at.desc()).limit(_PANEL_LIMIT)
    ).all()
    return jsonify({"history": [
        {"grant_id": str(r.grant_id), "role": r.role.value, "active": r.grant_status == VaStatuses.active,
         "pii": r.cadre_id is not None, "cadre_code": r.resolved_cadre_code, "unit_code": r.resolved_unit_code,
         "granted_by": r.granted_by,
         "created_at": r.grant_created_at.isoformat() if r.grant_created_at else None,
         "updated_at": r.grant_updated_at.isoformat() if r.grant_updated_at else None}
        for r in rows
    ]})


@admin.post(f"{_API}/mentoring/districts")
@role_required("admin")
def admin_org_mentoring_districts(project_id):
    """Platform-admin actions for project mentoring institutes: sync district links or create/attach/detach/add_scientist."""
    if err := _guard(project_id):
        return err
    from app.models import MapMentorInstituteOrgUnit, MasMentorInstitute, MasOrgUnit
    from app.services import mentor_institute_service as mentor_svc

    p = _payload()
    action = str(p.get("action") or "").strip()
    try:
        if not action and p.get("mentor_institute_id") is not None:
            inst_uuid = org._uuid(p.get("mentor_institute_id"), what="Institute id")
            inst = db.session.get(MasMentorInstitute, inst_uuid)
            if inst is None or not inst.is_active:
                return _json_error("Active mentoring institute not found.", 404)
            desired_ids = {
                org._uuid(uid, what="Unit id")
                for uid in (p.get("district_unit_ids") or [])
            }
            project_districts = {
                u.org_unit_id: u
                for u in db.session.scalars(
                    sa.select(MasOrgUnit).where(
                        MasOrgUnit.project_id == project_id,
                        MasOrgUnit.is_active.is_(True),
                    )
                ).all()
            }
            for uid in desired_ids:
                if uid not in project_districts:
                    raise org.OrganizationError("Selected district unit does not belong to this project.")
            for uid in desired_ids:
                mentor_svc.attach_district(
                    inst.institute_code,
                    project_id,
                    project_districts[uid].unit_code,
                    actor_user_id=current_user.user_id,
                )
            existing_links = db.session.scalars(
                sa.select(MapMentorInstituteOrgUnit).where(
                    MapMentorInstituteOrgUnit.institute_id == inst.institute_id,
                    MapMentorInstituteOrgUnit.org_unit_id.in_(list(project_districts.keys())),
                    MapMentorInstituteOrgUnit.is_active.is_(True),
                )
            ).all()
            for link in existing_links:
                if link.org_unit_id not in desired_ids:
                    mentor_svc.detach_district(
                        inst.institute_code,
                        project_id,
                        project_districts[link.org_unit_id].unit_code,
                        actor_user_id=current_user.user_id,
                    )
        elif action == "create_and_attach":
            code = p.get("institute_code")
            name = p.get("institute_name")
            unit_code = p.get("unit_code")
            mentor_svc.create_institute(code, name, actor_user_id=current_user.user_id)
            if unit_code:
                mentor_svc.attach_district(code, project_id, unit_code, actor_user_id=current_user.user_id)
        elif action == "attach":
            mentor_svc.attach_district(
                p.get("institute_code"),
                project_id,
                p.get("unit_code"),
                actor_user_id=current_user.user_id,
            )
        elif action == "detach":
            mentor_svc.detach_district(
                p.get("institute_code"),
                project_id,
                p.get("unit_code"),
                actor_user_id=current_user.user_id,
            )
        elif action == "add_scientist":
            mentor_svc.add_member(
                p.get("institute_code"),
                email=str(p.get("email") or "").strip() or None,
                user_id=p.get("user_id") or None,
                actor_user_id=current_user.user_id,
            )
        else:
            return _json_error("Unknown action; use create_and_attach, attach, detach, or add_scientist.", 400)
        db.session.commit()
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    overview = org.project_mentoring_overview(project_id)
    return jsonify({"overview": overview, **overview})


# ---------------------------------------------------------------------------
# Project Users Grid & 2-Dropdown Bulk Apply (digitva-dus.4)
# ---------------------------------------------------------------------------


def _roster_projects():
    """Projects whose People roster the caller uses besides an admin: the PI
    projects (``can_manage_project``, as before) and those where they are
    project_pi or a project-scope data manager (``authz.roster_project_ids``,
    access-control-model.md "Project membership"). Admins: None (all)."""
    return user_import.roster_projects(current_user)


def _may_use_roster(project_id):
    projects = _roster_projects()
    return projects is None or project_id in projects


def _actor_role(project_id):
    """The audit actor role for a roster grant write in *project_id*."""
    return user_import.actor_role(current_user, project_id)


@admin.get("/project-roster", strict_slashes=False)
@role_required("admin", "project_pi", "data_manager")
def project_roster_page():
    """The Project Setup People roster ("All Users") on its own page, for an
    admin, the project's PI or a project-scope data manager (digitva-dcdb).

    Renders the Project Setup template with ``roster_only``: every other
    section and tab is left out server-side and their APIs refuse these
    callers as before. 403 when the caller manages no roster; a
    ``project_id`` outside their projects is 404, like an unknown one.
    """
    projects = _roster_projects()
    stmt = sa.select(VaProjectMaster).where(VaProjectMaster.project_status == VaStatuses.active)
    if projects is not None:
        if not projects:
            abort(403)
        stmt = stmt.where(VaProjectMaster.project_id.in_(sorted(projects)))
    choices = list(db.session.scalars(stmt.order_by(VaProjectMaster.project_id)))
    if not choices:
        abort(403)
    requested = (request.args.get("project_id") or "").strip().upper()
    project = next((p for p in choices if p.project_id == requested), None)
    if requested and project is None:
        abort(404)
    project = project or choices[0]
    return render_template(
        "admin/project_roster.html",
        project=project,
        all_projects=choices if len(choices) > 1 else [],
        roster_only=True,
        can_manage_structure=_current_user_can_manage_project(project.project_id),
        may_create_accounts=user_import.may_create_member_accounts(current_user, project.project_id),
    )


@admin.get("/api/projects/<project_id>/users-grid")
@admin.get(f"{_API}/users-grid")
@role_required("admin", "project_pi", "data_manager")
def admin_project_users_grid(project_id):
    if not _may_use_roster(project_id):
        return _json_error("You do not have access to that project.", 403)
    try:
        data = org.get_project_users_grid(project_id, viewer=current_user)
    except org.OrganizationError as exc:
        return _json_error(str(exc), 404)
    return jsonify(data)


@admin.post("/api/projects/<project_id>/users-grid/<uuid:target_user_id>/sign-in-code")
@role_required("admin", "project_pi", "data_manager")
@limiter.limit("20 per hour")
def admin_project_users_grid_sign_in_code(project_id, target_user_id):
    """Issue a one-time sign-in code from the project roster, shown once
    (docs/policy/mobile-sign-in.md section 3, roster rule). Allowed when
    ``may_issue_code_in_project`` (for a non-admin, never for someone
    already signed in on a phone); anyone else gets the same 404 as an
    unknown account. Issuing voids the previous code and audits
    ``mobile_code_issued``; the code is never logged.
    """
    from app.services import mobile_sign_in_service

    user = db.session.get(VaUsers, target_user_id)
    if not user or not mobile_sign_in_service.may_issue_code_in_project(
        current_user, target_user_id, project_id
    ):
        return _json_error("User not found.", 404)
    try:
        code = mobile_sign_in_service.issue_code(
            user, actor_user_id=current_user.user_id,
            audit_detail={"project_id": project_id, "via": "project_roster"},
        )
    except ValueError as exc:
        return _json_error(str(exc), 400)
    db.session.commit()
    response = jsonify({"sign_in_code": code, **mobile_sign_in_service.code_lifetime()})
    response.headers["Cache-Control"] = "no-store"
    return response


# ---------------------------------------------------------------------------
# Roster user panel (digitva-eyp3)
# Policy: docs/policy/dm-user-grant-management.md, "Roster User Panel".
# ---------------------------------------------------------------------------

_PANEL = "/api/projects/<project_id>/users-grid/<uuid:target_user_id>"
#: The account events the panel lists: type, time and actor name, never detail.
_PANEL_EVENT_TYPES = (
    "web_sign_in", "web_sign_in_failed", "device_enrolled", "device_revoked",
    "device_session_opened", "device_session_revoked", "mobile_code_issued",
    "mobile_code_redeemed", "mobile_code_voided", "sign_in_qr_issued",
    "sign_in_qr_redeemed", "password_generated", "factor_reset", "email_verified",
    "verification_email_sent", "account_created", "account_reactivated",
    "project_member_added", "coding_languages_changed", "account_profile_changed",
    "password_reset_sent", "removed_from_project",
)
_PANEL_LIMIT = 100
_MAX_AGE = 130


def _roster_person(project_id, user_id):
    """The account *user_id* when it is on *project_id*'s roster, else None
    (the route answers 404, for admins too, so the panel cannot probe)."""
    return db.session.scalar(
        sa.select(VaUsers).where(VaUsers.user_id == user_id, org.on_project_roster(project_id, VaUsers.user_id))
    )


def _panel_grants(project_id, user_id, status=VaStatuses.active):
    """The person's grants of *status* in *project_id* only (owner
    2026-11-29): the panel is one person in one project, so other projects'
    grants are not listed, for an admin too. The roster gate already checked
    the caller manages *project_id*. Inactive (past) grants come newest
    change first, at most ``_PANEL_LIMIT``; ``updated_at`` is when the grant
    last changed, for a past grant when it was removed."""
    from app.models import VaProjectSites
    from app.services.grant_queries import (
        _grant_org_unit_columns,
        _grant_project_id_expression,
        _grant_site_id_expression,
    )
    G = VaUserAccessGrants
    project_expr = _grant_project_id_expression()
    stmt = (
        sa.select(G.grant_id, G.role, G.scope_type, G.grant_updated_at, project_expr.label("project_id"),
                  _grant_site_id_expression().label("site_id"), *_grant_org_unit_columns())
        .outerjoin(VaProjectSites, VaProjectSites.project_site_id == G.project_site_id)
        .where(G.user_id == user_id, G.grant_status == status, project_expr == project_id)
        .order_by(G.role if status == VaStatuses.active else G.grant_updated_at.desc())
    )
    if status != VaStatuses.active:
        stmt = stmt.limit(_PANEL_LIMIT)
    return [
        {"grant_id": str(r.grant_id), "role": r.role.value, "scope_type": r.scope_type.value,
         "project_id": r.project_id, "site_id": r.site_id, "unit_code": r.resolved_unit_code,
         "unit_name": r.resolved_unit_name, "cadre_code": r.resolved_cadre_code,
         "updated_at": r.grant_updated_at.isoformat() if r.grant_updated_at else None}
        for r in db.session.execute(stmt).all()
    ]


def _panel_placements(project_id, user_id):
    """The person's worker placements in *project_id* (unit, level, cadre),
    active first; one query."""
    from app.models import MasCadre, MasOrgLevel, MasOrgUnitWorker

    W = MasOrgUnitWorker
    rows = db.session.execute(
        sa.select(MasOrgUnit.unit_code, MasOrgUnit.unit_name, MasOrgLevel.level_name,
                  MasCadre.cadre_code, MasCadre.cadre_name, W.is_active)
        .join(MasOrgUnit, MasOrgUnit.org_unit_id == W.org_unit_id)
        .join(MasOrgLevel, MasOrgLevel.org_level_id == MasOrgUnit.org_level_id)
        .join(MasCadre, MasCadre.cadre_id == W.cadre_id)
        .where(W.project_id == project_id, W.user_id == user_id)
        .order_by(W.is_active.desc(), MasOrgUnit.path)
    ).all()
    return [{"unit_code": r.unit_code, "unit_name": r.unit_name, "level_name": r.level_name,
             "cadre_code": r.cadre_code, "cadre_name": r.cadre_name, "is_active": bool(r.is_active)}
            for r in rows]


def _panel_activity(project_id, user_id):
    """Submission actions in *project_id* (time, action, form id) and the
    allowlisted account events (type, time, actor name), newest first."""
    from app.models.auth_factors import AuthSecurityEvent
    from app.routes.admin import _build_activity_rows

    rows, _ = _build_activity_rows(limit=_PANEL_LIMIT, project_id=project_id, user_id=str(user_id))
    actor = sa.orm.aliased(VaUsers)
    E = AuthSecurityEvent
    events = db.session.execute(
        sa.select(E.event_type, E.occurred_at, actor.name)
        .outerjoin(actor, actor.user_id == E.actor_user_id)
        .where(E.user_id == user_id, E.event_type.in_(_PANEL_EVENT_TYPES))
        .order_by(E.occurred_at.desc())
        .limit(_PANEL_LIMIT)
    ).all()
    return {
        "submissions": [{"at": r.created_at.isoformat() if r.created_at else None,
                         "action": r.action, "form_id": r.form_id} for r in rows],
        "events": [{"type": t, "at": at.isoformat(), "actor_name": name} for t, at, name in events],
    }


@admin.get("/project-roster/<project_id>/people/<uuid:user_id>")
@role_required("admin", "project_pi", "data_manager")
def project_roster_person_page(project_id, user_id):
    """One person in one project as a page (digitva-eyp3). Same gate as the
    JSON API below (``_guard(roster=True)``: 403), 404 for a person not on the
    roster; the page itself fetches ``admin_project_user_panel``."""
    if not (_current_user_can_manage_project(project_id) or _may_use_roster(project_id)):
        abort(403)
    user = _roster_person(project_id, user_id)
    if user is None:
        abort(404)
    return render_template("admin/project_person.html", project_id=project_id, person=user)


@admin.get(_PANEL)
@role_required("admin", "project_pi", "data_manager")
def admin_project_user_panel(project_id, target_user_id):
    """One person in one project for the roster panel: profile, grants in the
    caller's managed projects, live phones, activity, and the actions the
    caller may take (``may_edit_account``, ``may_issue_code``, ``may_remove``)."""
    if err := _guard(project_id, roster=True):
        return err
    user = _roster_person(project_id, target_user_id)
    if user is None:
        return _json_error("User not found.", 404)
    from app.models.mas_languages import MasLanguages
    from app.services import mobile_sign_in_service as mobile
    from app.services.device_auth_service import list_account_devices

    may_edit = mobile.may_edit_account(current_user, user.user_id, project_id)
    target_admin = user.is_admin()
    phones = [{k: d[k] for k in ("device_id", "name", "platform", "app_version", "enrolled_at", "last_seen_at")}
              for d in list_account_devices(user.user_id)]
    body = {
        "user": {
            "user_id": str(user.user_id), "name": user.name, "email": user.email,
            "email_verified": bool(user.email_verified), "phone": user.phone or user.mobile_login,
            "mobile_only": user.is_mobile_only, "is_active": user.is_active, "is_admin": target_admin,
            "year_of_birth": user.year_of_birth,
            "age": (datetime.now(UTC).year - user.year_of_birth) if user.year_of_birth else None,
            "sex": user.sex, "languages": list(user.vacode_language or []),
        },
        "may_edit_account": may_edit,
        "may_issue_code": user.is_active and mobile.may_issue_code_in_project(current_user, user.user_id, project_id),
        "may_remove": user.user_id != current_user.user_id and (current_user.is_admin() or not target_admin),
        "grants": _panel_grants(project_id, user.user_id),
        "past_grants": _panel_grants(project_id, user.user_id, status=VaStatuses.deactive),
        "placements": _panel_placements(project_id, user.user_id),
        "project": {"project_id": project_id,
                    "project_name": db.session.scalar(
                        sa.select(VaProjectMaster.project_name).where(VaProjectMaster.project_id == project_id))},
        "phones": phones,
        "activity": _panel_activity(project_id, user.user_id),
    }
    if may_edit:
        body["language_options"] = [
            {"code": c, "name": n} for c, n in db.session.execute(
                sa.select(MasLanguages.language_code, MasLanguages.language_name)
                .where(MasLanguages.is_active.is_(True)).order_by(MasLanguages.language_name)
            ).all()
        ]
    response = jsonify(body)
    response.headers["Cache-Control"] = "no-store"
    return response


@admin.get("/api/projects/<project_id>/app-versions")
@role_required("admin", "project_pi", "data_manager")
def admin_project_app_versions(project_id):
    """Read-only app versions for the project's devices and roster people
    (digitva-jrzd; docs/policy/app-versions-screen.md). Same gate as the
    roster panel (``_guard(roster=True)``: 403); unknown project 404.
    ``app_version`` (optional, at most 32 characters; empty: no version
    reported) limits the people list."""
    from app.services.app_versions_service import project_app_versions

    if err := _guard(project_id, roster=True):
        return err
    if db.session.get(VaProjectMaster, project_id) is None:
        return _json_error("Project not found.", 404)
    filter_version = "app_version" in request.args
    app_version = request.args.get("app_version", "").strip() or None
    if app_version is not None and len(app_version) > 32:
        return _json_error("app_version is too long.", 400)
    if app_version is not None and "\x00" in app_version:
        return _json_error("app_version is not valid.", 400)
    response = jsonify(project_app_versions(project_id, app_version=app_version, filter_version=filter_version))
    response.headers["Cache-Control"] = "no-store"
    return response


def _panel_year_of_birth(p):
    """The year from ``year_of_birth`` or ``age`` (converted to a year);
    ``set_interviewer_profile`` validates the result. Raises ValueError."""
    if "age" not in p:
        return p.get("year_of_birth")
    if "year_of_birth" in p:
        raise ValueError("Give a year of birth or an age, not both.")
    age = p["age"]
    if age in (None, ""):
        return None
    if isinstance(age, bool) or not isinstance(age, (int, str)) or not str(age).strip().isdigit():
        raise ValueError("Age must be a whole number.")
    if int(age) > _MAX_AGE:
        raise ValueError(f"Age must be at most {_MAX_AGE}.")
    return datetime.now(UTC).year - int(age)


@admin.patch(f"{_PANEL}/profile")
@role_required("admin", "project_pi", "data_manager")
def admin_project_user_panel_profile(project_id, target_user_id):
    """Change name, year of birth (or age), sex and languages, when
    ``may_edit_account``. One ``account_profile_changed`` event names the
    fields changed, never their values."""
    if err := _guard(project_id, roster=True):
        return err
    user = _roster_person(project_id, target_user_id)
    if user is None:
        return _json_error("User not found.", 404)
    from app.models.mas_languages import MasLanguages
    from app.services import mobile_sign_in_service as mobile
    from app.services.security_event_service import record_security_event
    from app.services.user_admin_tools_service import clean_user_name
    from app.services.user_directory_service import UserDirectoryError

    if not mobile.may_edit_account(current_user, user.user_id, project_id):
        return _json_error("This account is shared with other projects; only an admin may change it.", 403)
    p = _payload()
    if not {"name", "year_of_birth", "age", "sex", "languages"} & set(p):
        return _json_error("Provide name, year_of_birth or age, sex and/or languages.", 400)
    before = {"name": user.name, "year_of_birth": user.year_of_birth, "sex": user.sex,
              "languages": list(user.vacode_language or [])}
    try:
        name = clean_user_name(p["name"]) if "name" in p else user.name
        year = _panel_year_of_birth(p) if {"year_of_birth", "age"} & set(p) else user.year_of_birth
        user.set_interviewer_profile(year, p["sex"] if "sex" in p else user.sex)
    except (ValueError, UserDirectoryError) as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    user.name = name
    if "languages" in p:
        languages = p["languages"]
        if not isinstance(languages, list) or not languages or not all(isinstance(c, str) for c in languages):
            db.session.rollback()
            return _json_error("At least one language must be selected.", 400)
        valid = set(db.session.scalars(
            sa.select(MasLanguages.language_code).where(MasLanguages.is_active.is_(True))
        ))
        if set(languages) - valid:
            db.session.rollback()
            return _json_error("Unknown language code.", 400)
        if languages != before["languages"]:
            user.vacode_language = languages
    after = {"name": user.name, "year_of_birth": user.year_of_birth, "sex": user.sex,
             "languages": list(user.vacode_language or [])}
    changed = sorted(k for k in before if before[k] != after[k])
    if changed:
        record_security_event(
            user_id=user.user_id, actor_user_id=current_user.user_id, event_type="account_profile_changed",
            detail={"fields": changed, "project_id": project_id, "via": "project_roster"},
        )
        db.session.commit()
    log.info("roster profile | project=%s | by=%s | user=%s | fields=%s",
             project_id, current_user.user_id, user.user_id, changed)
    return jsonify({"changed": changed})


@admin.post(f"{_PANEL}/password-reset")
@role_required("admin", "project_pi", "data_manager")
@limiter.limit("20 per hour")
def admin_project_user_panel_password_reset(project_id, target_user_id):
    """Email the person the standard single-use reset link at their own
    verified address (the admin action's send), when ``may_edit_account``;
    audited as ``password_reset_sent``."""
    if err := _guard(project_id, roster=True):
        return err
    user = _roster_person(project_id, target_user_id)
    if user is None:
        return _json_error("User not found.", 404)
    from app.routes.admin import send_reset_link
    from app.services import mobile_sign_in_service as mobile
    from app.services.security_event_service import record_security_event

    if not mobile.may_edit_account(current_user, user.user_id, project_id):
        return _json_error("This account is shared with other projects; only an admin may reset it.", 403)
    if err := send_reset_link(user):
        return err
    record_security_event(
        user_id=user.user_id, actor_user_id=current_user.user_id, event_type="password_reset_sent",
        detail={"project_id": project_id, "via": "project_roster"},
    )
    db.session.commit()
    return jsonify({"message": "Password reset link sent."})


@admin.post(f"{_PANEL}/resend-verification")
@role_required("admin", "project_pi", "data_manager")
@limiter.limit("20 per hour")
def admin_project_user_panel_resend_verification(project_id, target_user_id):
    """Email a fresh verification link to the person's own address, so a
    manager can re-invite someone whose first link expired. Only ever goes
    to the address on file, so it needs no shared-account gate."""
    if err := _guard(project_id, roster=True):
        return err
    user = _roster_person(project_id, target_user_id)
    if user is None:
        return _json_error("User not found.", 404)
    from app.routes.admin import send_verification_link

    if err := send_verification_link(user):
        return err
    from app.services.security_event_service import record_security_event

    record_security_event(
        user_id=user.user_id, actor_user_id=current_user.user_id, event_type="verification_sent",
        detail={"project_id": project_id, "via": "project_roster"},
    )
    db.session.commit()
    return jsonify({"message": "Verification email sent."})


@admin.post(f"{_PANEL}/remove")
@role_required("admin", "project_pi", "data_manager")
def admin_project_user_panel_remove(project_id, target_user_id):
    """Remove the person from this project, all or nothing
    (``organization_service.remove_from_project``). Refused for oneself and,
    to a non-admin, for an admin account."""
    if err := _guard(project_id, roster=True):
        return err
    user = _roster_person(project_id, target_user_id)
    if user is None:
        return _json_error("User not found.", 404)
    if user.user_id == current_user.user_id:
        return _json_error("You cannot remove yourself from a project.", 400)
    if user.is_admin() and not current_user.is_admin():
        return _json_error("Only an admin may remove an admin account.", 403)
    try:
        detail, changed = org.remove_from_project(project_id, user, actor=current_user)
        db.session.commit()
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 403)
    user_import.finalize_apply(
        project_id, actor_user_id=current_user.user_id, actor_role=_actor_role(project_id),
        changed_grants=changed, invitations=[], request_ip=request.remote_addr,
    )
    log.info("roster remove | project=%s | by=%s | user=%s | grants=%s workers=%s",
             project_id, current_user.user_id, user.user_id, detail["grants_revoked"], detail["workers_deactivated"])
    return jsonify({"removed": detail})


@admin.get("/api/projects/<project_id>/users-grid/members/template.csv")
@role_required("admin", "project_pi", "data_manager")
def admin_project_members_template(project_id):
    if err := _guard(project_id, roster=True):
        return err
    return current_app.response_class(
        user_import.template_csv(user_import.MEMBER_HEADERS), mimetype="text/csv",
        headers={"Content-Disposition": 'attachment; filename="project_members_template.csv"'},
    )


@admin.get("/api/projects/<project_id>/users-grid/members/export.csv")
@export_required(placement_scoped=False)
@role_required("admin", "project_pi", "data_manager")
@limiter.limit("30 per hour")
def admin_project_members_export(project_id):
    """The project's roster people as ``name, email, phone`` rows that another
    project's members import takes unchanged. Rows come from the users grid
    (``get_project_users_grid``); a deactivated account (the import refuses
    it) or one with neither email nor a valid mobile is left out, and the
    phone is the canonical ten digits. Audited as ``project_members_exported``
    with the row count only."""
    from app.services.case_export_service import safe_cell
    from app.services.security_event_service import record_security_event

    if err := _guard(project_id, roster=True):
        return err
    try:
        users = org.get_project_users_grid(project_id, viewer=current_user)["users"]
    except org.OrganizationError as exc:
        return _json_error(str(exc), 404)
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\r\n")
    writer.writerow(user_import.MEMBER_HEADERS)
    count = 0
    for user in users:
        mobile = canonical_mobile(user["phone"])
        mobile = mobile if mobile and mobile[0] in "6789" else ""
        email = user["email"] or ""
        if not user["is_active"] or not (email or mobile):
            continue
        writer.writerow([safe_cell(user["name"]), safe_cell(email), mobile])
        count += 1
    record_security_event(
        user_id=None, actor_user_id=current_user.user_id, event_type="project_members_exported",
        detail={"project_id": project_id, "rows": count},
    )
    db.session.commit()
    log.info("project members export | project=%s by=%s rows=%s", project_id, current_user.user_id, count)
    return current_app.response_class(
        out.getvalue(), mimetype="text/csv",
        headers={"Content-Disposition": f'attachment; filename="project_members_{project_id}.csv"'},
    )


MIS_HEADERS = [
    "Name", "Email", "Phone", "Status", "Date created", "Email verified", "Date email verified",
    "Mobile onboarded", "Date onboarded", "Date deactivated", "Date removed from project", "Units and roles",
]


def _mis_unit_roles(user: dict) -> str:
    """``[Unit (CODE): Role, Role]; ...`` from one users-grid row, project
    and site grants first. A PII coder or reviewer says so, since the grid's
    label alone does not."""
    by_place: dict[str, list[str]] = {}
    for g in user["project_grants"]:
        by_place.setdefault(g["site_name"] or g["site_id"] or "Project", []).append(g["label"])
    for group in user["grouped_unit_roles"]:
        label = group["label"] + (" (PII)" if group["role_key"] in ("coder_pii", "reviewer_pii") else "")
        for unit in group["units"]:
            by_place.setdefault(f"{unit['unit_name']} ({unit['unit_code']})", []).append(label)
    return "; ".join(f"[{place}: {', '.join(roles)}]" for place, roles in by_place.items())


@admin.get("/api/projects/<project_id>/users-grid/members/mis.csv")
@export_required(placement_scoped=False)
@role_required("admin", "project_pi", "data_manager")
@limiter.limit("30 per hour")
def admin_project_members_mis(project_id):
    """Export MIS: roster people with account dates and units-and-roles, from the users grid
    (``get_project_users_grid``). Email verified date is the last
    ``email_verified`` security event (none for accounts verified before that
    event existed); mobile onboarded means the person has ever opened a
    device session, dated by the first one. Date deactivated is
    ``user_deactivated_at`` (blank before 2026-12-11); date removed is the last
    ``removed_from_project`` event for this project, shown only while the
    person holds no active grant or membership here (a re-added person has
    none). Query: ``include_deactivated=1`` and ``include_removed=1`` add
    those people (off by default); ``added`` = ``all`` (default) or ``1`` /
    ``3`` / ``7``, accounts created today or in the last 3 or 7 days counting
    today, in the viewer's timezone. Dates in the viewer's timezone. Audited as
    ``project_members_mis_exported`` with the row count only."""
    from app.models import AuthDeviceSession, MapProjectMember, VaUsers
    from app.models.auth_factors import AuthSecurityEvent
    from app.services.case_export_service import safe_cell
    from app.services.security_event_service import record_security_event
    from app.template_helpers import user_timezone_filter

    if err := _guard(project_id, roster=True):
        return err
    include_deactivated = request.args.get("include_deactivated") == "1"
    include_removed = request.args.get("include_removed") == "1"
    added = request.args.get("added", "all")
    if added not in ("all", "1", "3", "7"):
        return _json_error("added must be all, 1, 3 or 7.", 400)
    added_days = 0 if added == "all" else int(added)
    try:
        users = org.get_project_users_grid(project_id, viewer=current_user)["users"]
    except org.OrganizationError as exc:
        return _json_error(str(exc), 404)
    # People removed from the project with no grant left here are no longer in
    # the grid; the MIS still lists them, with no roles.
    removed_at = dict(db.session.execute(
        sa.select(AuthSecurityEvent.user_id, sa.func.max(AuthSecurityEvent.occurred_at))
        .where(AuthSecurityEvent.event_type == "removed_from_project",
               AuthSecurityEvent.detail["project_id"].astext == project_id)
        .group_by(AuthSecurityEvent.user_id)
    ).all())
    in_grid = {u["user_id"] for u in users}
    gone = [uid for uid in removed_at if str(uid) not in in_grid]
    for u_obj in db.session.scalars(sa.select(VaUsers).where(VaUsers.user_id.in_(gone))).all() if gone else []:
        users.append({
            "user_id": str(u_obj.user_id), "name": u_obj.name or u_obj.email or "", "email": u_obj.email,
            "phone": u_obj.phone or u_obj.mobile_login, "is_active": u_obj.user_status == VaStatuses.active,
            "user_created_at": u_obj.user_created_at, "email_verified": bool(u_obj.email_verified),
            "active_grant_count": 0, "project_grants": [], "grouped_unit_roles": [],
        })
    user_ids = [uuid.UUID(u["user_id"]) for u in users]
    members = set(db.session.scalars(
        sa.select(MapProjectMember.user_id).where(MapProjectMember.project_id == project_id)
    ).all())
    removed = {uid for uid, u in zip(user_ids, users)
               if uid in removed_at and uid not in members and not u["active_grant_count"]}
    since = None
    if added_days:
        from app import _current_user_timezone

        tz = _current_user_timezone()
        since = datetime.now(tz).replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=added_days - 1)

    def created(u):
        value = u["user_created_at"]
        value = datetime.fromisoformat(value) if isinstance(value, str) else value
        return value.replace(tzinfo=UTC) if value.tzinfo is None else value

    keep = [
        (u, uid) for u, uid in zip(users, user_ids)
        if (include_deactivated or u["is_active"])
        and (include_removed or uid not in removed)
        and (since is None or created(u) >= since)
    ]
    users, user_ids = [u for u, _ in keep], [uid for _, uid in keep]
    verified_at = dict(db.session.execute(
        sa.select(AuthSecurityEvent.user_id, sa.func.max(AuthSecurityEvent.occurred_at))
        .where(AuthSecurityEvent.user_id.in_(user_ids), AuthSecurityEvent.event_type == "email_verified")
        .group_by(AuthSecurityEvent.user_id)
    ).all()) if user_ids else {}
    onboarded_at = dict(db.session.execute(
        sa.select(AuthDeviceSession.user_id, sa.func.min(AuthDeviceSession.created_at))
        .where(AuthDeviceSession.user_id.in_(user_ids))
        .group_by(AuthDeviceSession.user_id)
    ).all()) if user_ids else {}
    deactivated_at = dict(db.session.execute(
        sa.select(VaUsers.user_id, VaUsers.user_deactivated_at).where(VaUsers.user_id.in_(user_ids))
    ).all()) if user_ids else {}

    def day(value):
        return user_timezone_filter(value, "%Y-%m-%d")

    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\r\n")
    writer.writerow(MIS_HEADERS)
    for user, uid in zip(users, user_ids):
        # Removed people: no email or phone (owner 2026-12-11). Their current
        # contact details are not the project's to hand on.
        gone_here = uid in removed
        writer.writerow([
            safe_cell(user["name"]), "" if gone_here else safe_cell(user["email"] or ""),
            "" if gone_here else (canonical_mobile(user["phone"]) or safe_cell(user["phone"] or "")),
            "Active" if user["is_active"] else "Deactivated",
            day(user["user_created_at"]),
            ("Yes" if user["email_verified"] else "No") if user["email"] else "",
            day(verified_at.get(uid)),
            "Yes" if uid in onboarded_at else "No",
            day(onboarded_at.get(uid)),
            day(deactivated_at.get(uid)) if not user["is_active"] else "",
            day(removed_at.get(uid)) if gone_here else "",
            safe_cell(_mis_unit_roles(user)),
        ])
    record_security_event(
        user_id=None, actor_user_id=current_user.user_id, event_type="project_members_mis_exported",
        detail={"project_id": project_id, "rows": len(users), "include_deactivated": include_deactivated,
                "include_removed": include_removed, "added": added},
    )
    db.session.commit()
    log.info("project members MIS export | project=%s by=%s rows=%s", project_id, current_user.user_id, len(users))
    return current_app.response_class(
        out.getvalue(), mimetype="text/csv",
        headers={"Content-Disposition": f'attachment; filename="project_users_mis_{project_id}.csv"'},
    )


@admin.post("/api/projects/<project_id>/users-grid/members/import")
@role_required("admin", "project_pi", "data_manager")
@limiter.limit("30 per hour")
def admin_project_members_import(project_id):
    """Upload ``name, email, phone`` rows as project members (digitva-plgm).

    The file is checked and parsed here (400 / 413 at once); the preview or
    apply then runs on the Celery worker (docs/policy/background-jobs.md):
    202 with a ``status_url`` to poll, whose finished ``result`` is the body
    this route answered when it ran the import itself.

    ``dry_run`` (default ``1``) previews each row's action and writes
    nothing; ``dry_run=0`` writes every row or, when any row is refused,
    nothing (``refused_rows`` with the rows). Membership grants no access
    (docs/policy/access-control-model.md, "Project membership"); no sign-in
    code is issued here. An admin or the project's project-scope data manager
    may create accounts (``user_import.may_create_member_accounts``), the PI
    adds existing ones only; reactivation is admin-only. 30 requests an hour
    per caller, dry runs included.
    """
    if err := _guard(project_id, roster=True):
        return err
    request.max_content_length = user_import.MAX_BYTES + 64 * 1024
    try:
        uploaded = request.files.get("file")
    except RequestEntityTooLarge:
        return _json_error("The upload exceeds the 1 MB limit.", 413)
    if uploaded is None or not uploaded.filename or not uploaded.filename.lower().endswith((".csv", ".xlsx")):
        return _json_error("Upload a users CSV or XLSX as 'file'.", 400)
    dry_run = request.form.get("dry_run", "1") != "0"
    # Lines the admin ticked "Reactivate and add" for (off unless ticked).
    reactivate_rows = {int(part) for part in request.form.get("reactivate", "").split(",")
                       if part.strip().isascii() and part.strip().isdigit()}
    try:
        rows = user_import.parse_upload(uploaded.stream, uploaded.filename, user_import.MEMBER_HEADERS,
                                        max_rows=user_import.MEMBER_MAX_ROWS)
    except user_import.ProjectUserImportError as exc:
        return _json_error(str(exc), 400)
    if current_app.extensions.get("celery") is None:
        return _json_error("Celery is not configured.", 503)
    job = background_jobs.create_job(
        kind=JOB_KIND_MEMBERS_IMPORT,
        user_id=current_user.user_id,
        params={"project_id": project_id, "dry_run": dry_run, "reactivate_rows": sorted(reactivate_rows),
                "request_ip": request.remote_addr, "filename": uploaded.filename},
        payload=rows,
    )
    db.session.commit()
    if not background_jobs.enqueue(job):
        return _json_error("The import could not be queued. Try again.", 503)
    log.info("project members import queued | project=%s by=%s job=%s rows=%s",
             project_id, current_user.user_id, job.job_id, len(rows))
    return jsonify(_members_import_job_body(job)), 202


def _members_import_job_body(job):
    body = {
        "job_id": str(job.job_id),
        "kind": job.kind,
        "status": job.status,
        "status_url": url_for("admin.admin_project_members_import_job",
                              project_id=job.params["project_id"], job_id=job.job_id),
    }
    if job.status == JOB_DONE:
        body["result"] = job.result
    if job.status == JOB_FAILED:
        body.update(background_jobs.failure_fields(job))
        body.update(job.result or {})  # a refused apply's rows and counts
    return body


@admin.get("/api/projects/<project_id>/users-grid/members/import-jobs/<job_id>")
@role_required("admin", "project_pi", "data_manager")
@limiter.limit("240 per minute")
def admin_project_members_import_job(project_id, job_id):
    """One members import job of the caller's own in *project_id*; anyone
    else's, or another project's, is 404."""
    if err := _guard(project_id, roster=True):
        return err
    job = background_jobs.owned_job(job_id, current_user.user_id, JOB_KIND_MEMBERS_IMPORT)
    if job is None or job.params.get("project_id") != project_id:
        return _json_error("Import job not found.", 404)
    return jsonify(_members_import_job_body(job))


@admin.post("/api/projects/<project_id>/users-grid/bulk-apply")
@admin.post(f"{_API}/users-grid/bulk-apply")
@role_required("admin", "project_pi", "data_manager")
def admin_project_users_grid_bulk_apply(project_id):
    """Every grant written here passes ``authz.can_grant`` for the caller,
    account activation is admin-only and a non-admin selects only people on
    the project's roster (``bulk_apply_project_users_grid``), so opening it to
    a project-scope data manager widens no grant write."""
    if not _may_use_roster(project_id):
        return _json_error("You do not have access to that project.", 403)
    p = _payload()
    try:
        summary, changed_grants = org.bulk_apply_project_users_grid(
            project_id,
            p,
            actor=current_user,
        )
        db.session.commit()
    except org.OrganizationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    if changed_grants:
        user_import.finalize_apply(
            project_id,
            actor_user_id=current_user.user_id,
            actor_role=_actor_role(project_id),
            changed_grants=changed_grants,
            invitations=[],
            request_ip=request.remote_addr,
        )
    log.info(
        "project users-grid bulk-apply | project=%s | by=%s | summary=%s",
        project_id,
        getattr(current_user, "user_id", None),
        summary,
    )
    grid = org.get_project_users_grid(project_id, viewer=current_user)
    return jsonify({"summary": summary, "grid": grid, **grid})

