"""Coder workflow service — allocation operations with no Flask dependency.

Pure domain logic consumed by both:
  app/routes/coding.py          (HTMX page routes)
  app/routes/api/coding.py      (JSON API routes)
"""

from __future__ import annotations

import functools
import uuid
from dataclasses import dataclass
from datetime import UTC, datetime

import sqlalchemy as sa
from flask import current_app

from app import cache, db
from app.models import (
    MapTrainingCase,
    VaAllocation,
    VaAllocations,
    VaFinalAssessments,
    VaForms,
    VaProjectMaster,
    VaStatuses,
    VaSubmissions,
    VaSubmissionsAuditlog,
    VaSubmissionWorkflow,
    VaWebIntakeDraft,
)
from app.models.va_allocations import ALLOCATION_KIND_DEMO, ALLOCATION_KIND_RECODE
from app.services import training_scope
from app.services.viewer_pii_service import pii_scope
from app.services.authz import (
    Action,
    Reason,
    can,
    coding_gate_waivers,
    resolve_grants,
    scope_filter,
)
from app.services.authz.predicates import own_collected_sids
from app.services.coding_allocation_service import (
    ActiveAllocationHeld,
    _release_coding_allocation,
    active_allocation_savepoint,
    lock_coding_submission,
    release_stale_coding_allocations,
)
from app.services.demo_project_service import (
    is_demo_training_submission,
    should_use_demo_actiontype_for_submission,
)
from app.services.duplicate_exclusion import (
    HELD_MESSAGE,
    excluded_message,
    is_held,
    is_confirmed_duplicate,
    not_confirmed_duplicate_condition,
)
from app.services.final_cod_authority_service import (
    abandon_active_recode_episode,
    get_active_coder_not_codeable,
    get_active_recode_episode,
    get_authoritative_final_assessment,
    start_recode_episode,
)
from app.services.odk_retirement_service import (
    RETIRED_MESSAGE,
    is_submission_retired,
    submission_is_in_odk,
)
from app.services.project_clock import project_days
from app.services.queue_card_service import sort_order
from app.services.workflow.definition import (
    CODER_READY_POOL_STATES,
    WORKFLOW_ATTACHMENT_SYNC_PENDING,
    WORKFLOW_CODER_FINALIZED,
    WORKFLOW_CODER_STEP1_SAVED,
    WORKFLOW_CODING_IN_PROGRESS,
    WORKFLOW_NOT_CODEABLE_BY_CODER,
    WORKFLOW_READY_FOR_CODING,
    WORKFLOW_REVIEWER_ELIGIBLE,
    WORKFLOW_SMARTVA_PENDING,
)
from app.services.workflow.intake_modes import (
    CODING_INTAKE_PICK,
    get_project_coding_intake_mode,
    split_form_ids_by_coding_intake_mode,
)
from app.services.workflow.state_store import get_submission_workflow_state
from app.services.workflow.upstream_changes import get_open_revision_request
from app.services.workflow.transitions import (
    WorkflowTransitionError,
    admin_actor,
    coder_actor,
    mark_admin_override_to_recode,
    mark_coding_started,
    mark_demo_started,
    mark_recode_started,
    mark_reviewer_eligible_after_recode_window,
    reset_demo_state,
    system_actor,
)
from app.utils import va_local_date, va_user_timezone_name
from app.utils.va_permission.va_permission_05_validaterecodelimits import (
    recode_limit_error,
)

# ---------------------------------------------------------------------------
# Stats / dashboard helpers
# ---------------------------------------------------------------------------

def _normalized_vacode_languages(user) -> list[str]:
    return [
        str(language).strip().lower()
        for language in (user.vacode_language or [])
        if str(language).strip()
    ]


def _narration_language_filter(user):
    normalized = _normalized_vacode_languages(user)
    if not normalized:
        return None
    return sa.func.lower(VaSubmissions.va_narration_language).in_(normalized)


def get_coder_ready_stats(user, project_id: str | None = None, place=()) -> dict:
    """Return ready-pool counts for the coder dashboard.

    Returns a dict with:
      random_ready   – submissions available for random allocation
      pick_ready     – submissions available for pick-mode (len of pick list)
      has_random_mode – bool
      has_pick_mode   – bool

    *place* (conditions on ``VaForms`` / ``VaSubmissions``) narrows both
    counts; the mode flags stay the forms' (a place never changes the mode).
    """
    va_form_access = training_scope.filter_form_ids(user.get_coder_va_forms() | user.get_coding_tester_va_forms())
    if not va_form_access:
        return {"random_ready": 0, "pick_ready": 0, "has_random_mode": False, "has_pick_mode": False}

    if project_id:
        from app.models import VaForms
        va_form_access = db.session.scalars(
            sa.select(VaForms.form_id).where(
                VaForms.form_id.in_(va_form_access),
                VaForms.project_id == project_id,
            )
        ).all() or []
        if not va_form_access:
            return {"random_ready": 0, "pick_ready": 0, "has_random_mode": False, "has_pick_mode": False}

    random_form_ids, pick_form_ids = split_form_ids_by_coding_intake_mode(va_form_access)

    def _count_ready(form_ids):
        # The gates too, so the count agrees with what allocation offers.
        filters = _available_submission_filters(form_ids, user=user) + _coding_gate_filters(form_ids, user)
        stmt = (
            sa.select(sa.func.count())
            .select_from(VaSubmissions)
            .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
            .where(sa.and_(*filters))
        )
        if place:
            stmt = stmt.join(VaForms, VaForms.form_id == VaSubmissions.va_form_id).where(*place)
        return db.session.scalar(stmt) or 0

    random_ready = _count_ready(random_form_ids) if random_form_ids else 0
    pick_ready = count_pick_available(user, pick_form_ids, place) if pick_form_ids else 0

    return {
        "random_ready": random_ready,
        "pick_ready": pick_ready,
        "has_random_mode": bool(random_form_ids),
        "has_pick_mode": bool(pick_form_ids),
    }


UNRECORDED_LANGUAGE = "unrecorded"


def pending_by_language(user, project_id: str | None = None, place=()) -> list[dict]:
    """"Forms pending coding": ``[{language, count}]`` of the forms *user*
    could be allocated to code now -- random and pick forms of their coder
    reach, in *project_id* when given, within the current (training) scope --
    by narration language, whatever the coder's own languages
    (coding-workflow-state-machine.md, "Coder coding languages"). The same
    predicate as allocation (``_available_submission_filters`` without its
    language filter, plus ``_coding_gate_filters``). One grouped count query;
    a blank or missing language is ``unrecorded``; only non-zero buckets,
    largest first. Counts only. *place* narrows it as it does the list."""
    form_ids = training_scope.filter_form_ids(user.get_coder_va_forms() | user.get_coding_tester_va_forms())
    if not form_ids:
        return []
    form_ids = sorted(form_ids)
    language = sa.func.coalesce(
        sa.func.nullif(sa.func.lower(sa.func.trim(VaSubmissions.va_narration_language)), ""),
        UNRECORDED_LANGUAGE,
    ).label("language")
    stmt = (
        sa.select(language, sa.func.count().label("count"))
        .select_from(VaSubmissions)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .where(sa.and_(
            *_available_submission_filters(form_ids, project_id=project_id, user=user, languages=False),
            *_coding_gate_filters(form_ids, user),
        ))
        .group_by(language)
        .order_by(sa.func.count().desc(), language)
    )
    if place:
        stmt = stmt.join(VaForms, VaForms.form_id == VaSubmissions.va_form_id).where(*place)
    rows = db.session.execute(stmt).all()
    return [{"language": row.language, "count": row.count} for row in rows]


# ---------------------------------------------------------------------------
# Result / error types
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class AllocationResult:
    va_sid: str
    actiontype: str  # vastartcoding | vapickcoding | vademo_start_coding | varesumecoding


class AllocationError(Exception):
    """Raised when an allocation cannot be completed.

    *code* (a machine code) and *workflow_state* are set only where a client
    acts on them ("Code this case now": retry while ``not_ready``).
    """

    def __init__(
        self,
        message: str,
        status_code: int = 403,
        *,
        code: str | None = None,
        workflow_state: str | None = None,
    ):
        self.message = message
        self.status_code = status_code
        self.code = code
        self.workflow_state = workflow_state
        super().__init__(message)


def _excluded_error(va_sid: str) -> "AllocationError":
    """Refusal for an excluded *va_sid*. A held interview carries
    ``collection_held`` so a phone coding result stays pending until the
    data manager releases it; a duplicate stays a plain refusal."""
    if is_held(va_sid):
        return AllocationError(HELD_MESSAGE, 409, code="collection_held")
    return AllocationError(excluded_message(va_sid), 409)


def _demo_recode_reset_message() -> str:
    return (
        "This demo form can no longer be recoded because its demo coding "
        "session was reset. Start a fresh demo coding session instead."
    )


# ---------------------------------------------------------------------------
# Internal helpers (no current_user — caller passes user explicitly)
# ---------------------------------------------------------------------------

def _on_units(va_sid_column, unit_ids) -> sa.ColumnElement:
    """*va_sid_column* is a submission on one of *unit_ids* (a collection or a select). An uncorrelated IN
    over an alias: it means the same however deep it is nested under a query
    already FROM ``VaSubmissions`` (auto-correlation reaches one level only)."""
    sub = sa.orm.aliased(VaSubmissions)
    return va_sid_column.in_(sa.select(sub.va_sid).where(sub.org_unit_id.in_(unit_ids)))


def _training_own_condition(user, va_sid_column=VaSubmissions.va_sid) -> sa.ColumnElement:
    """*va_sid_column* is *user*'s own submitted training interview on one of
    their self-coding slot units, not a standard-set copy: the "Code from my
    interviews" queue (training-session-types.md). False without such units."""
    from app.services.training_demo_service import training_self_coding_ids

    unit_ids = training_self_coding_ids(user.user_id)
    if not unit_ids:
        return sa.false()
    return sa.and_(
        sa.exists().where(
            VaWebIntakeDraft.va_sid == va_sid_column,
            VaWebIntakeDraft.user_id == user.user_id,
            VaWebIntakeDraft.status == "submitted",
            VaWebIntakeDraft.project_id == training_scope.training_project_id(),
        ),
        sa.not_(sa.exists().where(MapTrainingCase.va_sid == va_sid_column)),
        _on_units(va_sid_column, sorted(unit_ids)),
    )


def _training_queue_condition(user, queue: str) -> sa.ColumnElement:
    """The training side's queue: ``own`` (``_training_own_condition``) or
    ``standard``, the user's standard training set (their slots' copies)."""
    from app.services.training_demo_service import standard_set_sids

    if queue == "own":
        return _training_own_condition(user)
    return VaSubmissions.va_sid.in_(standard_set_sids(user.user_id))


def get_training_queue_counts(user) -> dict:
    """``{own: {coded, total} | None, standard: {coded, total}}`` for the
    training coding page's "X of Y": coded = an active final assessment (as the
    trainer report counts); own total = the user's submitted interviews on
    their self-coding units (None outside a self-coding session). Two queries."""
    from app.services.training_demo_service import standard_set_sids, training_self_coding_ids

    coded = sa.exists().where(
        VaFinalAssessments.va_sid == VaSubmissions.va_sid,
        VaFinalAssessments.va_finassess_status == VaStatuses.active,
    )

    def _counts(condition) -> dict:
        total, done = db.session.execute(
            sa.select(sa.func.count(), sa.func.count().filter(coded)).select_from(VaSubmissions).where(condition)
        ).one()
        return {"coded": done, "total": total}

    standard = _counts(VaSubmissions.va_sid.in_(standard_set_sids(user.user_id)))
    own = _counts(_training_own_condition(user)) if training_self_coding_ids(user.user_id) else None
    return {"own": own, "standard": standard}


def _available_submission_filters(form_ids, project_id=None, user=None, *, languages=True):
    """The allocation predicate: what *user* may be offered to code now in
    *form_ids*. *languages* False drops only the coder-language filter
    ("Forms pending coding"). Callers add ``_coding_gate_filters``."""
    filters = [
        VaSubmissions.va_form_id.in_(form_ids),
        VaSubmissionWorkflow.workflow_state.in_(CODER_READY_POOL_STATES),
        # Retired-from-ODK submissions never enter a pool that creates a new
        # allocation. See docs/policy/odk-retired-submissions.md.
        submission_is_in_odk(),
        # Confirmed-duplicate web cases never enter a pool either.
        not_confirmed_duplicate_condition(VaSubmissions.va_sid),
    ]
    # The training side codes one queue at a time, the standard set by default.
    queue = training_scope.queue() if user is not None else None
    if user is not None:
        # An own interview is coded in its interview language (not the coder's).
        language_filter = _narration_language_filter(user) if queue != "own" and languages else None
        if language_filter is not None:
            filters.append(language_filter)
        # The coding scope: the same predicate require(CODE) answers for
        # one submission, so the pool never offers what pick refuses.
        filters.append(scope_filter(user, Action.CODE))
        if queue is not None:
            filters.append(_training_queue_condition(user, queue))
    if project_id:
        filters.append(
            VaSubmissions.va_form_id.in_(
                sa.select(VaForms.form_id).where(VaForms.project_id == project_id)
            )
        )
    # The Expo training scope (docs/policy/training-demo-project.md): the pool,
    # random allocation and the pick list all start here.
    filters += training_scope.form_conditions(VaSubmissions.va_form_id)
    return filters


#: Coding allocations a coder may take per project per project-clock day
#: (docs/policy/coding-workflow-state-machine.md, "Coder daily allocation limit").
CODER_DAILY_ALLOCATION_CAP = 200
CODER_DAILY_CAP_MESSAGE = (
    "You have reached today's limit of 200 coding allocations in this project."
)


def _since_project_midnight(created_col, project_col, days: dict) -> sa.ColumnElement:
    """*created_col* falls on or after the midnight of *project_col*'s project.

    *days* is ``project_clock.project_days`` for the projects in play, so rows
    of several projects are each cut at their own project's midnight in one query.
    """
    return sa.or_(*[
        sa.and_(project_col == project_id, created_col >= day.midnight)
        for project_id, day in days.items()
    ])


def _capped_project_ids(user, days: dict, waivers) -> set[str]:
    """Projects in *days* where *user* has taken today's coding allocation cap.

    One grouped count of the user's coding allocations since each project's
    midnight (served by ix_va_allocations_to_for_createdat). Only new cases
    count: recode and demo allocations (``va_allocation_kind`` set) and
    practice allocations (the training project, ``va_allocation_training``)
    are not counted. Allocations at a pair or unit where the user holds a
    coding_tester grant are tester allocations and are not counted either.
    Allocation rows carry no tester flag, so this reads the user's current
    grants, not those held when allocated.
    """
    if not days:
        return set()
    rows = db.session.execute(
        sa.select(
            VaForms.project_id,
            VaForms.site_id,
            VaSubmissions.org_unit_id,
            sa.func.count().label("cnt"),
        )
        .select_from(VaAllocations)
        .join(VaSubmissions, VaSubmissions.va_sid == VaAllocations.va_sid)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .where(
            VaAllocations.va_allocated_to == user.user_id,
            VaAllocations.va_allocation_for == VaAllocation.coding,
            VaAllocations.va_allocation_kind.is_(None),
            VaAllocations.va_allocation_training.is_(False),
            VaAllocations.va_allocation_createdat >= min(d.midnight for d in days.values()),
            _since_project_midnight(
                VaAllocations.va_allocation_createdat, VaForms.project_id, days
            ),
        )
        .group_by(VaForms.project_id, VaForms.site_id, VaSubmissions.org_unit_id)
    ).all()
    counts: dict[str, int] = {}
    for r in rows:
        if waivers.is_tester(r.project_id, r.site_id, r.org_unit_id):
            continue
        counts[r.project_id] = counts.get(r.project_id, 0) + r.cnt
    return {pid for pid, cnt in counts.items() if cnt >= CODER_DAILY_ALLOCATION_CAP}


def coder_daily_cap_error(user, project_id: str, site_id=None, org_unit_id=None) -> str | None:
    """The cap refusal when a new coding allocation for *user* in *project_id*
    would pass today's cap, else None. A tester allocation is not capped."""
    waivers = coding_gate_waivers(user)
    if waivers.is_tester(project_id, site_id, org_unit_id):
        return None
    if project_id in _capped_project_ids(user, project_days([project_id]), waivers):
        return CODER_DAILY_CAP_MESSAGE
    return None


def _get_excluded_sites_for_coding(form_ids: list, user, *, waivers=None) -> set:
    """Return (project_id, site_id) pairs ineligible for new coding allocations.

    Keyed on the pair, never the bare site id: a site_id is shared across
    projects, and a gate closed in one project must not close the same site
    in another (digitva-d5s).

    A pair is excluded when any of the following are true:
      - coding_enabled is False
      - today is before coding_start_date
      - today is after coding_end_date
      - the user has already met the daily_coder_limit for that site today
      - the user has taken today's coder cap of coding allocations in the
        project (``CODER_DAILY_ALLOCATION_CAP``)

    "Today" is the project clock (``project_clock``), per pair's project.
    PI and coding_tester waivers (``authz.coding_gate_waivers``; pass
    *waivers* when the caller already resolved them) exempt a pair from the
    first four gates; only a tester waiver exempts it from the cap. A unit tester's waiver is per submission, not per site, so it
    does not exempt the site here; ``allocate_random_form`` lets the tester's
    own units through a closed site instead.

    Sites with no VaProjectSites row are not restricted.
    """
    from app.models.va_project_sites import VaProjectSites

    if not form_ids:
        return set()

    user_id = user.user_id

    waivers = waivers or coding_gate_waivers(user)

    pairs = db.session.execute(
        sa.select(VaForms.project_id, VaForms.site_id).distinct()
        .where(VaForms.form_id.in_(form_ids))
    ).all()
    if not pairs:
        return set()
    days = project_days(p.project_id for p in pairs)
    capped = _capped_project_ids(user, days, waivers)

    ps_rows = db.session.scalars(
        sa.select(VaProjectSites).where(
            VaProjectSites.project_site_status == VaStatuses.active,
            sa.or_(*[
                sa.and_(VaProjectSites.project_id == p.project_id, VaProjectSites.site_id == p.site_id)
                for p in pairs
            ])
        )
    ).all()
    ps_by_pair = {(ps.project_id, ps.site_id): ps for ps in ps_rows}

    today_counts = {
        (r.project_id, r.site_id): r.cnt
        for r in db.session.execute(
            sa.select(VaForms.project_id, VaForms.site_id, sa.func.count().label("cnt"))
            .select_from(VaAllocations)
            .join(VaSubmissions, VaSubmissions.va_sid == VaAllocations.va_sid)
            .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
            .where(
                VaAllocations.va_allocated_to == user_id,
                VaAllocations.va_allocation_for == VaAllocation.coding,
                _since_project_midnight(
                    VaAllocations.va_allocation_createdat, VaForms.project_id, days
                ),
                sa.tuple_(VaForms.project_id, VaForms.site_id).in_(
                    sorted((p.project_id, p.site_id) for p in pairs)
                ),
            )
            .group_by(VaForms.project_id, VaForms.site_id)
        ).all()
    }

    excluded = set()
    for p in pairs:
        pair = (p.project_id, p.site_id)
        if p.project_id in capped and not waivers.is_tester(*pair):
            excluded.add(pair)
            continue
        ps = ps_by_pair.get(pair)
        if not ps:
            continue
        today = days[p.project_id].today
        # coding_enabled + date-window + daily limit checks are waived for PI
        # and coding_tester users.
        if waivers.waives(p.project_id, p.site_id):
            continue
        if not ps.coding_enabled:
            excluded.add(pair)
            continue
        if ps.coding_start_date and ps.coding_start_date > today:
            excluded.add(pair)
            continue
        if ps.coding_end_date and ps.coding_end_date < today:
            excluded.add(pair)
            continue
        if today_counts.get(pair, 0) >= ps.daily_coder_limit:
            excluded.add(pair)
    return excluded


def _get_excluded_org_units_for_coding(form_ids: list, user, *, waivers=None) -> set:
    """Return org_unit_ids that are ineligible for new coding allocations.

    Per-unit counterpart of ``_get_excluded_sites_for_coding``: a unit gate
    (``map_org_unit_coding_gate``, resolved to the nearest gated ancestor via
    ``org_grant_service.resolve_unit_coding_gates``) can only narrow what the
    site gate already allows, never widen it, so this is checked in addition
    to the site exclusion, not instead of it. A unit with no gate at all --
    its own or inherited -- is unaffected.

    Same coding_tester and PI waivers as the site gate (``coding_gate_waivers``),
    plus a unit tester's waiver for the units of their subtree; a unit gate
    never has its own waiver.

    The daily limit is counted once per gate (allocations today whose
    submission falls anywhere in the gated unit's subtree) and compared
    against that gate's own ``daily_coder_limit`` -- a second ceiling beside
    the site's, never a replacement for it.
    """
    from app.models import MapOrgUnitCodingGate, MasOrgUnit
    from app.services.org_grant_service import resolve_unit_coding_gates

    if not form_ids:
        return set()

    # No unit gate in these forms' projects: resolve_unit_coding_gates would
    # return {} for every unit, so skip the per-submission scan below.
    has_gate = db.session.scalar(
        sa.select(
            sa.exists().where(
                MapOrgUnitCodingGate.org_unit_id == MasOrgUnit.org_unit_id,
                MasOrgUnit.project_id.in_(
                    sa.select(VaForms.project_id).where(VaForms.form_id.in_(form_ids))
                ),
            )
        )
    )
    if not has_gate:
        return set()

    user_id = user.user_id

    rows = db.session.execute(
        sa.select(VaForms.project_id, VaForms.site_id, VaSubmissions.org_unit_id)
        .join(VaSubmissions, VaSubmissions.va_form_id == VaForms.form_id)
        .where(VaForms.form_id.in_(form_ids), VaSubmissions.org_unit_id.isnot(None))
        .distinct()
    ).all()
    if not rows:
        return set()

    site_by_unit = {}
    for r in rows:
        site_by_unit.setdefault(r.org_unit_id, (r.project_id, r.site_id))

    gates = resolve_unit_coding_gates(set(site_by_unit))
    if not gates:
        return set()

    waivers = waivers or coding_gate_waivers(user)

    days = project_days(project_id for project_id, _ in site_by_unit.values())
    gate_unit_ids = {gate.org_unit_id for gate in gates.values()}
    submission_unit = sa.orm.aliased(MasOrgUnit, name="submission_unit")
    gate_unit = sa.orm.aliased(MasOrgUnit, name="gate_unit")
    today_counts_by_gate_unit = {
        r.gate_unit_id: r.cnt
        for r in db.session.execute(
            sa.select(gate_unit.org_unit_id.label("gate_unit_id"), sa.func.count().label("cnt"))
            .select_from(VaAllocations)
            .join(VaSubmissions, VaSubmissions.va_sid == VaAllocations.va_sid)
            .join(
                submission_unit,
                submission_unit.org_unit_id == VaSubmissions.org_unit_id,
            )
            .join(
                gate_unit,
                sa.and_(
                    gate_unit.project_id == submission_unit.project_id,
                    sa.text("submission_unit.path <@ gate_unit.path"),
                ),
            )
            .where(
                VaAllocations.va_allocated_to == user_id,
                VaAllocations.va_allocation_for == VaAllocation.coding,
                _since_project_midnight(
                    VaAllocations.va_allocation_createdat, gate_unit.project_id, days
                ),
                gate_unit.org_unit_id.in_(gate_unit_ids),
            )
            .group_by(gate_unit.org_unit_id)
        ).all()
    }

    excluded_units = set()
    for target_unit_id, gate in gates.items():
        project_id, site_id = site_by_unit.get(target_unit_id, (None, None))
        if project_id is None:
            continue
        if waivers.waives(project_id, site_id, target_unit_id):
            continue
        today = days[project_id].today
        if not gate.coding_enabled:
            excluded_units.add(target_unit_id)
            continue
        if gate.coding_start_date and gate.coding_start_date > today:
            excluded_units.add(target_unit_id)
            continue
        if gate.coding_end_date and gate.coding_end_date < today:
            excluded_units.add(target_unit_id)
            continue
        if gate.daily_coder_limit is not None:
            count = today_counts_by_gate_unit.get(gate.org_unit_id, 0)
            if count >= gate.daily_coder_limit:
                excluded_units.add(target_unit_id)
    return excluded_units


def _coding_gate_filters(form_ids: list, user) -> list:
    """Filters dropping the submissions a closed site or unit gate keeps from *user*.

    Shared by the random pool and the pick list, so a list never offers what
    ``allocate_pick_form`` would then refuse on a gate (F16). A unit
    tester's waiver is per submission: their own units stay open inside a
    site that is closed to everyone else. Unit gates narrow within open
    sites and never touch an unrouted submission.
    """
    waivers = coding_gate_waivers(user)
    filters = []
    excluded_pairs = _get_excluded_sites_for_coding(form_ids, user, waivers=waivers)
    if excluded_pairs:
        outside_closed_sites = VaSubmissions.va_form_id.not_in(
            sa.select(VaForms.form_id).where(
                sa.tuple_(VaForms.project_id, VaForms.site_id).in_(sorted(excluded_pairs))
            )
        )
        if waivers.tester_unit_ids:
            outside_closed_sites = sa.or_(
                outside_closed_sites,
                VaSubmissions.org_unit_id.in_(sorted(waivers.tester_unit_ids)),
            )
        filters.append(outside_closed_sites)
    excluded_units = _get_excluded_org_units_for_coding(form_ids, user, waivers=waivers)
    if excluded_units:
        filters.append(sa.or_(
            VaSubmissions.org_unit_id.is_(None),
            VaSubmissions.org_unit_id.not_in(sorted(excluded_units)),
        ))
    return filters


def _get_site_coding_error(
    project_id: str, site_id: str, user, org_unit_id: uuid.UUID | None = None
) -> str:
    """Return a human-readable reason why a specific site is blocked.

    PI and coding_tester waivers apply to all coding gates. When
    *org_unit_id* is given and the site's own gate does not block the
    submission, the unit's own or inherited gate (nearest ancestor) is
    checked next and, if it is what actually blocks coding, the message
    names the unit -- "Coding for Yelahanka PHC ended on ..." -- rather than
    repeating a site-level reason that would not be true for this submission.
    """
    from app.models.va_project_sites import VaProjectSites

    today, today_start = project_days([project_id])[project_id]
    user_id = user.user_id

    cap_error = coder_daily_cap_error(user, project_id, site_id, org_unit_id)
    if cap_error:
        return cap_error
    waived = coding_gate_waivers(user).waives(project_id, site_id, org_unit_id)

    ps = db.session.scalar(
        sa.select(VaProjectSites).where(
            VaProjectSites.project_id == project_id,
            VaProjectSites.site_id == site_id,
            VaProjectSites.project_site_status == VaStatuses.active,
        )
    )
    if not ps:
        return "Coding is not configured for this site."
    if not waived:
        if not ps.coding_enabled:
            return "Coding is currently disabled for this site."
        if ps.coding_start_date and ps.coding_start_date > today:
            return f"Coding for this site opens on {ps.coding_start_date.strftime('%B %-d, %Y')}."
        if ps.coding_end_date and ps.coding_end_date < today:
            return f"Coding for this site ended on {ps.coding_end_date.strftime('%B %-d, %Y')}."

    if org_unit_id is not None and not waived:
        from app.models import MasOrgUnit
        from app.services.org_grant_service import resolve_unit_coding_gates

        gate = resolve_unit_coding_gates({org_unit_id}).get(org_unit_id)
        if gate is not None:
            unit_name = gate.unit.unit_name or "this unit"
            if not gate.coding_enabled:
                return f"Coding is currently disabled for {unit_name}."
            if gate.coding_start_date and gate.coding_start_date > today:
                return f"Coding for {unit_name} opens on {gate.coding_start_date.strftime('%B %-d, %Y')}."
            if gate.coding_end_date and gate.coding_end_date < today:
                return f"Coding for {unit_name} ended on {gate.coding_end_date.strftime('%B %-d, %Y')}."
            if gate.daily_coder_limit is not None:
                submission_unit = sa.orm.aliased(MasOrgUnit, name="submission_unit")
                unit_count = db.session.scalar(
                    sa.select(sa.func.count())
                    .select_from(VaAllocations)
                    .join(VaSubmissions, VaSubmissions.va_sid == VaAllocations.va_sid)
                    .join(
                        submission_unit,
                        submission_unit.org_unit_id == VaSubmissions.org_unit_id,
                    )
                    .where(
                        VaAllocations.va_allocated_to == user_id,
                        VaAllocations.va_allocation_for == VaAllocation.coding,
                        VaAllocations.va_allocation_createdat >= today_start,
                        sa.text("submission_unit.path <@ CAST(:gate_path AS ltree)"),
                    )
                    .params(gate_path=str(gate.unit.path))
                ) or 0
                if unit_count >= gate.daily_coder_limit:
                    return (
                        f"You have reached today's coding limit of {gate.daily_coder_limit} "
                        f"form{'s' if gate.daily_coder_limit != 1 else ''} for {unit_name}."
                    )

    count = db.session.scalar(
        sa.select(sa.func.count())
        .select_from(VaAllocations)
        .join(VaSubmissions, VaSubmissions.va_sid == VaAllocations.va_sid)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .where(
            VaAllocations.va_allocated_to == user_id,
            VaAllocations.va_allocation_for == VaAllocation.coding,
            VaAllocations.va_allocation_createdat >= today_start,
            VaForms.project_id == project_id,
            VaForms.site_id == site_id,
        )
    ) or 0
    if not waived and count >= ps.daily_coder_limit:
        return (
            f"You have reached today's coding limit of {ps.daily_coder_limit} "
            f"form{'s' if ps.daily_coder_limit != 1 else ''} for this site."
        )
    return "Coding is not available for this site."


def _actiontype_for_submission(va_sid: str, default_actiontype: str) -> str:
    if should_use_demo_actiontype_for_submission(va_sid):
        return "vademo_start_coding"
    return default_actiontype


def _require_submission_exists(va_sid: str):
    row = db.session.execute(
        sa.select(
            VaSubmissions.va_sid,
            VaForms.project_id,
            VaForms.site_id,
        )
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .where(VaSubmissions.va_sid == va_sid)
    ).first()
    if not row:
        raise AllocationError("Submission not found.", 404)
    return row


# Refusals as the coder screens have always worded them; the decision is
# authz's (CODE / RECODE), only the message is chosen here.
_OUT_OF_CODING_SCOPE = "This submission belongs to a unit outside your coding scope."
_OWN_COLLECTED_MESSAGE = "You cannot code a case you collected yourself in this project."
_CODING_REFUSALS = {
    Reason.NOT_FOUND: ("Submission not found.", 404),
    Reason.NO_ROLE: ("You do not have coder access for this VA form.", 403),
}


def _require_coder_access(user, va_sid: str, action: Action = Action.CODE) -> VaSubmissions:
    """Return the submission once *user* may *action* it, else raise AllocationError.

    *action* is ``Action.CODE`` or ``Action.RECODE`` (same scope). The scope
    is ``authz.can``; a closed project keeps authz's message, any other
    out-of-scope reason reads "outside your coding scope".
    """
    decision = can(user, action, va_sid)
    if not decision:
        # Refusal path only: say why when the case is the user's own collection.
        if action is Action.CODE and db.session.scalar(
            sa.select(sa.literal(va_sid).in_(own_collected_sids(user)))
        ):
            # In training an own interview off the user's slot units is just
            # not in their set: keep that refusal (training-session-types.md).
            if training_scope.is_training_sid(va_sid):
                raise AllocationError(
                    "This case is not in your training set.", 403, code="not_in_your_training_set"
                )
            raise AllocationError(_OWN_COLLECTED_MESSAGE, 403, code="forbidden")
        if decision.reason in _CODING_REFUSALS:
            raise AllocationError(*_CODING_REFUSALS[decision.reason])
        if decision.reason is Reason.PROJECT_CLOSED:
            raise AllocationError(decision.message)
        raise AllocationError(_OUT_OF_CODING_SCOPE)
    return db.session.get(VaSubmissions, va_sid)


def _create_coding_allocation(
    va_sid: str,
    user,
    audit_action: str,
    by_role: str,
    *,
    demo_session: bool = False,
):
    """Create allocation row, write audit, advance workflow state.

    Raises ActiveAllocationHeld, having written nothing, when *user* already
    holds an active coding allocation (a concurrent request inserted first).

    Locks submission, then workflow before inserting the allocation, as do
    saves and releases. Re-locking rows this transaction holds returns at once.
    """
    lock_coding_submission(va_sid)
    _require_coder_access(user, va_sid)
    gen_uuid = uuid.uuid4()
    with active_allocation_savepoint():
        db.session.add(VaAllocations(
            va_allocation_id=gen_uuid,
            va_sid=va_sid,
            va_allocated_to=user.user_id,
            va_allocation_for=VaAllocation.coding,
            va_allocation_training=training_scope.is_training_sid(va_sid),
            va_allocation_kind=ALLOCATION_KIND_DEMO if demo_session else None,
        ))
    db.session.add(VaSubmissionsAuditlog(
        va_sid=va_sid,
        va_audit_byrole=by_role,
        va_audit_by=user.user_id,
        va_audit_operation="c",
        va_audit_action=audit_action,
        va_audit_entityid=gen_uuid,
    ))
    actor = coder_actor(user.user_id) if by_role == "vacoder" else admin_actor(user.user_id)
    if demo_session:
        mark_demo_started(
            va_sid,
            reason="demo_coder_allocation_created",
            actor=actor,
        )
    elif get_active_recode_episode(va_sid):
        mark_recode_started(
            va_sid,
            reason="recode_allocation_created",
            actor=actor,
        )
    else:
        mark_coding_started(
            va_sid,
            reason="coder_allocation_created",
            actor=actor,
        )


# ---------------------------------------------------------------------------
# Public service functions
# ---------------------------------------------------------------------------

def get_active_coding_allocation(user_id: str, training: bool | None = None) -> str | None:
    """Return the va_sid of the current active coding allocation, or None.

    A coder holds one allocation per side, training and real work
    (digitva-rcwt); *training* picks the side, default the request's scope
    (real work when none is set). The unique index allows one per side; newest
    first keeps "Resume" on the same case should rows from before it ever
    coexist.
    """
    if training is None:
        training = training_scope.on_training_side()
    return db.session.scalar(
        sa.select(VaAllocations.va_sid)
        .where(
            VaAllocations.va_allocated_to == user_id,
            VaAllocations.va_allocation_training.is_(training),
            VaAllocations.va_allocation_for == VaAllocation.coding,
            VaAllocations.va_allocation_status == VaStatuses.active,
        )
        .order_by(VaAllocations.va_allocation_createdat.desc())
        .limit(1)
    )


def require_active_coding_allocation(user) -> str | None:
    """The va_sid of *user*'s active coding allocation, or None when none is held.

    Holding an allocation is ownership, not scope: a grant revoked or
    narrowed, or a submission rerouted out of the user's unit, leaves the
    row behind (docs/policy/attachment-storage.md: an old allocation grants
    nothing after reroute). So the held submission is asked of authz again
    (RECODE while a recode episode is open, else CODE) before anyone resumes
    or reads it. Raises AllocationError when authz refuses; the allocation
    is left as it is and the stale-allocation release clears it.
    """
    va_sid = get_active_coding_allocation(user.user_id)
    if va_sid is None:
        return None
    action = Action.RECODE if get_active_recode_episode(va_sid) else Action.CODE
    _require_coder_access(user, va_sid, action)
    return va_sid


def _release_stale_coding_allocations_throttled() -> None:
    """Run the stale-allocation sweep at most once per
    ``CODING_STALE_SWEEP_MIN_INTERVAL_SECONDS`` across all workers.

    Beat runs the sweep unthrottled; this inline run only shortens how long a
    timed-out case waits, so skipping it delays a release by at most the
    interval. A case a coder validly holds is never handed out meanwhile: it is
    in coding_in_progress, which the pool excludes. A cache failure runs the
    sweep, as before throttling.
    """
    interval = current_app.config.get("CODING_STALE_SWEEP_MIN_INTERVAL_SECONDS", 30)
    if interval > 0:
        try:
            if not cache.add("coding:stale_sweep", 1, timeout=interval):
                return
        except Exception:
            current_app.logger.warning("coding stale-sweep throttle unavailable", exc_info=True)
    release_stale_coding_allocations(timeout_hours=1)


def _deadlock_as_conflict(fn):
    """Answer a Postgres deadlock (40P01) that escapes *fn* with a retryable
    409 instead of a 500: the aborted transaction is rolled back and the
    client's retry resumes or allocates (digitva-nw4b)."""

    @functools.wraps(fn)
    def wrapper(*args, **kwargs):
        try:
            return fn(*args, **kwargs)
        except sa.exc.OperationalError as exc:
            if getattr(exc.orig, "pgcode", None) != "40P01":
                raise
            db.session.rollback()
            raise AllocationError(
                "Another request is allocating this case. Try again.", 409, code="conflict"
            ) from None

    return wrapper


@_deadlock_as_conflict
def allocate_random_form(user, project_id: str | None = None) -> AllocationResult:
    """Allocate a random available form for coding.

    If the user already has an active allocation still in their coding
    scope, returns it (resume); one outside it raises AllocationError.
    If project_id is given, restricts the pool to that project only —
    the caller must have already validated the user has access to it.
    Raises AllocationError if no forms are available.
    """
    _release_stale_coding_allocations_throttled()

    existing_sid = require_active_coding_allocation(user)
    if existing_sid:
        return AllocationResult(va_sid=existing_sid, actiontype="varesumecoding")

    all_form_ids = user.get_coder_va_forms() | user.get_coding_tester_va_forms()
    random_form_ids, _ = split_form_ids_by_coding_intake_mode(all_form_ids)
    if not random_form_ids:
        raise AllocationError("No random-allocation coding projects are available to you.")

    if project_id:
        allowed_projects = set(db.session.scalars(
            sa.select(VaForms.project_id).where(VaForms.form_id.in_(random_form_ids))
        ).all())
        if project_id not in allowed_projects:
            raise AllocationError("You do not have coder access to the selected project.")

    base_filters = _available_submission_filters(random_form_ids, project_id=project_id, user=user)
    base_filters += _coding_gate_filters(random_form_ids, user)

    va_new_sid = db.session.scalar(
        sa.select(VaSubmissions.va_sid)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .where(sa.and_(*base_filters))
        .order_by(sa.func.random())
        .limit(1)
        # All coder mutations lock the submission first; skip busy cases.
        .with_for_update(skip_locked=True, of=VaSubmissions)
    )
    if not va_new_sid:
        if _random_pool_capped(user, random_form_ids, project_id):
            raise AllocationError(CODER_DAILY_CAP_MESSAGE)
        msg = (
            f"No forms are available to you for VA coding in project {project_id}."
            if project_id
            else "No forms are available to you for VA coding."
        )
        raise AllocationError(msg)

    actiontype = _actiontype_for_submission(va_new_sid, "vastartcoding")
    try:
        _create_coding_allocation(
            va_new_sid,
            user,
            "form allocated to coder",
            "vacoder",
            demo_session=(actiontype == "vademo_start_coding"),
        )
    except WorkflowTransitionError:
        # Taken between the locked pick and the transition (a state changed
        # by a writer that does not hold this lock): a 409, not a 500.
        db.session.rollback()
        raise _unavailable(get_submission_workflow_state(va_new_sid)) from None
    except ActiveAllocationHeld:
        # A concurrent request of this user allocated first: resume it.
        existing_sid = require_active_coding_allocation(user)
        if existing_sid is None:  # and was released since
            raise _allocation_exists() from None
        return AllocationResult(va_sid=existing_sid, actiontype="varesumecoding")
    db.session.commit()
    return AllocationResult(va_sid=va_new_sid, actiontype=actiontype)


def _random_pool_capped(user, form_ids, project_id: str | None) -> bool:
    """An empty random pool is down to the daily cap: *project_id* (or, with
    none, one of the user's random projects) has reached it."""
    project_ids = (
        [project_id]
        if project_id
        else db.session.scalars(
            sa.select(VaForms.project_id).distinct().where(VaForms.form_id.in_(form_ids))
        ).all()
    )
    waivers = coding_gate_waivers(user)
    return bool(_capped_project_ids(user, project_days(project_ids), waivers))


#: States a case passes through on its way to the pool: "Code this case now"
#: is refused with ``not_ready`` and the client retries.
_NOT_YET_READY_STATES = frozenset({WORKFLOW_ATTACHMENT_SYNC_PENDING, WORKFLOW_SMARTVA_PENDING})
#: States of a case another coder holds.
_HELD_STATES = frozenset({WORKFLOW_CODING_IN_PROGRESS, WORKFLOW_CODER_STEP1_SAVED})


def _unavailable(workflow_state: str | None) -> AllocationError:
    """The 409 for a case outside the pool, naming why in ``code``."""
    if workflow_state in _NOT_YET_READY_STATES:
        code, message = "not_ready", "This case is not ready for coding yet."
    elif workflow_state in _HELD_STATES:
        code, message = "held_by_another", "This submission is no longer available for coding."
    else:
        code, message = "not_available", "This submission is no longer available for coding."
    return AllocationError(message, 409, code=code, workflow_state=workflow_state)


@_deadlock_as_conflict
def allocate_pick_form(user, va_sid: str, *, own_case: bool = False) -> AllocationResult:
    """Allocate a specific form for coding (pick-mode projects).

    *own_case* skips only the pick-mode check, for "Code this case now"
    (``allocate_own_case``), which also works in a random-allocation project.
    Raises AllocationError if the form is ineligible.
    """
    _release_stale_coding_allocations_throttled()

    existing_sid = get_active_coding_allocation(user.user_id)
    if existing_sid:
        return _resume_picked(user, existing_sid, va_sid)

    form = _require_coder_access(user, va_sid)

    sub_row = _require_submission_exists(va_sid)
    # In the training project a coder picks only from their own set, whatever
    # the request's scope or own_case (training-session-types.md; N5).
    own_training = False
    if sub_row.project_id is not None and sub_row.project_id == training_scope.training_project_id():
        from app.services.training_demo_service import standard_set_sids

        own_training = bool(db.session.scalar(sa.select(_training_own_condition(user, sa.literal(va_sid)))))
        if not own_training and not db.session.scalar(
            sa.select(sa.literal(va_sid).in_(standard_set_sids(user.user_id)))
        ):
            raise AllocationError(
                "This case is not in your training set.", 403, code="not_in_your_training_set"
            )
    if not own_case and get_project_coding_intake_mode(sub_row.project_id) != CODING_INTAKE_PICK:
        raise AllocationError("This project does not use pick-and-choose coding.")

    workflow_state = get_submission_workflow_state(va_sid)
    if workflow_state not in CODER_READY_POOL_STATES:
        raise _unavailable(workflow_state)

    if is_submission_retired(va_sid):
        raise AllocationError(RETIRED_MESSAGE, 409)
    if is_confirmed_duplicate(va_sid):
        raise _excluded_error(va_sid)
    # The pick list filters on the narration language; so does the pick (F16).
    # An own training interview is coded in its interview language.
    languages = _normalized_vacode_languages(user)
    narration = (form.va_narration_language or "").strip().lower()
    if languages and narration not in languages and not own_training:
        raise AllocationError(
            "Your profile does not support coding forms in "
            f"{form.va_narration_language or 'an unrecorded language'}."
        )

    waivers = coding_gate_waivers(user)
    excluded = _get_excluded_sites_for_coding([form.va_form_id], user, waivers=waivers)
    if (sub_row.project_id, sub_row.site_id) in excluded and not waivers.is_tester(
        sub_row.project_id, sub_row.site_id, form.org_unit_id
    ):
        raise AllocationError(_get_site_coding_error(sub_row.project_id, sub_row.site_id, user))

    excluded_units = _get_excluded_org_units_for_coding([form.va_form_id], user, waivers=waivers)
    if form.org_unit_id and form.org_unit_id in excluded_units:
        raise AllocationError(
            _get_site_coding_error(
                sub_row.project_id, sub_row.site_id, user, org_unit_id=form.org_unit_id
            )
        )

    actiontype = _actiontype_for_submission(va_sid, "vapickcoding")
    try:
        _create_coding_allocation(
            va_sid,
            user,
            "form picked by coder for coding",
            "vacoder",
            demo_session=(actiontype == "vademo_start_coding"),
        )
    except WorkflowTransitionError:
        # The case was taken between the check above and the row-locked
        # transition: a 409, not a 500 (digitva-kxit).
        db.session.rollback()
        raise _unavailable(get_submission_workflow_state(va_sid)) from None
    except ActiveAllocationHeld:
        # A concurrent request of this user allocated first.
        existing_sid = get_active_coding_allocation(user.user_id)
        if existing_sid is None:  # and was released since
            raise _allocation_exists() from None
        return _resume_picked(user, existing_sid, va_sid)
    db.session.commit()
    return AllocationResult(va_sid=va_sid, actiontype=actiontype)


def _allocation_exists() -> AllocationError:
    return AllocationError(
        "You already have an active coding allocation.", 409, code="allocation_exists"
    )


def _resume_picked(user, existing_sid: str, va_sid: str) -> AllocationResult:
    """*user* already holds *existing_sid*: resume it when it is the picked
    *va_sid*, else refuse with ``allocation_exists``."""
    if existing_sid != va_sid:
        raise _allocation_exists()
    _require_coder_access(user, va_sid)
    return AllocationResult(va_sid=va_sid, actiontype="varesumecoding")


def allocate_own_case(user, va_sid: str) -> AllocationResult:
    """"Code this case now": allocate *va_sid* to the interviewer who submitted it.

    Only in a self-coding project, or for a training interview on the user's
    self-coding slot unit (``_training_own_condition``), and only for the user who owns the case's
    submitted web intake draft (docs/policy/coding-workflow-state-machine.md,
    "Self-coding"). Everything else is ``allocate_pick_form``'s: the case
    must be ``ready_for_coding`` (409 ``not_ready`` with its state while
    attachments or SmartVA are pending, 409 ``held_by_another`` when a coder
    holds it), the user must hold no other allocation, and scope, language
    and coding gates apply. Raises AllocationError.
    """
    project_id = db.session.scalar(
        sa.select(VaWebIntakeDraft.project_id).where(
            VaWebIntakeDraft.va_sid == va_sid,
            VaWebIntakeDraft.user_id == user.user_id,
            VaWebIntakeDraft.status == "submitted",
        )
    )
    if project_id is None:
        _require_submission_exists(va_sid)  # 404 for an unknown case, else not theirs
    settings = resolve_grants(user).projects.get(project_id)
    own_training = (
        project_id is not None
        and project_id == training_scope.training_project_id()
        and bool(db.session.scalar(sa.select(_training_own_condition(user, sa.literal(va_sid)))))
    )
    if not (settings and settings.self_coding) and not own_training:
        raise AllocationError(
            "Only the interviewer who submitted this case can code it now, "
            "and only in a self-coding project.",
            403,
            code="forbidden",
        )
    return allocate_pick_form(user, va_sid, own_case=True)


def release_own_coding_allocation(user) -> str:
    """Release *user*'s own active coding allocation; returns its va_sid.

    The coder's choice, with the timeout's effect (``_release_coding_allocation``;
    docs/policy/coding-allocation-timeouts.md, "Coder release"), audited under
    the coder's user id. Raises AllocationError (409 ``no_allocation``) when
    the user holds none.
    """
    record = db.session.scalars(
        sa.select(VaAllocations)
        .where(
            VaAllocations.va_allocated_to == user.user_id,
            VaAllocations.va_allocation_training.is_(training_scope.on_training_side()),
            VaAllocations.va_allocation_for == VaAllocation.coding,
            VaAllocations.va_allocation_status == VaStatuses.active,
        )
        .order_by(VaAllocations.va_allocation_createdat)
        .limit(1)
    ).first()
    if record is None:
        raise AllocationError(
            "You have no active coding allocation to release.", 409, code="no_allocation"
        )
    va_sid = record.va_sid
    try:
        released = _release_coding_allocation(
            record,
            cause="coder release",
            reason="coder_release",
            audit_action="va_allocation_released_by_coder",
            actor=coder_actor(user.user_id),
        )
        if not released:
            raise AllocationError(
                "You have no active coding allocation to release.", 409, code="no_allocation"
            )
    except WorkflowTransitionError:
        db.session.rollback()
        state = get_submission_workflow_state(va_sid)
        raise AllocationError(
            "This case changed state while you released it; refresh and try again.",
            409,
            code=_unavailable(state).code,
            workflow_state=state,
        ) from None
    db.session.commit()
    return va_sid


def start_recode_allocation(user, va_sid: str) -> AllocationResult:
    """Start a recode episode and create an allocation.

    Only the coder whose final COD is authoritative, or whose own Not Codeable
    is operative (digitva-p0qar), may recode, any number of
    times within the project's recode window from their first final
    (``recode_limit_error``, ``app/services/recode_window.py``), while
    they still hold coder access to the form and the
    submission is inside their coding scope. An existing live allocation on the
    same submission resumes after the scope check alone (RECODE): the recode
    window was checked when it was created, the scope can have changed since.

    Raises AllocationError when any of those fails.
    """
    if lock_coding_submission(va_sid) is None:
        raise AllocationError("Submission not found.", 404)
    existing_sid = get_active_coding_allocation(user.user_id)
    active_recode_episode = get_active_recode_episode(va_sid)
    if existing_sid:
        if existing_sid == va_sid and active_recode_episode:
            _require_coder_access(user, va_sid, Action.RECODE)
            current_state = get_submission_workflow_state(va_sid)
            if current_state in (
                WORKFLOW_CODER_FINALIZED,
                WORKFLOW_NOT_CODEABLE_BY_CODER,
                WORKFLOW_READY_FOR_CODING,
            ):
                mark_recode_started(
                    va_sid,
                    reason="recode_allocation_resumed",
                    actor=coder_actor(user.user_id),
                )
                db.session.commit()
            return AllocationResult(va_sid=va_sid, actiontype="varesumecoding")
        raise _allocation_exists()

    _require_coder_access(user, va_sid, Action.RECODE)

    if is_submission_retired(va_sid):
        raise AllocationError(RETIRED_MESSAGE, 409)
    if is_confirmed_duplicate(va_sid):
        raise _excluded_error(va_sid)

    current_state = get_submission_workflow_state(va_sid)
    if current_state == WORKFLOW_NOT_CODEABLE_BY_CODER:
        # The coder's own Not Codeable is recoded like a final (digitva-p0qar):
        # it stays operative until a final COD or a new Not Codeable replaces it.
        if get_active_coder_not_codeable(va_sid, user.user_id) is None:
            raise AllocationError("You can only re-code VA forms you initially coded.")
        if get_open_revision_request(va_sid) is not None:
            # The data manager sent it back to its interviewer (digitva-wc76f).
            raise AllocationError(
                "This case is sent back to its interviewer; the data manager must cancel that first.", 409
            )
        authoritative_final = None
    elif current_state != WORKFLOW_CODER_FINALIZED:
        if (
            current_state == WORKFLOW_READY_FOR_CODING
            and is_demo_training_submission(va_sid)
        ):
            raise AllocationError(_demo_recode_reset_message(), 409)
        raise AllocationError("Only coder-finalized submissions can be reopened for recode.")
    else:
        authoritative_final = get_authoritative_final_assessment(va_sid)
        if not authoritative_final:
            raise AllocationError("Only coder-finalized submissions can be reopened for recode.")
        if authoritative_final.va_finassess_by != user.user_id:
            raise AllocationError("You can only re-code VA forms you initially coded.")
    limit_error = recode_limit_error(user, va_sid)
    if limit_error:
        raise AllocationError(limit_error)
    if authoritative_final is None:
        # A recode of the coder's own Not Codeable opens a fresh episode with
        # no base final; older data may still hold an open episode on the
        # case (a recode of a final that ended in Not Codeable before
        # digitva-p0qar), which would reset to coder_finalized if abandoned.
        abandon_active_recode_episode(
            va_sid,
            by_role="vacoder",
            by_user_id=user.user_id,
            audit_action="stale recode episode closed before not codeable recode",
        )

    gen_uuid = uuid.uuid4()
    try:
        # The episode shares the savepoint: a refused allocation leaves none.
        with active_allocation_savepoint():
            episode = start_recode_episode(
                va_sid, user.user_id, base_final_assessment=authoritative_final
            )
            db.session.add(VaAllocations(
                va_allocation_id=gen_uuid,
                va_sid=va_sid,
                va_allocated_to=user.user_id,
                va_allocation_for=VaAllocation.coding,
                va_allocation_training=training_scope.is_training_sid(va_sid),
                va_allocation_kind=ALLOCATION_KIND_RECODE,
            ))
    except ActiveAllocationHeld:
        raise _allocation_exists() from None
    db.session.add(VaSubmissionsAuditlog(
        va_sid=va_sid,
        va_audit_byrole="vacoder",
        va_audit_by=user.user_id,
        va_audit_operation="c",
        va_audit_action="form allocated to coder for recoding",
        va_audit_entityid=gen_uuid,
    ))
    db.session.add(VaSubmissionsAuditlog(
        va_sid=va_sid,
        va_audit_byrole="vacoder",
        va_audit_by=user.user_id,
        va_audit_operation="c",
        va_audit_action="recode episode started",
        va_audit_entityid=episode.episode_id,
    ))
    mark_recode_started(
        va_sid,
        reason="recode_allocation_created",
        actor=coder_actor(user.user_id),
    )
    db.session.commit()
    # After recode setup, coder resumes on the same form
    return AllocationResult(va_sid=va_sid, actiontype="varesumecoding")


def admin_override_to_recode(user, va_sid: str) -> None:
    """Prepare a finalized submission for recode without allocating it yet.

    Current policy uses global-only admin grants, so this action is restricted
    by admin role membership rather than project/site-scoped admin access.
    """
    _require_submission_exists(va_sid)
    lock_coding_submission(va_sid)
    if is_confirmed_duplicate(va_sid):
        raise _excluded_error(va_sid)
    current_state = get_submission_workflow_state(va_sid)
    if current_state not in (WORKFLOW_CODER_FINALIZED, WORKFLOW_REVIEWER_ELIGIBLE):
        raise AllocationError(
            "Only coder-finalized or reviewer-eligible submissions can be overridden for recode."
        )

    authoritative_final = get_authoritative_final_assessment(va_sid)
    if not authoritative_final:
        raise AllocationError(
            "Only coder-finalized or reviewer-eligible submissions can be overridden for recode."
        )

    start_recode_episode(
        va_sid,
        user.user_id,
        base_final_assessment=authoritative_final,
    )
    mark_admin_override_to_recode(
        va_sid,
        reason="admin_override_to_recode",
        actor=admin_actor(user.user_id),
    )
    db.session.add(
        VaSubmissionsAuditlog(
            va_sid=va_sid,
            va_audit_byrole="vaadmin",
            va_audit_by=user.user_id,
            va_audit_operation="u",
            va_audit_action="admin override to recode",
            va_audit_entityid=uuid.uuid4(),
        )
    )
    db.session.commit()


def mark_reviewer_eligible_after_recode_window_submissions(
    *,
    now: datetime | None = None,
    actor=None,
) -> int:
    """Transition coder-finalized submissions to reviewer_eligible after the recode window.

    The window is the submission's project's ``recode_window_minutes``,
    counted from the first final COD or review of the authoritative final's
    coder in the current coding round (``recode_window.first_coding_at_expr``),
    so a recode never extends
    it. One query reads each candidate with its project's window (joined, not
    looked up per project); one more reads the window starts of all of them.
    """
    from datetime import timedelta

    from app.services.recode_window import first_coding_times

    now = now or datetime.now(UTC)
    finalized = db.session.execute(
        sa.select(VaSubmissionWorkflow.va_sid, VaProjectMaster.recode_window_minutes)
        .join(VaSubmissions, VaSubmissions.va_sid == VaSubmissionWorkflow.va_sid)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaProjectMaster, VaProjectMaster.project_id == VaForms.project_id)
        .where(
            VaSubmissionWorkflow.workflow_state == WORKFLOW_CODER_FINALIZED,
            # A finalized duplicate keeps its coding but does not advance to
            # review; after a reopen the next sweep picks it up.
            not_confirmed_duplicate_condition(VaSubmissionWorkflow.va_sid),
        )
    ).all()

    # ponytail: per-candidate episode/final lookups (pre-existing); move them
    # into the select if the coder_finalized backlog grows large.
    candidates = []
    for va_sid, window_minutes in finalized:
        if get_active_recode_episode(va_sid):
            continue
        authoritative_final = get_authoritative_final_assessment(va_sid)
        if authoritative_final is None:
            continue
        candidates.append((va_sid, authoritative_final, window_minutes))
    starts = first_coding_times(
        (va_sid, final.va_finassess_by) for va_sid, final, _ in candidates
    )

    transitioned = 0
    for va_sid, final, window_minutes in candidates:
        started_at = starts.get((va_sid, final.va_finassess_by), final.va_finassess_createdat)
        if started_at.tzinfo is None:
            started_at = started_at.replace(tzinfo=UTC)
        if started_at > now - timedelta(minutes=window_minutes):
            continue
        mark_reviewer_eligible_after_recode_window(
            va_sid,
            reason="reviewer_eligible_after_recode_window",
            actor=actor or system_actor(),
        )
        transitioned += 1

    if transitioned:
        db.session.commit()
    return transitioned


def start_demo_allocation(user, project_id: str | None = None) -> AllocationResult:
    """Start a demo coding session, releasing any existing allocation first.

    Accessible to coders, coding_testers and data_managers. Demo project forms
    come only from explicit grants on the demo project (owner 2026-11-23).

    Raises AllocationError if no forms are available.
    """
    coder_form_ids = (
        user.get_coder_va_forms()
        | user.get_coding_tester_va_forms()
        | user.get_data_manager_va_forms()
    )
    if not coder_form_ids:
        raise AllocationError("You do not have access to any VA forms for demo coding.")

    if project_id:
        allowed = set(db.session.scalars(
            sa.select(VaForms.project_id).where(VaForms.form_id.in_(coder_form_ids))
        ).all())
        if project_id not in allowed:
            raise AllocationError("You do not have access to the selected project for demo coding.")

    existing_alloc = db.session.scalar(
        sa.select(VaAllocations).where(
            VaAllocations.va_allocated_to == user.user_id,
            VaAllocations.va_allocation_for == VaAllocation.coding,
            VaAllocations.va_allocation_status == VaStatuses.active,
            VaAllocations.va_allocation_training.is_(training_scope.on_training_side()),
        )
    )
    if existing_alloc:
        lock_coding_submission(existing_alloc.va_sid)
        existing_alloc = db.session.scalar(
            sa.select(VaAllocations).where(
                VaAllocations.va_allocation_id == existing_alloc.va_allocation_id,
                VaAllocations.va_allocation_status == VaStatuses.active,
            ).with_for_update().execution_options(populate_existing=True)
        )
    if existing_alloc:
        existing_alloc.va_allocation_status = VaStatuses.deactive
        db.session.flush()
        reset_demo_state(
            existing_alloc.va_sid,
            reason="demo_allocation_reset",
            actor=admin_actor(user.user_id),
        )
        db.session.add(VaSubmissionsAuditlog(
            va_sid=existing_alloc.va_sid,
            va_audit_entityid=existing_alloc.va_allocation_id,
            va_audit_byrole="vaadmin",
            va_audit_by=user.user_id,
            va_audit_operation="d",
            va_audit_action="va_allocation_released_by_admin_for_demo",
        ))

    va_new_sid = db.session.scalar(
        sa.select(VaSubmissions.va_sid)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .where(sa.and_(*_available_submission_filters(coder_form_ids, project_id=project_id, user=user)))
        .order_by(sa.func.random())
        .limit(1)
        .with_for_update(skip_locked=True, of=VaSubmissions)
    )
    if not va_new_sid:
        raise AllocationError("No forms are currently available for demo coding.")

    lock_coding_submission(va_new_sid)
    gen_uuid = uuid.uuid4()
    try:
        with active_allocation_savepoint():
            db.session.add(VaAllocations(
                va_allocation_id=gen_uuid,
                va_sid=va_new_sid,
                va_allocated_to=user.user_id,
                va_allocation_for=VaAllocation.coding,
                va_allocation_training=training_scope.is_training_sid(va_new_sid),
                va_allocation_kind=ALLOCATION_KIND_DEMO,
            ))
    except ActiveAllocationHeld:
        # A concurrent demo start inserted first; drop this one's release too.
        db.session.rollback()
        raise AllocationError(
            "You already have an active coding allocation.", 409, code="allocation_exists"
        ) from None
    db.session.add(VaSubmissionsAuditlog(
        va_sid=va_new_sid,
        va_audit_byrole="vaadmin",
        va_audit_by=user.user_id,
        va_audit_operation="c",
        va_audit_action="form allocated to admin for demo coding",
        va_audit_entityid=gen_uuid,
    ))
    # The pool only contains ready_for_coding forms, but guard here in case
    # the demo cleanup task hasn't run yet and the form is in a stale state.
    from app.services.workflow.definition import WORKFLOW_READY_FOR_CODING
    wf_state = db.session.scalar(
        sa.select(VaSubmissionWorkflow.workflow_state)
        .where(VaSubmissionWorkflow.va_sid == va_new_sid)
    )
    if wf_state and wf_state != WORKFLOW_READY_FOR_CODING:
        reset_demo_state(
            va_new_sid,
            reason="demo_allocation_stale_state_reset",
            actor=admin_actor(user.user_id),
        )
    mark_demo_started(
        va_new_sid,
        reason="demo_coder_allocation_created",
        actor=admin_actor(user.user_id),
    )
    db.session.commit()

    return AllocationResult(va_sid=va_new_sid, actiontype="vademo_start_coding")


def _pick_available_stmt(user, pick_form_ids: list[str], project_id: str | None = None, place=(), sort=None):
    """The pick list's query: ordered for display, ``va_sid`` last so a page
    boundary never falls between equal rows. Callers add the page's bounds.
    *place* is extra conditions on ``VaForms`` / ``VaSubmissions`` that only
    narrow the list (``request_helpers.place_filter_arg``, and the queue
    filters' conditions). *sort* (a ``queue_card_service.QUEUE_SORTS`` key)
    replaces the display order; None keeps it."""
    stmt = (
        sa.select(
            VaSubmissions.va_sid,
            VaSubmissions.va_uniqueid_masked,
            VaSubmissions.va_form_id,
            VaForms.project_id,
            VaForms.site_id,
            va_local_date(VaSubmissions.va_submission_date, va_user_timezone_name(user)).label(
                "va_submission_date"
            ),
            VaSubmissions.va_data_collector,
            VaSubmissions.va_deceased_age,
            VaSubmissions.va_deceased_gender,
            VaSubmissions.va_narration_language,
        )
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .where(sa.and_(
            *_available_submission_filters(pick_form_ids, project_id=project_id, user=user),
            # The gates allocate_pick_form enforces, so the list agrees (F16).
            *_coding_gate_filters(pick_form_ids, user),
            *place,
        ))
    )
    if sort:
        return stmt.order_by(*sort_order(
            sort, interviewed=VaSubmissions.va_submission_date,
            age=VaSubmissions.va_deceased_age_normalized_days, sid=VaSubmissions.va_sid,
        ))
    return stmt.order_by(
        VaForms.project_id,
        VaForms.site_id,
        VaSubmissions.va_submission_date,
        VaSubmissions.va_uniqueid_masked,
        VaSubmissions.va_sid,
    )


def _with_names(user, forms: list[dict], *, names: bool = True) -> list[dict]:
    """*forms* with ``deceased_name`` (``None`` unless the caller may see it:
    ``case_list_service.coding_names``), the page's names in one batch, and
    ``va_data_collector`` nulled outside the user's PII projects. *names* False
    skips the name lookup and adds no ``deceased_name``."""
    from app.services.case_list_service import coding_names

    pii = pii_scope(user)
    names_by_sid = coding_names(user, [f["va_sid"] for f in forms]) if names else None
    return [
        {
            **f,
            **({"deceased_name": names_by_sid.get(f["va_sid"])} if names else {}),
            # Staff identity: only where the user has a PII grant (ssg7.11).
            "va_data_collector": f["va_data_collector"] if pii.sees(f["project_id"]) else None,
        }
        for f in forms
    ]


def get_pick_available_forms(
    user, pick_form_ids: list[str], project_id: str | None = None,
    with_names: bool = True, place=(), sort=None,
) -> list[dict]:
    """Return submissions available for pick-mode coding, ordered for display.

    Unpaged: the web dashboard reads the whole list. *project_id* only narrows
    the pool the caller's own scope already allows. *with_names* False skips
    opening any deceased name (callers that never render one). See
    ``get_pick_available_page`` for the bounded form.
    """
    if not pick_form_ids:
        return []
    from app.utils import va_render_serialisedates
    forms = [
        va_render_serialisedates(row, ["va_submission_date"])
        for row in db.session.execute(
            _pick_available_stmt(user, pick_form_ids, project_id, place, sort)
        ).mappings().all()
    ]
    return _with_names(user, forms, names=with_names)


def count_pick_available(user, pick_form_ids: list[str], place=()) -> int:
    """Size of the pick list, counted in SQL: the same rows as
    ``get_pick_available_forms``, none of them materialized."""
    if not pick_form_ids:
        return 0
    stmt = _pick_available_stmt(user, pick_form_ids, None, place).order_by(None).subquery()
    return db.session.scalar(sa.select(sa.func.count()).select_from(stmt)) or 0


def get_pick_available_page(
    user,
    pick_form_ids: list[str],
    *,
    limit: int,
    offset: int,
    project_id: str | None = None,
    place=(),
    sort=None,
) -> tuple[list[dict], bool, int]:
    """One page of the pick list, whether more follow, and the list's total.

    Same rows and order as ``get_pick_available_forms``; ``limit + 1`` rows are
    fetched to answer ``has_more`` without a count. OFFSET is a position in a
    live pool: a case another coder takes between two pages shifts the later
    ones by one, so a client that must not skip refetches the first page.
    """
    if not pick_form_ids:
        return [], False, 0
    from app.utils import va_render_serialisedates
    stmt = _pick_available_stmt(user, pick_form_ids, project_id, place, sort)
    rows = db.session.execute(stmt.limit(limit + 1).offset(offset)).mappings().all()
    total = db.session.scalar(sa.select(sa.func.count()).select_from(stmt.order_by(None).subquery())) or 0
    return (
        _with_names(user, [va_render_serialisedates(row, ["va_submission_date"]) for row in rows[:limit]]),
        len(rows) > limit,
        total,
    )


def is_upstream_recode(va_sid: str) -> bool:
    """Check if this submission is a re-code due to accepted upstream data change.

    Returns True if the submission has a recent data_manager_accepted_upstream_odk_change
    audit action and no subsequent coding activity yet.
    """
    # Check for the DM accept action
    accept_action = db.session.scalar(
        sa.select(VaSubmissionsAuditlog.va_audit_id)
        .where(VaSubmissionsAuditlog.va_sid == va_sid)
        .where(VaSubmissionsAuditlog.va_audit_action == "data_manager_accepted_upstream_odk_change")
        .order_by(VaSubmissionsAuditlog.va_audit_createdat.desc())
        .limit(1)
    )
    return accept_action is not None
