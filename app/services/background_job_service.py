"""Long data-management exports and the roster members import on the worker.

Policy: docs/policy/background-jobs.md. A request only inserts a
``va_background_jobs`` row and queues ``run_background_job(job_id)``; the
worker claims the row once (``pending`` -> ``running``) and does the work
inside a replayed request context as the user who started it, so
``current_user``, their timezone and the training scope (``exclude`` inside a
request, no filter at all outside one) are what the synchronous route used.

Logs carry job ids, kinds and counts only: never rows, filters or messages
from the database (an IntegrityError's text can hold an email address).
"""

from __future__ import annotations

import hashlib
import json
import logging
import uuid
from contextlib import contextmanager
from datetime import UTC, datetime, timedelta
from functools import partial

import sqlalchemy as sa
from flask import current_app, g
from flask_login import login_user

from app import db
from app.models import VaUsers
from app.models.va_background_jobs import (
    JOB_DONE,
    JOB_FAILED,
    JOB_KIND_DM_EXPORT,
    JOB_KIND_MEMBERS_IMPORT,
    JOB_PENDING,
    JOB_RUNNING,
    VaBackgroundJob,
)
from app.services import export_store_service as export_store

log = logging.getLogger(__name__)

#: A ``running`` job older than this is dead: the task's hard limit is 20 min.
STALE_AFTER = timedelta(minutes=30)
GENERIC_FAILURE = "The job failed. Try again."
STALE_FAILURE = "The job was interrupted. Try again."

#: The roles of the export routes' ``role_required`` (``begin_export`` reads them).
EXPORT_ROLES = ("data_manager", "admin")

# SmartVA reads these files directly; a BOM would corrupt its first header.
NO_BOM_EXPORT_KINDS = frozenset({"smartva_input", "smartva_input_raw"})


class JobFailed(Exception):
    """End the job as ``failed`` with a code, a user-facing message and,
    for a refused import, its rows and counts."""

    def __init__(self, code: str, message: str, result: dict | None = None):
        super().__init__(code)
        self.code = code
        self.message = message
        self.result = result


# ---------------------------------------------------------------------------
# Export identity (shared with the synchronous export routes)
# ---------------------------------------------------------------------------

def write_str_export(export_csv_fn):
    """Adapt a ``-> str`` export to the ``(out, user, **filters)`` writer shape."""
    def write(out, user, **filters):
        out.write(export_csv_fn(user, **filters))
    return write


def export_spec(client_kind: str):
    """``(export_kind, filename_prefix, write_fn)`` for a job's ``kind``, or
    None for an unknown one. The same choices as the synchronous routes:
    ``smartva_input_raw`` is ``?for_processing=1`` (no formula guard).
    Resolved per call so a test patch on the service writer is seen."""
    from app.services import data_management_service as dms

    specs = {
        "data": ("submissions", "data-management-submissions", dms.write_dm_submissions_export_csv),
        "smartva_input": ("smartva_input", "data-management-smartva-input",
                          dms.write_dm_smartva_input_export_csv),
        "smartva_input_raw": ("smartva_input_raw", "data-management-smartva-input-raw",
                              partial(dms.write_dm_smartva_input_export_csv, raw=True)),
        "smartva_results": ("smartva_results", "data-management-smartva-results",
                            write_str_export(dms.dm_smartva_results_export_csv)),
        "smartva_likelihoods": ("smartva_likelihoods", "data-management-smartva-likelihoods",
                                write_str_export(dms.dm_smartva_likelihoods_export_csv)),
        "coded_cod_snapshot": ("coded_cod_snapshot", "data-management-coded-cod-snapshot",
                               write_str_export(dms.dm_coded_cod_snapshot_export_csv)),
    }
    return specs.get(client_kind)


def _access_projection(user) -> list:
    """*user*'s access projection: grants, PII reach and the request's
    training scope, in a canonical order."""
    from app.services import training_scope
    from app.services.authz import grant_cache
    from app.services.authz.grants import resolve_grants
    from app.services.viewer_pii_service import pii_scope

    grants = resolve_grants(user)
    encoded = json.loads(grant_cache.encode(grants))
    encoded["grants"] = sorted(encoded["grants"], key=lambda item: json.dumps(item))
    encoded["projects"] = sorted(encoded["projects"], key=lambda item: json.dumps(item))
    pii = pii_scope(user, _grants=grants)
    return [
        encoded, pii.everywhere, sorted(pii.project_ids),
        training_scope.current(), training_scope.training_project_id(),
    ]


def _digest(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def scope_fingerprint(user) -> str | None:
    """The export cache's scope key: the access projection under the global
    grant version, or None if it cannot be versioned. Any grant change
    anywhere changes it, which is right for a cache and too strict for an
    authorization check (``access_fingerprint``)."""
    from app.services.authz import grant_cache

    version = grant_cache.global_version()
    if not version:
        return None
    return _digest([version, *_access_projection(user)])


def access_fingerprint(user) -> str:
    """*user*'s own access projection, unversioned: changes only when what
    this user may see changes. The export download compares it with the one
    the file was built under."""
    return _digest(_access_projection(user))


def export_identity(export_kind: str, args, user) -> dict:
    """What one export is built from and cached under, for this request:
    ``filters`` (the writer's keywords), ``bom``, ``scope``, ``timezone`` and
    ``cache_filters`` (``export_store.export_cache_filters``). The
    synchronous route and the job start both call this, so they share
    cached objects."""
    from app.services.data_management_service import DmFilters
    from app.utils import va_user_timezone_name

    filters = DmFilters.from_args(args).kwargs()
    bom = export_kind not in NO_BOM_EXPORT_KINDS
    scope = scope_fingerprint(user)
    timezone_name = va_user_timezone_name(user)
    return {
        "filters": filters,
        "bom": bom,
        "scope": scope,
        "timezone": timezone_name,
        "cache_filters": export_store.export_cache_filters(
            filters, timezone_name=timezone_name, scope=scope, bom=bom,
        ),
    }


# ---------------------------------------------------------------------------
# Start (request side)
# ---------------------------------------------------------------------------

def create_job(*, kind: str, user_id, params: dict, payload=None, status: str = JOB_PENDING,
               export_key: str | None = None) -> VaBackgroundJob:
    """Add one job row to the session (the caller commits)."""
    now = datetime.now(UTC)
    job = VaBackgroundJob(
        job_id=uuid.uuid4(), kind=kind, user_id=user_id, status=status, params=params,
        payload=sa.null() if payload is None else payload, export_key=export_key, created_at=now,
        started_at=now if status == JOB_DONE else None,
        finished_at=now if status == JOB_DONE else None,
    )
    db.session.add(job)
    return job


def enqueue(job: VaBackgroundJob) -> bool:
    """Queue the committed *job*. On a broker failure the job is failed and
    its payload cleared at once, so no parsed rows wait for retention."""
    from app.tasks.background_job_tasks import run_background_job

    try:
        run_background_job.delay(str(job.job_id))
    except Exception as exc:  # noqa: BLE001 - any broker error answers 503
        log.error("background job enqueue failed | job=%s kind=%s error=%s",
                  job.job_id, job.kind, type(exc).__name__)
        _finish(job.job_id, JOB_FAILED, error_code="enqueue_failed", error_message=GENERIC_FAILURE)
        return False
    return True


#: Exports one user may have pending or running at once.
MAX_ACTIVE_EXPORTS = 3


def active_export_jobs(user_id) -> list[VaBackgroundJob]:
    """*user_id*'s pending or running export jobs younger than ``STALE_AFTER``
    (bounded by the (user_id, created_at) index)."""
    return list(db.session.scalars(
        sa.select(VaBackgroundJob).where(
            VaBackgroundJob.user_id == user_id,
            VaBackgroundJob.kind == JOB_KIND_DM_EXPORT,
            VaBackgroundJob.status.in_((JOB_PENDING, JOB_RUNNING)),
            VaBackgroundJob.created_at >= datetime.now(UTC) - STALE_AFTER,
        )
    ))


def owned_job(job_id: str, user_id, kind: str) -> VaBackgroundJob | None:
    """The job *job_id* of *kind* started by *user_id*, else None (a
    malformed id included): any other caller gets the same 404."""
    try:
        parsed = uuid.UUID(str(job_id))
    except ValueError:
        return None
    job = db.session.get(VaBackgroundJob, parsed)
    if job is None or job.kind != kind or job.user_id != user_id:
        return None
    return job


# ---------------------------------------------------------------------------
# Run (worker side)
# ---------------------------------------------------------------------------

def run_job(job_id: str) -> str | None:
    """Claim and run one job; return its final status, or None when another
    delivery already claimed it (or it does not exist). The work's own
    failures end the job ``failed``; only a database outage escapes."""
    try:
        parsed = uuid.UUID(str(job_id))
    except ValueError:
        return None
    claimed = db.session.execute(
        sa.update(VaBackgroundJob)
        .where(VaBackgroundJob.job_id == parsed, VaBackgroundJob.status == JOB_PENDING)
        .values(status=JOB_RUNNING, started_at=datetime.now(UTC))
    ).rowcount
    db.session.commit()
    if not claimed:
        log.info("background job not claimed | job=%s", parsed)
        return None

    job = db.session.get(VaBackgroundJob, parsed)
    kind = job.kind
    try:
        user = db.session.get(VaUsers, job.user_id)
        if user is None:  # an inactive account is refused by login_user in _as_user
            raise JobFailed("forbidden", "Your account can no longer run this job.")
        if kind == JOB_KIND_DM_EXPORT:
            values = _run_export(job, user)
        elif kind == JOB_KIND_MEMBERS_IMPORT:
            values = _run_members_import(job, user)
        else:
            raise JobFailed("failed", GENERIC_FAILURE)
    except JobFailed as exc:
        db.session.rollback()
        log.info("background job refused | job=%s kind=%s code=%s", parsed, kind, exc.code)
        _finish(parsed, JOB_FAILED, error_code=exc.code, error_message=exc.message, result=exc.result)
        return JOB_FAILED
    except BaseException as exc:  # noqa: BLE001 - soft time limit included; the row must end
        db.session.rollback()
        log.error("background job failed | job=%s kind=%s error=%s", parsed, kind, type(exc).__name__)
        _finish(parsed, JOB_FAILED, error_code="failed", error_message=GENERIC_FAILURE)
        if not isinstance(exc, Exception):
            raise
        return JOB_FAILED
    _finish(parsed, JOB_DONE, **values)
    log.info("background job done | job=%s kind=%s", parsed, kind)
    return JOB_DONE


def _finish(job_id, status: str, *, error_code=None, error_message=None, result=None,
            export_key=None, params=None) -> None:
    """End one job: status, finish time, outcome; the payload always cleared.
    *params* replaces the stored params (an export's build-time scope)."""
    extra = {} if params is None else {"params": params}
    db.session.execute(
        sa.update(VaBackgroundJob)
        .where(VaBackgroundJob.job_id == job_id)
        .values(
            **extra,
            status=status,
            finished_at=datetime.now(UTC),
            payload=sa.null(),
            result=sa.null() if result is None else result,
            export_key=export_key,
            error_code=error_code,
            error_message=error_message,
        )
    )
    db.session.commit()


@contextmanager
def _as_user(user, path: str, *, remote_addr=None):
    """A POST request context for *path* with *user* signed in, as the route had
    (POST so a guard that checks writes, like the roster guard, checks them).

    No ``before_request`` hook runs, so the training scope stays the request
    default, ``exclude``. The app context (and its database session) is the
    caller's; only the signed-in user cached on ``g`` is dropped afterwards.
    """
    with current_app.test_request_context(
        path, method="POST",
        environ_base={"REMOTE_ADDR": remote_addr or ""},
    ):
        try:
            if not login_user(user):
                raise JobFailed("forbidden", "Your account can no longer run this job.")
            yield
        finally:
            g.pop("_login_user", None)


def _run_export(job: VaBackgroundJob, user) -> dict:
    """Build and store one export as *user*; the values that end the job."""
    from flask_login import current_user

    params = job.params
    spec = export_spec(params["client_kind"])
    if spec is None:
        raise JobFailed("failed", GENERIC_FAILURE)
    export_kind, _prefix, write_fn = spec
    with _as_user(user, "/api/v1/data-management/submissions/export-jobs"):
        from app.services.authz.grants import begin_export
        from app.utils import va_user_timezone_name

        # What @export_required did for the start request: export mode narrows
        # a mentoring-institute member's rows (and so the scope fingerprint).
        if not begin_export(current_user, EXPORT_ROLES):
            raise JobFailed("forbidden", "Your account can no longer run this export.")
        # Built and stored under the access the user has now, not at start:
        # any grant change anywhere bumps the version, so failing on a
        # mismatch would fail exports on a busy server. The download then
        # checks the caller's access against this build-time scope.
        scope = scope_fingerprint(current_user)
        access = access_fingerprint(current_user)
        timezone_name = va_user_timezone_name(current_user)
        cache_filters = export_store.export_cache_filters(
            params["filters"], timezone_name=timezone_name, scope=scope, bom=params["bom"],
        )
        csv_file = export_store.build_export_file(write_fn, current_user, params["filters"])
        try:
            ref = export_store.store_export(
                export_kind=export_kind,
                user_id=current_user.user_id,
                filters=cache_filters,
                csv_file=csv_file,
                bom=params["bom"],
            )
        finally:
            csv_file.close()
    if ref is None:
        raise JobFailed("store_failed", "The export could not be saved. Try again.")
    return {"export_key": ref.key,
            "params": {**params, "scope": scope, "access": access, "timezone": timezone_name,
                       "cache_filters": cache_filters}}


def _run_members_import(job: VaBackgroundJob, user) -> dict:
    """Preview or apply the stored rows as *user*, after the roster guard."""
    from flask_login import current_user

    from app.services import project_user_import_service as user_import

    params = job.params
    project_id = params["project_id"]
    rows = job.payload or []
    with _as_user(user, f"/admin/api/projects/{project_id}/users-grid/members/import",
                  remote_addr=params.get("request_ip")):
        refusal = user_import.roster_write_refusal(current_user, project_id)
        if refusal is not None:
            raise JobFailed("forbidden", refusal[0])
        try:
            result = user_import.run_members_import(
                project_id, rows, actor=current_user, dry_run=params["dry_run"],
                reactivate_rows=set(params.get("reactivate_rows") or ()),
                request_ip=params.get("request_ip"),
            )
        except user_import.MembersImportRefused as exc:
            raise JobFailed("refused_rows", str(exc), {"rows": exc.rows, "counts": exc.counts}) from None
        except user_import.ProjectUserImportError as exc:
            raise JobFailed("invalid", str(exc)) from None
        except sa.exc.IntegrityError:
            raise JobFailed("conflict", "Another change touched these accounts; preview the file again.") from None
    return {"result": result}


# ---------------------------------------------------------------------------
# Status bodies
# ---------------------------------------------------------------------------

def failure_fields(job: VaBackgroundJob) -> dict:
    """``error_code`` and ``error`` of a failed job, else nothing."""
    if job.status != JOB_FAILED:
        return {}
    return {"error_code": job.error_code or "failed", "error": job.error_message or GENERIC_FAILURE}


def export_download_ref(job: VaBackgroundJob):
    """The stored object of a done export job, or None once it has expired."""
    ref = export_store.export_ref_for_key(job.export_key or "")
    if ref is None or ref.expires_at <= datetime.now(UTC):
        return None
    return ref


# ---------------------------------------------------------------------------
# Housekeeping
# ---------------------------------------------------------------------------

def fail_stale_jobs() -> int:
    """Mark ``running`` jobs started, and ``pending`` jobs created, longer
    than ``STALE_AFTER`` ago failed (``stale``) and clear their payload, so
    parsed import rows never wait for retention. Called on worker startup.
    A late message for a swept job finds it claimed and does nothing. Never
    raises."""
    cutoff = datetime.now(UTC) - STALE_AFTER
    try:
        count = db.session.execute(
            sa.update(VaBackgroundJob)
            .where(sa.or_(
                sa.and_(VaBackgroundJob.status == JOB_RUNNING, VaBackgroundJob.started_at < cutoff),
                sa.and_(VaBackgroundJob.status == JOB_PENDING, VaBackgroundJob.created_at < cutoff),
            ))
            .values(status=JOB_FAILED, finished_at=datetime.now(UTC), payload=sa.null(),
                    error_code="stale", error_message=STALE_FAILURE)
        ).rowcount
        db.session.commit()
    except Exception as exc:  # noqa: BLE001 - startup housekeeping must not stop the worker
        log.warning("Could not clean up stale background jobs: %s", type(exc).__name__)
        db.session.rollback()
        return 0
    if count:
        log.warning("Cleaned up %d stale background job(s).", count)
    return count


def delete_expired_jobs() -> int:
    """Delete job rows older than the export retention window."""
    cutoff = datetime.now(UTC) - timedelta(hours=export_store.export_retention_hours())
    count = db.session.execute(
        sa.delete(VaBackgroundJob).where(VaBackgroundJob.created_at < cutoff)
    ).rowcount
    db.session.commit()
    return count
