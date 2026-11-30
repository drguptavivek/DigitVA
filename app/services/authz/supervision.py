"""Intake supervision (``Action.SUPERVISE_INTAKE``): who supervises which case.

The one rule for supervisory reach over a ``VaDeathRegister`` case.
``predicates.can(user, SUPERVISE_INTAKE, case)`` asks it for one case;
``supervised_case_condition`` is the same rule as a SQL condition for the
worklist; ``supervising_grant`` and ``dm_shaped_grant`` name the grant a
supervisor action's audit row relies on (case_transition_service).

Decisions 15-17 (.tasks/2026-09-28-interviewer-worklist.md): an
``interview_supervisor`` unit grant reaches its unit's subtree on its own
(no interviewer grant needed); a ``data_manager`` grant supervises through
its own scope; so does an In-charge (``site_pi`` at a unit) through its
subtree and a ``project_pi`` on a tree project through the whole project
(digitva-0wc). No other role confers supervision, and admin has no bypass.

Under a device credential only the roles in ``NATIVE_DEVICE_ROLES`` count
(``_covering_grants``, the one place): an explicit ``interview_supervisor``
grant supervises and edits interviews; the In-charge,
project PI and data manager powers stay browser-only
(docs/policy/mobile-sign-in.md, "Interview supervisors on the phone").
"""

from __future__ import annotations

import uuid

import sqlalchemy as sa
from flask import g, has_request_context
from sqlalchemy.orm import aliased

from app import db
from app.models import (
    MasOrgLevel,
    MasOrgUnit,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaDeathRegister,
    VaProjectSites,
    VaStatuses,
    VaUserAccessGrants,
)
from app.services.authz.actions import SUPERVISING_ROLES
from app.services.authz.grants import NATIVE_DEVICE_ROLES, narrowed_export
from app.services.org_grant_service import active_project_condition, worker_backed_condition

# SUPERVISING_ROLES (site_pi counts at a unit only: the In-charge), plus
# project_pi on a tree project. Sorted so the SQL is stable.
_SUPERVISING_ROLES = (*sorted(SUPERVISING_ROLES, key=lambda r: r.value), VaAccessRoles.project_pi)
# Every data-manager power, as ResolvedGrants.is_dm_grant: data_manager,
# the In-charge and project_pi on a tree project.
_DM_SHAPED_ROLES = (VaAccessRoles.data_manager, VaAccessRoles.site_pi, VaAccessRoles.project_pi)
DM_SHAPED_ROLES = _DM_SHAPED_ROLES


def _covering_grants(
    user_id: uuid.UUID, roles: tuple[VaAccessRoles, ...], project_id, site_id, org_unit_id,
    *, worker_backed_only: bool = False,
) -> list[sa.Select]:
    """The one source of supervisory reach: *user_id*'s grants of *roles*
    that cover the case named by *project_id*, *site_id* and *org_unit_id*.

    The three case identifiers are SQL expressions: ``VaDeathRegister``
    columns (the selects correlate with the outer row) or bound values for
    one case. Each select yields ``(grant_id, cadre_id, depth, role_rank)``.
    A unit grant reaches its unit's subtree (same ltree join as
    ``org_grant_service.scope_unit_ids``, on the case's unit and project);
    ``depth`` is its unit's depth, so the deepest unit is the narrowest. A
    ``data_manager`` project-site grant (depth 0) or project grant (depth -1)
    reaches that whole project-site or project, and a ``project_pi`` grant on
    a tree project (depth -1) its whole project. ``site_pi`` reaches only
    through a unit grant (the In-charge) and ranks with
    ``interview_supervisor`` at equal depth; a ``site_pi`` held by an active
    mentoring-institute member confers nothing (``ResolvedGrants.oversees``),
    nor does such a member's ``data_manager`` grant unless their worker
    record backs it (``ResolvedGrants.is_view_only_dm``, digitva-yg9j), nor
    such a member's leftover ``project_pi``.
    Active grants, units, project sites and projects only (closed-project
    dormancy via ``active_project_condition``). Under a device credential
    *roles* narrow to ``NATIVE_DEVICE_ROLES``; ``[]`` when none is left.
    *worker_backed_only* keeps the unit grants the user's own worker record
    backs and nothing else: a member's export (``authz.narrowed_export``).
    """
    from app.services.mentor_institute_service import active_member_ids_select

    if has_request_context() and g.get("bearer_auth"):
        roles = tuple(role for role in roles if role in NATIVE_DEVICE_ROLES)
        if not roles:
            return []

    granted = aliased(MasOrgUnit, name="sup_granted_unit")
    covered = aliased(MasOrgUnit, name="sup_covered_unit")
    role_rank = sa.case(
        (VaUserAccessGrants.role.in_((VaAccessRoles.interview_supervisor, VaAccessRoles.site_pi)), 0),
        else_=1,
    )
    live = (
        VaUserAccessGrants.user_id == user_id,
        VaUserAccessGrants.grant_status == VaStatuses.active,
    )
    if worker_backed_only:
        # Same rule as Grant.worker_backed (grants._load_grants).
        live = (
            *live,
            VaUserAccessGrants.cadre_id.is_not(None),
            worker_backed_condition(
                VaUserAccessGrants.user_id, VaUserAccessGrants.org_unit_id,
                VaUserAccessGrants.cadre_id,
            ),
        )
    selects = [
        sa.select(
            VaUserAccessGrants.grant_id, VaUserAccessGrants.cadre_id,
            sa.func.nlevel(granted.path).label("depth"), role_rank.label("role_rank"),
        )
        .select_from(VaUserAccessGrants)
        .join(granted, granted.org_unit_id == VaUserAccessGrants.org_unit_id)
        .join(
            covered,
            sa.and_(
                covered.project_id == granted.project_id,
                sa.text("sup_covered_unit.path <@ sup_granted_unit.path"),
            ),
        )
        .where(
            *live,
            VaUserAccessGrants.role.in_(roles),
            VaUserAccessGrants.scope_type == VaAccessScopeTypes.org_unit,
            sa.or_(
                VaUserAccessGrants.role.not_in((VaAccessRoles.site_pi, VaAccessRoles.data_manager)),
                VaUserAccessGrants.user_id.not_in(active_member_ids_select()),
                sa.and_(
                    VaUserAccessGrants.role == VaAccessRoles.data_manager,
                    VaUserAccessGrants.cadre_id.is_not(None),
                    worker_backed_condition(
                        VaUserAccessGrants.user_id, VaUserAccessGrants.org_unit_id,
                        VaUserAccessGrants.cadre_id,
                    ),
                ),
            ),
            granted.is_active.is_(True),
            covered.is_active.is_(True),
            active_project_condition(granted.project_id),
            covered.org_unit_id == org_unit_id,
            covered.project_id == project_id,
        )
    ]
    if worker_backed_only:
        # A project, pair or project_pi grant is never worker-backed.
        return selects
    if VaAccessRoles.data_manager in roles:
        # A project or pair grant is never worker-backed: a member's is view-only.
        data_manager = (
            *live,
            VaUserAccessGrants.role == VaAccessRoles.data_manager,
            VaUserAccessGrants.user_id.not_in(active_member_ids_select()),
        )
        selects.append(
            sa.select(
                VaUserAccessGrants.grant_id, VaUserAccessGrants.cadre_id,
                sa.literal_column("0").label("depth"), role_rank.label("role_rank"),
            )
            .select_from(VaUserAccessGrants)
            .join(VaProjectSites, VaProjectSites.project_site_id == VaUserAccessGrants.project_site_id)
            .where(
                *data_manager,
                VaUserAccessGrants.scope_type == VaAccessScopeTypes.project_site,
                VaProjectSites.project_site_status == VaStatuses.active,
                active_project_condition(VaProjectSites.project_id),
                VaProjectSites.project_id == project_id,
                VaProjectSites.site_id == site_id,
            )
        )
        selects.append(
            sa.select(
                VaUserAccessGrants.grant_id, VaUserAccessGrants.cadre_id,
                sa.literal_column("-1").label("depth"), role_rank.label("role_rank"),
            )
            .where(
                *data_manager,
                VaUserAccessGrants.scope_type == VaAccessScopeTypes.project,
                active_project_condition(VaUserAccessGrants.project_id),
                VaUserAccessGrants.project_id == project_id,
            )
        )
    if VaAccessRoles.project_pi in roles:
        selects.append(
            sa.select(
                VaUserAccessGrants.grant_id, VaUserAccessGrants.cadre_id,
                sa.literal_column("-1").label("depth"), role_rank.label("role_rank"),
            )
            .where(
                *live,
                VaUserAccessGrants.role == VaAccessRoles.project_pi,
                VaUserAccessGrants.scope_type == VaAccessScopeTypes.project,
                # A member's leftover project_pi confers nothing (digitva-yg9j).
                VaUserAccessGrants.user_id.not_in(active_member_ids_select()),
                active_project_condition(VaUserAccessGrants.project_id),
                VaUserAccessGrants.project_id == project_id,
                sa.exists().where(
                    MasOrgLevel.project_id == VaUserAccessGrants.project_id,
                    MasOrgLevel.is_active.is_(True),
                ),
            )
        )
    return selects


def supervised_case_condition(user, roles: tuple[VaAccessRoles, ...] = _SUPERVISING_ROLES):
    """SQL condition on ``VaDeathRegister``: the cases *user* supervises
    through grants of *roles* (default: every supervising role; a narrower set
    asks "supervises as ..." for a rule that excludes the data manager).
    In a member's export only their worker-backed grants count, as
    ``ResolvedGrants.export_projection`` (digitva-yg9j)."""
    return sa.or_(sa.false(), *(
        select.exists()
        for select in _covering_grants(
            user.user_id, roles,
            VaDeathRegister.project_id, VaDeathRegister.site_id, VaDeathRegister.org_unit_id,
            worker_backed_only=narrowed_export(user),
        )
    ))


def _grant_for(user_id: uuid.UUID, case, roles: tuple[VaAccessRoles, ...]):
    """The narrowest of *user_id*'s *roles* grants covering *case*, or None.

    *case* is anything with ``project_id``, ``site_id`` and ``org_unit_id``.
    Returns a row ``(grant_id, cadre_id)``. Narrowest: the unit grant at the
    deepest unit, then a project-site grant, then a project grant; at equal
    depth ``interview_supervisor`` or ``site_pi`` before ``data_manager`` or
    ``project_pi``, then the lowest grant id, so the choice is deterministic.
    """
    selects = _covering_grants(user_id, roles, case.project_id, case.site_id, case.org_unit_id)
    if not selects:
        return None
    covering = sa.union_all(*selects).subquery()
    return db.session.execute(
        sa.select(covering.c.grant_id, covering.c.cadre_id)
        .order_by(covering.c.depth.desc(), covering.c.role_rank, covering.c.grant_id)
        .limit(1)
    ).first()


def supervising_grant(user_id: uuid.UUID, case):
    """The grant *user_id* supervises *case* through, as ``(grant_id,
    cadre_id)``, or None. What a supervisor action's audit row names
    (decision 15); ``can(SUPERVISE_INTAKE)`` allows exactly when it exists."""
    return _grant_for(user_id, case, _SUPERVISING_ROLES)


def dm_shaped_grant(user_id: uuid.UUID, case):
    """The narrowest data-manager shaped grant of *user_id* over *case*, or
    None: what confirming an already coded duplicate relies on (decisions
    10, 14). An In-charge and a project_pi on a tree project hold every
    data-manager power (access-control-model.md, "In-charge")."""
    return _grant_for(user_id, case, _DM_SHAPED_ROLES)


def edits_interviews(user_id: uuid.UUID, case) -> bool:
    """Whether *user_id* may correct the interviews of *case* as a supervisor
    (docs/policy/interview-revisions.md "Supervisor correction"): some live
    ``interview_supervisor`` unit grant of theirs reaches *case*. Every
    interview supervisor may (owner 2026-11-25, digitva-4650); the grid is not
    consulted. Data manager, In-charge, project PI and admin confer nothing
    here. One EXISTS query."""
    selects = _covering_grants(
        user_id, (VaAccessRoles.interview_supervisor,), case.project_id, case.site_id, case.org_unit_id,
    )
    if not selects:
        return False
    return bool(db.session.scalar(sa.select(sa.union_all(*selects).exists())))
