"""Per-submission attachment sync with ETag-based caching.

Replaces the full ZIP attachment extraction. For each submission:
  1. Fetch attachment list from ODK Central (cheap — no binary).
  2. For each file with exists=true, check the stored ETag.
  3. Conditional GET with If-None-Match → 304 (skip) or 200 (download).
  4. Hand the downloaded temp file to the attachment service, which converts
     ``.amr`` narration, writes the blob into DigitVA's store and returns the
     readiness state the row should carry.
  5. Apply that state with a PK-safe upsert.

This module owns the *network* half of attachment sync only. Where bytes live,
how a derivative is made, whether a blob is present, and which superseded blob
may be removed are all decisions of
``app/services/attachment_service.py`` — nothing here touches the filesystem,
the object store, or a media directory.

The form media directory is NEVER cleared (no rmtree). Existing files for
unchanged submissions remain in the store, so coders never see missing
attachments during an active sync.
"""

from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import datetime, timezone
import logging
import threading
from urllib.parse import quote

import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import insert as pg_insert
from sqlalchemy.exc import IntegrityError
from flask import current_app, has_app_context

from app.services.attachment_service import (
    AmrConversionError,
    DERIVATIVE_ERROR,
    DERIVATIVE_ERROR_CONVERSION_FAILED,
    REFUSED_TOO_LARGE,
    STORE_STATE_LOCAL,
    STORE_STATE_S3,
    attachment_present,
    cleanup_superseded_after_commit,
    discard_ingest_temp_file,
    generate_storage_name,
    ingest_download,
    max_bytes_for,
    new_ingest_temp_path,
    mark_removed_on_odk,
    safe_mime_type,
)
from app.services.odk_connection_guard_service import guarded_odk_call
from app.services.web_intake_attachment_service import detect_type

log = logging.getLogger(__name__)
_ATTACHMENT_SYNC_MAX_WORKERS = 3
_STREAM_CHUNK_SIZE = 64 * 1024
# Enough leading bytes for detect_type() to recognise every accepted container.
_TYPE_SNIFF_BYTES = 64
# Central labels a browser could run or render from our origin: stored inert.
_ACTIVE_MIME_TYPES = frozenset({
    "text/html",
    "application/xhtml+xml",
    "image/svg+xml",
    "text/xml",
    "application/xml",
})


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _normalize_attachment_filename(filename: str) -> str:
    """Normalize filename for cache key use. Case-insensitive .amr → .mp3."""
    if filename.lower().endswith(".amr"):
        return filename[: -len(".amr")] + ".mp3"
    return filename


def _invalidate_attachment_cache(
    storage_name: str | None,
    va_sid: str,
    filename: str,
    extra_storage_name: str | None = None,
) -> None:
    """Delete Redis cache entries for an attachment.

    Deletes:
      att:{storage_name}            — serving route cache
      att_name:{va_sid}:{normalized} — render resolver cache
      att:{extra_storage_name}      — pre-emptive new-token invalidation (optional)
    """
    try:
        from app import cache as flask_cache
        normalized = _normalize_attachment_filename(filename)
        if storage_name:
            flask_cache.delete(f"att:{storage_name}")
        flask_cache.delete(f"att_name:{va_sid}:{normalized}")
        if extra_storage_name:
            flask_cache.delete(f"att:{extra_storage_name}")
    except Exception as exc:
        log.warning("Cache invalidation error for %s/%s: %s", va_sid, filename, exc)


# ---------------------------------------------------------------------------
# Dataclasses
# ---------------------------------------------------------------------------

def _declared_length(dl_resp) -> int | None:
    """Central's Content-Length in bytes, or None when absent or unparseable."""
    raw = dl_resp.headers.get("Content-Length")
    try:
        return int(raw) if raw is not None else None
    except (TypeError, ValueError):
        return None


def _write_capped_body(dl_resp, tmp_path: str, cap: int) -> tuple[int, bool]:
    """Stream the body into tmp_path, stopping as soon as it passes ``cap``.

    Returns ``(bytes read, passed the cap)``. A capped body is left partly
    written; the caller's ``finally`` removes the temp file.
    """
    size = 0
    with open(tmp_path, "wb") as f:
        for chunk in dl_resp.iter_content(chunk_size=_STREAM_CHUNK_SIZE):
            if not chunk:
                continue
            size += len(chunk)
            if size > cap:
                return size, True
            f.write(chunk)
    return size, False


def _stored_mime_type(head: bytes, central_label: str | None) -> str | None:
    """The MIME to store for one ODK file.

    ODK sends files outside the intake allow-list (audit.csv, video, ...), so
    nothing is rejected on type. Recognised leading bytes win. Otherwise
    Central's label is kept, except a label a browser could run or render from
    our origin, which is stored as application/octet-stream.
    """
    detected = detect_type(head)
    if detected:
        return detected[0]
    label = safe_mime_type(central_label)
    if label is None:
        return None
    if _is_active_mime(label):
        return "application/octet-stream"
    return label


def _is_active_mime(mime_type: str) -> bool:
    lowered = mime_type.lower()
    return (
        lowered in _ACTIVE_MIME_TYPES
        or "javascript" in lowered
        or "+xml" in lowered
        or "script" in lowered
    )


def _refusal_change(va_sid: str, filename: str, etag: str | None, size_bytes: int) -> "AttachmentChange":
    """The row change for an ODK file over its size cap: no blob, the ETag kept
    so the same copy is not fetched again, and the size seen recorded."""
    log.warning(
        "Attachment not stored, over size cap [%s/%s]: %d bytes, cap %d",
        va_sid, filename, size_bytes, max_bytes_for(filename),
    )
    return AttachmentChange(
        filename=filename,
        exists_on_odk=True,
        etag=etag,
        state_values={
            "refused_reason": REFUSED_TOO_LARGE,
            "refused_size_bytes": size_bytes,
        },
    )


@dataclass(slots=True)
class AttachmentChange:
    filename: str
    exists_on_odk: bool
    local_path: str | None = None
    mime_type: str | None = None
    etag: str | None = None
    last_downloaded_at: datetime | None = None
    storage_name: str | None = None
    # Which store the blob was written to; 's3' rows carry no ``local_path``.
    store_state: str = STORE_STATE_LOCAL
    # Readiness state the attachment service decided this change implies.
    state_values: dict = field(default_factory=dict)


@dataclass(slots=True)
class SubmissionAttachmentSyncResult:
    va_sid: str
    downloaded: int
    non_audit_downloaded: int
    audit_downloaded: int
    skipped: int
    errors: int
    etag_not_modified: int
    local_present_on_etag: int
    local_missing_on_etag: int
    changes: list[AttachmentChange]
    # Filenames whose AMR→MP3 conversion failed; the row keeps its previous
    # blob and is marked with an explicit derivative error (plan Finding 5).
    derivative_failures: list[str] = field(default_factory=list)
    # Attachments over the size cap this run: newly refused, or still refused
    # on an unchanged ETag (skipped, not fetched). Neither is stored.
    refused: int = 0


# ---------------------------------------------------------------------------
# Network-only sync (no DB, no ORM)
# ---------------------------------------------------------------------------

def _sync_submission_attachments_no_db(
    va_form,
    instance_id: str,
    va_sid: str,
    existing_etags: dict[str, str | None],
    existing_local_paths: dict[str, str | None],
    existing_storage_names: dict[str, str | None],
    client,
    force_redownload: bool = False,
    existing_store_states: dict[str, str | None] | None = None,
    existing_refused: set[str] | None = None,
) -> SubmissionAttachmentSyncResult:
    """Sync one submission's attachments without touching the ORM session.

    ``existing_refused`` names the filenames already refused for size. A 304
    for one of them is skipped outright: its ETag is unchanged, so the copy
    that was too large is still the one on Central.
    """
    if has_app_context():
        request_timeout = (
            current_app.config.get("ODK_CONNECT_TIMEOUT_SECONDS", 10),
            current_app.config.get("ODK_READ_TIMEOUT_SECONDS", 60),
        )
    else:
        request_timeout = (10, 60)

    # Central-supplied values are one path segment each, never path or query.
    project_seg = quote(str(va_form.odk_project_id), safe="")
    form_seg = quote(str(va_form.odk_form_id), safe="")
    instance_seg = quote(str(instance_id), safe="")
    list_url = f"projects/{project_seg}/forms/{form_seg}/submissions/{instance_seg}/attachments"
    list_resp = guarded_odk_call(
        lambda: client.session.get(list_url, timeout=request_timeout),
        client=client,
    )
    if list_resp.status_code != 200:
        raise Exception(
            f"Attachment list fetch failed HTTP {list_resp.status_code} "
            f"for {va_sid}: {list_resp.text[:200]}"
        )
    attachments: list[dict] = list_resp.json()

    downloaded = 0
    non_audit_downloaded = 0
    audit_downloaded = 0
    skipped = 0
    errors = 0
    etag_not_modified = 0
    local_present_on_etag = 0
    local_missing_on_etag = 0
    changes: list[AttachmentChange] = []
    derivative_failures: list[str] = []
    refused = 0
    refused_filenames = existing_refused or set()

    for attachment in attachments:
        filename: str = attachment.get("name", "")
        exists_on_odk: bool = bool(attachment.get("exists", False))
        if not filename:
            continue

        if not exists_on_odk:
            changes.append(AttachmentChange(
                filename=filename,
                exists_on_odk=False,
                state_values=mark_removed_on_odk(va_sid, filename),
            ))
            continue

        headers: dict = {}
        stored_etag = existing_etags.get(filename)
        if stored_etag and not force_redownload:
            headers["If-None-Match"] = stored_etag

        dl_url = (
            f"projects/{project_seg}/forms/{form_seg}"
            f"/submissions/{instance_seg}/attachments/{quote(filename, safe='')}"
        )
        dl_resp = None
        tmp_path: str | None = None
        try:
            dl_resp = guarded_odk_call(
                lambda: client.session.get(
                    dl_url,
                    headers=headers,
                    stream=True,
                    timeout=request_timeout,
                ),
                client=client,
            )

            if dl_resp.status_code == 304:
                etag_not_modified += 1
                if filename in refused_filenames:
                    refused += 1
                    skipped += 1
                    continue
                storage_name = existing_storage_names.get(filename)
                # Presence is the attachment service's answer, never a stat or
                # a store_state read here.
                local_exists = attachment_present(
                    va_form_id=va_form.form_id,
                    local_path=existing_local_paths.get(filename),
                    storage_name=storage_name,
                    store_state=(existing_store_states or {}).get(filename),
                )
                if local_exists and storage_name:
                    skipped += 1
                    local_present_on_etag += 1
                    continue
                else:
                    if not local_exists:
                        local_missing_on_etag += 1
                    # Self-heal: ETag says unchanged but the local blob is
                    # missing or the row is still on the legacy storage model.
                    # Re-fetch without If-None-Match to restore or migrate it.
                    if dl_resp is not None and hasattr(dl_resp, "close"):
                        dl_resp.close()
                    dl_resp = guarded_odk_call(
                        lambda: client.session.get(
                            dl_url,
                            stream=True,
                            timeout=request_timeout,
                        ),
                        client=client,
                    )
                    if dl_resp.status_code != 200:
                        raise Exception(
                            "ETag=304 with missing local file; forced re-download "
                            f"failed HTTP {dl_resp.status_code}: {dl_resp.text[:200]}"
                        )

            if dl_resp.status_code != 200:
                raise Exception(f"HTTP {dl_resp.status_code}: {dl_resp.text[:200]}")

            new_etag: str | None = (
                dl_resp.headers.get("ETag") or dl_resp.headers.get("etag")
            )
            size_cap = max_bytes_for(filename)
            declared_size = _declared_length(dl_resp)
            if declared_size is not None and declared_size > size_cap:
                changes.append(_refusal_change(va_sid, filename, new_etag, declared_size))
                refused += 1
                continue

            tmp_path = new_ingest_temp_path(va_form.form_id)

            # Bounded chunks; the stream stops at the cap, never after the whole body.
            size_bytes, over_cap = _write_capped_body(dl_resp, tmp_path, size_cap)
            if over_cap:
                changes.append(_refusal_change(va_sid, filename, new_etag, size_bytes))
                refused += 1
                continue

            # The type comes from the bytes just written, not from Central's label alone.
            with open(tmp_path, "rb") as f:
                head = f.read(_TYPE_SNIFF_BYTES)
            mime_type = _stored_mime_type(head, dl_resp.headers.get("Content-Type", ""))

            downloaded_at = datetime.now(timezone.utc)
            ingested = ingest_download(
                va_sid=va_sid,
                va_form_id=va_form.form_id,
                filename=filename,
                temp_path=tmp_path,
                mime_type=mime_type,
                etag=new_etag,
                downloaded_at=downloaded_at,
            )
            # ingest_download owns the temp file on every path.
            tmp_path = None

            changes.append(
                AttachmentChange(
                    filename=filename,
                    exists_on_odk=True,
                    local_path=ingested.local_path,
                    mime_type=mime_type,
                    etag=new_etag,
                    last_downloaded_at=downloaded_at,
                    storage_name=ingested.storage_name,
                    store_state=ingested.store_state,
                    state_values=ingested.state_values,
                )
            )
            downloaded += 1
            if filename.lower() == "audit.csv":
                audit_downloaded += 1
            else:
                non_audit_downloaded += 1
        except Exception as exc:
            errors += 1
            if isinstance(exc, AmrConversionError):
                derivative_failures.append(filename)
            log.warning(
                "Attachment sync error [%s/%s]: %s", va_sid, filename, exc, exc_info=True
            )
        finally:
            # A temp file only survives here when the download itself failed;
            # once handed to ingest_download the service owns its cleanup.
            if tmp_path:
                discard_ingest_temp_file(tmp_path)
            if dl_resp is not None and hasattr(dl_resp, "close"):
                dl_resp.close()

    return SubmissionAttachmentSyncResult(
        va_sid=va_sid,
        downloaded=downloaded,
        non_audit_downloaded=non_audit_downloaded,
        audit_downloaded=audit_downloaded,
        skipped=skipped,
        errors=errors,
        etag_not_modified=etag_not_modified,
        local_present_on_etag=local_present_on_etag,
        local_missing_on_etag=local_missing_on_etag,
        changes=changes,
        derivative_failures=derivative_failures,
        refused=refused,
    )


# ---------------------------------------------------------------------------
# DB apply
# ---------------------------------------------------------------------------

def _apply_submission_attachment_result(
    existing_records, result, *, va_form_id=None, stale_objects=None,
):
    """Apply a network-only attachment sync result using PK-safe upserts.

    ``stale_objects`` collects ``(form_id, superseded_storage_name)`` for rows
    whose blob lives in the object store, where there is no ``local_path`` to
    put on ``stale_paths``. It is filled, never read, here.
    """
    from app import db
    from app.models.va_submission_attachments import VaSubmissionAttachments

    stale_paths = []

    existing = existing_records.setdefault(result.va_sid, {})
    for change in result.changes:
        rec = existing.get(change.filename)
        if rec:
            # A fresh download is a newly stored blob, which always has a
            # storage_name. An S3 store write has no local_path, so the
            # local_path alone would misread it as a refusal or a removal.
            if change.exists_on_odk and change.storage_name is not None:
                # Fresh download — rotate storage_name
                old_storage_name = rec.storage_name
                old_local_path = rec.local_path
                rec.exists_on_odk = True
                rec.local_path = change.local_path
                rec.mime_type = change.mime_type
                rec.etag = change.etag
                rec.last_downloaded_at = change.last_downloaded_at
                rec.storage_name = change.storage_name
                # A stored copy supersedes any earlier refusal.
                rec.refused_reason = None
                rec.refused_size_bytes = None
                for attr, value in (change.state_values or {}).items():
                    setattr(rec, attr, value)
                if old_storage_name is not None:
                    _invalidate_attachment_cache(
                        old_storage_name,
                        result.va_sid,
                        change.filename,
                        extra_storage_name=change.storage_name,
                    )
                if change.local_path is not None:
                    stale_paths.append((old_local_path, change.local_path))
                # An S3 write leaves the old local file alone: sync deletes only
                # superseded object keys, and a local copy goes to the manual
                # quarantine (docs/policy/attachment-storage.md, "Never delete").
                if (
                    stale_objects is not None
                    and change.store_state == STORE_STATE_S3
                    and old_storage_name
                    and old_storage_name != change.storage_name
                ):
                    stale_objects.append((va_form_id, old_storage_name))
            else:
                # Removed on ODK, or refused for size (no new blob, old blob kept):
                # update the flag and state, and invalidate the cache.
                old_storage_name = rec.storage_name
                rec.exists_on_odk = change.exists_on_odk
                if change.exists_on_odk:
                    rec.etag = change.etag
                else:
                    # Gone from Central: a refusal no longer describes anything.
                    rec.refused_reason = None
                    rec.refused_size_bytes = None
                for attr, value in (change.state_values or {}).items():
                    setattr(rec, attr, value)
                _invalidate_attachment_cache(old_storage_name, result.va_sid, change.filename)
            continue

        # New record — upsert with collision retry
        values = {
            "va_sid": result.va_sid,
            "filename": change.filename,
            "exists_on_odk": change.exists_on_odk,
            "local_path": change.local_path if change.exists_on_odk else None,
            "mime_type": change.mime_type if change.exists_on_odk else None,
            "etag": change.etag if change.exists_on_odk else None,
            "last_downloaded_at": (
                change.last_downloaded_at if change.exists_on_odk else None
            ),
            "storage_name": change.storage_name if change.exists_on_odk else None,
            "refused_reason": None,
            "refused_size_bytes": None,
        }
        state_values = dict(change.state_values or {})
        values.update(state_values)

        for attempt in range(3):
            try:
                insert_stmt = pg_insert(VaSubmissionAttachments).values(**values)
                db.session.execute(
                    insert_stmt.on_conflict_do_update(
                        index_elements=[
                            VaSubmissionAttachments.va_sid,
                            VaSubmissionAttachments.filename,
                        ],
                        set_={
                            "exists_on_odk": insert_stmt.excluded.exists_on_odk,
                            "local_path": insert_stmt.excluded.local_path,
                            "mime_type": insert_stmt.excluded.mime_type,
                            "etag": insert_stmt.excluded.etag,
                            "last_downloaded_at": insert_stmt.excluded.last_downloaded_at,
                            "storage_name": insert_stmt.excluded.storage_name,
                            "refused_reason": insert_stmt.excluded.refused_reason,
                            "refused_size_bytes": insert_stmt.excluded.refused_size_bytes,
                            **{
                                column: getattr(insert_stmt.excluded, column)
                                for column in state_values
                            },
                        },
                    )
                )
                break
            except IntegrityError as exc:
                db.session.rollback()
                if "ix_va_submission_attachments_storage_name" in str(exc) and attempt < 2:
                    log.warning(
                        "storage_name collision for %s/%s, retrying (%d/3)",
                        result.va_sid, change.filename, attempt + 1,
                    )
                    values["storage_name"] = generate_storage_name(change.filename)
                else:
                    raise

        existing.pop(change.filename, None)

    # A failed AMR→MP3 conversion leaves the previous blob and row alone, but
    # must be distinguishable from a successful one (plan Finding 5).
    for filename in result.derivative_failures:
        rec = existing.get(filename)
        if rec is None:
            continue
        rec.derivative_state = DERIVATIVE_ERROR
        rec.derivative_error_code = DERIVATIVE_ERROR_CONVERSION_FAILED

    return stale_paths


# ---------------------------------------------------------------------------
# Batch form sync
# ---------------------------------------------------------------------------

def _load_existing_attachment_records(va_sids):
    """Load existing ORM attachment records keyed by submission and filename."""
    from app import db
    from app.models.va_submission_attachments import VaSubmissionAttachments

    if not va_sids:
        return {}
    rows = db.session.scalars(
        sa.select(VaSubmissionAttachments).where(
            VaSubmissionAttachments.va_sid.in_(va_sids)
        )
    ).all()
    existing = {}
    for row in rows:
        existing.setdefault(row.va_sid, {})[row.filename] = row
    return existing


def _load_existing_attachment_state(va_sids):
    """Load existing attachment state without keeping ORM rows live.

    Returns per-submission maps of etags, local paths, storage names, store
    states and the set of filenames refused for size.
    """
    from app import db
    from app.models.va_submission_attachments import VaSubmissionAttachments

    if not va_sids:
        return {}, {}, {}, {}, {}

    rows = db.session.execute(
        sa.select(
            VaSubmissionAttachments.va_sid,
            VaSubmissionAttachments.filename,
            VaSubmissionAttachments.etag,
            VaSubmissionAttachments.local_path,
            VaSubmissionAttachments.storage_name,
            VaSubmissionAttachments.store_state,
            VaSubmissionAttachments.refused_reason,
        ).where(VaSubmissionAttachments.va_sid.in_(va_sids))
    ).all()

    per_sid_etags = {}
    per_sid_local_paths = {}
    per_sid_storage_names = {}
    per_sid_store_states = {}
    per_sid_refused = {}
    for va_sid, filename, etag, local_path, storage_name, store_state, refused_reason in rows:
        per_sid_etags.setdefault(va_sid, {})[filename] = etag
        per_sid_local_paths.setdefault(va_sid, {})[filename] = local_path
        per_sid_storage_names.setdefault(va_sid, {})[filename] = storage_name
        per_sid_store_states.setdefault(va_sid, {})[filename] = store_state
        if refused_reason is not None:
            per_sid_refused.setdefault(va_sid, set()).add(filename)
    return (
        per_sid_etags,
        per_sid_local_paths,
        per_sid_storage_names,
        per_sid_store_states,
        per_sid_refused,
    )


def va_odk_sync_form_attachments(
    va_form,
    upserted_map: dict[str, str],
    *,
    client_factory,
    max_workers: int = _ATTACHMENT_SYNC_MAX_WORKERS,
    progress_callback=None,
    force_redownload: bool = False,
):
    """Sync attachments for all changed submissions in a form with bounded parallelism."""
    from app import db

    if not upserted_map:
        return {"downloaded": 0, "skipped": 0, "errors": 0}

    (
        per_sid_etags,
        per_sid_local_paths,
        per_sid_storage_names,
        per_sid_store_states,
        per_sid_refused,
    ) = _load_existing_attachment_state(list(upserted_map.keys()))
    db.session.rollback()
    if not any(upserted_map.values()):
        # Nothing to download (repair passes "" instance ids): build no client.
        return {"downloaded": 0, "skipped": 0, "errors": 0}
    # The rollback expires every ORM object. Workers read va_form attributes
    # and client_factory() reads ORM attributes (va_form, mapping); first
    # access from several threads would lazy-load concurrently on this
    # thread's session ("provisioning a new connection"). Reload them here,
    # in the calling thread, before any worker starts. The client built is
    # handed to the first worker so per-thread clients stay unchanged.
    va_form.form_id, va_form.odk_project_id, va_form.odk_form_id  # noqa: B018
    spare_clients = [client_factory()]
    app = current_app._get_current_object() if has_app_context() else None

    thread_local = threading.local()

    def _get_client():
        client = getattr(thread_local, "odk_client", None)
        if client is None:
            client = spare_clients.pop() if spare_clients else client_factory()
            thread_local.odk_client = client
        return client

    def _run_submission_sync(va_sid: str, instance_id: str):
        if app is not None:
            with app.app_context():
                return _sync_submission_attachments_no_db(
                    va_form,
                    instance_id,
                    va_sid,
                    per_sid_etags.get(va_sid, {}),
                    per_sid_local_paths.get(va_sid, {}),
                    per_sid_storage_names.get(va_sid, {}),
                    _get_client(),
                    force_redownload=force_redownload,
                    existing_store_states=per_sid_store_states.get(va_sid, {}),
                    existing_refused=per_sid_refused.get(va_sid, set()),
                )
        return _sync_submission_attachments_no_db(
            va_form,
            instance_id,
            va_sid,
            per_sid_etags.get(va_sid, {}),
            per_sid_local_paths.get(va_sid, {}),
            per_sid_storage_names.get(va_sid, {}),
            _get_client(),
            force_redownload=force_redownload,
            existing_store_states=per_sid_store_states.get(va_sid, {}),
            existing_refused=per_sid_refused.get(va_sid, set()),
        )

    results = []
    total_count = len(upserted_map)
    completed = 0
    worker_count = min(max_workers, max(1, len(upserted_map)))
    with ThreadPoolExecutor(max_workers=worker_count) as executor:
        future_map = {
            executor.submit(_run_submission_sync, va_sid, instance_id): (
                va_sid,
                instance_id,
            )
            for va_sid, instance_id in upserted_map.items()
            if instance_id
        }
        for future in as_completed(future_map):
            va_sid, _ = future_map[future]
            try:
                results.append(future.result())
            except Exception as exc:
                log.warning(
                    "Attachment sync failed for %s: %s",
                    va_sid,
                    exc,
                    exc_info=True,
                )
                results.append(
                    SubmissionAttachmentSyncResult(
                        va_sid=va_sid,
                        downloaded=0,
                        non_audit_downloaded=0,
                        audit_downloaded=0,
                        skipped=0,
                        errors=1,
                        etag_not_modified=0,
                        local_present_on_etag=0,
                        local_missing_on_etag=0,
                        changes=[],
                    )
                )
            completed += 1
            if progress_callback and completed % 50 == 0:
                progress_callback(f"[{va_form.form_id}] attachments: {completed}/{total_count}")

    totals = {
        "downloaded": 0,
        "non_audit_downloaded": 0,
        "audit_downloaded": 0,
        "skipped": 0,
        "errors": 0,
        "etag_not_modified": 0,
        "local_present_on_etag": 0,
        "local_missing_on_etag": 0,
        "refused": 0,
    }
    stale_paths = []
    stale_objects = []
    for result in results:
        totals["downloaded"] += result.downloaded
        totals["non_audit_downloaded"] += result.non_audit_downloaded
        totals["audit_downloaded"] += result.audit_downloaded
        totals["skipped"] += result.skipped
        totals["errors"] += result.errors
        totals["etag_not_modified"] += result.etag_not_modified
        totals["local_present_on_etag"] += result.local_present_on_etag
        totals["local_missing_on_etag"] += result.local_missing_on_etag
        totals["refused"] += result.refused
        if "existing_records" not in locals():
            existing_records = _load_existing_attachment_records(list(upserted_map.keys()))
        stale_paths.extend(
            _apply_submission_attachment_result(
                existing_records, result,
                va_form_id=va_form.form_id, stale_objects=stale_objects,
            )
        )

    db.session.flush()
    cleanup_superseded_after_commit(stale_paths=stale_paths, stale_objects=stale_objects)
    return totals


def va_odk_sync_submission_attachments(
    va_form,
    instance_id: str,
    va_sid: str,
    client=None,
    force_redownload: bool = False,
) -> dict:
    """Sync attachments for one submission using ETag-based conditional download."""
    from app import db
    from app.models.va_submission_attachments import VaSubmissionAttachments
    from app.utils.va_odk.va_odk_01_clientsetup import va_odk_clientsetup

    client = client or va_odk_clientsetup(project_id=va_form.project_id)
    (
        per_sid_etags,
        per_sid_local_paths,
        per_sid_storage_names,
        per_sid_store_states,
        per_sid_refused,
    ) = _load_existing_attachment_state([va_sid])
    db.session.rollback()
    result = _sync_submission_attachments_no_db(
        va_form,
        instance_id,
        va_sid,
        per_sid_etags.get(va_sid, {}),
        per_sid_local_paths.get(va_sid, {}),
        per_sid_storage_names.get(va_sid, {}),
        client,
        force_redownload=force_redownload,
        existing_store_states=per_sid_store_states.get(va_sid, {}),
        existing_refused=per_sid_refused.get(va_sid, set()),
    )
    existing: dict[str, VaSubmissionAttachments] = {
        r.filename: r
        for r in db.session.scalars(
            sa.select(VaSubmissionAttachments).where(
                VaSubmissionAttachments.va_sid == va_sid
            )
        ).all()
    }
    stale_objects = []
    stale_paths = _apply_submission_attachment_result(
        {va_sid: existing}, result,
        va_form_id=va_form.form_id, stale_objects=stale_objects,
    )
    db.session.flush()
    cleanup_superseded_after_commit(stale_paths=stale_paths, stale_objects=stale_objects)
    return {
        "downloaded": result.downloaded,
        "skipped": result.skipped,
        "errors": result.errors,
        "etag_not_modified": result.etag_not_modified,
        "local_present_on_etag": result.local_present_on_etag,
        "local_missing_on_etag": result.local_missing_on_etag,
        "refused": result.refused,
    }
