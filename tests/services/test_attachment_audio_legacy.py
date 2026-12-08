"""Rebuilding the MP3 of a legacy AMR row (no ``storage_name``) records the
name the rebuilt object was stored under (digitva-aycy).

``ingest_download`` generates a name when the row has none. If the row update
does not write it, the row keeps ``storage_name`` NULL: on the local store it
stays a legacy repair candidate, and on S3 it reads as absent while the
uploaded object is orphaned.
"""

import os
import uuid
from unittest.mock import patch

import sqlalchemy as sa
from moto import mock_aws

from app import db
from app.models.va_submission_attachments import VaSubmissionAttachments
from app.services import attachment_service as svc
from app.services import attachment_store as store_mod
from app.services.odk_repair_helpers import _legacy_attachment_rows_by_submission
from tests.services.test_attachment_lifecycle import AttachmentLifecycleBase, _FakeResponse


def _fake_convert(amr_path, form_id, output_path=None):
    os.remove(amr_path)
    with open(output_path, "wb") as handle:
        handle.write(b"rebuilt-mp3")
    return output_path


class LegacyAmrRebuildBase(AttachmentLifecycleBase):
    def _legacy_amr_row(self, sub, *, with_local_file):
        local_path = None
        if with_local_file:
            media_dir = os.path.join(self._tmp_dir.name, self.FORM_ID, "media")
            os.makedirs(media_dir, exist_ok=True)
            local_path = os.path.join(media_dir, "narration.mp3")
            with open(local_path, "wb") as handle:
                handle.write(b"old-mp3")
        return self._row(
            sub.va_sid, "narration.amr", None,
            local_path=local_path,
            mime_type="audio/mpeg",
            derivative_state=svc.DERIVATIVE_STALE,
        )

    def _repair(self, row):
        from app.services import attachment_source_central as central

        result = central.CentralFetch(
            outcome=central.FETCH_OK,
            response=_FakeResponse(b"amr-bytes", headers={"ETag": '"amr-v2"'}),
            mime_type="audio/amr",
        )
        with patch.object(central, "fetch", return_value=result), \
                patch.object(central, "record_fetch_state"), \
                patch.object(svc, "_convert_amr_to_mp3", side_effect=_fake_convert):
            return svc.repair_attachment(self._record(row))

    def _stored(self, sub):
        return db.session.execute(
            sa.select(
                VaSubmissionAttachments.storage_name,
                VaSubmissionAttachments.store_state,
                VaSubmissionAttachments.local_path,
                VaSubmissionAttachments.derivative_state,
            ).where(
                VaSubmissionAttachments.va_sid == sub.va_sid,
                VaSubmissionAttachments.filename == "narration.amr",
            )
        ).one()


class LocalLegacyAmrRebuildTests(LegacyAmrRebuildBase):
    def test_the_rebuilt_mp3_name_is_recorded_on_the_row(self):
        self._set_central_fetch(True)
        sub = self._submission()
        row = self._legacy_amr_row(sub, with_local_file=True)
        self.assertIn(sub.va_sid, _legacy_attachment_rows_by_submission(self.FORM_ID))

        outcome = self._repair(row)

        self.assertEqual(outcome.outcome, svc.REPAIR_DERIVATIVE_REBUILT)
        stored = self._stored(sub)
        self.assertIsNotNone(stored.storage_name)
        self.assertEqual(stored.derivative_state, svc.DERIVATIVE_READY)
        self.assertIn(stored.storage_name, self._media_files())
        self.assertEqual(
            stored.local_path,
            os.path.join(self._tmp_dir.name, self.FORM_ID, "media", stored.storage_name),
        )
        self.assertNotIn(sub.va_sid, _legacy_attachment_rows_by_submission(self.FORM_ID))


class S3LegacyAmrRebuildTests(LegacyAmrRebuildBase):
    def setUp(self):
        super().setUp()
        self.mock = mock_aws()
        self.mock.start()
        self.addCleanup(self.mock.stop)
        self.addCleanup(store_mod.reset_s3_clients)
        store_mod.reset_s3_clients()
        old_store = self.app.config.get("ATTACHMENT_STORE")
        self.app.config["ATTACHMENT_STORE"] = "s3"
        self.app.extensions.pop("attachment_store", None)
        self.addCleanup(self.app.extensions.pop, "attachment_store", None)
        self.addCleanup(self.app.config.__setitem__, "ATTACHMENT_STORE", old_store)
        self.store = store_mod.get_attachment_store()
        self.store.client.create_bucket(
            Bucket=self.store.bucket,
            CreateBucketConfiguration={"LocationConstraint": self.app.config["S3_REGION"]},
        )

    def test_the_rebuilt_object_is_the_one_the_row_points_at(self):
        self._set_central_fetch(True)
        sub = self._submission()
        row = self._legacy_amr_row(sub, with_local_file=False)

        outcome = self._repair(row)

        self.assertEqual(outcome.outcome, svc.REPAIR_DERIVATIVE_REBUILT)
        stored = self._stored(sub)
        self.assertIsNotNone(stored.storage_name)
        self.assertEqual(stored.store_state, svc.STORE_STATE_S3)
        self.assertIsNone(stored.local_path)
        keys = [key for key, _size, _etag in self.store.iter_keys()]
        self.assertEqual(
            keys,
            [self.store.key_for(store_mod.StoreTarget(
                va_form_id=self.FORM_ID, storage_name=stored.storage_name,
            ))],
        )
        self.assertNotIn(sub.va_sid, _legacy_attachment_rows_by_submission(self.FORM_ID))
