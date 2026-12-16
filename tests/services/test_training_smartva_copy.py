"""digitva-8jhxc: a training copy carries its source's SmartVA result."""
import sqlalchemy as sa

from app import db
from app.models import (
    MapTrainingCase,
    VaSmartvaResults,
    VaStatuses,
    VaSubmissions,
    VaSubmissionsAuditlog,
)
from app.services import smartva_service
from app.services import training_demo_service as svc
from app.services.case_content_service import get_active_smartva, smartva_summary
from tests.training_demo_fixtures import TrainingDemoTestBase


class TrainingCopySmartvaTests(TrainingDemoTestBase):
    def _result(self, sid, outcome=VaSmartvaResults.OUTCOME_SUCCESS, cause="Pneumonia"):
        sub = db.session.get(VaSubmissions, sid)
        db.session.add(VaSmartvaResults(
            va_sid=sid, payload_version_id=sub.active_payload_version_id, va_smartva_outcome=outcome,
            va_smartva_cause1=cause, va_smartva_age="55.0", va_smartva_gender="2",
        ))

    def test_a_new_session_copies_the_source_result_onto_the_copy(self):
        self._result("src-001")
        self._result("src-002", outcome=VaSmartvaResults.OUTCOME_FAILED, cause=None)
        db.session.commit()
        created = svc.create_training_session("Training SmartVA", self.admin, source_form_id="TRNSRC000001")
        db.session.commit()
        copies = dict(db.session.execute(
            sa.select(MapTrainingCase.source_va_sid, MapTrainingCase.va_sid).where(
                MapTrainingCase.training_session_id == created["training_session_id"])
        ).all())
        self.assertIn("src-001", copies)
        self.assertIn("src-002", copies)
        self.assertIn("src-003", copies)

        with self.app.test_request_context("/"):
            self.assertEqual(smartva_service.smartva_status(copies["src-001"]), smartva_service.SMARTVA_DONE)
            # A failed or missing source result gives the copy none.
            self.assertEqual(smartva_service.smartva_status(copies["src-002"]), smartva_service.SMARTVA_NOT_REQUESTED)
            self.assertEqual(smartva_service.smartva_status(copies["src-003"]), smartva_service.SMARTVA_NOT_REQUESTED)
        # What the workspace feeds the final COD step's SmartVA choice.
        summary = smartva_summary(get_active_smartva(copies["src-001"]))
        self.assertEqual(summary["causes"][0]["cause"], "Pneumonia")
        self.assertIsNone(smartva_summary(get_active_smartva(copies["src-003"])))
        row = db.session.scalar(sa.select(VaSmartvaResults).where(VaSmartvaResults.va_sid == copies["src-001"]))
        self.assertEqual((row.va_smartva_cause1, row.va_smartva_status, row.smartva_run_id),
                         ("Pneumonia", VaStatuses.active, None))
        audit = db.session.scalar(sa.select(VaSubmissionsAuditlog).where(
            VaSubmissionsAuditlog.va_audit_entityid == row.va_smartva_id))
        self.assertEqual(audit.va_audit_action, svc.SMARTVA_COPY_AUDIT_ACTION)

    def test_backfill_is_a_dry_run_by_default_applies_once_and_reverts(self):
        session = svc.create_training_session("Training backfill", self.admin, source_form_id="TRNSRC000001")
        db.session.commit()
        copies = dict(db.session.execute(
            sa.select(MapTrainingCase.source_va_sid, MapTrainingCase.va_sid).where(
                MapTrainingCase.training_session_id == session["training_session_id"])
        ).all())
        self.assertIn("src-004", copies)  # made before its source had a result
        self._result("src-004", cause="Stroke")
        db.session.commit()
        code = session["session_code"]

        def copy_results():
            return db.session.scalars(sa.select(VaSmartvaResults).where(
                VaSmartvaResults.va_sid == copies["src-004"],
                VaSmartvaResults.va_smartva_status == VaStatuses.active)).all()

        dry = svc.backfill_copy_smartva(code)
        self.assertEqual((dry["results_to_copy"], dry["applied"]), (1, False))
        self.assertEqual(copy_results(), [])
        done = svc.backfill_copy_smartva(code, apply=True, actor_id=self.admin.user_id)
        self.assertEqual((done["results_to_copy"], done["applied"]), (1, True))
        self.assertEqual([r.va_smartva_cause1 for r in copy_results()], ["Stroke"])
        # A rerun finds nothing left to copy.
        rerun = svc.backfill_copy_smartva(code, apply=True)
        self.assertEqual(rerun["results_to_copy"], 0)
        self.assertGreater(rerun["copies_without_result"], 0)  # copies whose source has none remain

        # A session closed after the apply can still be reverted.
        svc.close_training_session(code, self.admin)
        self.assertEqual(svc.backfill_copy_smartva(code)["copies_without_result"], 0)  # closed: no backfill
        self.assertEqual(svc.backfill_copy_smartva(code, revert=True),
                         {"backfilled_results_active": 1, "reverted": False})
        undone = svc.backfill_copy_smartva(code, apply=True, revert=True, actor_id=self.admin.user_id)
        self.assertEqual(undone, {"backfilled_results_active": 1, "reverted": True})
        self.assertEqual(copy_results(), [])

    def test_backfill_rechecks_after_locking_a_copy(self):
        session = svc.create_training_session("Training race", self.admin, source_form_id="TRNSRC000001")
        db.session.commit()
        copy_sid = db.session.scalar(sa.select(MapTrainingCase.va_sid).where(
            MapTrainingCase.training_session_id == session["training_session_id"],
            MapTrainingCase.source_va_sid == "src-004",
        ))
        self.assertIsNotNone(copy_sid)
        copy_version = db.session.get(VaSubmissions, copy_sid).active_payload_version_id
        self._result("src-004", cause="Stroke")
        self._result("src-005", cause="Other")
        db.session.commit()
        inserted = []

        def writer_before_lock(conn, cursor, statement, parameters, context, executemany):
            if "FOR UPDATE" not in statement or inserted:
                return
            self.assertIn("FOR UPDATE OF va_submissions", statement)
            self.assertIn("ORDER BY va_submissions.va_sid", statement)
            inserted.append(True)
            conn.execute(sa.insert(VaSmartvaResults).values(
                va_sid=copy_sid, payload_version_id=copy_version,
                va_smartva_outcome=VaSmartvaResults.OUTCOME_SUCCESS,
                va_smartva_cause1="Writer result",
            ))

        sa.event.listen(db.engine, "before_cursor_execute", writer_before_lock)
        try:
            result = svc.backfill_copy_smartva(session["session_code"], apply=True)
        finally:
            sa.event.remove(db.engine, "before_cursor_execute", writer_before_lock)
        self.assertEqual(inserted, [True])
        self.assertEqual((result["results_to_copy"], result["applied"]), (1, True))
        results = db.session.scalars(sa.select(VaSmartvaResults).where(
            VaSmartvaResults.va_sid == copy_sid,
            VaSmartvaResults.va_smartva_status == VaStatuses.active,
        )).all()
        self.assertEqual([row.va_smartva_cause1 for row in results], ["Writer result"])
