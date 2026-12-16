"""Reviewer dashboard and queue reads, shared by the web page and /api/v1/reviewing."""

from __future__ import annotations

from datetime import UTC

import sqlalchemy as sa

from app import db
from app.models import (
    VaAllocation,
    VaAllocations,
    VaDeathRegister,
    VaFinalAssessments,
    VaForms,
    VaProjectMaster,
    VaProjectSites,
    VaResearchProjects,
    VaReviewerFinalAssessments,
    VaStatuses,
    VaSubmissions,
    VaSubmissionWorkflow,
)
from app.services import training_scope
from app.services.authz import Action, can, scope_filter
from app.services.duplicate_exclusion import not_confirmed_duplicate_condition
from app.services.odk_retirement_service import submission_is_in_odk
from app.services.queue_card_service import sort_order
from app.services.viewer_pii_service import pii_scope
from app.services.workflow.definition import (
    PENDING_STATES,
    WORKFLOW_REVIEWER_CODING_IN_PROGRESS,
    WORKFLOW_REVIEWER_ELIGIBLE,
    WORKFLOW_REVIEWER_FINALIZED,
)
from app.utils import va_local_date, va_render_serialisedates, va_user_timezone_name

#: Rows per page of the API lists: the default, and the server-side clamp.
DEFAULT_PAGE_SIZE = 50
MAX_PAGE_SIZE = 200


def _active_project_site():
    """Join condition: the form's project-site is active."""
    return sa.and_(
        VaProjectSites.project_id == VaForms.project_id,
        VaProjectSites.site_id == VaForms.site_id,
        VaProjectSites.project_site_status == VaStatuses.active,
    )


def count_in_scope(user, project_id: str | None = None, place=()) -> int:
    """Submissions the reviewer may see on the dashboard (any workflow state).

    The reviewing scope: the same predicate require(REVIEW) answers for one
    submission (form, pair and unit scope, the coding-scope rule on
    reviewer grants), so the list never offers what start refuses. It
    lists every workflow state (F19, unchanged). *place* only narrows it.
    """
    return db.session.scalar(_in_scope_count(user, project_id, place))


def count_pending_coding(user, project_id: str | None = None, place=()) -> int:
    """The ``count_in_scope`` cases still before the coder's final COD:
    workflow state in ``PENDING_STATES`` (waiting for coding -- screening,
    attachment sync, SmartVA, ready -- or being coded: in progress, Step 1
    saved). *place* only narrows it."""
    stmt = _in_scope_count(user, project_id, place).join(
        VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid
    ).where(VaSubmissionWorkflow.workflow_state.in_(PENDING_STATES))
    return db.session.scalar(stmt)


def _in_scope_count(user, project_id: str | None, place) -> sa.Select:
    """The ``count_in_scope`` statement, unexecuted."""
    review_scope = scope_filter(user, Action.REVIEW)
    stmt = (
        sa.select(sa.func.count())
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaProjectSites, _active_project_site())
        .where(
            sa.sql.and_(
                review_scope,
                VaSubmissions.va_narration_language.in_(user.vacode_language),
                not_confirmed_duplicate_condition(VaSubmissions.va_sid),
            )
        )
    )
    if project_id:
        stmt = stmt.where(VaForms.project_id == project_id)
    return stmt.where(*training_scope.conditions(VaForms.project_id), *place)


def get_project_options(user) -> list[dict[str, str]]:
    """Projects the reviewer's queue reaches, one row per project.

    Same scope as ``/stats`` and ``/available`` (``count_in_scope``), so the
    picker never offers a project whose count is always zero. Each form is
    tested with EXISTS, which stops at its first in-scope submission (index on
    va_form_id), so no DISTINCT runs over every in-scope submission.
    """
    review_scope = scope_filter(user, Action.REVIEW)
    has_work = sa.exists().where(
        VaSubmissions.va_form_id == VaForms.form_id,
        review_scope,
        VaSubmissions.va_narration_language.in_(user.vacode_language),
        not_confirmed_duplicate_condition(VaSubmissions.va_sid),
    )
    # Admin edits va_project_master; va_research_projects is a stale copy.
    project_name = sa.func.coalesce(
        VaProjectMaster.project_name, VaResearchProjects.project_name
    )
    rows = db.session.execute(
        sa.select(VaForms.project_id, project_name)
        .select_from(VaForms)
        .join(VaProjectSites, _active_project_site())
        .outerjoin(VaProjectMaster, VaProjectMaster.project_id == VaForms.project_id)
        .outerjoin(VaResearchProjects, VaResearchProjects.project_id == VaForms.project_id)
        .where(has_work, *training_scope.conditions(VaForms.project_id))
        .group_by(VaForms.project_id, project_name)
        .order_by(VaForms.project_id)
    ).all()
    return [
        {"project_id": project_id, "project_name": project_name or project_id}
        for project_id, project_name in rows
    ]


def count_completed(user, project_id: str | None = None, place=()) -> int:
    # "Completed" = this reviewer has submitted a final COD
    # (reviewer_finalized state). NQA and Social Autopsy are supporting
    # artifacts filled during the session — they are not terminal actions
    # and do not count as "completed". A confirmed duplicate is not counted,
    # as Reviewed by me (``list_history``) leaves it out.
    stmt = (
        sa.select(sa.func.count())
        .select_from(VaReviewerFinalAssessments)
        .where(
            VaReviewerFinalAssessments.va_rfinassess_by == user.user_id,
            VaReviewerFinalAssessments.va_rfinassess_status == VaStatuses.active,
            not_confirmed_duplicate_condition(VaReviewerFinalAssessments.va_sid),
        )
    )
    if project_id or place or training_scope.conditions(VaForms.project_id):
        stmt = (
            stmt.join(
                VaSubmissions,
                VaSubmissions.va_sid == VaReviewerFinalAssessments.va_sid,
            )
            .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
            .where(*training_scope.conditions(VaForms.project_id), *place)
        )
        if project_id:
            stmt = stmt.where(VaForms.project_id == project_id)
    return db.session.scalar(stmt)


def _redact_collector(user, rows: list[dict]) -> list[dict]:
    """Null ``va_data_collector`` (staff identity) on rows of projects where
    *user* has no PII grant (digitva-ssg7.11); the key stays for old clients."""
    pii = pii_scope(user)
    for row in rows:
        if not pii.sees(row["project_id"]):
            row["va_data_collector"] = None
    return rows


#: A case by its number; aliased so it never correlates with the register
#: subqueries of the list's filters (not_confirmed_duplicate_condition).
_case_death = sa.orm.aliased(VaDeathRegister, name="case_death")


def list_dashboard_forms(user) -> list[dict]:
    """Every in-scope submission with its review status, for the web dashboard."""
    tz_name = va_user_timezone_name(user)
    review_scope = scope_filter(user, Action.REVIEW)
    active_final = (
        sa.select(
            VaFinalAssessments.va_sid.label("va_sid"),
            sa.func.max(VaFinalAssessments.va_finassess_createdat).label(
                "va_coded_at"
            ),
        )
        .where(VaFinalAssessments.va_finassess_status == VaStatuses.active)
        .group_by(VaFinalAssessments.va_sid)
        .subquery()
    )
    va_forms_raw = (
        db.session.execute(
            sa.select(
                va_local_date(VaSubmissions.va_submission_date, tz_name).label(
                    "va_submission_date"
                ),
                VaForms.project_id.label("project_id"),
                VaForms.site_id.label("site_id"),
                VaSubmissions.va_form_id,
                VaSubmissions.va_sid,
                VaSubmissions.va_uniqueid_masked,
                # The case number (docs/policy/case-numbers.md, case_number.js).
                VaSubmissions.case_number,
                VaSubmissions.interview_seq,
                _case_death.phone_alias,
                VaSubmissions.va_data_collector,
                VaSubmissions.va_narration_language,
                VaSubmissions.va_deceased_age,
                VaSubmissions.va_deceased_gender,
                va_local_date(active_final.c.va_coded_at, tz_name).label("va_coded_at"),
                # Workflow state is the canonical source for review status.
                # reviewer_finalized  → terminal, final COD submitted
                # reviewer_coding_in_progress → session active
                # anything else       → not yet started
                sa.case(
                    (
                        VaSubmissionWorkflow.workflow_state
                        == "reviewer_finalized",
                        sa.literal("Reviewed"),
                    ),
                    (
                        VaSubmissionWorkflow.workflow_state
                        == "reviewer_coding_in_progress",
                        sa.literal("In Progress"),
                    ),
                    else_=sa.literal("Not Reviewed"),
                ).label("va_review_status"),
                va_local_date(
                    VaReviewerFinalAssessments.va_rfinassess_createdat, tz_name
                ).label("va_reviewed_at"),
            )
            .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
            .join(VaProjectSites, _active_project_site())
            # unique_id is unique, so rows do not multiply.
            .outerjoin(_case_death, _case_death.unique_id == VaSubmissions.case_number)
            .outerjoin(
                active_final,
                active_final.c.va_sid == VaSubmissions.va_sid,
            )
            .outerjoin(
                VaSubmissionWorkflow,
                VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid,
            )
            .outerjoin(
                VaReviewerFinalAssessments,
                sa.and_(
                    VaReviewerFinalAssessments.va_sid == VaSubmissions.va_sid,
                    VaReviewerFinalAssessments.va_rfinassess_status
                    == VaStatuses.active,
                ),
            )
            .where(
                sa.sql.and_(
                    review_scope,
                    VaSubmissions.va_narration_language.in_(user.vacode_language),
                    not_confirmed_duplicate_condition(VaSubmissions.va_sid),
                    # A retired submission is not offered for review, but a
                    # review already done or still in session stays visible
                    # (docs/policy/odk-retired-submissions.md). That carve-out
                    # is for retirement only: a confirmed duplicate leaves the
                    # list in every state, finished reviews included.
                    sa.or_(
                        submission_is_in_odk(),
                        VaSubmissionWorkflow.workflow_state.in_(
                            (
                                WORKFLOW_REVIEWER_CODING_IN_PROGRESS,
                                WORKFLOW_REVIEWER_FINALIZED,
                            )
                        ),
                    ),
                )
            )
        )
        .mappings()
        .all()
    )
    va_date_fields = ["va_submission_date", "va_coded_at", "va_reviewed_at"]
    return _redact_collector(
        user, [va_render_serialisedates(row, va_date_fields) for row in va_forms_raw]
    )


def get_scoped_allocation(user) -> str | None:
    """The va_sid of the reviewer's active reviewing allocation, or None.

    An allocation grants nothing once the submission leaves review scope.
    """
    va_has_allocation = db.session.scalar(
        sa.select(VaAllocations.va_sid).where(
            (VaAllocations.va_allocated_to == user.user_id)
            & (VaAllocations.va_allocation_for == VaAllocation.reviewing)
            & (VaAllocations.va_allocation_status == VaStatuses.active)
            & VaAllocations.va_allocation_training.is_(training_scope.on_training_side())
        )
    )
    if va_has_allocation and not can(user, Action.REVIEW, va_has_allocation).allowed:
        return None
    return va_has_allocation


def _available_where(user, project_id: str | None, place=()) -> list:
    """What ``start_reviewer_coding`` accepts, as conditions.

    REVIEW scope, ``reviewer_eligible``, narration language in the reviewer's
    profile, in ODK (not retired), not a confirmed duplicate, no active
    reviewer final yet, and an active project-site (the join the callers add).
    An allocation the reviewer already holds does not narrow it: the held case
    is in session, not eligible, and the client reads ``allocation`` from stats.
    *place* (conditions on ``VaForms`` / ``VaSubmissions``) only narrows it.
    """
    conditions = [
        scope_filter(user, Action.REVIEW),
        VaSubmissionWorkflow.workflow_state == WORKFLOW_REVIEWER_ELIGIBLE,
        VaSubmissions.va_narration_language.in_(user.vacode_language),
        submission_is_in_odk(),
        not_confirmed_duplicate_condition(VaSubmissions.va_sid),
        ~sa.exists().where(
            VaReviewerFinalAssessments.va_sid == VaSubmissions.va_sid,
            VaReviewerFinalAssessments.va_rfinassess_status == VaStatuses.active,
        ),
    ]
    if project_id:
        conditions.append(VaForms.project_id == project_id)
    conditions += training_scope.conditions(VaForms.project_id)
    conditions += place
    return conditions


def count_available(user, project_id: str | None = None, place=()) -> int:
    return db.session.scalar(
        sa.select(sa.func.count())
        .select_from(VaSubmissions)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaProjectSites, _active_project_site())
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .where(*_available_where(user, project_id, place))
    )


def list_available(
    user, *, limit: int, offset: int, project_id: str | None = None, place=(), sort=None,
) -> tuple[list[dict], bool]:
    """One page of the cases the reviewer may start, and whether more follow.

    Fetches ``limit + 1`` rows to answer ``has_more`` without a count. Order is
    project, site, submission date, masked id, then ``va_sid`` so paging is
    stable; *sort* (a ``queue_card_service.QUEUE_SORTS`` key) replaces it.
    *place* is any narrowing conditions (``count_available`` takes the same).
    """
    tz_name = va_user_timezone_name(user)
    order = (
        sort_order(sort, interviewed=VaSubmissions.va_submission_date,
                   age=VaSubmissions.va_deceased_age_normalized_days, sid=VaSubmissions.va_sid)
        if sort
        else [
            VaForms.project_id,
            VaForms.site_id,
            VaSubmissions.va_submission_date,
            VaSubmissions.va_uniqueid_masked,
            VaSubmissions.va_sid,
        ]
    )
    rows = (
        db.session.execute(
            sa.select(
                VaSubmissions.va_sid,
                VaSubmissions.va_uniqueid_masked,
                VaSubmissions.va_form_id,
                VaForms.project_id,
                VaForms.site_id,
                va_local_date(VaSubmissions.va_submission_date, tz_name).label(
                    "va_submission_date"
                ),
                VaSubmissions.va_data_collector,
                VaSubmissions.va_deceased_age,
                VaSubmissions.va_deceased_gender,
                VaSubmissions.va_narration_language,
            )
            .select_from(VaSubmissions)
            .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
            .join(VaProjectSites, _active_project_site())
            .join(
                VaSubmissionWorkflow,
                VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid,
            )
            .where(*_available_where(user, project_id, place))
            .order_by(*order)
            .limit(limit + 1)
            .offset(offset)
        )
        .mappings()
        .all()
    )
    return (
        _redact_collector(
            user, [va_render_serialisedates(row, ["va_submission_date"]) for row in rows[:limit]]
        ),
        len(rows) > limit,
    )


def _history_stmt(user, project_id: str | None, place) -> sa.Select:
    """``list_history``'s rows, unordered and unbounded (``count_history`` counts it)."""
    tz_name = va_user_timezone_name(user)
    stmt = (
        sa.select(
            VaSubmissions.va_sid,
            VaSubmissions.va_uniqueid_masked,
            VaSubmissions.va_form_id,
            VaForms.project_id,
            VaForms.site_id,
            va_local_date(VaSubmissions.va_submission_date, tz_name).label("va_submission_date"),
            VaSubmissions.va_data_collector,
            VaSubmissions.va_deceased_age,
            VaSubmissions.va_deceased_gender,
            VaSubmissions.va_narration_language,
            VaReviewerFinalAssessments.va_rfinassess_createdat.label("va_reviewed_at"),
        )
        .select_from(VaReviewerFinalAssessments)
        .join(VaSubmissions, VaSubmissions.va_sid == VaReviewerFinalAssessments.va_sid)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .where(
            VaReviewerFinalAssessments.va_rfinassess_by == user.user_id,
            VaReviewerFinalAssessments.va_rfinassess_status == VaStatuses.active,
            scope_filter(user, Action.VIEW),
            not_confirmed_duplicate_condition(VaSubmissions.va_sid),
        )
    )
    if project_id:
        stmt = stmt.where(VaForms.project_id == project_id)
    return stmt.where(*training_scope.conditions(VaForms.project_id), *place)


def count_history(user, project_id: str | None = None, place=()) -> int:
    """Size of ``list_history`` with the same narrowing."""
    stmt = _history_stmt(user, project_id, place).subquery()
    return db.session.scalar(sa.select(sa.func.count()).select_from(stmt))


def list_history(
    user, *, limit: int, offset: int, project_id: str | None = None, place=(), sort=None,
) -> tuple[list[dict], bool]:
    """One page of the reviewer's own active final CODs, newest first.

    Only submissions the reviewer may still VIEW (what the history's view link
    opens): authoring a final grants nothing once the case is rerouted out of
    the reviewer's unit; a confirmed duplicate is left out, as on Available.
    ``va_reviewed_at`` is the final's UTC timestamp, ISO with ``+00:00``.
    *place* (conditions on ``VaForms`` / ``VaSubmissions``) only narrows it;
    *sort* (a ``queue_card_service.QUEUE_SORTS`` key) replaces the order.
    """
    order = (
        [*sort_order(sort, interviewed=VaSubmissions.va_submission_date,
                     age=VaSubmissions.va_deceased_age_normalized_days, sid=VaSubmissions.va_sid),
         VaReviewerFinalAssessments.va_rfinassess_id.desc()]
        if sort
        else [
            VaReviewerFinalAssessments.va_rfinassess_createdat.desc(),
            VaReviewerFinalAssessments.va_rfinassess_id.desc(),
        ]
    )
    stmt = _history_stmt(user, project_id, place).order_by(*order).limit(limit + 1).offset(offset)
    rows = db.session.execute(stmt).mappings().all()
    history = []
    for row in rows[:limit]:
        item = va_render_serialisedates(row, ["va_submission_date"])
        # The column is naive and written as UTC (the model default); say so.
        item["va_reviewed_at"] = (
            row["va_reviewed_at"].replace(tzinfo=UTC).isoformat()
        )
        history.append(item)
    return _redact_collector(user, history), len(rows) > limit
