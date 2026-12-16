"""Data management API — /api/v1/data-management/

Resources:
  POST forms/<form_id>/sync        — trigger form sync from ODK
  POST sync/preview                — preview what will sync
  GET  sync/runs                   — recent sync run history
  GET  project-site-submissions    — submission stats per project/site
  POST submissions/<sid>/sync      — trigger individual submission refresh
  GET  collection-holds            — interviews held outside the collection period
  POST submissions/<sid>/collection-hold/<release|reject>
  POST submissions/export-jobs     — start a CSV export on the worker
  GET  export-jobs/<job_id>[/download] — its status; the finished file
"""

from __future__ import annotations

import logging
import os
import uuid
from datetime import datetime, timezone
from functools import partial

import sqlalchemy as sa
from flask import (
    Blueprint,
    Response,
    current_app,
    jsonify,
    redirect,
    request,
    send_file,
    url_for,
)
from flask_login import current_user

from app import cache, db, limiter
from app.decorators import export_required, role_required
from app.models import VaSyncRun
from app.models.va_background_jobs import JOB_DONE, JOB_KIND_DM_EXPORT
from app.routes.api.request_helpers import error as api_error
from app.routes.api.request_helpers import intake_error, optional_object_body, parse_body
from app.services.data_management_service import (
    DmFilters,
    NotPermitted,
    SubmissionNotFound,
    audit_dm_submission_action,
    dm_accept_upstream_change,
    dm_cancel_revision_request,
    dm_coded_cod_snapshot_export_csv,
    dm_coder_daily_statistics,
    dm_filter_options,
    dm_set_submission_org_unit,
    dm_unrouted_submissions,
    dm_grant_scope,
    dm_screening_pass,
    dm_screening_reject,
    dm_reject_upstream_change,
    dm_scoped_forms,
    dm_smartva_likelihoods_export_csv,
    dm_smartva_results_export_csv,
    dm_submissions_page,
    dm_upstream_change_details,
    filter_scoped_forms,
    preview_sync,
    sync_run_entries,
    sync_run_target_label,
    write_dm_smartva_input_export_csv,
    write_dm_submissions_export_csv,
)
from app.services import collection_hold, smartva_service
from app.services.case_transition_service import WebIntakeError
from app.services.interview_send_back_service import send_back_not_codeable
from app.services.authz import Action, AuthzError, begin_export, can, require
from app.services import dm_dashboard_cache
from app.utils import va_user_timezone_name
from app.services import background_job_service as background_jobs
from app.services import export_store_service as export_store
from app.services.export_store_service import (
    EXPORT_CONTENT_TYPE,
    UTF8_BOM,
)
from app.services.submission_analytics_mv import (
    get_dm_kpi_from_mv,
    get_dm_org_unit_stats_from_mv,
    get_dm_project_site_stats_from_mv,
)
from app.services.organization_service import list_levels as org_list_levels

bp = Blueprint("data_management_api", __name__)
log = logging.getLogger(__name__)
_CACHE_TTL = 300
_EXPORT_CACHE_TTL = 900


@bp.errorhandler(SubmissionNotFound)
@bp.errorhandler(NotPermitted)
def _submission_refused(exc):
    """404 / 403 with the service's message. Only routes that let these
    escape reach it: the action routes that answer a missing submission 400
    still catch it as a ValueError themselves."""
    return api_error(str(exc), status_code=404 if isinstance(exc, SubmissionNotFound) else 403)


def _refusal(action: Action, target, message: str):
    """``authz.require`` as a JSON refusal: ``None`` when allowed, else the
    response (404 for a missing target, 403 with *message* otherwise)."""
    try:
        require(current_user, action, target)
    except AuthzError as exc:
        if exc.status_code == 404:
            return api_error(exc.message, status_code=404)
        return api_error(message, status_code=403)
    return None


def _scope_cache_key() -> str | None:
    """Fingerprint the current access projection, or None if it cannot be versioned."""
    return background_jobs.scope_fingerprint(current_user)


def _cache_key(suffix: str, scope: str) -> str:
    qs = request.query_string.decode()
    # Date filters are the user's local days, so the timezone is part of the key.
    return (
        f"dm_analytics:{current_user.user_id}:{scope}:{dm_dashboard_cache.generation()}"
        f":{va_user_timezone_name(current_user)}:{suffix}:{qs}"
    )


def _cached(key: str, compute_fn, timeout: int = _CACHE_TTL):
    scope = _scope_cache_key()
    if scope is None:
        return compute_fn()
    full_key = _cache_key(key, scope)
    try:
        data = cache.get(full_key)
    except Exception:
        data = None
    if data is not None and not isinstance(data, BaseException):
        return data
    data = compute_fn()
    try:
        cache.set(full_key, data, timeout=timeout)
    except Exception as exc:
        log.warning("Data-manager cache set failed (%s): %s", full_key, exc, exc_info=True)
    return data


def _refresh_dm_dashboard_analytics() -> None:
    """Queue the dashboard analytics refresh after a workflow-mutating DM action.

    Call after the commit. The worker refreshes concurrently (readers are not
    blocked) and bumps the dashboard cache once the refresh is done, so figures
    follow the action a few seconds later.
    """
    from app.tasks.sync_tasks import queue_dm_dashboard_refresh

    queue_dm_dashboard_refresh()


def _export_cache_ttl_seconds() -> int:
    value = current_app.config.get("DM_EXPORT_CACHE_TTL_SECONDS", _EXPORT_CACHE_TTL)
    try:
        return max(0, int(value))
    except (TypeError, ValueError):
        return _EXPORT_CACHE_TTL


def _csv_response(csv_file, filename: str, cache_status: str, bom: bool = True) -> Response:
    """The CSV inline, streamed from *csv_file* (closed when the body is sent).

    Only a fallback now — see ``_deliver_export``.
    """
    response = Response(
        export_store.encoded_file_chunks(csv_file, bom),
        content_type=EXPORT_CONTENT_TYPE,
        headers={
            "Content-Disposition": f'attachment; filename="{filename}"',
            "Cache-Control": "private, no-store",
            "X-Export-Cache": cache_status,
        },
    )
    # utf-8 text written with newline="": the file's size is its byte count.
    csv_file.flush()
    response.content_length = (len(UTF8_BOM.encode("utf-8")) if bom else 0) + os.fstat(csv_file.fileno()).st_size
    # The WSGI server closes the response even when the client disconnects
    # before the body starts, which a generator's ``finally`` would miss.
    response.call_on_close(csv_file.close)
    return response


_write_str_export = background_jobs.write_str_export


def _deliver_export(ref, filename: str, cache_status: str) -> Response | None:
    """Hand one stored export to the browser, or None when it cannot be.

    On the S3 store that is a ``302`` to a presigned ``attachment`` GET, so the
    CSV never passes through this app server. On the local store it is the
    stored file. Both are ``private, no-store``: an export is scoped to the one
    data manager who asked for it and must not be cached by a proxy.
    """
    url = export_store.presigned_download_url(ref, filename)
    if url:
        response = redirect(url, code=302)
    else:
        path = export_store.export_local_path(ref)
        if path is None:
            return None
        response = send_file(
            path,
            mimetype="text/csv",
            as_attachment=True,
            download_name=filename,
            max_age=0,
        )
    response.headers["Cache-Control"] = "private, no-store"
    response.headers["X-Export-Cache"] = cache_status
    return response


def _serve_cached_export_csv(export_kind: str, filename_prefix: str, write_fn) -> Response:
    """Serve one filtered CSV export for the signed-in data manager.

    ``write_fn(out, user, **filters)`` writes the CSV to the text handle
    ``out``; the export is built in a scratch file, never one string.

    The export object in the store *is* the cache: a still-fresh object for the
    same kind, user, access scope and filters is reused rather than recomputed.
    The ``user_id`` in the key means a lookup
    can never reach another user's export. A store failure is never fatal — the
    CSV is already in hand, so it is sent inline and only the caching is lost.
    """
    identity = background_jobs.export_identity(export_kind, request.args, current_user)
    filters, bom, scope = identity["filters"], identity["bom"], identity["scope"]
    cache_filters = identity["cache_filters"]
    ttl_seconds = _export_cache_ttl_seconds()
    filename = f"{filename_prefix}-{datetime.now(timezone.utc):%Y%m%d-%H%M%S}.csv"

    ref = None
    if scope is not None:
        ref = export_store.export_cache_lookup(
            export_kind=export_kind,
            user_id=current_user.user_id,
            filters=cache_filters,
            ttl_seconds=ttl_seconds,
        )
    if ref is not None:
        response = _deliver_export(ref, filename, cache_status="HIT")
        if response is not None:
            return response

    csv_file = export_store.build_export_file(write_fn, current_user, filters)
    ref = export_store.store_export(
        export_kind=export_kind,
        user_id=current_user.user_id,
        filters=cache_filters,
        csv_file=csv_file,
        bom=bom,
    )
    if ref is None:
        return _csv_response(csv_file, filename, cache_status="BYPASS", bom=bom)

    try:
        response = _deliver_export(ref, filename, cache_status="MISS")
    except BaseException:
        csv_file.close()
        raise
    if response is None:
        return _csv_response(csv_file, filename, cache_status="BYPASS", bom=bom)
    csv_file.close()
    return response


# ---------------------------------------------------------------------------
# GET /api/v1/data-management/submissions  — paginated submission table
# ---------------------------------------------------------------------------

@bp.get("/submissions")
@role_required("data_manager", "collaborator", "collaborator_pii", "admin")
@limiter.limit("120 per minute")
def submissions():

    page     = max(1, request.args.get("page", 1, type=int))
    per_page = min(100, max(10, request.args.get("size", 25, type=int)))

    # Tabulator sends sort as sort[0][field] / sort[0][dir]
    sort_field = request.args.get("sort[0][field]", "va_submission_date")
    sort_dir   = request.args.get("sort[0][dir]", "desc")

    result = dm_submissions_page(
        current_user,
        page=page,
        per_page=per_page,
        **DmFilters.from_args(request.args).kwargs(),
        sort_field=sort_field,
        sort_dir=sort_dir,
    )
    return jsonify(result)


@bp.get("/submissions/export.csv")
@export_required()
@role_required("data_manager", "admin")
@limiter.limit("30 per minute")
def submissions_export_csv():
    return _serve_cached_export_csv(
        export_kind="submissions",
        filename_prefix="data-management-submissions",
        write_fn=write_dm_submissions_export_csv,
    )


@bp.get("/submissions/export-smartva-input.csv")
@export_required()
@role_required("data_manager", "admin")
@limiter.limit("30 per minute")
def submissions_export_smartva_input_csv():
    # ?for_processing=1: same rows/columns without the Excel formula guard. A
    # distinct export_kind keeps the two files apart in the export cache.
    if request.args.get("for_processing") == "1":
        return _serve_cached_export_csv(
            export_kind="smartva_input_raw",
            filename_prefix="data-management-smartva-input-raw",
            write_fn=partial(write_dm_smartva_input_export_csv, raw=True),
        )
    return _serve_cached_export_csv(
        export_kind="smartva_input",
        filename_prefix="data-management-smartva-input",
        write_fn=write_dm_smartva_input_export_csv,
    )


@bp.get("/submissions/export-smartva-results.csv")
@export_required()
@role_required("data_manager", "admin")
@limiter.limit("30 per minute")
def submissions_export_smartva_results_csv():
    return _serve_cached_export_csv(
        export_kind="smartva_results",
        filename_prefix="data-management-smartva-results",
        write_fn=_write_str_export(dm_smartva_results_export_csv),
    )


@bp.get("/submissions/export-smartva-likelihoods.csv")
@export_required()
@role_required("data_manager", "admin")
@limiter.limit("30 per minute")
def submissions_export_smartva_likelihoods_csv():
    return _serve_cached_export_csv(
        export_kind="smartva_likelihoods",
        filename_prefix="data-management-smartva-likelihoods",
        write_fn=_write_str_export(dm_smartva_likelihoods_export_csv),
    )


@bp.get("/submissions/export-coded-cod-snapshot.csv")
@export_required()
@role_required("data_manager", "admin")
@limiter.limit("30 per minute")
def submissions_export_coded_cod_snapshot_csv():
    return _serve_cached_export_csv(
        export_kind="coded_cod_snapshot",
        filename_prefix="data-management-coded-cod-snapshot",
        write_fn=_write_str_export(dm_coded_cod_snapshot_export_csv),
    )


# ---------------------------------------------------------------------------
# Export jobs: the same exports built on the Celery worker
# (docs/policy/background-jobs.md). The GET routes above stay for pinned
# older web bundles.
# ---------------------------------------------------------------------------

def _export_job_urls(job) -> dict:
    urls = {"status_url": url_for(".export_job_status", job_id=job.job_id)}
    if job.status == JOB_DONE:
        urls["download_url"] = url_for(".export_job_download", job_id=job.job_id)
    return urls


def _export_job_body(job) -> dict:
    return {
        "job_id": str(job.job_id),
        "kind": job.params.get("client_kind"),
        "status": job.status,
        "created_at": job.created_at.isoformat(),
        **_export_job_urls(job),
        **background_jobs.failure_fields(job),
    }


_SCOPE_CHANGED = ("scope_changed", "Your access changed since this export was made. Start a new export.", 409)
_EXPIRED = ("expired", "This export has expired. Start a new export.", 410)


def _download_refusal(job):
    """Why the caller cannot download the done *job* now: ``_SCOPE_CHANGED``
    when their own access differs from the one it was built under,
    ``_EXPIRED`` once its file is gone; else None. Needs the request in
    export mode (``begin_export``), as the download route is."""
    if background_jobs.access_fingerprint(current_user) != job.params.get("access"):
        return _SCOPE_CHANGED
    if background_jobs.export_download_ref(job) is None:
        return _EXPIRED
    return None


@bp.post("/submissions/export-jobs")
@export_required()
@role_required("data_manager", "admin")
@limiter.limit("30 per minute")
def start_export_job():
    """Start one filtered export as a job: ``?kind=`` plus the GET exports'
    filter query string. A still-fresh cached object answers 200 ``done``;
    otherwise the job is queued and answers 202 ``pending``."""
    client_kind = request.args.get("kind", "")
    spec = background_jobs.export_spec(client_kind)
    if spec is None:
        return api_error("Unknown export kind.", status_code=400)
    if current_app.extensions.get("celery") is None:
        return api_error("Celery is not configured.", status_code=503)
    export_kind = spec[0]
    identity = background_jobs.export_identity(export_kind, request.args, current_user)
    params = {"client_kind": client_kind, "export_kind": export_kind, **identity,
              "access": background_jobs.access_fingerprint(current_user)}

    ref = None
    if identity["scope"] is not None:
        ref = export_store.export_cache_lookup(
            export_kind=export_kind,
            user_id=current_user.user_id,
            filters=identity["cache_filters"],
            ttl_seconds=_export_cache_ttl_seconds(),
        )
    if ref is not None:
        job = background_jobs.create_job(
            kind=JOB_KIND_DM_EXPORT, user_id=current_user.user_id, params=params,
            status=JOB_DONE, export_key=ref.key,
        )
        db.session.commit()
        return jsonify(_export_job_body(job)), 200

    # A repeat click joins the job already building the same file; past
    # MAX_ACTIVE_EXPORTS one user cannot tie up the worker further.
    active = background_jobs.active_export_jobs(current_user.user_id)
    for running in active:
        if (running.params.get("client_kind") == client_kind
                and running.params.get("cache_filters") == identity["cache_filters"]):
            return jsonify(_export_job_body(running)), 202
    if len(active) >= background_jobs.MAX_ACTIVE_EXPORTS:
        return api_error("Wait for your other exports to finish, then try again.", status_code=429)

    job = background_jobs.create_job(kind=JOB_KIND_DM_EXPORT, user_id=current_user.user_id, params=params)
    db.session.commit()
    if not background_jobs.enqueue(job):
        return api_error("The export could not be queued. Try again.", status_code=503)
    return jsonify(_export_job_body(job)), 202


@bp.get("/export-jobs/<job_id>")
@role_required("data_manager", "admin")
@limiter.limit("240 per minute")
def export_job_status(job_id: str):
    """One export job of the caller's own; anyone else's is 404."""
    job = background_jobs.owned_job(job_id, current_user.user_id, JOB_KIND_DM_EXPORT)
    if job is None:
        return api_error("Export job not found.", status_code=404)
    body = _export_job_body(job)
    if job.status == JOB_DONE:
        # Answer now what the download would refuse, so a page shows a
        # readable message instead of navigating to a JSON error.
        exporting = begin_export(current_user, ("data_manager", "admin"))
        refusal = _download_refusal(job) if exporting else _SCOPE_CHANGED
        if refusal is not None:
            body.pop("download_url", None)
            body.update(status="failed", error_code=refusal[0], error=refusal[1])
    return jsonify(body)


@bp.get("/export-jobs/<job_id>/download")
@export_required()
@role_required("data_manager", "admin")
@limiter.limit("30 per minute")
def export_job_download(job_id: str):
    """The finished export, delivered as the GET exports deliver it, after
    re-checking the owner and that the caller's access scope is the one it
    was built under (409 ``scope_changed`` otherwise; 410 once expired)."""
    job = background_jobs.owned_job(job_id, current_user.user_id, JOB_KIND_DM_EXPORT)
    if job is None:
        return api_error("Export job not found.", status_code=404)
    if job.status != JOB_DONE:
        return api_error("The export is not ready.", status_code=409)
    refusal = _download_refusal(job)
    if refusal is not None:
        code, message, status = refusal
        return api_error(message, code=code, status_code=status, error_code=code)
    code, message, status = _EXPIRED
    gone = api_error(message, code=code, status_code=status, error_code=code)
    ref = background_jobs.export_download_ref(job)
    if ref is None:
        return gone
    spec = background_jobs.export_spec(job.params.get("client_kind", ""))
    prefix = spec[1] if spec else "data-management-export"
    response = _deliver_export(ref, f"{prefix}-{ref.created_at:%Y%m%d-%H%M%S}.csv", cache_status="JOB")
    return response if response is not None else gone


# ---------------------------------------------------------------------------
# GET /api/v1/data-management/kpi  — dashboard KPI counts
# ---------------------------------------------------------------------------

@bp.get("/kpi")
@role_required("data_manager", "collaborator", "collaborator_pii", "admin")
@limiter.limit("120 per minute")
def kpi():
    scope = dm_grant_scope(current_user, viewers=True)
    filters = DmFilters.from_args(request.args).kwargs(without=("search",))
    return jsonify(_cached("kpi", lambda:
        get_dm_kpi_from_mv(
            sorted(scope.project_ids),
            scope.pairs,
            unit_ids=scope.unit_subtree(),
            **filters,
        )
    ))


@bp.get("/coder-daily-stats")
@role_required("data_manager", "admin")
@limiter.limit("120 per minute")
def coder_daily_stats():
    filters = DmFilters.from_args(request.args).kwargs()
    return jsonify(
        _cached(
            "coder_daily_stats",
            lambda: dm_coder_daily_statistics(
                current_user,
                **filters,
                days=7,
            ),
        )
    )


# ---------------------------------------------------------------------------
# GET /api/v1/data-management/filter-options  — distinct filter values
# ---------------------------------------------------------------------------

@bp.get("/filter-options")
@role_required("data_manager", "collaborator", "collaborator_pii", "admin")
@limiter.limit("120 per minute")
def filter_options():
    return jsonify(dm_filter_options(current_user))


@bp.get("/submissions/<path:va_sid>/upstream-change-details")
@role_required("data_manager", "admin")
@limiter.limit("120 per minute")
def upstream_change_details(va_sid: str):
    try:
        return jsonify(dm_upstream_change_details(current_user, va_sid))
    except PermissionError as exc:
        return api_error(str(exc), status_code=403)
    except ValueError as exc:
        return api_error(str(exc), status_code=404)


# ---------------------------------------------------------------------------
# (existing endpoints below)
# ---------------------------------------------------------------------------

def _dm_syncable_forms(user) -> list[dict]:
    """``dm_scoped_forms`` narrowed to the forms ``SYNC_FORM`` allows: a
    data-manager project or pair grant, or project_pi on a tree project
    (authz ``Lens.DM_DIRECT``; a unit grant never covers a whole form)."""
    scope = dm_grant_scope(user, acting=True)
    return [
        form for form in dm_scoped_forms(user)
        if form["project_id"] in scope.project_ids
        or (form["project_id"], form["site_id"]) in scope.pairs
    ]


@bp.post("/forms/<form_id>/sync")
@role_required("data_manager", "admin")
@limiter.limit("30 per minute")
def sync_form(form_id: str):
    refused = _refusal(Action.SYNC_FORM, form_id, "You do not have access to sync this form.")
    if refused:
        return refused

    try:
        from app.tasks.sync_tasks import run_single_form_sync

        if current_app.extensions.get("celery") is None:
            return api_error("Celery is not configured.", status_code=503)

        task = run_single_form_sync.delay(
            form_id=form_id,
            triggered_by="data-manager",
            user_id=str(current_user.user_id),
        )
        return jsonify({"message": f"Sync started for form {form_id}.", "task_id": task.id}), 202
    except Exception as exc:
        log.error("sync_form failed for %s", form_id, exc_info=True)
        return api_error("Operation failed. Check server logs.", status_code=500)


@bp.post("/sync/preview")
@role_required("data_manager", "admin")
@limiter.limit("5 per minute")
def sync_preview():
    # ODK-side counts cannot be narrowed to a unit, so the preview, like the
    # form sync it previews, is for project and project_site grants only.
    if not dm_grant_scope(current_user, acting=True).has_direct:
        return api_error("Form sync requires a project or site grant.", status_code=403)

    payload = optional_object_body()
    if payload is None:
        return api_error("A JSON object is required.", status_code=400)
    project_ids = payload.get("project_ids") or []
    site_ids = payload.get("site_ids") or []
    if not all(
        isinstance(ids, list) and all(isinstance(i, str) for i in ids)
        for ids in (project_ids, site_ids)
    ):
        return api_error("project_ids and site_ids must be lists of text.", status_code=400)

    try:
        matched = filter_scoped_forms(_dm_syncable_forms(current_user), project_ids, site_ids)
        return jsonify(preview_sync(matched))
    except Exception as exc:
        log.error("sync_preview failed", exc_info=True)
        return api_error("Operation failed. Check server logs.", status_code=500)


_SYNC_RUNS_SCAN_CAP = 500


@bp.get("/sync/runs")
@role_required("data_manager", "admin")
def sync_runs():

    # Other managers' runs only on forms this user may sync: a whole-form run's
    # counts and errors span every unit of the form.
    scoped_form_ids = {f["form_id"] for f in _dm_syncable_forms(current_user)}
    runs = db.session.scalars(
        sa.select(VaSyncRun)
        .where(VaSyncRun.triggered_by == "data-manager")
        .order_by(VaSyncRun.started_at.desc())
        .limit(_SYNC_RUNS_SCAN_CAP)
    ).all()
    # Scope-filter first, then keep 25: a busy form outside this user's scope
    # must not push their own runs off the page (digitva-d92d).
    # ponytail: the scope test reads progress_log in Python, so scan at most
    # _SYNC_RUNS_SCAN_CAP recent runs; store the target form on the run to push it into SQL.
    runs = [
        run for run in runs
        if (
            run.triggered_user_id == current_user.user_id
            or sync_run_target_label(run) in scoped_form_ids
        )
    ][:25]

    return jsonify({
        "runs": [
            {
                "sync_run_id": str(run.sync_run_id),
                "target": sync_run_target_label(run),
                "started_at": run.started_at.isoformat() if run.started_at else None,
                "finished_at": run.finished_at.isoformat() if run.finished_at else None,
                "status": run.status,
                "records_added": run.records_added,
                "records_updated": run.records_updated,
                "error_message": run.error_message,
                "entries": sync_run_entries(run)[-6:],
            }
            for run in runs
        ]
    })


@bp.get("/project-site-submissions")
@role_required("data_manager", "admin")
@limiter.limit("120 per minute")
def project_site_submissions():

    timezone_name = getattr(current_user, "timezone", "Asia/Kolkata") or "Asia/Kolkata"
    scope = dm_grant_scope(current_user)
    project_ids = sorted(scope.project_ids)
    project_site_pairs = scope.pairs
    unit_ids = scope.unit_subtree()
    filters = DmFilters.from_args(request.args)
    project_filter = filters.project
    common_filters = filters.kwargs(without=("search", "project"))

    # Grouping by organization unit needs exactly one project with a tree —
    # units belong to a single project. A project with no tree (org_list_levels
    # returns nothing) keeps the site-grouped stats it always had; that is
    # what makes this opt-in rather than a behaviour change for every project.
    # docs/policy/organization-model.md. project_ids/project_site_pairs are
    # this DM's own granted scope (project-scoped and project-site-scoped
    # grants respectively, exactly as the site-grouped branch below uses
    # them) — the requested project must be inside one of the two, the same
    # authorization every other DM query in this module already applies.
    # A unit-only data manager groups by unit too, but is shown only the
    # units of their own subtree: the rest of the tree is not theirs to see.
    dm_sees_whole_project = project_filter and (
        project_filter in project_ids
        or any(pair[0] == project_filter for pair in project_site_pairs)
    )
    dm_may_see_project = dm_sees_whole_project or project_filter in scope.unit_project_ids
    if (
        request.args.get("group_by", "") == "org_unit"
        and dm_may_see_project
        and org_list_levels(project_filter)
    ):
        return jsonify({
            "group_by": "org_unit",
            "stats": get_dm_org_unit_stats_from_mv(
                project_id=project_filter,
                project_ids=project_ids,
                project_site_pairs=project_site_pairs,
                project=project_filter,
                unit_ids=None if dm_sees_whole_project else unit_ids,
                scope_unit_ids=unit_ids,
                **common_filters,
            ),
            "timezone": timezone_name,
        })

    return jsonify({
        "group_by": "site",
        "stats": get_dm_project_site_stats_from_mv(
            project_ids=project_ids,
            project_site_pairs=project_site_pairs,
            unit_ids=unit_ids,
            project=project_filter,
            **common_filters,
        ),
        "timezone": timezone_name,
    })


@bp.post("/submissions/<va_sid>/sync")
@role_required("data_manager", "admin")
@limiter.limit("30 per minute")
def sync_submission(va_sid: str):
    refused = _refusal(
        Action.SYNC_SUBMISSION, va_sid, "You do not have access to sync this submission."
    )
    if refused:
        return refused

    try:
        from app.tasks.sync_tasks import run_single_submission_sync

        if current_app.extensions.get("celery") is None:
            return api_error("Celery is not configured.", status_code=503)

        task = run_single_submission_sync.delay(
            va_sid=va_sid,
            triggered_by="data-manager",
            user_id=str(current_user.user_id),
        )
        audit_dm_submission_action(
            va_sid, "data_manager_requested_submission_refresh", operation="u"
        )
        return jsonify({"message": f"Refresh started for submission {va_sid}.", "task_id": task.id}), 202
    except Exception as exc:
        log.error("sync_submission failed for %s", va_sid, exc_info=True)
        return api_error("Operation failed. Check server logs.", status_code=500)


# ---------------------------------------------------------------------------
# POST /submissions/<sid>/accept-upstream-change
# POST /submissions/<sid>/reject-upstream-change
# POST /submissions/<sid>/cancel-revision-request
# POST /submissions/<sid>/send-back-not-codeable
# ---------------------------------------------------------------------------

@bp.post("/submissions/<va_sid>/accept-upstream-change")
@role_required("data_manager", "admin")
def accept_upstream_change(va_sid: str):
    """Accept an upstream ODK data change: clear COD artifacts and reopen coding."""
    try:
        dm_accept_upstream_change(current_user, va_sid)
        db.session.commit()
        _refresh_dm_dashboard_analytics()
    except PermissionError as exc:
        return api_error(str(exc), status_code=403)
    except ValueError as exc:
        return api_error(str(exc), status_code=400)
    except Exception as exc:
        db.session.rollback()
        log.error("accept_upstream_change failed for %s", va_sid, exc_info=True)
        return api_error("Operation failed. Check server logs.", status_code=500)

    # Fire SmartVA immediately so the submission doesn't wait for the next sweep;
    # enqueue_smartva also marks it queued for the coding page's status panel.
    queued = smartva_service.enqueue_smartva(va_sid, "data-manager-accept")

    return jsonify({
        "message": "Upstream change accepted for recoding. Submission moved to SmartVA pending.",
        "smartva_queued": queued,
    })


@bp.post("/submissions/<va_sid>/screening-pass")
@role_required("data_manager", "admin")
def screening_pass(va_sid: str):
    """Pass a screening-pending submission into SmartVA processing."""
    try:
        dm_screening_pass(current_user, va_sid)
        db.session.commit()
        return jsonify({"message": "Screening passed. Submission moved to SmartVA pending."})
    except PermissionError as exc:
        return api_error(str(exc), status_code=403)
    except ValueError as exc:
        return api_error(str(exc), status_code=400)
    except Exception as exc:
        db.session.rollback()
        log.error("screening_pass failed for %s", va_sid, exc_info=True)
        return api_error("Operation failed. Check server logs.", status_code=500)


@bp.get("/collection-holds")
@role_required("data_manager", "admin")
def collection_holds():
    """Interviews held outside the collection period (``status=held``, the
    default) or rejected, in the caller's data-manager scope; keyset paged
    (``limit`` <= 200, ``cursor``), optional ``project_id`` / ``site_id``."""
    try:
        page = collection_hold.list_held(
            current_user, status=request.args.get("status") or collection_hold.HELD,
            project_id=request.args.get("project_id") or None, site_id=request.args.get("site_id") or None,
            limit=request.args.get("limit"), cursor=request.args.get("cursor"),
        )
    except ValueError as exc:
        return api_error(str(exc), status_code=400)
    return jsonify(page)


@bp.post("/submissions/<va_sid>/collection-hold/<action>")
@role_required("data_manager", "admin")
def collection_hold_decide(va_sid: str, action: str):
    """``release`` (enter coding now) or ``reject`` (stay out; data kept) a
    held interview, with an optional ``note`` (audited)."""
    if action not in ("release", "reject"):
        return api_error("Not found.", status_code=404)
    body = request.get_json(silent=True)
    note = body.get("note") if isinstance(body, dict) else None
    try:
        collection_hold.decide(current_user, va_sid, action, note)
        db.session.commit()
    except (SubmissionNotFound, NotPermitted):
        db.session.rollback()
        raise
    except PermissionError as exc:
        db.session.rollback()
        return api_error(str(exc), status_code=403)
    except ValueError as exc:
        db.session.rollback()
        return api_error(str(exc), status_code=400)
    except LookupError as exc:
        db.session.rollback()
        return api_error(str(exc), status_code=409)
    dm_dashboard_cache.bump()
    return jsonify({"va_sid": va_sid, "collection_hold": "released" if action == "release" else "rejected"})


@bp.post("/submissions/<va_sid>/screening-reject")
@role_required("data_manager", "admin")
def screening_reject(va_sid: str):
    """Reject a screening-pending submission before SmartVA/coding."""
    try:
        dm_screening_reject(current_user, va_sid)
        db.session.commit()
        return jsonify({"message": "Screening rejected. Submission marked not codeable."})
    except PermissionError as exc:
        return api_error(str(exc), status_code=403)
    except ValueError as exc:
        return api_error(str(exc), status_code=400)
    except Exception as exc:
        db.session.rollback()
        log.error("screening_reject failed for %s", va_sid, exc_info=True)
        return api_error("Operation failed. Check server logs.", status_code=500)


@bp.post("/submissions/<va_sid>/reject-upstream-change")
@role_required("data_manager", "admin")
def reject_upstream_change(va_sid: str):
    """Keep the current ICD decision while adopting the latest upstream ODK data."""
    try:
        cancelled_to = dm_reject_upstream_change(current_user, va_sid)
        db.session.commit()
        _refresh_dm_dashboard_analytics()
        if cancelled_to is not None:
            # A send-back or reopen carries no ODK data: rejecting it cancels it.
            return jsonify({
                "message": f"Revision request cancelled; the case returned to {cancelled_to}.",
                "previous_state": cancelled_to,
            })
        return jsonify({
            "message": (
                "Latest upstream ODK data adopted. Current finalized ICD decision kept."
            )
        })
    except PermissionError as exc:
        return api_error(str(exc), status_code=403)
    except ValueError as exc:
        return api_error(str(exc), status_code=400)
    except Exception as exc:
        db.session.rollback()
        log.error("reject_upstream_change failed for %s", va_sid, exc_info=True)
        return api_error("Operation failed. Check server logs.", status_code=500)


@bp.post("/submissions/<va_sid>/cancel-revision-request")
@role_required("data_manager", "admin")
def cancel_revision_request(va_sid: str):
    """Cancel an open send-back or reopen; the case returns to the state it left."""
    try:
        returned_to = dm_cancel_revision_request(current_user, va_sid)
        db.session.commit()
        _refresh_dm_dashboard_analytics()
        return jsonify({
            "message": f"Revision request cancelled; the case returned to {returned_to}.",
            "previous_state": returned_to,
        })
    except (SubmissionNotFound, NotPermitted):
        raise
    except PermissionError as exc:
        return api_error(str(exc), "forbidden", 403)
    except ValueError as exc:
        return api_error(str(exc), "not_cancellable", 400)
    except Exception:
        db.session.rollback()
        log.error("cancel_revision_request failed for %s", va_sid, exc_info=True)
        return api_error("Operation failed. Check server logs.", "server_error", 500)


@bp.post("/submissions/<va_sid>/send-back-not-codeable")
@role_required("data_manager", "admin")
def send_back_not_codeable_route(va_sid: str):
    """Send a Not codeable web or device interview back to its interviewer
    for correction (docs/policy/interview-revisions.md, "Data manager sends a
    Not codeable case back"). Body: ``reason_code`` (a send-back code). 200
    ``{va_sid, workflow_state, reason_code}``: the state stays Not codeable.
    404 an unknown submission; 403 out of the caller's triage scope or no
    triage grant; 409 ``not_web_submission`` / ``case_closed`` (duplicate,
    cancelled or consent-withdrawn case) / ``wrong_state``; 422
    ``invalid_reason``."""
    try:
        reply = send_back_not_codeable(current_user, va_sid, reason_code=parse_body().get("reason_code"))
        db.session.commit()
    except WebIntakeError as exc:
        db.session.rollback()
        return intake_error(exc)
    _refresh_dm_dashboard_analytics()
    return jsonify(reply)


# ---------------------------------------------------------------------------
# Organization routing: the unrouted queue
#
# A health-system project's submissions are attributed to an organization unit
# from the payload's org_<level_code>_code fields at sync time. Submissions
# that nothing in the payload resolved land here: either unrouted entirely, or
# sitting on the ODK mapping's fallback unit rather than their own. A data
# manager pins the right unit by hand, and that pin outranks later syncs.
# Every data manager of a tree project (any scope, the In-charge and the
# project_pi included) sees the project's unrouted cases and pins them into
# their own subtree; a fallback-routed case is theirs when it sits inside
# what they manage. Policy: docs/policy/organization-model.md, design
# .tasks/digitva-0wc-design.md section 2.3.
# ---------------------------------------------------------------------------

@bp.get("/submissions/unrouted")
@role_required("data_manager", "admin")
@limiter.limit("120 per minute")
def unrouted_submissions():
    """Submissions in the DM's scope that are not attributed to their own unit.

    ``include=fallback`` (the default) also lists submissions sitting on their
    ODK mapping's fallback unit; ``include=unrouted`` lists only the ones with
    no unit at all. Unrouted cases: authz ``LIST_UNROUTED`` (every DM of the
    project; admin, tree projects only). Fallback cases are routed, so they
    follow ``ROUTE_PIN``: the ones the user may pin.
    """
    include = (request.args.get("include") or "fallback").strip().lower()
    if include not in {"fallback", "unrouted"}:
        return api_error("include must be 'fallback' or 'unrouted'.", status_code=400)
    return jsonify(dm_unrouted_submissions(
        current_user, include=include, project_id=(request.args.get("project") or "").strip(),
    ))


@bp.post("/submissions/<path:va_sid>/org-unit")
@role_required("data_manager")
def set_submission_org_unit(va_sid: str):
    """Pin a submission to an organization unit, or clear an existing pin.

    Body ``{"org_unit_id": "<uuid>"}`` pins; ``{"org_unit_id": null}`` clears
    the pin so the next sync routes the submission from its payload again.
    """
    from app.services.organization_service import OrganizationError

    refused = _refusal(Action.ROUTE_PIN, va_sid, "You do not have access to this submission.")
    if refused:
        return refused

    payload = optional_object_body()
    if payload is None:
        return api_error("A JSON object is required.", status_code=400)
    raw_unit_id = payload.get("org_unit_id")
    # The target unit is checked on its own (authz ROUTE_PIN on a unit): a
    # project or pair grant pins anywhere in the project; a unit data
    # manager or In-charge only inside their own subtree, so a death is
    # never moved out of their area into someone else's. Clearing a pin
    # needs only the submission check above.
    if raw_unit_id not in (None, ""):
        try:
            target_unit_id = uuid.UUID(str(raw_unit_id))
        except ValueError:
            return api_error("Invalid org_unit_id.", status_code=400)
        if not can(current_user, Action.ROUTE_PIN, ("unit", target_unit_id)):
            return api_error("You may pin only to a unit inside your area.", status_code=403)

    try:
        submission, action, message, unit_code = dm_set_submission_org_unit(
            current_user, va_sid, raw_unit_id
        )
    except OrganizationError as exc:
        return api_error(str(exc), status_code=400)

    audit_dm_submission_action(va_sid, action, operation="u")
    db.session.commit()
    return jsonify({
        "va_sid": va_sid,
        "org_unit_id": str(submission.org_unit_id) if submission.org_unit_id else None,
        "unit_code": unit_code,
        "resolution": submission.org_unit_resolution,
        "message": message,
    })
