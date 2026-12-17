"""Frozen training media publication and reuse with a synthetic corpus."""

from pathlib import Path
from unittest import mock

import sqlalchemy as sa

from app import db
from app.models import (
    MapTrainingCase,
    VaSubmissionAttachments,
    VaSubmissionPayloadVersion,
    VaSubmissions,
)
from app.models.mas_training_corpus_media import TRAINING_CORPUS_MEDIA_FORM, MasTrainingCorpusMedia
from app.services import training_demo_service as svc
from app.services.attachment_store import AttachmentStoreError, get_attachment_store
from app.services.submission_payload_version_service import write_payload_version
from tests.training_demo_fixtures import SRC_FORM, TrainingDemoTestBase, source_payload


class TrainingCorpusMediaTests(TrainingDemoTestBase):
    def setUp(self):
        super().setUp()
        self.corpus_path = svc.CORPUS_DIR / f"{svc.CORPUS_NAME}.txt"
        self.corpus_path.parent.mkdir(exist_ok=True)
        self.corpus_path.write_text(
            "".join(f"{SRC_FORM},src-{i:03d}\n" for i in range(1, 11)), encoding="utf-8",
        )
        self.addCleanup(self.corpus_path.unlink)
        corpus_size = mock.patch.object(svc, "CORPUS_SIZE", 10)
        corpus_size.start()
        self.addCleanup(corpus_size.stop)
        self.media_dir = Path(self._tmp.name, TRAINING_CORPUS_MEDIA_FORM, "media")
        self.addCleanup(self._remove_frozen_files)

    def _remove_frozen_files(self):
        for path in self.media_dir.glob("*"):
            path.unlink()
        if self.media_dir.is_dir():
            self.media_dir.rmdir()

    def test_publish_once_then_single_add_and_csv_import_only_link_media(self):
        preview = svc.freeze_corpus_media()
        self.assertEqual((preview["cases"], preview["attachments"], preview["objects_written"]), (10, 3, 0))
        self.assertFalse(preview["published"])
        self.assertFalse(list(self.media_dir.glob("*")))

        published = svc.freeze_corpus_media(apply=True)
        self.assertEqual((published["attachments"], published["objects_written"]), (3, 3))
        self.assertTrue(published["published"])
        rerun = svc.freeze_corpus_media(apply=True)
        self.assertEqual(rerun["objects_written"], 0)

        session = svc.create_training_session("Shared media", self.admin, session_type="coder", coder_slots=2)
        first, second = self._user("frozen.first"), self._user("frozen.second")
        store = get_attachment_store()
        with (
            mock.patch.object(store, "put", side_effect=AssertionError("enrolment wrote a media object")),
            mock.patch.object(store, "open_local_path", side_effect=AssertionError("enrolment read a media object")),
        ):
            svc.add_participant(session["session_code"], first.email, "coder", self.admin)
            result = svc.import_trainees(
                session["session_code"],
                [{"email": second.email, "name": "", "phone": "", "_line_number": 2}],
                "coder", self.admin, dry_run=False,
            )
        self.assertTrue(result["applied"])
        rows = db.session.execute(
            sa.select(VaSubmissionAttachments, MapTrainingCase.source_va_sid)
            .join(MapTrainingCase, MapTrainingCase.va_sid == VaSubmissionAttachments.va_sid)
            .where(MapTrainingCase.training_session_id == session["training_session_id"])
        ).all()
        self.assertEqual(len(rows), 6)
        self.assertEqual(len({row.storage_name for row, _ in rows}), 6)
        self.assertEqual(len({row.training_media_name for row, _ in rows}), 3)
        for row, source_sid in rows:
            self.assertEqual((self.media_dir / row.training_media_name).read_bytes(), self.source_bytes[source_sid])
            self.assertEqual(row.mime_type, "image/jpeg")
        self.assertEqual(len(list(self.media_dir.iterdir())), 3)
        old = db.session.scalars(
            sa.select(VaSubmissionAttachments).where(VaSubmissionAttachments.va_sid.like("trn-S001-%"))
        ).all()
        self.assertEqual(len(old), 3)
        self.assertTrue(all(row.training_media_name is None for row in old))

    def test_failed_publication_removes_created_objects_and_retry_can_publish(self):
        store = get_attachment_store()
        put = store.put
        written = []

        def fail_second_put(*args, **kwargs):
            written.append(put(*args, **kwargs))
            if len(written) == 2:
                raise AttachmentStoreError("synthetic write failure")
            return written[-1]

        with mock.patch.object(store, "put", side_effect=fail_second_put):
            with self.assertRaises(svc.TrainingDemoError) as raised:
                svc.freeze_corpus_media(apply=True)
        self.assertEqual(raised.exception.code, "corpus_media_unavailable")
        self.assertEqual(len(written), 2)
        self.assertFalse(any(Path(path).exists() for path in written))
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(MasTrainingCorpusMedia)), 0)
        self.assertEqual(svc.freeze_corpus_media(apply=True)["objects_written"], 3)

    def test_missing_expected_media_requires_explicit_acceptance(self):
        missing_key = db.session.get(VaSubmissionAttachments, ("src-001", "img_1.jpg"))
        missing_key.storage_name = "missing-file.img"
        missing_key.local_path = None
        never_stored = db.session.get(VaSubmissionAttachments, ("src-002", "img_2.jpg"))
        never_stored.storage_name = None
        db.session.add(VaSubmissionAttachments(
            va_sid="src-003", filename="too-large.jpg", exists_on_odk=True, refused_reason="too_large",
        ))
        db.session.commit()

        preview = svc.freeze_corpus_media()
        self.assertEqual(preview["new_missing_expected"], 2)
        self.assertEqual((preview["attachments_skipped"], preview["attachments_not_stored"]), (1, 2))
        with self.assertRaises(svc.TrainingDemoError) as raised:
            svc.freeze_corpus_media(apply=True)
        self.assertEqual(raised.exception.code, "corpus_media_missing")
        self.assertFalse(list(self.media_dir.glob("*")))
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(MasTrainingCorpusMedia)), 0)

        published = svc.freeze_corpus_media(apply=True, allow_missing=True)
        self.assertTrue(published["published"])
        self.assertEqual((published["objects_written"], published["new_missing_expected"]), (1, 2))
        self.assertEqual(svc.freeze_corpus_media(apply=True)["objects_written"], 0)

    def test_selected_payload_drift_prevents_admission(self):
        svc.freeze_corpus_media(apply=True)
        session = svc.create_training_session("Frozen payload", self.admin, session_type="coder", coder_slots=1)
        user = self._user("frozen.drift")
        first = db.session.get(VaSubmissions, "src-001")
        old_version = db.session.get(VaSubmissionPayloadVersion, first.active_payload_version_id)
        old_version.version_status = "superseded"
        db.session.flush()
        new_version = VaSubmissionPayloadVersion(va_sid=first.va_sid, version_status="active")
        write_payload_version(new_version, source_payload(1), new=True)
        db.session.add(new_version)
        db.session.flush()
        first.active_payload_version_id = new_version.payload_version_id
        db.session.commit()
        with self.assertRaises(svc.TrainingDemoError) as raised:
            svc.add_participant(session["session_code"], user.email, "coder", self.admin)
        self.assertEqual(raised.exception.code, "corpus_media_drift")
        self.assertFalse(self._session_sids(session["training_session_id"]))
        self.assertEqual(len(list(self.media_dir.iterdir())), 3)
        self.assertEqual(svc.freeze_corpus_media(apply=True)["objects_written"], 1)
        self.assertEqual(svc.add_participant(session["session_code"], user.email, "coder", self.admin)["coder_slot"], 1)
        self.assertEqual(len(list(self.media_dir.iterdir())), 4)

    def test_batch_rollback_preserves_published_files(self):
        svc.freeze_corpus_media(apply=True)
        session = svc.create_training_session("Rollback", self.admin, session_type="coder", coder_slots=1)
        user = self._user("frozen.rollback")
        db.session.commit()
        before = {path.name: path.read_bytes() for path in self.media_dir.iterdir()}
        with mock.patch.object(svc, "_write_participant", side_effect=RuntimeError("synthetic grant failure")):
            with self.assertRaisesRegex(RuntimeError, "synthetic grant failure"):
                svc.add_participant(session["session_code"], user.email, "coder", self.admin)
        self.assertFalse(self._session_sids(session["training_session_id"]))
        self.assertEqual({path.name: path.read_bytes() for path in self.media_dir.iterdir()}, before)
