"""Site PI reporting helpers.

Submissions retired from ODK are excluded from every count here
(docs/policy/odk-retired-submissions.md).
"""

from __future__ import annotations

import sqlalchemy as sa

from app import db
from app.models import VaAccessRoles, VaAccessScopeTypes, VaStatuses
from app.services import case_number_lookup
from app.services.duplicate_exclusion import not_confirmed_duplicate_sql
from app.services.odk_retirement_service import IN_ODK_BIND, in_odk_sql
from app.services.workflow.revision_request_sql import (
    dm_reopen_event_sql,
    odk_detected_event_sql,
    revision_request_open_sql,
)
from app.services.workflow.definition import (
    WORKFLOW_ATTACHMENT_SYNC_PENDING,
    TRANSITION_ADMIN_OVERRIDE_TO_RECODE,
    TRANSITION_CODER_FINALIZED,
    TRANSITION_RECODE_FINALIZED,
    TRANSITION_RECODE_STARTED,
    TRANSITION_REVIEWER_CODING_STARTED,
    TRANSITION_REVIEWER_FINALIZED,
    TRANSITION_UPSTREAM_CHANGE_ACCEPTED,
    TRANSITION_UPSTREAM_CHANGE_DETECTED,
    WORKFLOW_CODER_FINALIZED,
    WORKFLOW_CODER_STEP1_SAVED,
    WORKFLOW_CODING_IN_PROGRESS,
    WORKFLOW_FINALIZED_UPSTREAM_CHANGED,
    WORKFLOW_NOT_CODEABLE_BY_CODER,
    WORKFLOW_NOT_CODEABLE_BY_DATA_MANAGER,
    WORKFLOW_READY_FOR_CODING,
    WORKFLOW_REVIEWER_ELIGIBLE,
    WORKFLOW_REVIEWER_FINALIZED,
    WORKFLOW_SCREENING_PENDING,
    WORKFLOW_SMARTVA_PENDING,
)


_PENDING_STATES = (
    WORKFLOW_SCREENING_PENDING,
    WORKFLOW_ATTACHMENT_SYNC_PENDING,
    WORKFLOW_SMARTVA_PENDING,
    WORKFLOW_READY_FOR_CODING,
    WORKFLOW_CODING_IN_PROGRESS,
    WORKFLOW_CODER_STEP1_SAVED,
)

# Retired submissions are not counted (docs/policy/odk-retired-submissions.md).
_IN_ODK_SQL = in_odk_sql("s")
# Confirmed-duplicate web cases leave every count (app/services/duplicate_exclusion.py).
_NOT_DUPLICATE_SQL = not_confirmed_duplicate_sql("s.va_sid")


def _workflow_kpis(scope_sql: str, scope_params: dict) -> dict:
    """Workflow and final-COD authority counts over the forms *scope_sql* selects.

    ``upstream_changed`` and the upstream event counts are ODK changes only;
    open send-backs and reopens count as ``sent_back``
    (``app/services/workflow/revision_request_sql.py``).

    *scope_sql* is a fixed predicate on ``va_submissions s`` / ``va_forms f`` written by a caller in
    this module, never user input; its values travel in *scope_params*. One
    query. Counts only, no staff or subject identity.
    """
    kpi_sql = sa.text(
        f"""
        WITH site_submissions AS (
            SELECT
                s.va_sid,
                COALESCE(w.workflow_state, :default_ready_state) AS workflow_state
            FROM va_submissions s
            JOIN va_forms f ON f.form_id = s.va_form_id
            LEFT JOIN va_submission_workflow w ON w.va_sid = s.va_sid
            WHERE {scope_sql}
              AND {_IN_ODK_SQL}
              AND {_NOT_DUPLICATE_SQL}
        ),
        authority AS (
            SELECT
                ss.va_sid,
                CASE
                    WHEN a.authoritative_reviewer_final_assessment_id IS NOT NULL THEN 'reviewer'
                    WHEN a.authoritative_final_assessment_id IS NOT NULL THEN 'coder'
                    ELSE 'none'
                END AS authority_source
            FROM site_submissions ss
            LEFT JOIN va_final_cod_authority a ON a.va_sid = ss.va_sid
        ),
        event_totals AS (
            SELECT
                COUNT(*) FILTER (WHERE e.transition_id = :transition_admin_override) AS admin_reset_events,
                COUNT(*) FILTER (
                    WHERE e.transition_id = :transition_upstream_detected
                      AND {odk_detected_event_sql("e")}
                ) AS upstream_change_events,
                COUNT(*) FILTER (
                    WHERE e.transition_id = :transition_upstream_accepted
                      AND {dm_reopen_event_sql("e")}
                ) AS upstream_change_accept_events,
                COUNT(*) FILTER (WHERE e.transition_id = :transition_recode_started) AS recode_started_events,
                COUNT(*) FILTER (WHERE e.transition_id = :transition_recode_finalized) AS recode_finalized_events,
                COUNT(*) FILTER (WHERE e.transition_id = :transition_reviewer_started) AS reviewer_started_events,
                COUNT(*) FILTER (WHERE e.transition_id = :transition_reviewer_finalized) AS reviewer_finalized_events
            FROM va_submission_workflow_events e
            JOIN site_submissions ss ON ss.va_sid = e.va_sid
        )
        SELECT
            COUNT(*) AS total_submissions,
            COUNT(*) FILTER (
                WHERE authority.authority_source IN ('coder', 'reviewer')
            ) AS total_authoritative_coded,
            COUNT(*) FILTER (
                WHERE ss.workflow_state = :workflow_reviewer_eligible
            ) AS reviewer_eligible_submissions,
            COUNT(*) FILTER (
                WHERE ss.workflow_state = :workflow_reviewer_finalized
            ) AS reviewer_finalized_submissions,
            COUNT(*) FILTER (
                WHERE ss.workflow_state = :workflow_upstream_changed
                  AND NOT {revision_request_open_sql("ss.va_sid")}
            ) AS upstream_changed_submissions,
            COUNT(*) FILTER (
                WHERE ss.workflow_state = :workflow_upstream_changed
                  AND {revision_request_open_sql("ss.va_sid")}
            ) AS sent_back_submissions,
            COUNT(*) FILTER (
                WHERE ss.workflow_state IN (:workflow_not_codeable_coder, :workflow_not_codeable_dm)
            ) AS total_not_codeable,
            COUNT(*) FILTER (
                WHERE ss.workflow_state IN :pending_states
            ) AS pending_or_active_submissions,
            COUNT(*) FILTER (
                WHERE ss.workflow_state IN (:workflow_reviewer_eligible, :workflow_reviewer_finalized)
            ) AS post_coder_complete_submissions,
            COUNT(*) FILTER (
                WHERE authority.authority_source = 'coder'
            ) AS coder_authority_submissions,
            COUNT(*) FILTER (
                WHERE authority.authority_source = 'reviewer'
            ) AS reviewer_authority_submissions,
            MAX(event_totals.admin_reset_events) AS admin_reset_events,
            MAX(event_totals.upstream_change_events) AS upstream_change_events,
            MAX(event_totals.upstream_change_accept_events) AS upstream_change_accept_events,
            MAX(event_totals.recode_started_events) AS recode_started_events,
            MAX(event_totals.recode_finalized_events) AS recode_finalized_events,
            MAX(event_totals.reviewer_started_events) AS reviewer_started_events,
            MAX(event_totals.reviewer_finalized_events) AS reviewer_finalized_events
        FROM site_submissions ss
        JOIN authority ON authority.va_sid = ss.va_sid
        CROSS JOIN event_totals
        """
    ).bindparams(sa.bindparam("pending_states", expanding=True))

    kpi_row = db.session.execute(
        kpi_sql,
        {
            **IN_ODK_BIND,
            **scope_params,
            "default_ready_state": WORKFLOW_READY_FOR_CODING,
            "workflow_reviewer_eligible": WORKFLOW_REVIEWER_ELIGIBLE,
            "workflow_reviewer_finalized": WORKFLOW_REVIEWER_FINALIZED,
            "workflow_upstream_changed": WORKFLOW_FINALIZED_UPSTREAM_CHANGED,
            "workflow_not_codeable_coder": WORKFLOW_NOT_CODEABLE_BY_CODER,
            "workflow_not_codeable_dm": WORKFLOW_NOT_CODEABLE_BY_DATA_MANAGER,
            "pending_states": list(_PENDING_STATES),
            "transition_admin_override": TRANSITION_ADMIN_OVERRIDE_TO_RECODE,
            "transition_upstream_detected": TRANSITION_UPSTREAM_CHANGE_DETECTED,
            "transition_upstream_accepted": TRANSITION_UPSTREAM_CHANGE_ACCEPTED,
            "transition_recode_started": TRANSITION_RECODE_STARTED,
            "transition_recode_finalized": TRANSITION_RECODE_FINALIZED,
            "transition_reviewer_started": TRANSITION_REVIEWER_CODING_STARTED,
            "transition_reviewer_finalized": TRANSITION_REVIEWER_FINALIZED,
        },
    ).mappings().one()

    return {
        "total_submissions": kpi_row["total_submissions"] or 0,
        "total_coded": kpi_row["total_authoritative_coded"] or 0,
        "total_not_codeable": kpi_row["total_not_codeable"] or 0,
        "current_state_kpis": {
            "pending_or_active": kpi_row["pending_or_active_submissions"] or 0,
            "reviewer_eligible": kpi_row["reviewer_eligible_submissions"] or 0,
            "reviewer_finalized": kpi_row["reviewer_finalized_submissions"] or 0,
            "post_coder_complete": kpi_row["post_coder_complete_submissions"] or 0,
            "upstream_changed": kpi_row["upstream_changed_submissions"] or 0,
            "sent_back": kpi_row["sent_back_submissions"] or 0,
        },
        "authority_kpis": {
            "coder_authority": kpi_row["coder_authority_submissions"] or 0,
            "reviewer_authority": kpi_row["reviewer_authority_submissions"] or 0,
        },
        "cycle_kpis": {
            "admin_resets": kpi_row["admin_reset_events"] or 0,
            "upstream_changes": kpi_row["upstream_change_events"] or 0,
            "upstream_accepts": kpi_row["upstream_change_accept_events"] or 0,
            "recode_started": kpi_row["recode_started_events"] or 0,
            "recode_finalized": kpi_row["recode_finalized_events"] or 0,
            "reviewer_started": kpi_row["reviewer_started_events"] or 0,
            "reviewer_finalized": kpi_row["reviewer_finalized_events"] or 0,
        },
    }


def get_project_workflow_kpis(project_id: str) -> dict:
    """The Site PI KPIs over a whole project's active project-sites, in one query.

    Used by the area dashboard's project card. Inactive project-sites are
    left out, as on the data manager dashboard.
    """
    return _workflow_kpis(
        """f.project_id = :project_id
              AND EXISTS (
                  SELECT 1 FROM va_project_sites ps
                  WHERE ps.project_id = f.project_id
                    AND ps.site_id = f.site_id
                    AND ps.project_site_status = :project_site_active
              )""",
        {"project_id": project_id, "project_site_active": VaStatuses.active.value},
    )


# The active units in the subtree of :org_unit_id (ltree, GiST
# ix_mas_org_unit_path), as authz.subtree_select builds it for SQLAlchemy.
_UNIT_SUBTREE_SQL = """(
    SELECT covered.org_unit_id
    FROM mas_org_unit anchor
    JOIN mas_org_unit covered
      ON covered.project_id = anchor.project_id
     AND covered.path <@ anchor.path
    WHERE anchor.org_unit_id = :org_unit_id
      AND covered.is_active
)"""

# A district subtree is not a site: the unit report lists at most this many
# submission rows, most recent workflow event first. The KPI cards still
# count every submission.
UNIT_SUBMISSION_ROW_LIMIT = 2000


def get_sitepi_dashboard_data(project_id: str, site_id: str) -> dict:
    """Return workflow-aware reporting for one Site PI (project, site) pair.

    Every query keys on the pair: a site_id is shared across projects, and a
    PI of the site in one project sees nothing of it in another (digitva-d5s).
    """
    return _dashboard_data(
        "f.project_id = :project_id AND f.site_id = :site_id",
        """g.scope_type = :project_site_scope
         AND g.project_site_id IN (
             SELECT ps.project_site_id
             FROM va_project_sites ps
             WHERE ps.project_id = :project_id
               AND ps.site_id = :site_id
               AND ps.project_site_status = :active_status
         )""",
        {
            "project_id": project_id,
            "site_id": site_id,
            "project_site_scope": VaAccessScopeTypes.project_site.value,
        },
        row_limit=None,
    )


def get_sitepi_unit_dashboard_data(org_unit_id) -> dict:
    """The site PI report for one unit: the same KPIs as the site report over
    the submissions routed into the unit's subtree (digitva-0wc stage 5).

    No site gate: a subtree spans sites, and only routing places a case in
    it. The coder roster lists coder grants held on units of the subtree.
    The caller authorizes the unit (``authz.can(user, SITE_PI_REPORT, ...)``).
    """
    return _dashboard_data(
        # Reach stops at a deactivated (project, site) pair, as everywhere
        # (authz.active_pair; digitva-26pg).
        f"""s.org_unit_id IN {_UNIT_SUBTREE_SQL}
              AND EXISTS (
                  SELECT 1 FROM va_project_sites ps
                  WHERE ps.project_id = f.project_id
                    AND ps.site_id = f.site_id
                    AND ps.project_site_status = :project_site_active
              )""",
        f"g.scope_type = :org_unit_scope AND g.org_unit_id IN {_UNIT_SUBTREE_SQL}",
        {
            "org_unit_id": org_unit_id,
            "org_unit_scope": VaAccessScopeTypes.org_unit.value,
            "project_site_active": VaStatuses.active.value,
        },
        row_limit=UNIT_SUBMISSION_ROW_LIMIT,
    )


def _dashboard_data(
    scope_sql: str, coder_grant_sql: str, scope_params: dict, *, row_limit: int | None
) -> dict:
    """KPIs, coder roster and per-submission rows over one report scope.

    *scope_sql* is a fixed predicate on ``va_submissions s`` / ``va_forms f``
    and *coder_grant_sql* one on ``va_user_access_grants g``, both written by
    the callers above, never user input; their values travel in
    *scope_params*. *row_limit* caps the submission rows (None: every row).
    """
    kpis = _workflow_kpis(scope_sql, scope_params)

    coder_kpi_sql = sa.text(
        f"""
        SELECT
            u.name AS coder_name,
            u.pw_reset_t_and_c AS onboarded,
            COALESCE(work.total_done, 0) AS total_done,
            COALESCE(review.total_errors, 0) AS total_errors
        FROM va_users u
        LEFT JOIN (
            SELECT
                fa.va_finassess_by AS user_id,
                COUNT(*) AS total_done
            FROM va_final_assessments fa
            JOIN va_submissions s ON s.va_sid = fa.va_sid
            JOIN va_forms f ON f.form_id = s.va_form_id
            WHERE fa.va_finassess_status = :active_status
              AND {scope_sql}
              AND {_IN_ODK_SQL}
              AND {_NOT_DUPLICATE_SQL}
            GROUP BY fa.va_finassess_by
        ) work ON work.user_id = u.user_id
        LEFT JOIN (
            SELECT
                cr.va_creview_by AS user_id,
                COUNT(*) AS total_errors
            FROM va_coder_review cr
            JOIN va_submissions s ON s.va_sid = cr.va_sid
            JOIN va_forms f ON f.form_id = s.va_form_id
            WHERE cr.va_creview_status = :active_status
              AND {scope_sql}
              AND {_IN_ODK_SQL}
              AND {_NOT_DUPLICATE_SQL}
            GROUP BY cr.va_creview_by
        ) review ON review.user_id = u.user_id
        -- EXISTS, not a join: a coder holding several grants in a subtree is one row.
        WHERE EXISTS (
            SELECT 1
            FROM va_user_access_grants g
            WHERE g.user_id = u.user_id
              AND g.role = :coder_role
              AND g.grant_status = :active_status
              AND {coder_grant_sql}
        )
        ORDER BY coder_name
        """
    )

    coder_rows = db.session.execute(
        coder_kpi_sql,
        {
            **IN_ODK_BIND,
            **scope_params,
            "active_status": VaStatuses.active.value,
            "coder_role": VaAccessRoles.coder.value,
        },
    ).mappings().all()

    submission_rows_sql = sa.text(
        f"""
        WITH site_submissions AS (
            SELECT
                s.va_sid,
                s.case_number,
                s.interview_seq,
                COALESCE(w.workflow_state, :default_ready_state) AS workflow_state
            FROM va_submissions s
            JOIN va_forms f ON f.form_id = s.va_form_id
            LEFT JOIN va_submission_workflow w ON w.va_sid = s.va_sid
            WHERE {scope_sql}
              AND {_IN_ODK_SQL}
              AND {_NOT_DUPLICATE_SQL}
        ),
        authority AS (
            SELECT
                ss.va_sid,
                CASE
                    WHEN a.authoritative_reviewer_final_assessment_id IS NOT NULL THEN 'reviewer'
                    WHEN a.authoritative_final_assessment_id IS NOT NULL THEN 'coder'
                    ELSE 'none'
                END AS authority_source
            FROM site_submissions ss
            LEFT JOIN va_final_cod_authority a ON a.va_sid = ss.va_sid
        ),
        event_counts AS (
            SELECT
                e.va_sid,
                COUNT(*) FILTER (WHERE e.transition_id = :transition_coder_finalized) AS coder_finalized_count,
                COUNT(*) FILTER (WHERE e.transition_id = :transition_admin_override) AS admin_reset_count,
                COUNT(*) FILTER (
                    WHERE e.transition_id = :transition_upstream_detected
                      AND {odk_detected_event_sql("e")}
                ) AS upstream_change_count,
                COUNT(*) FILTER (
                    WHERE e.transition_id = :transition_upstream_accepted
                      AND {dm_reopen_event_sql("e")}
                ) AS upstream_accept_count,
                COUNT(*) FILTER (WHERE e.transition_id = :transition_recode_started) AS recode_started_count,
                COUNT(*) FILTER (WHERE e.transition_id = :transition_recode_finalized) AS recode_finalized_count,
                COUNT(*) FILTER (WHERE e.transition_id = :transition_reviewer_started) AS reviewer_started_count,
                COUNT(*) FILTER (WHERE e.transition_id = :transition_reviewer_finalized) AS reviewer_finalized_count,
                MAX(e.event_created_at) AS last_workflow_event_at
            FROM va_submission_workflow_events e
            JOIN site_submissions ss ON ss.va_sid = e.va_sid
            GROUP BY e.va_sid
        )
        SELECT
            ss.va_sid,
            ss.workflow_state,
            authority.authority_source,
            COALESCE(ec.coder_finalized_count, 0) AS coder_finalized_count,
            COALESCE(ec.admin_reset_count, 0) AS admin_reset_count,
            COALESCE(ec.upstream_change_count, 0) AS upstream_change_count,
            COALESCE(ec.upstream_accept_count, 0) AS upstream_accept_count,
            COALESCE(ec.recode_started_count, 0) AS recode_started_count,
            COALESCE(ec.recode_finalized_count, 0) AS recode_finalized_count,
            COALESCE(ec.reviewer_started_count, 0) AS reviewer_started_count,
            COALESCE(ec.reviewer_finalized_count, 0) AS reviewer_finalized_count,
            ec.last_workflow_event_at,
            -- Case numbers (docs/policy/case-numbers.md): the case by its unique
            -- number (one row at most), and its old ids for the table's search.
            ss.case_number,
            ss.interview_seq,
            cr.phone_alias,
            (
                SELECT string_agg(a.alias, ' ' ORDER BY a.alias)
                FROM map_case_number_aliases a
                WHERE a.death_id = cr.death_id AND a.kind <> 'phone'
            ) AS old_ids
        FROM site_submissions ss
        JOIN authority ON authority.va_sid = ss.va_sid
        LEFT JOIN event_counts ec ON ec.va_sid = ss.va_sid
        LEFT JOIN va_death_register cr ON cr.unique_id = ss.case_number
        ORDER BY ec.last_workflow_event_at DESC NULLS LAST, ss.va_sid
        LIMIT :row_limit
        """
    )
    submission_rows = db.session.execute(
        submission_rows_sql,
        {
            **IN_ODK_BIND,
            **scope_params,
            "row_limit": row_limit,
            "default_ready_state": WORKFLOW_READY_FOR_CODING,
            "transition_coder_finalized": TRANSITION_CODER_FINALIZED,
            "transition_admin_override": TRANSITION_ADMIN_OVERRIDE_TO_RECODE,
            "transition_upstream_detected": TRANSITION_UPSTREAM_CHANGE_DETECTED,
            "transition_upstream_accepted": TRANSITION_UPSTREAM_CHANGE_ACCEPTED,
            "transition_recode_started": TRANSITION_RECODE_STARTED,
            "transition_recode_finalized": TRANSITION_RECODE_FINALIZED,
            "transition_reviewer_started": TRANSITION_REVIEWER_CODING_STARTED,
            "transition_reviewer_finalized": TRANSITION_REVIEWER_FINALIZED,
        },
    ).mappings().all()

    return {
        **kpis,
        "coder_kpis": list(coder_rows),
        "submission_rows": _with_case_numbers(submission_rows),
        "submission_row_limit": row_limit,
    }



def _with_case_numbers(rows) -> list[dict]:
    """*rows* (with ``case_number``, ``interview_seq``, ``phone_alias`` and
    ``old_ids`` from the report query) plus ``case_label`` (the case number,
    else none: the table shows ``va_sid``) and ``case_search`` (the words the
    table's search matches): docs/policy/case-numbers.md. No query."""
    out = []
    for row in rows:
        fields = {key: row[key] for key in ("case_number", "interview_seq", "phone_alias")}
        words = case_number_lookup.search_text(fields, (row["old_ids"] or "").split())
        out.append({
            **row,
            "case_label": case_number_lookup.case_label(**fields),
            "case_search": " ".join(filter(None, (words, row["va_sid"]))),
        })
    return out
