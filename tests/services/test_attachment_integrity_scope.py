"""The S3 integrity check compares attachment objects only (digitva-9ubr).

The bucket prefix also holds the SmartVA run archive (``smartva_runs/``) and
the database backups (``db-backups/``); neither is an attachment, so neither
may be called an orphan. Web intake uploads are attachment objects held by
``va_web_intake_attachments`` until a submission links them, so they are
referenced too. Legacy rows (no ``storage_name``) have no object to check:
they are reported as their own count, outside ``clean``.
"""

import io
import uuid
from datetime import datetime, timezone

from moto import mock_aws

from app import db
from app.models import VaSiteMaster, VaStatuses, VaWebIntakeAttachment, VaWebIntakeDraft
from app.models.va_submission_attachments import VaSubmissionAttachments
from app.services import attachment_service as svc
from app.services import attachment_store as store_mod
from tests.services.test_attachment_lifecycle import AttachmentLifecycleBase

OTHER_FORM_ID = "ATTL01AL0102"


def _ensure_fixtures(cls):
    """The draft's site master row and a second form of the same project."""
    from app.models import VaForms

    now = datetime.now(timezone.utc)
    if not db.session.get(VaSiteMaster, cls.SITE_ID):
        db.session.add(VaSiteMaster(
            site_id=cls.SITE_ID, site_name="Attachment Lifecycle Site", site_abbr=cls.SITE_ID,
            site_status=VaStatuses.active, site_registered_at=now, site_updated_at=now,
        ))
    if not db.session.get(VaForms, OTHER_FORM_ID):
        db.session.add(VaForms(
            form_id=OTHER_FORM_ID, project_id=cls.PROJECT_ID, site_id=cls.SITE_ID,
            odk_form_id="ATTL_ODK2", odk_project_id="97", form_type="WHO VA 2022",
            form_status=VaStatuses.active, form_registered_at=now, form_updated_at=now,
        ))
    db.session.commit()


class S3IntegrityScopeTests(AttachmentLifecycleBase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        _ensure_fixtures(cls)

    def setUp(self):
        super().setUp()
        self.mock = mock_aws()
        self.mock.start()
        self.addCleanup(self.mock.stop)
        self.addCleanup(store_mod.reset_s3_clients)
        store_mod.reset_s3_clients()
        old_store = self.app.config.get("ATTACHMENT_STORE")
        self.app.config["ATTACHMENT_STORE"] = svc.STORE_STATE_S3
        self.app.extensions.pop("attachment_store", None)
        self.addCleanup(self.app.extensions.pop, "attachment_store", None)
        self.addCleanup(self.app.config.__setitem__, "ATTACHMENT_STORE", old_store)
        self.store = store_mod.get_attachment_store()
        self.store.client.create_bucket(
            Bucket=self.store.bucket,
            CreateBucketConfiguration={"LocationConstraint": self.app.config["S3_REGION"]},
        )

    # -- fixtures ----------------------------------------------------------

    def _put(self, form_id, storage_name):
        self.store.put(
            store_mod.StoreTarget(va_form_id=form_id, storage_name=storage_name),
            io.BytesIO(b"bytes"), content_type="image/jpeg",
        )

    def _stored_row(self, form_id=None):
        """A submission row whose object is in the bucket."""
        form_id = form_id or self.FORM_ID
        sub = self._submission()
        sub.va_form_id = form_id
        name = uuid.uuid4().hex + ".jpg"
        self._row(sub.va_sid, "photo.jpg", name, store_state=svc.STORE_STATE_S3)
        self._put(form_id, name)
        return name

    def _web_upload(self):
        """An upload of an open draft, not linked to any submission yet."""
        draft = VaWebIntakeDraft(
            project_id=self.PROJECT_ID, site_id=self.SITE_ID, form_id=self.FORM_ID,
            user_id=self.base_coder_user.user_id, unique_id=uuid.uuid4().hex[:12],
            status="draft", meta={}, prefill={},
        )
        db.session.add(draft)
        db.session.flush()
        name = uuid.uuid4().hex + ".png"
        db.session.add(VaWebIntakeAttachment(
            draft_id=draft.draft_id, client_attachment_id=uuid.uuid4(), filename="a.png",
            storage_name=name, store_state=svc.STORE_STATE_S3, mime_type="image/png",
            size_bytes=5, sha256="0" * 64, created_at=datetime.now(timezone.utc),
        ))
        db.session.flush()
        self._put(self.FORM_ID, name)
        return name

    def _non_media_objects(self):
        self.store.put_key("smartva_runs/ATTL01/ATTL01AL0101/run-1/smartva_input.csv",
                           io.BytesIO(b"a,b"), content_type="text/csv")
        self.store.put_key("db-backups/minerva/minerva-20261208.dump",
                           io.BytesIO(b"dump"), content_type="application/octet-stream")

    def _legacy_row(self):
        sub = self._submission()
        self._row(sub.va_sid, "audit.csv", None, local_path="/nowhere/audit.csv")

    # -- tests -------------------------------------------------------------

    def test_archive_and_backup_objects_are_not_orphans(self):
        self._stored_row()
        self._non_media_objects()

        report = svc.s3_integrity_check(form_id=None)

        self.assertEqual(report["orphan_keys"], [])
        self.assertEqual(report["non_media_keys"], 2)
        self.assertTrue(report["clean"])

    def test_an_unlinked_web_upload_is_referenced(self):
        self._stored_row()
        self._web_upload()

        report = svc.s3_integrity_check(form_id=None)

        self.assertEqual(report["orphan_keys"], [])
        self.assertTrue(report["clean"])

    def test_an_unreferenced_media_object_is_still_an_orphan(self):
        self._stored_row()
        stray = uuid.uuid4().hex + ".jpg"
        self._put(self.FORM_ID, stray)

        report = svc.s3_integrity_check(form_id=None)

        self.assertEqual(
            report["orphan_keys"],
            [self.store.key_for(store_mod.StoreTarget(va_form_id=self.FORM_ID, storage_name=stray))],
        )
        self.assertFalse(report["clean"])

    def test_a_form_scope_ignores_other_forms_objects(self):
        self._stored_row(self.FORM_ID)
        self._stored_row(OTHER_FORM_ID)

        report = svc.s3_integrity_check(form_id=self.FORM_ID)

        self.assertEqual(report["orphan_keys"], [])
        self.assertTrue(report["clean"])

    def test_legacy_rows_are_counted_outside_clean(self):
        self._stored_row()
        self._legacy_row()

        report = svc.s3_integrity_check(form_id=None)

        self.assertEqual(report["legacy_rows"], 1)
        self.assertEqual(report["missing_objects"], [])
        self.assertTrue(report["clean"])

    def test_the_summary_carries_the_new_counts(self):
        self._stored_row()
        self._legacy_row()
        self._non_media_objects()

        summary = svc.integrity_check_summary(form_id=None)

        self.assertEqual(summary["legacy_rows"], 1)
        self.assertEqual(summary["non_media_keys"], 2)
        self.assertEqual(summary["orphan_keys"], 0)
        self.assertTrue(summary["clean"])


class LocalIntegrityWebUploadTests(AttachmentLifecycleBase):
    """On the local store an unlinked web intake upload is a live draft's file:
    it must not be reported, or quarantined, as an orphan."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        _ensure_fixtures(cls)

    def test_an_unlinked_web_upload_is_not_an_orphan(self):
        import os

        draft = VaWebIntakeDraft(
            project_id=self.PROJECT_ID, site_id=self.SITE_ID, form_id=self.FORM_ID,
            user_id=self.base_coder_user.user_id, unique_id=uuid.uuid4().hex[:12],
            status="draft", meta={}, prefill={},
        )
        db.session.add(draft)
        db.session.flush()
        name = uuid.uuid4().hex + ".png"
        media_dir = os.path.join(self._tmp_dir.name, self.FORM_ID, "media")
        os.makedirs(media_dir, exist_ok=True)
        path = os.path.join(media_dir, name)
        with open(path, "wb") as handle:
            handle.write(b"png")
        db.session.add(VaWebIntakeAttachment(
            draft_id=draft.draft_id, client_attachment_id=uuid.uuid4(), filename="a.png",
            storage_name=name, local_path=path, store_state=svc.STORE_STATE_LOCAL,
            mime_type="image/png", size_bytes=3, sha256="0" * 64,
            created_at=datetime.now(timezone.utc),
        ))
        db.session.flush()

        report = svc.local_integrity_check(form_id=self.FORM_ID, quarantine_orphans=True)

        self.assertEqual(report["orphan_paths"], [])
        self.assertTrue(os.path.exists(path))

    def _media_file(self, form_id, name):
        import os

        media_dir = os.path.join(self._tmp_dir.name, form_id, "media")
        os.makedirs(media_dir, exist_ok=True)
        path = os.path.join(media_dir, name)
        with open(path, "wb") as handle:
            handle.write(b"x")
        return path

    def test_a_form_scope_never_touches_other_forms_files(self):
        import os

        other = self._media_file(OTHER_FORM_ID, uuid.uuid4().hex + ".jpg")

        report = svc.local_integrity_check(form_id=self.FORM_ID, quarantine_orphans=True)

        self.assertEqual(report["orphan_paths"], [])
        self.assertTrue(os.path.exists(other))

    def test_quarantine_reports_what_it_moved(self):
        import os

        stray = self._media_file(self.FORM_ID, uuid.uuid4().hex + ".jpg")

        report = svc.local_integrity_check(form_id=self.FORM_ID, quarantine_orphans=True)

        self.assertFalse(os.path.exists(stray))
        self.assertEqual(report["quarantined_files"], 1)

    def test_a_pattern_form_id_is_refused_and_moves_nothing(self):
        import os

        mine = self._media_file(self.FORM_ID, uuid.uuid4().hex + ".jpg")
        other = self._media_file(OTHER_FORM_ID, uuid.uuid4().hex + ".jpg")

        for bad in ("ATTL01AL01*", "ATTL01AL010[12]", "../ATTL01AL0101", "ATTL01AL0101/..", "NOSUCHFORM"):
            with self.subTest(form_id=bad):
                with self.assertRaises(svc.IntegrityScopeError):
                    svc.local_integrity_check(form_id=bad, quarantine_orphans=True)
        self.assertTrue(os.path.exists(mine))
        self.assertTrue(os.path.exists(other))

    def test_the_shared_legacy_audit_file_is_never_an_orphan(self):
        import os

        shared = self._media_file(self.FORM_ID, "audit.csv")
        for _ in range(2):
            sub = self._submission()
            self._row(sub.va_sid, "audit.csv", None, local_path=shared)

        report = svc.local_integrity_check(form_id=self.FORM_ID, quarantine_orphans=True)

        self.assertTrue(os.path.exists(shared))
        self.assertEqual(report["orphan_paths"], [])
        self.assertEqual(report["quarantined_files"], 0)
