"""Coder dashboard queries backed by canonical workflow state."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime, timezone
import hashlib

import sqlalchemy as sa
from flask import current_app

from app import cache, db
from app.models import (
    VaAllocation,
    VaAllocations,
    VaCoderReview,
    VaFinalAssessments,
    VaForms,
    VaProjectMaster,
    VaResearchProjects,
    VaStatuses,
    VaSubmissionWorkflow,
    VaSubmissions,
)
from app.services import dm_dashboard_cache, training_scope
from app.services.demo_project_service import get_coder_demo_project_form_ids
from app.services.duplicate_exclusion import not_confirmed_duplicate_condition
from app.services.odk_retirement_service import submission_is_in_odk
from app.services.queue_card_service import NO_FILTERS, QueueFilters, coded_state_condition, sort_order
from app.services.workflow.definition import (
    WORKFLOW_CODER_FINALIZED,
    WORKFLOW_FINALIZED_UPSTREAM_CHANGED,
    WORKFLOW_NOT_CODEABLE_BY_CODER,
)
from app.utils import va_local_date, va_render_serialisedates, va_user_timezone_name


CODER_DASHBOARD_CACHE_TTL = 300
CODER_DASHBOARD_CACHE_PREFIX = "coder_dashboard:"


def _normalize_form_ids(form_ids: Sequence[str]) -> tuple[str, ...]:
    return tuple(sorted({str(form_id) for form_id in form_ids if str(form_id).strip()}))


def _exclude_demo_form_ids(form_ids: Sequence[str]) -> tuple[str, ...]:
    normalized_form_ids = _normalize_form_ids(form_ids)
    if not normalized_form_ids:
        return ()
    demo_form_ids = get_coder_demo_project_form_ids(only_active=True)
    return tuple(form_id for form_id in normalized_form_ids if form_id not in demo_form_ids)


def _dashboard_scope_hash(form_ids: Sequence[str]) -> str:
    normalized_form_ids = _normalize_form_ids(form_ids)
    digest = hashlib.sha1(
        "\x1f".join(normalized_form_ids).encode("utf-8")
    ).hexdigest()
    return digest


def _dashboard_cache_key(user_id, suffix: str, form_ids: Sequence[str]) -> str:
    return (
        f"{CODER_DASHBOARD_CACHE_PREFIX}{user_id}:{dm_dashboard_cache.generation()}:{suffix}:"
        f"{_dashboard_scope_hash(form_ids)}"
    )


def _cached_dashboard_value(user_id, suffix: str, form_ids: Sequence[str], compute_fn):
    cache_key = _dashboard_cache_key(user_id, suffix, form_ids)
    try:
        cached_value = cache.get(cache_key)
    except Exception:
        cached_value = None
    if cached_value is not None and not isinstance(cached_value, BaseException):
        return cached_value

    value = compute_fn()
    try:
        cache.set(cache_key, value, timeout=CODER_DASHBOARD_CACHE_TTL)
    except Exception:
        pass
    return value


def _cached_dashboard_project_value(user_id, suffix: str, project_id: str | None, compute_fn):
    scope = training_scope.current() or ""
    cache_key = (
        f"{CODER_DASHBOARD_CACHE_PREFIX}{user_id}:{dm_dashboard_cache.generation()}"
        f":{suffix}:{project_id or 'ALL'}:{scope}"
    )
    try:
        cached_value = cache.get(cache_key)
    except Exception:
        cached_value = None
    if cached_value is not None and not isinstance(cached_value, BaseException):
        return cached_value

    value = compute_fn()
    try:
        cache.set(cache_key, value, timeout=CODER_DASHBOARD_CACHE_TTL)
    except Exception:
        pass
    return value


def bust_coder_dashboard_cache(user_id) -> int:
    """Delete cached coder dashboard stats/history entries for one user."""
    key_prefix = CODER_DASHBOARD_CACHE_PREFIX
    deleted = 0
    try:
        redis_client = cache.cache._write_client  # type: ignore[attr-defined]
        # The leading wildcard would reach another deployment's keys on a
        # shared Redis, so the public demo's own cache prefix replaces it.
        lead = current_app.config["CACHE_KEY_PREFIX"] if current_app.config.get("PUBLIC_DEMO_ENABLED") else "*"
        keys = redis_client.keys(f"{lead}{key_prefix}{user_id}:*")
        if keys:
            deleted = redis_client.delete(*keys)
    except Exception:
        return 0
    return deleted


def get_coder_output_summary(user_id, project_id: str | None = None, place=()) -> dict[str, int]:
    """Return cached authored-output KPIs, excluding demo-training projects.

    A confirmed duplicate counts in neither, as it is not in the history the
    counts describe (``_history_selects``). *place* (conditions on
    ``VaForms`` / ``VaSubmissions``) narrows both counts; a place-narrowed
    answer is computed fresh, never cached.
    """

    def compute():
        final_filters = [
            VaFinalAssessments.va_finassess_by == user_id,
            VaFinalAssessments.va_finassess_status == VaStatuses.active,
            sa.or_(
                VaProjectMaster.project_id.is_(None),
                VaProjectMaster.demo_training_enabled.is_(False),
            ),
        ]
        review_filters = [
            VaCoderReview.va_creview_by == user_id,
            VaCoderReview.va_creview_status == VaStatuses.active,
            sa.or_(
                VaProjectMaster.project_id.is_(None),
                VaProjectMaster.demo_training_enabled.is_(False),
            ),
        ]
        if project_id:
            final_filters.append(VaForms.project_id == project_id)
            review_filters.append(VaForms.project_id == project_id)
        elif training_scope.current() != training_scope.ONLY and current_app.config.get("DIGITVA_TRAINING_PROJECT_ID"):
            # Practice coding in the Training & demo project is not output
            # (docs/policy/training-demo-project.md); asking for that project
            # by id still counts it.
            training_project = current_app.config["DIGITVA_TRAINING_PROJECT_ID"]
            final_filters.append(VaForms.project_id != training_project)
            review_filters.append(VaForms.project_id != training_project)
        # The request's training scope also decides an explicit project_id.
        final_filters += training_scope.conditions(VaForms.project_id)
        review_filters += training_scope.conditions(VaForms.project_id)
        final_filters += [*place, not_confirmed_duplicate_condition(VaSubmissions.va_sid)]
        review_filters += [*place, not_confirmed_duplicate_condition(VaSubmissions.va_sid)]

        completed = db.session.scalar(
            sa.select(sa.func.count(sa.distinct(VaFinalAssessments.va_sid)))
            .select_from(VaFinalAssessments)
            .join(VaSubmissions, VaSubmissions.va_sid == VaFinalAssessments.va_sid)
            .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
            .outerjoin(VaProjectMaster, VaProjectMaster.project_id == VaForms.project_id)
            .where(
                *final_filters,
            )
        ) or 0

        not_codeable = db.session.scalar(
            sa.select(sa.func.count(sa.distinct(VaCoderReview.va_sid)))
            .select_from(VaCoderReview)
            .join(VaSubmissions, VaSubmissions.va_sid == VaCoderReview.va_sid)
            .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
            .outerjoin(VaProjectMaster, VaProjectMaster.project_id == VaForms.project_id)
            .where(
                *review_filters,
            )
        ) or 0

        return {
            "completed": completed,
            "not_codeable": not_codeable,
        }

    if place:
        return compute()
    return _cached_dashboard_project_value(
        user_id,
        "output_summary",
        project_id,
        compute,
    )


def get_coder_completed_count(user_id, accessible_form_ids: Sequence[str]) -> int:
    """Return authored final-coding count for non-demo projects."""
    return get_coder_output_summary(user_id)["completed"]


def get_coder_not_codeable_count(user_id, accessible_form_ids: Sequence[str]) -> int:
    """Return authored not-codeable count for non-demo projects."""
    return get_coder_output_summary(user_id)["not_codeable"]


def _history_selects(user, scoped_form_ids, project_id: str | None = None, place=()):
    """The two history queries (coder finals, coder reviews), one row shape.

    Only submissions *user* may still VIEW (what the history's view link
    opens): authoring an outcome grants nothing once the case is rerouted
    out of the user's unit, even on a form they still hold. A confirmed
    duplicate (and a withdrawn or held case) leaves the history, as it
    leaves the pick list (owner 2026-11-27). *project_id* and *place*
    (conditions on ``VaForms`` / ``VaSubmissions``) only narrow what that
    scope already allows.
    """
    from app.services.authz import Action, scope_filter

    user_id = user.user_id
    tz_name = va_user_timezone_name(user)
    view_scope = scope_filter(user, Action.VIEW)
    final_sel = (
        sa.select(
            VaForms.project_id.label("project_id"),
            VaForms.site_id.label("site_id"),
            va_local_date(VaSubmissions.va_submission_date, tz_name).label("va_submission_date"),
            VaSubmissions.va_form_id,
            VaSubmissions.va_sid,
            VaSubmissions.va_uniqueid_masked,
            VaSubmissions.va_deceased_age,
            VaSubmissions.va_deceased_gender,
            VaSubmissions.va_narration_language,
            VaFinalAssessments.va_finassess_createdat.label("va_coding_date"),
            sa.literal("VA Coding Completed").label("va_code_status"),
            VaFinalAssessments.is_tester,
        )
        .select_from(VaFinalAssessments)
        .join(VaSubmissions, VaSubmissions.va_sid == VaFinalAssessments.va_sid)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .where(
            VaFinalAssessments.va_finassess_by == user_id,
            # A tester's own test codings are stored deactive; they stay
            # in their history, labelled, never in the KPIs (digitva-ggc3).
            sa.or_(
                VaFinalAssessments.va_finassess_status == VaStatuses.active,
                VaFinalAssessments.is_tester.is_(True),
            ),
            VaSubmissions.va_form_id.in_(scoped_form_ids),
            view_scope,
            not_confirmed_duplicate_condition(VaSubmissions.va_sid),
        )
    )
    review_sel = (
        sa.select(
            VaForms.project_id.label("project_id"),
            VaForms.site_id.label("site_id"),
            va_local_date(VaSubmissions.va_submission_date, tz_name).label("va_submission_date"),
            VaSubmissions.va_form_id,
            VaSubmissions.va_sid,
            VaSubmissions.va_uniqueid_masked,
            VaSubmissions.va_deceased_age,
            VaSubmissions.va_deceased_gender,
            VaSubmissions.va_narration_language,
            VaCoderReview.va_creview_createdat.label("va_coding_date"),
            sa.literal("Not Codeable").label("va_code_status"),
            VaCoderReview.is_tester,
        )
        .select_from(VaCoderReview)
        .join(VaSubmissions, VaSubmissions.va_sid == VaCoderReview.va_sid)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .where(
            VaCoderReview.va_creview_by == user_id,
            sa.or_(
                VaCoderReview.va_creview_status == VaStatuses.active,
                VaCoderReview.is_tester.is_(True),
            ),
            VaSubmissions.va_form_id.in_(scoped_form_ids),
            view_scope,
            not_confirmed_duplicate_condition(VaSubmissions.va_sid),
        )
    )
    if project_id:
        final_sel = final_sel.where(VaForms.project_id == project_id)
        review_sel = review_sel.where(VaForms.project_id == project_id)
    final_sel = final_sel.where(*training_scope.conditions(VaForms.project_id), *place)
    review_sel = review_sel.where(*training_scope.conditions(VaForms.project_id), *place)
    return final_sel, review_sel


def _history_row(row) -> dict:
    serialized = va_render_serialisedates(dict(row), ["va_submission_date"])
    coding_date = serialized.get("va_coding_date")
    serialized["va_coding_date"] = coding_date.isoformat() if coding_date else ""
    return serialized


def get_coder_completed_history(user, accessible_form_ids: Sequence[str]) -> list[dict]:
    """Return cached coder history rows for non-demo authored outputs.

    The whole list, for the web dashboard; ``get_coder_history_page`` is the
    bounded form.
    """
    user_id = user.user_id
    scoped_form_ids = _exclude_demo_form_ids(accessible_form_ids)
    if not scoped_form_ids:
        return []

    def compute():
        final_sel, review_sel = _history_selects(user, scoped_form_ids)
        final_rows = db.session.execute(final_sel).mappings().all()
        review_rows = db.session.execute(review_sel).mappings().all()
        rows = [_history_row(row) for row in [*final_rows, *review_rows]]
        rows.sort(
            key=lambda row: (
                row.get("va_coding_date") or "",
                row.get("va_submission_date") or "",
            ),
            reverse=True,
        )
        return rows

    # ponytail: keyed on the form set, not the unit scope, so a reroute or a
    # narrowed unit grant shows here for up to CODER_DASHBOARD_CACHE_TTL;
    # add the grants digest to the key if that window matters.
    return _cached_dashboard_value(
        user_id,
        f"history:{va_user_timezone_name(user)}",
        scoped_form_ids,
        compute,
    )


def _demo_history_stmt(user_id, project_id: str | None = None, tz_name: str = "Asia/Kolkata", place=()):
    """Unexpired demo finals of *user_id*; see ``get_coder_demo_history``."""
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    stmt = (
        sa.select(
            VaForms.project_id.label("project_id"),
            VaForms.site_id.label("site_id"),
            va_local_date(VaSubmissions.va_submission_date, tz_name).label("va_submission_date"),
            VaSubmissions.va_form_id,
            VaSubmissions.va_sid,
            VaSubmissions.va_uniqueid_masked,
            VaSubmissions.va_deceased_age,
            VaSubmissions.va_deceased_gender,
            VaSubmissions.va_narration_language,
            VaFinalAssessments.va_finassess_createdat.label("va_coding_date"),
            VaFinalAssessments.demo_expires_at,
        )
        .select_from(VaFinalAssessments)
        .join(VaSubmissions, VaSubmissions.va_sid == VaFinalAssessments.va_sid)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaProjectMaster, VaProjectMaster.project_id == VaForms.project_id)
        .where(
            VaFinalAssessments.va_finassess_by == user_id,
            VaFinalAssessments.va_finassess_status == VaStatuses.active,
            VaFinalAssessments.demo_expires_at > now,
            VaProjectMaster.demo_training_enabled.is_(True),
            not_confirmed_duplicate_condition(VaSubmissions.va_sid),
            *training_scope.conditions(VaForms.project_id),
            *place,
        )
    )
    if project_id:
        stmt = stmt.where(VaForms.project_id == project_id)
    return stmt


def _demo_history_row(row) -> dict:
    item = va_render_serialisedates(dict(row), ["va_submission_date"])
    item["va_coding_date"] = row["va_coding_date"].isoformat()
    # Stored as naive UTC; the Z lets the browser show local time.
    item["demo_expires_at"] = row["demo_expires_at"].isoformat() + "Z"
    item["va_code_status"] = "VA Coding Completed"
    item["is_demo"] = True
    return item


def get_coder_history_page(
    user,
    accessible_form_ids: Sequence[str],
    *,
    limit: int,
    offset: int,
    project_id: str | None = None,
    place=(),
    filters: QueueFilters = NO_FILTERS,
) -> tuple[list[dict], bool, int]:
    """One page of the coder's history, whether more follow, and the total.

    The list ``GET /coding/history`` serves whole: demo rows first, then the
    authored outputs newest first. Ordered by coding date, submission date,
    status (completed before not-codeable), ``va_sid`` and the row id, so a
    page boundary never falls between ties. Bounds go into SQL, a constant
    number of queries whatever the history's size; the cached full list is not
    read. ``recodeable`` is set on each row. ``limit + 1`` rows answer
    ``has_more``; the total is two counts. *place* narrows both parts (see
    ``_history_selects``).

    *filters* (``queue_card_service.QueueFilters``) narrow both parts too; a
    ``sort`` orders each part by itself (demo rows stay first). ``state`` is
    the card's pill: ``not_codeable`` the coder's Not Codeable rows,
    ``coded`` / ``recoded`` their finals by ``recoded_condition`` (the coder's
    own finals, as ``add_card_keys`` with ``coder_id``). ``recodeable`` keeps
    only the rows ``recodeable_sids_select`` offers (the coder's own finals and
    Not Codeable reviews; no demo rows).
    """
    user_id = user.user_id
    narrow = [*place, *filters.conditions]
    states = filters.states
    want_finals = not states or bool(states & {"coded", "recoded"})
    want_reviews = not states or "not_codeable" in states
    final_condition = coded_state_condition(states, user_id)
    final_extra = [final_condition] if final_condition is not None else []
    review_extra = []
    if filters.recodeable:
        # Same rule as the row flag and the Recode button; demo rows never match.
        recodeable_sids = VaSubmissions.va_sid.in_(
            recodeable_sids_select(user, accessible_form_ids).correlate(None)
        )
        final_extra.append(recodeable_sids)
        review_extra.append(recodeable_sids)

    demo_stmt = _demo_history_stmt(user_id, project_id, va_user_timezone_name(user), [*narrow, *final_extra])
    if not want_finals or filters.recodeable:
        demo_stmt = demo_stmt.where(sa.false())
    demo_total = db.session.scalar(
        sa.select(sa.func.count()).select_from(demo_stmt.order_by(None).subquery())
    )
    demo_order = (
        [*sort_order(filters.sort, interviewed=VaSubmissions.va_submission_date,
                     age=VaSubmissions.va_deceased_age_normalized_days, sid=VaSubmissions.va_sid),
         VaFinalAssessments.va_finassess_id.desc()]
        if filters.sort
        else [VaFinalAssessments.va_finassess_createdat.desc(), VaFinalAssessments.va_finassess_id.desc()]
    )
    demo_rows = db.session.execute(
        demo_stmt.order_by(*demo_order).limit(limit + 1).offset(offset)
    ).mappings().all()
    rows = [_demo_history_row(row) for row in demo_rows]
    for row in rows:
        row["recodeable"] = False

    real_rows: list[dict] = []
    real_total = 0
    need = limit + 1 - len(rows)
    scoped_form_ids = _exclude_demo_form_ids(accessible_form_ids)
    if scoped_form_ids and (want_finals or want_reviews):
        final_sel, review_sel = _history_selects(user, scoped_form_ids, project_id, narrow)
        # The sort's own columns ride along and are stripped, as ``row_id``.
        extra = (
            VaSubmissions.va_submission_date.label("_interviewed_at"),
            VaSubmissions.va_deceased_age_normalized_days.label("_age_days"),
        )
        parts = []
        if want_finals:
            parts.append(final_sel.where(*final_extra).add_columns(
                VaFinalAssessments.va_finassess_id.label("row_id"), *extra))
        if want_reviews:
            parts.append(review_sel.where(*review_extra).add_columns(
                VaCoderReview.va_creview_id.label("row_id"), *extra))
        union = (sa.union_all(*parts) if len(parts) > 1 else parts[0]).subquery()
        real_total = db.session.scalar(sa.select(sa.func.count()).select_from(union))
        if filters.sort:
            order = [*sort_order(filters.sort, interviewed=union.c._interviewed_at, age=union.c._age_days,
                                 sid=union.c.va_sid), union.c.va_code_status.desc(), union.c.row_id.desc()]
        else:
            order = [
                union.c.va_coding_date.desc(),
                union.c.va_submission_date.desc().nulls_last(),
                union.c.va_code_status.desc(),
                union.c.va_sid.desc(),
                union.c.row_id.desc(),
            ]
        page = db.session.execute(
            sa.select(union).order_by(*order).limit(need).offset(max(0, offset - demo_total))
        ).mappings().all() if need > 0 else []
        hidden = {"row_id", "_interviewed_at", "_age_days"}
        for row in page:
            item = _history_row({k: v for k, v in row.items() if k not in hidden})
            real_rows.append(item)
        recodeable = set(
            get_coder_recodeable_sids(
                user,
                accessible_form_ids,
                sids=[item["va_sid"] for item in real_rows[:limit]],
            )
        )
        for item in real_rows:
            item["recodeable"] = item["va_sid"] in recodeable
        set_recode_until(real_rows, user.user_id)
        set_needs_recode(real_rows)
    for row in rows:
        row["recode_until"] = None
        row["needs_recode"] = False
    rows.extend(real_rows)
    return rows[:limit], len(rows) > limit, demo_total + real_total


_RECODE_UNTIL_STATUSES = ("VA Coding Completed", "Not Codeable")


def set_recode_until(rows: list[dict], user_id) -> None:
    """Set ``recode_until`` on *user_id*'s history rows: when their recode window ends.

    The user's first final or review of the case in the current coding round
    (``first_coding_times``) plus
    its project's ``recode_window_minutes``, as tz-aware UTC ISO, so a recode
    never moves it; on final and Not Codeable rows (both recodeable,
    digitva-p0qar), None on tester rows. Set whether or not the row is still ``recodeable`` so a client can
    say the window has closed. One query for the rows' projects and one for
    the window starts; done outside the cached history so a changed window
    shows at once.
    """
    from app.services.recode_window import first_coding_times, recode_windows_by_project

    windows = recode_windows_by_project(row["project_id"] for row in rows)
    starts = first_coding_times(
        (row["va_sid"], user_id)
        for row in rows
        if not row.get("is_tester") and row.get("va_code_status") in _RECODE_UNTIL_STATUSES
    )
    for row in rows:
        row["recode_until"] = None
        window = windows.get(row["project_id"])
        if (
            window is None
            or row.get("is_tester")
            or row.get("va_code_status") not in _RECODE_UNTIL_STATUSES
            or not row.get("va_coding_date")
        ):
            continue
        coded_at = starts.get((row["va_sid"], user_id)) or datetime.fromisoformat(
            row["va_coding_date"]
        )
        if coded_at.tzinfo is None:
            # Stored as naive UTC.
            coded_at = coded_at.replace(tzinfo=timezone.utc)
        row["recode_until"] = (coded_at + window).isoformat()


def set_needs_recode(rows: list[dict]) -> None:
    """Set ``needs_recode`` on history rows: the case's ODK data changed after coding.

    True while the submission is ``finalized_upstream_changed``: the coding was
    made on answers that are no longer current, so the case must be coded
    again with the new data (a phone that holds no coding for it learns it
    here). One query for the rows' sids; additive, old clients ignore it.
    """
    sids = {row["va_sid"] for row in rows}
    changed = set(
        db.session.scalars(
            sa.select(VaSubmissionWorkflow.va_sid).where(
                VaSubmissionWorkflow.va_sid.in_(sids),
                VaSubmissionWorkflow.workflow_state == WORKFLOW_FINALIZED_UPSTREAM_CHANGED,
            )
        )
    ) if sids else set()
    for row in rows:
        row["needs_recode"] = row["va_sid"] in changed


def get_coder_demo_history(user_id, tz_name: str = "Asia/Kolkata") -> list[dict]:
    """Return the coder's demo final codes that have not expired yet.

    Demo work is kept out of the cached history and KPIs, but a trainee
    should still find what they just saved. Rows are read uncached so each
    disappears when its retention ends, matching the cleanup task's naive
    UTC comparison. Demo projects need no grant, so rows are scoped by
    author, not form access. Not-codeable reviews carry no demo expiry and
    are left out.
    """
    rows = db.session.execute(
        _demo_history_stmt(user_id, tz_name=tz_name).order_by(
            VaFinalAssessments.va_finassess_createdat.desc()
        )
    ).mappings().all()
    return [_demo_history_row(row) for row in rows]


def recodeable_sids_select(user, accessible_form_ids: Sequence[str]):
    """The SELECT of ``va_sid`` that *user* may recode right now.

    The one rule behind a row's ``recodeable`` flag, the Recode button and the
    history's "Recodeable only" filter: the user's own final COD of a
    coder-finalized case, or their own Not Codeable of a case still in
    ``not_codeable_by_coder``, inside the project's recode window (``get_coder_recodeable_sids`` and
    ``get_coder_history_page`` both build on it), so they cannot disagree.
    """
    from app.services.authz import Action, scope_filter

    user_id = user.user_id

    from app.services.recode_window import first_coding_at_expr, recode_window_interval

    # Each submission's own project window; the outer query joins the project.
    window_open = (
        first_coding_at_expr(VaSubmissions.va_sid, user_id) + recode_window_interval()
        > sa.func.now()
    )
    stmt = (
        sa.select(VaSubmissions.va_sid)
        .select_from(VaSubmissions)
        .join(VaSubmissionWorkflow, VaSubmissionWorkflow.va_sid == VaSubmissions.va_sid)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .join(VaProjectMaster, VaProjectMaster.project_id == VaForms.project_id)
        .outerjoin(
            VaFinalAssessments,
            sa.and_(
                VaFinalAssessments.va_sid == VaSubmissions.va_sid,
                VaFinalAssessments.va_finassess_status == VaStatuses.active,
                VaFinalAssessments.va_finassess_by == user_id,
            ),
        )
        .outerjoin(
            VaCoderReview,
            sa.and_(
                VaCoderReview.va_sid == VaSubmissions.va_sid,
                VaCoderReview.va_creview_status == VaStatuses.active,
                VaCoderReview.va_creview_by == user_id,
            ),
        )
        .where(
            VaSubmissions.va_form_id.in_(accessible_form_ids),
            scope_filter(user, Action.RECODE),
            # A recode creates a new allocation, so a retired submission is not
            # offered. See docs/policy/odk-retired-submissions.md.
            submission_is_in_odk(),
            not_confirmed_duplicate_condition(VaSubmissions.va_sid),
            sa.or_(
                sa.and_(
                    VaSubmissionWorkflow.workflow_state == WORKFLOW_CODER_FINALIZED,
                    VaFinalAssessments.va_finassess_id.is_not(None),
                    VaCoderReview.va_creview_id.is_(None),
                ),
                # The coder's own Not Codeable is recodeable too (digitva-p0qar).
                sa.and_(
                    VaSubmissionWorkflow.workflow_state == WORKFLOW_NOT_CODEABLE_BY_CODER,
                    VaCoderReview.va_creview_id.is_not(None),
                    VaCoderReview.is_tester.is_(False),
                ),
            ),
            window_open,
        )
    )
    return stmt


def get_coder_recodeable_sids(
    user, accessible_form_ids: Sequence[str], sids: Sequence[str] | None = None
) -> list[str]:
    """Return recently finalized SIDs that are eligible for recode.

    The same rule ``recode_limit_error`` applies when the recode starts
    (digitva-h67s), in SQL so the list stays one query: the user's own
    active final, inside the project's recode window
    (``recode_window_minutes``) counted from the user's first final or
    review of the submission in the current coding round
    (``first_coding_at_expr``), so recoding never
    extends it and may repeat inside it. And the same scope:
    only submissions *user* may RECODE (authz), so a case rerouted out of
    their unit is not offered on a form they still hold.

    *sids*, when given, narrows the answer to those submissions (a page's
    rows), in the same one query.
    """
    if not accessible_form_ids or (sids is not None and not sids):
        return []
    stmt = recodeable_sids_select(user, accessible_form_ids)
    if sids is not None:
        stmt = stmt.where(VaSubmissions.va_sid.in_(sids))
    return db.session.scalars(stmt).all()


def get_coder_project_ids(accessible_form_ids: Sequence[str]) -> list[str]:
    """Return distinct project IDs for the supplied form set."""
    if not accessible_form_ids:
        return []

    return db.session.execute(
        sa.select(VaForms.project_id)
        .where(VaForms.form_id.in_(accessible_form_ids))
        .distinct()
        .order_by(VaForms.project_id)
    ).scalars().all()


def get_coder_project_options(accessible_form_ids: Sequence[str]) -> list[dict[str, str]]:
    """Return distinct project options for the supplied form set."""
    if not accessible_form_ids:
        return []

    rows = db.session.execute(
        sa.select(
            VaForms.project_id,
            # Admin edits va_project_master; va_research_projects is a copy
            # made once at first form sync and never renamed.
            sa.func.coalesce(VaProjectMaster.project_name, VaResearchProjects.project_name),
        )
        .select_from(VaForms)
        .outerjoin(VaProjectMaster, VaProjectMaster.project_id == VaForms.project_id)
        .outerjoin(VaResearchProjects, VaResearchProjects.project_id == VaForms.project_id)
        .where(VaForms.form_id.in_(accessible_form_ids))
        .distinct()
        .order_by(VaForms.project_id)
    ).all()
    return [
        {
            "project_id": project_id,
            "project_name": project_name or project_id,
        }
        for project_id, project_name in rows
    ]


def last_allocated_project_id(
    user_id, allocation_for: VaAllocation, reachable_project_ids: set[str]
) -> str | None:
    """Project of the user's newest allocation for *allocation_for*, any status.

    None when the user has no such allocation or no longer reaches that project
    (*reachable_project_ids* is their own project options). One LIMIT 1 read on
    the allocated_to / allocation_for / createdat indexes. Not cached: a new
    allocation must show at once, and the cached KPIs do not carry it.
    """
    project_id = db.session.scalar(
        sa.select(VaForms.project_id)
        .select_from(VaAllocations)
        .join(VaSubmissions, VaSubmissions.va_sid == VaAllocations.va_sid)
        .join(VaForms, VaForms.form_id == VaSubmissions.va_form_id)
        .where(
            VaAllocations.va_allocated_to == user_id,
            VaAllocations.va_allocation_for == allocation_for,
        )
        .order_by(VaAllocations.va_allocation_createdat.desc())
        .limit(1)
    )
    return project_id if project_id in reachable_project_ids else None
