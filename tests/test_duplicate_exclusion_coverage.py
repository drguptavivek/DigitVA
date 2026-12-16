"""Every reader of coding state applies the confirmed-duplicate predicate.

Rule: a web case confirmed as a duplicate leaves every allocation, list,
count, export and analytics path through ONE predicate,
``app.services.duplicate_exclusion`` (docs/policy/coding-workflow-state-machine.md,
"Confirmed duplicate cases"). This guard makes "forgot the predicate" a test
failure instead of a silent leak.

How: sweep every function in ``app/`` with ``ast``. A function whose source
names coding workflow state or an analytics materialized view is a *reader*.
Each reader must

  - apply the predicate itself (``not_confirmed_duplicate_condition``,
    ``is_confirmed_duplicate`` or the raw-SQL ``_NOT_DUPLICATE_SQL``), or
  - call a ``COVERED_HELPERS`` function, each of which is itself checked to
    apply the predicate, or
  - sit on ``EXEMPT`` with the reason it is not a reader in this sense
    (a writer, a single-submission lookup behind an allocation, an MV
    definition, ...).

A new reader has exactly those three outcomes; "undecided" fails, naming it.
A stale ``EXEMPT`` or ``COVERED_HELPERS`` key (gone, no longer a reader, or
now applying the predicate) fails too, so the lists cannot rot.

A second check covers raw SQL: every ``AND {_IN_ODK_SQL}`` line (the
ODK-retirement reader rule, applied to the same readers) must be followed by
the duplicate rule, so a multi-CTE query cannot filter one CTE and leak
another.

ponytail: textual, not semantic. A reader that merely *names* a covered
helper passes, and one that reads coding state without naming it (a column
alias, a dynamic table name) is not seen. Upgrade path: route every coding
reader through one query builder and assert on the compiled SQL.
"""

import ast
import pathlib
import re

APP = pathlib.Path(__file__).resolve().parent.parent / "app"

#: Names coding workflow state or an analytics materialized view.
READER_PATTERN = re.compile(
    r"workflow_state|VaSubmissionWorkflow(Event)?\b|va_submission_workflow"
    r"|_MV_NAME\b|va_submission_analytics|va_submission_cod_"
)
PREDICATE_PATTERN = re.compile(
    r"not_confirmed_duplicate_condition|is_confirmed_duplicate|_NOT_DUPLICATE_SQL"
)

#: Shared builders that apply the predicate for their callers.
COVERED_HELPERS = frozenset({
    "services/public_demo_dashboard_service.py::_in_demo",
    "services/coder_workflow_service.py::_available_submission_filters",
    "services/coder_workflow_service.py::_pick_available_stmt",
    "services/submission_analytics_mv.py::_mv_scope_filter",
    "services/submission_analytics_mv.py::build_dm_mv_filter_conditions",
    "services/data_management_service.py::_dm_submission_query_parts",
    "services/sitepi_reporting_service.py::_workflow_kpis",
    "routes/api/analytics.py::_dm_scope_filter",
    "routes/api/dm_kpi/dm_kpi_scope.py::bucket_flow_by_day",
    "services/reviewer_dashboard_service.py::_available_where",
    "services/reviewer_dashboard_service.py::_in_scope_count",
    "services/ai_analytics_tables.py::_scope_filter",
    "services/area_dashboard_service.py::_medians",
})

_WRITER = "writer of workflow state; readers exclude the submission, writers keep it consistent"
_ONE_ROW = "acts on one named submission behind an active allocation, revoked on confirmation"
_COD_WRITE_ROUTE = (
    "thin route over a coder_cod_service write behind the caller's active allocation; "
    "echoes the case's own state in the reply"
)
_MV_DDL = "materialized-view definition or refresh; exclusion is applied at query time"
_SYNC = "ODK sync / payload maintenance; must keep a duplicate's data current for a reopen"
_RESOLVER = (
    "classifies a finalized_upstream_changed row as ODK change or send-back; callers "
    "apply their own scope and duplicate predicates"
)
_NO_REGISTER_ROW = (
    "reads only submissions that no va_death_register row names (NOT EXISTS on va_sid), "
    "a strictly stronger condition than not_confirmed_duplicate_condition: a confirmed "
    "duplicate always has its register row"
)

EXEMPT = {
    "services/offline_coding_import_service.py::apply_held": (
        "reads one case's state only to choose first coding or recode; both allocators "
        "(allocate_pick_form, start_recode_allocation) refuse a confirmed duplicate, and "
        "apply_held rejects the hold with that refusal code; never lists or counts coding work"
    ),
    "services/recode_window.py::_round_started_at": (
        "finds when a case's current coding round began, for that case's own recode "
        "window; the lists that offer recodes apply the predicate themselves"
    ),
    "services/coder_dashboard_service.py::set_needs_recode": (
        "flags rows its callers already listed (the coder's history, which those readers "
        "filter) by their workflow state; adds or drops no row and counts nothing"
    ),
    "services/recode_window.py::first_coding_times": (
        "reads given cases' first coding time for their own recode window; never lists "
        "or counts coding work, and its callers already filtered the cases"
    ),
    "services/public_demo_report_service.py::own_reports": (
        "lists the public-demo caller's own submissions with their state, a confirmed "
        "duplicate included, so the submitter sees what happened to each; never lists "
        "or counts coding work"
    ),
    "services/web_intake/revision.py::_revisable_now": (
        "reads one case's own workflow state to decide whether its submitter (or a supervisor "
        "who may correct it) may still revise it (revise_submission applies the same rule; "
        "a duplicate or cancelled case is refused); never lists or counts coding work"
    ),
    "services/synthetic_demo_service.py::_seed_cases": (
        "writes fresh synthetic workflow rows for the opted-in demo baseline; "
        "does not list or count existing coding work"
    ),
    "services/training_demo_service.py::_write_copies": (
        "writes fresh workflow rows for a training session's new copies (at session "
        "creation or coder add); does not list or count coding work"
    ),
    "services/training_report_service.py::training_session_report": (
        "counts coding of TRN01 training copies, which have no death-register rows and so "
        "can never be confirmed duplicates; not a coding pool"
    ),
    "routes/api/va_case.py::_may_see_cod_reference": (
        "single-submission gate on an already-authorized case view (one case's own state), "
        "not a list or count of coding work"
    ),
    "models/va_submission_workflow.py::VaSubmissionWorkflow.__repr__": "debug repr",
    "services/data_management_service.py::_dm_submission_export_row": (
        "formats one row of write_dm_submissions_export_csv's query, which already "
        "excludes confirmed duplicates through _dm_submission_query_parts"
    ),
    "services/case_list_service.py::combined_status_case": (
        "case list is a register view (death registrations, not coding pools): a confirmed duplicate is shown by its register status, only in the supervision preset or when filtered for, and the combined status reads register status first so its workflow state never surfaces; it is excluded from every coding pool"
    ),
    "services/case_list_service.py::_page_statement": (
        "case list is a register view (death registrations, not coding pools): a confirmed duplicate is shown by its register status, only in the supervision preset or when filtered for, and the combined status reads register status first so its workflow state never surfaces; it is excluded from every coding pool"
    ),
    "services/case_list_service.py::_counts_statement": (
        "case list is a register view (death registrations, not coding pools): a confirmed duplicate is shown by its register status, only in the supervision preset or when filtered for, and the combined status reads register status first so its workflow state never surfaces; it is excluded from every coding pool"
    ),
    "services/area_dashboard_service.py::_with_case_state": (
        "joins the workflow to the area's register counts for the overdue columns; every "
        "statement it extends filters _reported_deaths, which drops confirmed duplicates by "
        "their register status, and the combined status reads register status first"
    ),
    "services/case_list_service.py::_with_unregistered_rows": _NO_REGISTER_ROW,
    "services/case_list_service.py::_unregistered_counts_statement": _NO_REGISTER_ROW,
    "services/case_list_service.py::_stage_statements": (
        "the Statistics stage counts, the case list's own totals: its register branch is the "
        "list's register view, where every stage's status condition leaves duplicate (by its "
        "register status, read first by the combined status) out; its other branch reads only "
        "submissions with no register row (" + _NO_REGISTER_ROW + ")"
    ),
    "services/area_dashboard_service.py::_unregistered_overdue": _NO_REGISTER_ROW,
    "services/case_list_service.py::export_summary": (
        "counts the rows the case list would page through, for the export's audit row: a register view, the same scope and filters as _page_statement (a duplicate is listed by its register status), not a coding pool"
    ),
    "routes/admin.py::_project_has_in_progress_coding": (
        "safety guard on COD-mode changes: a duplicate's coding resumes on reopen, so it must "
        "still block"
    ),
    "routes/api/coding.py::admin_override_recode": (
        "thin route over admin_override_to_recode, which refuses a confirmed duplicate"
    ),
    "routes/api/coding.py::send_back": (
        "thin route over send_back_for_revision, which refuses a confirmed duplicate (409 case_closed)"
    ),
    "routes/api/coding.py::_allocation_error": "names workflow_state in an error body only",
    "routes/api/coding.py::code_now": "thin route over allocate_own_case -> allocate_pick_form, which refuses a confirmed duplicate",
    "routes/api/coding.py::initial": _COD_WRITE_ROUTE,
    "routes/api/coding.py::finalize": _COD_WRITE_ROUTE,
    "routes/api/coding.py::not_codeable": _COD_WRITE_ROUTE,
    "routes/api/coding.py::release_allocation": "thin route over release_own_coding_allocation",
    "routes/api/reviewing.py::release_allocation": (
        "thin route over release_own_reviewing_allocation; echoes the case's own state in the reply"
    ),
    "services/coder_workflow_service.py::AllocationError.__init__": "carries workflow_state on an error",
    "services/coder_workflow_service.py::_unavailable": "maps a workflow_state to an error code",
    "services/coder_workflow_service.py::release_own_coding_allocation": _ONE_ROW,
    "services/web_intake/worklist.py::_worklist_select": (
        "worklist rows are register rows; ready_for_coding excludes VaDeathRegister.status duplicate directly"
    ),
    "routes/api/data_management.py::send_back_not_codeable_route": (
        "thin route over send_back_not_codeable, which refuses a confirmed duplicate (409 case_closed)"
    ),
    "routes/api/intake/supervision.py::reopen_for_revision": (
        "thin route over reopen_for_revision, which refuses a confirmed duplicate (409 case_closed)"
    ),
    "services/interview_send_back_service.py::_open_for_revision": (
        "writer of one named submission's workflow state, called only after both public entry "
        "points refused a confirmed duplicate"
    ),
    "services/workflow/upstream_changes.py::get_open_revision_request": (
        "one named submission's latest workflow event, to decide whether its interviewer may "
        "revise or a data manager may cancel; not a coding list or count"
    ),
    "routes/api/intake/uploads.py::revise_submission": (
        "reads the caller's own one submission's state to decide the revision lock, not a "
        "coding list; a confirmed duplicate case is refused (409 case_closed)"
    ),
    "services/web_intake/revision.py::revise_submission": (
        "the submitter's own one submission, not a coding list; a confirmed duplicate case is "
        "refused (409 case_closed)"
    ),
    "services/web_intake/interview_choice.py::choose_interview": (
        "one named submitted case's submission under the case lock, to refuse a live reviewer "
        "session; a confirmed duplicate case is not submitted, so it is refused "
        "(409 case_not_submitted)"
    ),
    "services/web_intake/revision.py::_revision_reply": (
        "echoes the revised submission's own workflow state to its submitter"
    ),
    "routes/api/workflow.py::get_events": (
        "one named submission's event history for a user with form access; a view, not a "
        "coding list or count"
    ),
    "routes/api/reviewing.py::finalize": _ONE_ROW,
    "routes/api/va_case.py::workspace": (
        "reads one case's workflow state for the caller's own allocated case, gated by "
        "the active allocation; a view, not a coding list or count"
    ),
    "routes/va_form.py::renderpartial": (
        "renders one submission a user already reached through an allocation or view grant"
    ),
    "services/case_transition_service.py::_needs_data_manager": (
        "reads one case's coding state to decide who may confirm it"
    ),
    "services/coding_allocation_service.py::cleanup_expired_demo_coding_artifacts": (
        "demo-retention cleanup of expired demo coding, not a reader"
    ),
    "services/data_management_service.py::_submission_analytics_mv_available": "to_regclass probe",
    "services/data_management_service.py::_submission_cod_snapshot_mv_available": "to_regclass probe",
    "services/data_management_service.py::dm_upstream_change_details": (
        "one named submission's upstream diff for its data manager"
    ),
    "services/data_management_service.py::dm_screening_pass": _WRITER,
    "services/demo_project_service.py::should_use_demo_actiontype_for_submission": (
        "classifies one named submission as a demo session; decides no allocation or count"
    ),
    "services/demo_project_service.py::demo_sids_among_actively_allocated": (
        "batch form of the demo classification for already-allocated sids in the stale "
        "sweep; decides no allocation or count"
    ),
    "services/data_management_service.py::dm_screening_reject": _WRITER,
    "services/data_management_service.py::dm_accept_upstream_change": _WRITER,
    "services/data_management_service.py::dm_keep_current_icd_on_upstream_change": _WRITER,
    "services/data_management_service.py::dm_cancel_revision_request": _WRITER,
    "services/workflow/revision_request_sql.py::effective_workflow_state_sql": _RESOLVER,
    "services/workflow/revision_request_sql.py::odk_changed_sql": _RESOLVER,
    "services/workflow/revision_request_sql.py::sent_back_sql": _RESOLVER,
    "services/workflow/revision_request_sql.py::revision_request_open_condition": _RESOLVER,
    "services/workflow/revision_request_sql.py::open_revision_request_sids": _RESOLVER,
    "services/open_submission_repair_service.py::_advance_workflow_after_current_payload_repair": _SYNC,
    "services/odk_repair_helpers.py::_build_repair_map_for_form": _SYNC,
    "services/payload_enrichment_backfill_service.py::_run_single_submission_workflow_transition": _SYNC,
    "services/payload_enrichment_backfill_service.py::_find_transition_eligible_rows": _SYNC,
    "services/payload_enrichment_backfill_service.py::_run_workflow_transition_stage": _SYNC,
    "services/coder_cod_service.py::submit_coder_initial_cod": _ONE_ROW,
    "services/reviewer_coding_service.py::submit_reviewer_final_cod": _ONE_ROW,
    "services/reviewer_coding_service.py::submit_reviewer_initial_cod": _ONE_ROW,
    "services/smartva_service.py::_transition_to_ready_after_smartva_if_pending": _WRITER,
    "services/smartva_service.py::_transition_to_ready_after_smartva_failure_if_pending": _WRITER,
    "services/smartva_service.py::repair_protected_current_payload_smartva": (
        "rebinds existing SmartVA history to the current payload; generates nothing"
    ),
    "services/submission_analytics_mv.py::build_submission_analytics_core_mv_sql": _MV_DDL,
    "services/submission_analytics_mv.py::build_submission_analytics_demographics_mv_sql": _MV_DDL,
    "services/submission_analytics_mv.py::build_submission_cod_detail_mv_sql": _MV_DDL,
    "services/submission_analytics_mv.py::build_submission_cod_snapshot_mv_sql": _MV_DDL,
    "services/submission_analytics_mv.py::build_submission_analytics_mv_sql": _MV_DDL,
    "services/submission_analytics_mv.py::refresh_submission_analytics_mv": _MV_DDL,
    "services/submission_analytics_mv.py::ensure_submission_cod_snapshot_mv": _MV_DDL,
    "services/submission_analytics_mv.py::area_breakdown_columns": (
        "column builder; its callers scope through build_dm_mv_filter_conditions"
    ),
    "services/submission_analytics_mv.py::_core_table_with_org_unit": (
        "table reference; its callers scope through build_dm_mv_filter_conditions"
    ),
    "services/va_data_sync/va_data_sync_01_odkcentral.py::_handle_protected_submission_update": _SYNC,
    "services/va_data_sync/va_data_sync_01_odkcentral.py::_workflow_state_for_consent": _SYNC,
    "services/va_data_sync/va_data_sync_01_odkcentral.py::_upsert_form_submissions": _SYNC,
    "services/va_data_sync/va_data_sync_01_odkcentral.py::_finalize_enriched_submissions_for_form": _SYNC,
    "services/workflow/definition.py::coding_bucket": "pure state -> bucket mapping",
    "services/workflow/events.py::record_workflow_event": _WRITER,
    "services/workflow/state_store.py::get_submission_workflow_record": _WRITER,
    "services/workflow/state_store.py::set_submission_workflow_state": _WRITER,
    "services/workflow/state_store.py::infer_workflow_state_from_legacy_records": _WRITER,
    "services/workflow/state_store.py::infer_workflow_state_after_coding_release": _WRITER,
    "services/workflow/state_store.py::sync_submission_workflow_from_legacy_records": _WRITER,
    "services/workflow/state_store.py::get_submission_workflow_state": (
        "one submission's state; the allocating callers ask is_confirmed_duplicate"
    ),
    "services/workflow/transitions.py::_apply_transition": _WRITER,
    "services/workflow/transitions.py::_apply_release_reset_transition": _WRITER,
    "services/workflow/upstream_changes.py::record_protected_upstream_change": _SYNC,
    "services/odk_repair_helpers.py::_refresh_batch_plan_after_enrichment": _SYNC,
    "tasks/sync_tasks.py::refresh_submission_analytics_mv_task": _MV_DDL,
    "utils/va_permission/va_permission_07_ensurenotreviewed.py::va_permission_ensurenotreviewed": _ONE_ROW,
}


def _functions():
    """Yield (key, source) for every module-level function and method in app/.

    Nested functions belong to their enclosing function's source, so a
    ``compute`` closure is judged with the route that owns it.
    """
    for path in sorted(APP.rglob("*.py")):
        source = path.read_text()
        lines = source.splitlines()
        relative = path.relative_to(APP).as_posix()

        def visit(node, prefix):
            for child in ast.iter_child_nodes(node):
                if isinstance(child, ast.ClassDef):
                    yield from visit(child, f"{prefix}{child.name}.")
                elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    body = "\n".join(lines[child.lineno - 1:child.end_lineno])
                    yield f"{relative}::{prefix}{child.name}", body

        yield from visit(ast.parse(source), "")


FUNCTIONS = dict(_functions())
_HELPER_NAMES = {key.rsplit("::", 1)[1] for key in COVERED_HELPERS}
_HELPER_CALL = re.compile(r"\b(" + "|".join(sorted(_HELPER_NAMES)) + r")\(")


def _applies(source: str) -> bool:
    # Skip the ``def`` line, so a helper's own name does not count as a call.
    body = source.split("\n", 1)[-1]
    return bool(PREDICATE_PATTERN.search(body) or _HELPER_CALL.search(body))


def test_every_covered_helper_applies_the_predicate():
    for key in sorted(COVERED_HELPERS):
        assert key in FUNCTIONS, f"COVERED_HELPERS names a missing function: {key}"
        assert _applies(FUNCTIONS[key]), f"{key} is listed as covered but applies no predicate"


def test_every_coding_state_reader_applies_the_predicate_or_is_exempt():
    readers = {key for key, source in FUNCTIONS.items() if READER_PATTERN.search(source)}
    # Presence first: the sweep must see the readers this rule exists for.
    assert "services/coder_workflow_service.py::allocate_random_form" in readers
    assert "services/submission_analytics_mv.py::get_dm_kpi_from_mv" in readers
    # Readers of workflow *events* only (VaSubmissionWorkflowEvent) count too.
    assert "services/data_management_service.py::dm_coder_daily_statistics" in readers

    missing = sorted(
        key for key in readers - EXEMPT.keys() if not _applies(FUNCTIONS[key])
    )
    assert not missing, (
        "These functions read coding state but skip the confirmed-duplicate predicate "
        "(app/services/duplicate_exclusion.py). Apply it, or add the function to EXEMPT "
        "with the reason it is not a reader:\n  " + "\n  ".join(missing)
    )


def test_exempt_list_has_no_stale_entries():
    stale = sorted(key for key in EXEMPT if key not in FUNCTIONS)
    assert not stale, "EXEMPT names functions that no longer exist:\n  " + "\n  ".join(stale)
    not_readers = sorted(key for key in EXEMPT if not READER_PATTERN.search(FUNCTIONS[key]))
    assert not not_readers, "EXEMPT names functions that no longer read coding state:\n  " + "\n  ".join(not_readers)
    applying = sorted(key for key in EXEMPT if key in FUNCTIONS and PREDICATE_PATTERN.search(FUNCTIONS[key]))
    assert not applying, "EXEMPT names functions that now apply the predicate:\n  " + "\n  ".join(applying)


def test_every_raw_sql_odk_filter_is_paired_with_the_duplicate_filter():
    checked = 0
    unpaired = []
    for path in sorted(APP.rglob("*.py")):
        lines = path.read_text().splitlines()
        for index, line in enumerate(lines):
            match = re.fullmatch(r"(\s*)AND \{_IN_ODK_SQL(_S2)?\}", line)
            if not match:
                continue
            checked += 1
            expected = f"{match.group(1)}AND {{_NOT_DUPLICATE_SQL{match.group(2) or ''}}}"
            if index + 1 >= len(lines) or lines[index + 1] != expected:
                unpaired.append(f"{path.relative_to(APP)}:{index + 1}")
    assert checked, "the sweep found no raw-SQL reader; the pattern no longer matches"
    assert not unpaired, "Raw SQL filters retired rows but not duplicates:\n  " + "\n  ".join(unpaired)
