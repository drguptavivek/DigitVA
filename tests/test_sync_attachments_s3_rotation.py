"""Sync's row write for a fresh download into the S3 store (digitva-fvf6).

An S3 ingest returns a new ``storage_name`` and no ``local_path``. The apply
step must still treat that as a fresh download: point an existing row at the
new object, clear the legacy ``local_path`` pointer, and queue the superseded
object for cleanup. A refusal or a removal carries no ``storage_name`` and
keeps the old blob.

The old local file is never deleted by sync in S3 mode: the policy
(docs/policy/attachment-storage.md, "Never delete") limits sync to superseded
*object* keys; a leftover local copy is for the manual quarantine.
"""

import os
import uuid
from datetime import UTC, datetime
from unittest.mock import patch

from app import db
from app.services import attachment_service as svc
from app.services.odk_repair_helpers import _legacy_attachment_rows_by_submission
from app.utils.va_odk import va_odk_07_syncattachments as sync
from tests.services.test_attachment_lifecycle import AttachmentLifecycleBase

_DOWNLOADED_AT = datetime(2026, 12, 8, 10, 0, tzinfo=UTC)


def _s3_download(filename, storage_name, etag='"v2"'):
    """The change ``ingest_download`` produces for an S3 store write."""
    return sync.AttachmentChange(
        filename=filename,
        exists_on_odk=True,
        local_path=None,
        mime_type="image/jpeg",
        etag=etag,
        last_downloaded_at=_DOWNLOADED_AT,
        storage_name=storage_name,
        store_state=svc.STORE_STATE_S3,
        state_values=svc._ingest_state_values(
            filename=filename, mime_type="image/jpeg", etag=etag,
            downloaded_at=_DOWNLOADED_AT, store_state=svc.STORE_STATE_S3,
        ),
    )


def _result(va_sid, *changes):
    return sync.SubmissionAttachmentSyncResult(
        va_sid=va_sid, downloaded=0, non_audit_downloaded=0, audit_downloaded=0,
        skipped=0, errors=0, etag_not_modified=0, local_present_on_etag=0,
        local_missing_on_etag=0, changes=list(changes),
    )


class S3FreshDownloadApplyTests(AttachmentLifecycleBase):
    def setUp(self):
        super().setUp()
        patcher = patch.object(sync, "_invalidate_attachment_cache")
        patcher.start()
        self.addCleanup(patcher.stop)

    def _apply(self, row, change, stale_objects=None):
        return sync._apply_submission_attachment_result(
            {row.va_sid: {row.filename: row}},
            _result(row.va_sid, change),
            va_form_id=self.FORM_ID,
            stale_objects=stale_objects,
        )

    def _legacy_file(self, name="audit.csv"):
        media_dir = svc._form_media_dir(self.FORM_ID)
        os.makedirs(media_dir, exist_ok=True)
        path = os.path.join(media_dir, name)
        with open(path, "wb") as handle:
            handle.write(b"legacy")
        return path

    def test_legacy_row_migrates_to_the_new_object(self):
        legacy_path = self._legacy_file("photo.jpg")
        sub = self._submission()
        row = self._row(sub.va_sid, "photo.jpg", None, local_path=legacy_path, etag='"v1"')
        self.assertIn(sub.va_sid, _legacy_attachment_rows_by_submission(self.FORM_ID))
        new_name = uuid.uuid4().hex + ".jpg"
        stale_objects = []

        stale_paths = self._apply(row, _s3_download("photo.jpg", new_name), stale_objects)
        db.session.flush()

        self.assertEqual(row.storage_name, new_name)
        self.assertEqual(row.store_state, svc.STORE_STATE_S3)
        self.assertEqual(row.local_fallback_state, svc.LOCAL_ABSENT)
        self.assertIsNone(row.local_path)
        self.assertEqual(row.etag, '"v2"')
        self.assertEqual(row.last_downloaded_at, _DOWNLOADED_AT)
        self.assertNotIn(sub.va_sid, _legacy_attachment_rows_by_submission(self.FORM_ID))
        # No object was superseded, and the legacy file is not sync's to delete.
        self.assertEqual(stale_objects, [])
        self.assertEqual(stale_paths, [])
        self.assertTrue(os.path.exists(legacy_path))

    def test_s3_row_with_a_new_etag_rotates_and_queues_the_old_object(self):
        sub = self._submission()
        old_name = uuid.uuid4().hex + ".jpg"
        row = self._row(
            sub.va_sid, "photo.jpg", old_name,
            store_state=svc.STORE_STATE_S3, etag='"v1"',
            mime_type="image/png", last_downloaded_at=datetime(2026, 1, 1, tzinfo=UTC),
        )
        new_name = uuid.uuid4().hex + ".jpg"
        stale_objects = []

        stale_paths = self._apply(row, _s3_download("photo.jpg", new_name), stale_objects)

        self.assertEqual(row.storage_name, new_name)
        self.assertEqual(row.etag, '"v2"')
        self.assertEqual(row.mime_type, "image/jpeg")
        self.assertEqual(row.last_downloaded_at, _DOWNLOADED_AT)
        self.assertEqual(stale_objects, [(self.FORM_ID, old_name)])
        self.assertEqual(stale_paths, [])

    def test_refusal_on_an_s3_row_keeps_the_old_object(self):
        sub = self._submission()
        old_name = uuid.uuid4().hex + ".jpg"
        row = self._row(
            sub.va_sid, "photo.jpg", old_name,
            store_state=svc.STORE_STATE_S3, etag='"v1"',
        )
        stale_objects = []

        stale_paths = self._apply(
            row, sync._refusal_change(sub.va_sid, "photo.jpg", '"v2"', 30_000_000),
            stale_objects,
        )

        self.assertEqual(row.storage_name, old_name)
        self.assertEqual(row.etag, '"v2"')
        self.assertEqual(row.refused_reason, svc.REFUSED_TOO_LARGE)
        self.assertEqual(stale_objects, [])
        self.assertEqual(stale_paths, [])

    def test_removal_on_an_s3_row_keeps_the_old_object(self):
        sub = self._submission()
        old_name = uuid.uuid4().hex + ".jpg"
        row = self._row(
            sub.va_sid, "photo.jpg", old_name,
            store_state=svc.STORE_STATE_S3, etag='"v1"',
        )
        removed = sync.AttachmentChange(
            filename="photo.jpg", exists_on_odk=False,
            state_values=svc.mark_removed_on_odk(sub.va_sid, "photo.jpg"),
        )
        stale_objects = []

        stale_paths = self._apply(row, removed, stale_objects)

        self.assertFalse(row.exists_on_odk)
        self.assertEqual(row.storage_name, old_name)
        self.assertEqual(row.etag, '"v1"')
        self.assertEqual(row.source_state, svc.SOURCE_MISSING)
        self.assertEqual(stale_objects, [])
        self.assertEqual(stale_paths, [])

    def test_shared_legacy_file_survives_each_row_migrating(self):
        shared = self._legacy_file("audit.csv")
        first = self._row(self._submission().va_sid, "audit.csv", None, local_path=shared)
        second = self._row(self._submission().va_sid, "audit.csv", None, local_path=shared)

        for row in (first, second):
            stale_paths = self._apply(
                row, _s3_download("audit.csv", uuid.uuid4().hex + ".csv"), [],
            )
            db.session.flush()
            svc.cleanup_superseded(stale_paths=stale_paths)
            self.assertTrue(os.path.exists(shared))

        self.assertIsNone(first.local_path)
        self.assertIsNone(second.local_path)
