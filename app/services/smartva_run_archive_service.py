"""Archival of SmartVA run directories to the DigitVA object store.

A SmartVA run directory is a *working* area: the SmartVA CLI is a binary that
needs real files on real disk while it runs, and ``smartva_service`` copies the
finished workspace to ``APP_SMARTVA_RUNS/<project>/<form>/<run-uuid>/`` so an
operator can inspect what the binary saw. Nothing in the app reads it after
that — every figure DigitVA shows comes from ``va_smartva_run_outputs`` and
``va_smartva_results`` — which is exactly what makes the directory safe to move
off the VM.

So it is moved. With ``ATTACHMENT_STORE=s3`` a completed run is uploaded to the
same private bucket the attachments use, under
``smartva_runs/<project_id>/<form_id>/<form_run_id>/<relative path>``, verified
against a single listing of that prefix, and only then removed from disk (after
``SMARTVA_RUNS_KEEP_LOCAL_DAYS``, default 0). On the local store nothing
happens at all: runs stay where they are, exactly as before.

These files carry full VA payloads. They are PHI. The bucket is private, every
object is written with SSE and ``no-store``, and — unlike attachments — a
SmartVA run object is **never presigned and never served to a browser**. The
only way back to one is an operator with bucket credentials.

Policy baseline: ``docs/policy/smartva-generation-policy.md``.
"""

from __future__ import annotations

import logging
import os
import shutil
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta, timezone

import sqlalchemy as sa

from app import db
from app.models import VaSmartvaFormRun
from app.services.attachment_store import (
    DEFAULT_CONTENT_TYPE,
    AttachmentStoreError,
    get_attachment_store,
)
from config import ATTACHMENT_STORE_S3

log = logging.getLogger(__name__)

# Key prefix inside the store. Sits beside the attachment keys in the same
# bucket, which is what lets the existing digitva-s3 IAM user cover both.
ARCHIVE_KEY_ROOT = "smartva_runs/"

# Rows walked per page by the backlog sweep. Keyset-paginated on the primary
# key so a long sweep never holds a large result set or a long transaction.
ARCHIVE_PAGE_SIZE = 50

# Content types SmartVA actually produces. Anything else is stored as opaque
# bytes rather than guessed at.
_CONTENT_TYPES = {
    ".csv": "text/csv",
    ".txt": "text/plain",
    ".log": "text/plain",
    ".json": "application/json",
    ".png": "image/png",
    ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
}

# Short failure categories written to ``archive_error_code``. Never a path, a
# key, a bucket name or a message from the transport.
ERROR_STORE_UNAVAILABLE = "store_unavailable"
ERROR_WALK_FAILED = "walk_failed"
ERROR_UPLOAD_FAILED = "upload_failed"
ERROR_VERIFY_MISMATCH = "verify_mismatch"
ERROR_LOCAL_DELETE_FAILED = "local_delete_failed"
# A CSV in the run still holds a cell the PII scrub would blank (or could not
# be read to prove it does not): nothing is uploaded until the scrub has run.
ERROR_UNSCRUBBED = "unscrubbed"
# The run directory resolves outside the runs roots, or is a symlink: it is
# neither uploaded nor deleted.
ERROR_PATH_OUTSIDE_ROOT = "path_outside_root"


@dataclass(frozen=True)
class ArchiveOutcome:
    """What one ``archive_form_run`` call did. Counts only, no paths."""

    form_run_id: str
    state: str
    file_count: int
    archived_bytes: int
    key_prefix: str | None
    error_code: str | None
    local_deleted: bool

    @property
    def ok(self) -> bool:
        return self.state != VaSmartvaFormRun.ARCHIVE_STATE_FAILED


def content_type_for(relpath: str) -> str:
    """The MIME one archived run file is stored under, by extension."""
    return _CONTENT_TYPES.get(os.path.splitext(relpath)[1].lower(), DEFAULT_CONTENT_TYPE)


def archive_key_prefix_for(form_run: VaSmartvaFormRun) -> str:
    """``smartva_runs/<project_id>/<form_id>/<form_run_id>/``, store-relative."""
    return (
        f"{ARCHIVE_KEY_ROOT}{form_run.project_id}/"
        f"{form_run.form_id}/{form_run.form_run_id}/"
    )


def archiving_enabled() -> bool:
    """True only on the S3 store. The local store archives nothing, ever."""
    return get_attachment_store().name == ATTACHMENT_STORE_S3


def archive_form_run(
    form_run: VaSmartvaFormRun,
    *,
    delete_local: bool = True,
    sealed: frozenset[str] | None = None,
) -> ArchiveOutcome:
    """Archive one completed run directory and record the result on the row.

    Idempotent and resumable: an object already present with the local file's
    size and MD5 (its single-part ETag) is kept rather than re-uploaded, so
    re-running after a partial failure costs one LIST plus the files that are
    genuinely missing or different. Safe to
    call on a run that is already archived — it becomes the retention sweep
    that removes the local copy once ``SMARTVA_RUNS_KEEP_LOCAL_DAYS`` has
    passed.

    ``delete_local`` is the caller's *permission* to remove the directory, not
    an instruction: the keep-days window still has to have elapsed. Nothing is
    ever deleted unless every file is confirmed in the store first, and any
    failure leaves the directory alone and records ``failed``. Two refusals
    come before any upload: a directory outside the runs roots (or a symlink)
    is ``path_outside_root``, and a run whose CSVs still hold a cell the PII
    scrub would blank is ``unscrubbed``.

    ``sealed`` is ``sealed_field_ids()`` of the run's form type, the set the
    run's input prep dropped (``sealed_for_form``); a sweep passes it per form
    so it is not resolved again per run. Returns an ``ArchiveOutcome``; raises
    nothing the caller has to handle.
    """
    from app.services.smartva_service import resolve_form_run_disk_path

    if not archiving_enabled():
        return _outcome(form_run, VaSmartvaFormRun.ARCHIVE_STATE_LOCAL)

    run_dir = resolve_form_run_disk_path(form_run.disk_path)
    if not run_dir:
        return _record_absent(form_run)
    if not _inside_runs_root(run_dir):
        log.warning(
            "smartva archive: run directory outside the runs root for form=%s",
            form_run.form_id,
        )
        return _record_failure(form_run, ERROR_PATH_OUTSIDE_ROOT)
    if not os.path.isdir(run_dir):
        return _record_absent(form_run)
    # Contained and not a link, so the real path is the same directory; using
    # it means the walk and the rmtree act on what was checked.
    run_dir = os.path.realpath(run_dir)

    try:
        files = _walk_run_dir(run_dir)
    except OSError as exc:
        # The class only: an OSError message carries the path.
        log.warning(
            "smartva archive: could not read a run directory (%s)",
            type(exc).__name__,
        )
        return _record_failure(form_run, ERROR_WALK_FAILED)

    if not files:
        return _record_absent(form_run)

    if sealed is None:
        sealed = sealed_for_form(form_run.form_id)
    if _holds_unscrubbed_cells(files, sealed):
        log.warning(
            "smartva archive: run for form=%s holds unscrubbed cells; nothing "
            "uploaded (run `flask smartva scrub-runs --apply`)",
            form_run.form_id,
        )
        return _record_failure(form_run, ERROR_UNSCRUBBED)

    key_prefix = archive_key_prefix_for(form_run)
    store = get_attachment_store()
    md5s: dict[str, str] = {}

    try:
        present = _existing_objects(store, key_prefix)
        for relpath, abspath, size in files:
            if _stored_matches(store, key_prefix, present, md5s, relpath, abspath, size):
                continue
            store.put_key(
                f"{key_prefix}{relpath}",
                abspath,
                content_type=content_type_for(relpath),
            )
        missing = _verify(store, key_prefix, files, md5s)
    except AttachmentStoreError:
        log.warning(
            "smartva archive: store write failed for form=%s", form_run.form_id
        )
        return _record_failure(form_run, ERROR_UPLOAD_FAILED)
    except Exception as exc:  # noqa: BLE001 - recorded on the row
        # The class only: a transport message can carry the bucket or a key.
        log.warning("smartva archive: store error (%s)", type(exc).__name__)
        return _record_failure(form_run, ERROR_STORE_UNAVAILABLE)

    if missing:
        log.warning(
            "smartva archive: %d file(s) unverified for form=%s",
            missing,
            form_run.form_id,
        )
        return _record_failure(form_run, ERROR_VERIFY_MISMATCH)

    file_count = len(files)
    total_bytes = sum(size for _relpath, _abspath, size in files)
    local_deleted = False
    if delete_local and _keep_window_elapsed(form_run):
        try:
            shutil.rmtree(run_dir)
            local_deleted = True
        except OSError as exc:
            log.warning(
                "smartva archive: verified archive but could not remove the local "
                "run directory for form=%s (%s)",
                form_run.form_id,
                type(exc).__name__,
            )
            _record_state(
                form_run,
                VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED,
                key_prefix=key_prefix,
                file_count=file_count,
                archived_bytes=total_bytes,
                error_code=ERROR_LOCAL_DELETE_FAILED,
            )
            return _outcome(
                form_run,
                VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED,
                file_count=file_count,
                archived_bytes=total_bytes,
                key_prefix=key_prefix,
                error_code=ERROR_LOCAL_DELETE_FAILED,
            )

    _record_state(
        form_run,
        VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED,
        key_prefix=key_prefix,
        file_count=file_count,
        archived_bytes=total_bytes,
        error_code=None,
        clear_disk_path=local_deleted,
    )
    return _outcome(
        form_run,
        VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED,
        file_count=file_count,
        archived_bytes=total_bytes,
        key_prefix=key_prefix,
        local_deleted=local_deleted,
    )


def archive_run_backlog(
    *,
    form_id: str | None = None,
    dry_run: bool = False,
    limit: int = 0,
    delete_local: bool = False,
    on_progress=None,
) -> dict:
    """Archive the run directories that are still only on this VM.

    Idempotent and resumable: candidates are the rows that are not yet
    ``archived``, plus archived rows whose local copy is still on disk waiting
    out the keep-days window. The ids are taken once (never-archived first,
    ``failed`` retries last), then worked a page of rows at a time and
    committed per page so an interrupted sweep keeps everything it finished.

    ``on_progress`` is called with a counts-only message after each page, so a
    CLI or a Celery task can report without this function knowing about either.
    """
    counts = {
        "scanned": 0,
        "archived": 0,
        "would_archive": 0,
        "absent": 0,
        "deleted_local": 0,
        "failed": 0,
    }
    failures: list[str] = []

    if not archiving_enabled():
        counts["store"] = get_attachment_store().name
        return {**counts, "failures": failures, "skipped_local_store": True}

    ids = _candidate_ids(form_id, limit)
    sealed_by_form: dict[str, frozenset[str]] = {}
    for start in range(0, len(ids), ARCHIVE_PAGE_SIZE):
        rows = _load_runs(ids[start:start + ARCHIVE_PAGE_SIZE])
        counts["scanned"] += len(rows)

        if dry_run:
            counts["would_archive"] += len(rows)
        else:
            for form_run in rows:
                if form_run.form_id not in sealed_by_form:
                    sealed_by_form[form_run.form_id] = sealed_for_form(
                        form_run.form_id
                    )
                outcome = archive_form_run(
                    form_run,
                    delete_local=delete_local,
                    sealed=sealed_by_form[form_run.form_id],
                )
                if outcome.state == VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED:
                    counts["archived"] += 1
                    if outcome.local_deleted:
                        counts["deleted_local"] += 1
                elif outcome.state == VaSmartvaFormRun.ARCHIVE_STATE_ABSENT:
                    counts["absent"] += 1
                else:
                    counts["failed"] += 1
                    failures.append(
                        f"{form_run.form_id}/{form_run.form_run_id}: "
                        f"{outcome.error_code}"
                    )
            db.session.commit()

        if on_progress:
            on_progress(
                f"... scanned={counts['scanned']} archived={counts['archived']} "
                f"absent={counts['absent']} failed={counts['failed']}"
            )

    counts["store"] = ATTACHMENT_STORE_S3
    return {**counts, "failures": failures, "skipped_local_store": False}


def smartva_archive_overview(*, form_id: str | None = None) -> dict:
    """Counts by archive state, bytes still on this VM, and the last failure.

    One grouped query for the states, one bounded query for the most recent
    failure category, and one filesystem walk of the run directories in scope
    for the local byte total. Counts and a category only — never a path, a key
    or a submission identifier.
    """
    form_id = (form_id or "").strip() or None

    state_query = sa.select(
        VaSmartvaFormRun.archive_state,
        sa.func.count().label("runs"),
    ).group_by(VaSmartvaFormRun.archive_state)
    if form_id:
        state_query = state_query.where(VaSmartvaFormRun.form_id == form_id)
    counts = {
        state: int(runs)
        for state, runs in db.session.execute(state_query).all()
    }

    failure_query = (
        sa.select(
            VaSmartvaFormRun.archive_error_code,
            VaSmartvaFormRun.run_completed_at,
        )
        # A failed run, or an archived run whose later attempt was refused:
        # that one keeps state ``archived`` and carries the code
        # (``_record_failure``). Newest attempt first; rows from before
        # ``archive_attempted_at`` existed sort after every attempted row,
        # newest run start first among themselves.
        .where(
            sa.or_(
                VaSmartvaFormRun.archive_state == VaSmartvaFormRun.ARCHIVE_STATE_FAILED,
                sa.and_(
                    VaSmartvaFormRun.archive_state
                    == VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED,
                    VaSmartvaFormRun.archive_error_code.is_not(None),
                ),
            )
        )
        .order_by(
            VaSmartvaFormRun.archive_attempted_at.desc().nulls_last(),
            VaSmartvaFormRun.run_started_at.desc(),
        )
        .limit(1)
    )
    if form_id:
        failure_query = failure_query.where(VaSmartvaFormRun.form_id == form_id)
    failure_row = db.session.execute(failure_query).first()

    local_runs, local_bytes = _local_footprint(form_id)

    from flask import current_app

    return {
        "store": get_attachment_store().name,
        "key_prefix": ARCHIVE_KEY_ROOT,
        "keep_local_days": int(current_app.config["SMARTVA_RUNS_KEEP_LOCAL_DAYS"]),
        "form_id": form_id,
        "counts": {
            state: counts.get(state, 0) for state in VaSmartvaFormRun.ARCHIVE_STATES
        },
        "total_runs": sum(counts.values()),
        "local_run_dirs": local_runs,
        "local_bytes": local_bytes,
        "last_failure": (
            {
                "error_code": failure_row[0],
                "run_completed_at": (
                    failure_row[1].isoformat() if failure_row[1] else None
                ),
            }
            if failure_row
            else None
        ),
    }


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _walk_run_dir(run_dir: str) -> list[tuple[str, str, int]]:
    """Every file under the run directory as (relative key, path, size)."""
    files: list[tuple[str, str, int]] = []
    for dirpath, _dirnames, filenames in os.walk(run_dir):
        for filename in filenames:
            abspath = os.path.join(dirpath, filename)
            if not os.path.isfile(abspath) or os.path.islink(abspath):
                continue
            relpath = os.path.relpath(abspath, run_dir).replace(os.sep, "/")
            files.append((relpath, abspath, os.path.getsize(abspath)))
    return files


def _inside_runs_root(run_dir: str) -> bool:
    """True when ``run_dir`` is not a symlink and its real path sits strictly
    under one of the roots ``resolve_form_run_disk_path`` maps onto:
    ``APP_SMARTVA_RUNS``, or ``APP_DATA/smartva_runs`` for a ``smartva_runs/``
    disk path. Mirrors the containment check of ``scrub_local_runs``."""
    from flask import current_app

    if os.path.islink(run_dir.rstrip(os.sep)):
        return False
    real = os.path.realpath(run_dir)
    roots = [current_app.config.get("APP_SMARTVA_RUNS")]
    if current_app.config.get("APP_DATA"):
        roots.append(os.path.join(current_app.config["APP_DATA"], "smartva_runs"))
    for root in filter(None, roots):
        real_root = os.path.realpath(root)
        if real != real_root and os.path.commonpath([real_root, real]) == real_root:
            return True
    return False


def sealed_for_form(form_id: str) -> frozenset[str]:
    """The sealed set the input prep of ``form_id``'s runs drops.

    Resolved as ``va_smartva_prepdata`` resolves it, not the union across form
    types: an admin flags ``is_pii`` per form type, so a field sealed on one
    type can be a legitimate SmartVA input column of another, and the union
    would refuse every archive of that other type as ``unscrubbed``.
    """
    from app.models import VaForms
    from app.services.pii_field_registry import sealed_field_ids
    from app.utils.va_form.va_form_02_formtyperesolution import (
        va_get_form_type_code_from_form,
    )

    return sealed_field_ids(
        va_get_form_type_code_from_form(db.session.get(VaForms, form_id))
    )


def _holds_unscrubbed_cells(
    files: list[tuple[str, str, int]], sealed: frozenset[str]
) -> bool:
    """True when any CSV in the run has a cell the PII scrub would blank.

    The same check as ``smartva scrub-runs`` without ``--apply``. Fails
    closed: a CSV that cannot be read counts as unscrubbed.
    """
    from app.services.smartva_run_scrub_service import columns_to_blank, scrub_csv

    csvs = [(relpath, abspath) for relpath, abspath, _size in files if relpath.lower().endswith(".csv")]
    if not csvs:
        return False
    for relpath, abspath in csvs:
        filename = relpath.rsplit("/", 1)[-1]
        try:
            if scrub_csv(abspath, columns_to_blank(filename, sealed), apply=False):
                return True
        except Exception as exc:  # noqa: BLE001 - unreadable is not proven clean
            log.warning("smartva archive: scrub check failed: %s", type(exc).__name__)
            return True
    return False


def _existing_objects(store, key_prefix: str) -> dict[str, tuple[int, str]]:
    """One paginated LIST of the run's prefix as {relative key: (size, etag)}."""
    absolute = store.absolute_key(key_prefix)
    return {
        key[len(absolute):]: (int(size or 0), etag or "")
        for key, size, etag in store.iter_keys(absolute)
        if key.startswith(absolute)
    }


def _stored_matches(store, key_prefix, present, md5s, relpath, abspath, size) -> bool:
    """True when the object for ``relpath`` is this exact file.

    Size and a single-part ETag equal to the local MD5. A multipart ETag (it
    holds a ``-``) is not an MD5 of the content, so it never counts as a
    match and the file is re-uploaded as a single ``put_object``. A listing
    without an ETag falls back to a HEAD of the key. ``md5s`` caches each
    local file's hash so it is read once per call.
    """
    from app.services.attachment_service import _file_md5

    if relpath not in present:
        return False
    stored_size, etag = present[relpath]
    if stored_size != size:
        return False
    if not etag:
        head = store.head_key(f"{key_prefix}{relpath}") or {}
        etag = (head.get("ETag") or "").strip('"')
    if not etag or "-" in etag:
        return False
    if relpath not in md5s:
        md5s[relpath] = _file_md5(abspath)
    return etag == md5s[relpath]


def _verify(store, key_prefix: str, files: list[tuple[str, str, int]], md5s) -> int:
    """Re-list the prefix and count the files whose object is not this file."""
    present = _existing_objects(store, key_prefix)
    return sum(
        1
        for relpath, abspath, size in files
        if not _stored_matches(store, key_prefix, present, md5s, relpath, abspath, size)
    )


def _keep_window_elapsed(form_run: VaSmartvaFormRun) -> bool:
    """True when the local copy of this run may go.

    0 keep-days means the directory goes as soon as the archive is verified.
    Otherwise the window runs from the run's completion — the point at which
    the directory stopped being interesting to anybody debugging it.
    """
    from flask import current_app

    keep_days = int(current_app.config["SMARTVA_RUNS_KEEP_LOCAL_DAYS"])
    if keep_days <= 0:
        return True
    completed = form_run.run_completed_at or form_run.run_started_at
    if completed is None:
        return False
    if completed.tzinfo is None:
        completed = completed.replace(tzinfo=timezone.utc)
    return datetime.now(timezone.utc) - completed >= timedelta(days=keep_days)


def _candidate_filter(form_id: str | None) -> list:
    """WHERE clauses for runs whose directory may still be on this VM.

    An archived run with its directory still on disk is a candidate only once
    the keep-days window has elapsed: before that, ``archive_form_run`` can do
    nothing for it, and leaving it in would pad the count and crowd the sweep.

    A ``failed`` run, and an archived run carrying any error code (a failed
    local delete, or a refused re-archive such as ``unscrubbed``), cool off
    for ``SMARTVA_RUN_ARCHIVE_RETRY_HOURS`` (default 24; 0 disables) after the
    attempt: retrying a permanent failure every hourly tick would open a
    ``partial`` run row each time. A row never stamped (NULL) is eligible.
    """
    from flask import current_app

    retry_hours = int(current_app.config.get("SMARTVA_RUN_ARCHIVE_RETRY_HOURS", 24))
    not_cooling = sa.true()
    if retry_hours > 0:
        retry_cutoff = datetime.now(UTC) - timedelta(hours=retry_hours)
        not_cooling = sa.or_(
            VaSmartvaFormRun.archive_attempted_at.is_(None),
            VaSmartvaFormRun.archive_attempted_at <= retry_cutoff,
        )

    keep_days = int(current_app.config["SMARTVA_RUNS_KEEP_LOCAL_DAYS"])
    window_over = sa.true()
    if keep_days > 0:
        # run_completed_at is a naive UTC column (see _keep_window_elapsed).
        cutoff = (datetime.now(timezone.utc) - timedelta(days=keep_days)).replace(
            tzinfo=None
        )
        window_over = VaSmartvaFormRun.run_completed_at <= cutoff
    # ponytail: rides ix_va_smartva_form_runs_archive_state; if this ever
    # seq-scans hot, a partial index on (archive_state) WHERE archive_state IN
    # ('local', 'failed') OR disk_path IS NOT NULL is the upgrade.
    clauses = [
        sa.or_(
            VaSmartvaFormRun.archive_state == VaSmartvaFormRun.ARCHIVE_STATE_LOCAL,
            sa.and_(
                VaSmartvaFormRun.archive_state == VaSmartvaFormRun.ARCHIVE_STATE_FAILED,
                not_cooling,
            ),
            sa.and_(
                VaSmartvaFormRun.archive_state
                == VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED,
                VaSmartvaFormRun.disk_path.is_not(None),
                window_over,
                sa.or_(
                    VaSmartvaFormRun.archive_error_code.is_(None),
                    not_cooling,
                ),
            ),
        ),
        VaSmartvaFormRun.run_completed_at.is_not(None),
    ]
    if form_id:
        clauses.append(VaSmartvaFormRun.form_id == form_id)
    return clauses


def pending_candidate_count(form_id: str | None = None) -> int:
    """How many runs a sweep would look at; the cheap "is there work" check."""
    return int(
        db.session.scalar(
            sa.select(sa.func.count())
            .select_from(VaSmartvaFormRun)
            .where(*_candidate_filter(form_id))
        )
        or 0
    )


# Sweep order: runs never archived first, then archived runs waiting to free
# their disk, then ``failed`` retries last. A permanently failing run stays a
# candidate forever, so with failures first, ``limit`` of them would take the
# whole budget of every sweep and nothing behind them would ever be reached.
# Within a rank the oldest attempt goes first, so retries rotate.
_RANK = sa.case(
    (VaSmartvaFormRun.archive_state == VaSmartvaFormRun.ARCHIVE_STATE_LOCAL, 0),
    (VaSmartvaFormRun.archive_state == VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED, 1),
    else_=2,
)


def _candidate_ids(form_id: str | None, limit: int) -> list:
    """The ids a sweep will work, in rank order, taken once up front.

    A snapshot rather than a keyset: archiving moves a row between ranks, which
    a keyset over the rank would then meet a second time in the same sweep.
    Ids only, so even an unbounded CLI sweep holds a list of uuids, not rows.
    """
    query = (
        sa.select(VaSmartvaFormRun.form_run_id)
        .where(*_candidate_filter(form_id))
        .order_by(
            _RANK,
            VaSmartvaFormRun.archive_attempted_at.asc().nulls_first(),
            VaSmartvaFormRun.form_run_id,
        )
    )
    if limit:
        query = query.limit(limit)
    return list(db.session.scalars(query).all())


def _load_runs(ids: list) -> list[VaSmartvaFormRun]:
    """The rows for ``ids``, in the order given."""
    by_id = {
        row.form_run_id: row
        for row in db.session.scalars(
            sa.select(VaSmartvaFormRun).where(VaSmartvaFormRun.form_run_id.in_(ids))
        )
    }
    return [by_id[i] for i in ids if i in by_id]


def _local_footprint(form_id: str | None) -> tuple[int, int]:
    """(run directories, bytes) still on this VM for the scope.

    Walks only the ``<project>/<form>/`` subtrees of the forms in scope, so a
    per-form view never walks the whole base directory.
    """
    from flask import current_app

    base = current_app.config["APP_SMARTVA_RUNS"]
    if not base or not os.path.isdir(base):
        return 0, 0

    pair_query = sa.select(
        VaSmartvaFormRun.project_id, VaSmartvaFormRun.form_id
    ).distinct()
    if form_id:
        pair_query = pair_query.where(VaSmartvaFormRun.form_id == form_id)
    roots = [
        os.path.join(base, project_id, form)
        for project_id, form in db.session.execute(pair_query).all()
    ]

    run_dirs = 0
    total_bytes = 0
    for root in roots:
        if not os.path.isdir(root):
            continue
        for entry in os.scandir(root):
            if not entry.is_dir(follow_symlinks=False):
                continue
            run_dirs += 1
            for dirpath, _dirnames, filenames in os.walk(entry.path):
                for filename in filenames:
                    path = os.path.join(dirpath, filename)
                    try:
                        total_bytes += os.path.getsize(path)
                    except OSError:
                        continue
    return run_dirs, total_bytes


def _record_state(
    form_run: VaSmartvaFormRun,
    state: str,
    *,
    key_prefix: str | None = None,
    file_count: int | None = None,
    archived_bytes: int | None = None,
    error_code: str | None = None,
    clear_disk_path: bool = False,
) -> None:
    form_run.archive_state = state
    form_run.archive_key_prefix = key_prefix
    form_run.archive_file_count = file_count
    form_run.archive_bytes = archived_bytes
    form_run.archive_error_code = error_code
    now = datetime.now(UTC)
    form_run.archived_at = (
        now if state == VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED else None
    )
    # Drives the retry cool-off in _candidate_filter.
    form_run.archive_attempted_at = now
    if clear_disk_path:
        form_run.disk_path = None
    db.session.add(form_run)
    db.session.flush()


def _record_absent(form_run: VaSmartvaFormRun) -> ArchiveOutcome:
    """No directory to archive. Not a failure — and never a deletion."""
    if form_run.archive_state == VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED:
        # The verified archive stands and the local copy is already gone, so
        # the row says so; left set, it would stay a sweep candidate forever.
        form_run.disk_path = None
        return _outcome(
            form_run,
            VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED,
            file_count=form_run.archive_file_count or 0,
            archived_bytes=form_run.archive_bytes or 0,
            key_prefix=form_run.archive_key_prefix,
        )
    _record_state(form_run, VaSmartvaFormRun.ARCHIVE_STATE_ABSENT)
    return _outcome(form_run, VaSmartvaFormRun.ARCHIVE_STATE_ABSENT)


def _record_failure(form_run: VaSmartvaFormRun, error_code: str) -> ArchiveOutcome:
    """Record why an archive did not happen. The local directory stays put.

    A run already ``archived`` keeps its state, key prefix, counts and
    ``archived_at``: its objects are still in the store, and the demo purge
    and the overview find them only through that record. It gets the error
    code and the attempt stamp, which cool it off in ``_candidate_filter``.
    """
    if form_run.archive_state == VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED:
        form_run.archive_error_code = error_code
        form_run.archive_attempted_at = datetime.now(UTC)
        db.session.add(form_run)
        db.session.flush()
        return _outcome(
            form_run,
            VaSmartvaFormRun.ARCHIVE_STATE_FAILED,
            file_count=form_run.archive_file_count or 0,
            archived_bytes=form_run.archive_bytes or 0,
            key_prefix=form_run.archive_key_prefix,
            error_code=error_code,
        )
    _record_state(
        form_run, VaSmartvaFormRun.ARCHIVE_STATE_FAILED, error_code=error_code
    )
    return _outcome(
        form_run, VaSmartvaFormRun.ARCHIVE_STATE_FAILED, error_code=error_code
    )


def _outcome(
    form_run: VaSmartvaFormRun,
    state: str,
    *,
    file_count: int = 0,
    archived_bytes: int = 0,
    key_prefix: str | None = None,
    error_code: str | None = None,
    local_deleted: bool = False,
) -> ArchiveOutcome:
    return ArchiveOutcome(
        form_run_id=str(form_run.form_run_id),
        state=state,
        file_count=file_count,
        archived_bytes=archived_bytes,
        key_prefix=key_prefix,
        error_code=error_code,
        local_deleted=local_deleted,
    )
