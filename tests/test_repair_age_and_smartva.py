"""``flask repair age-and-smartva`` (digitva-rgr0u): dry run, age repair with
refusals, forced SmartVA regenerate that keeps the final COD, and the actor
gate. The SmartVA engine is mocked as in tests/services/test_smartva_service.py.
Presence is asserted before absence.
"""
import csv
import os
import tempfile
import uuid
from decimal import Decimal
from unittest.mock import patch

import pandas as pd
import sqlalchemy as sa

from app import db
from app.models import (
    VaFinalAssessments,
    VaSmartvaResults,
    VaStatuses,
    VaSubmissions,
    VaSubmissionsAuditlog,
)
from app.services.submission_payload_version_service import get_active_payload_version
from app.services.workflow.definition import WORKFLOW_CODER_FINALIZED
from app.services.workflow.state_store import (
    get_submission_workflow_state,
    set_submission_workflow_state,
)
from tests.services import test_smartva_service as sva

CHILD_PAYLOAD = {"isChild": "1", "age_child_unit": "years", "age_child_years": "5"}
MV = "app.services.submission_analytics_mv.refresh_submission_analytics_mv"


class RepairAgeAndSmartvaTests(sva.PendingSmartVaSidsTests):
    # Reuses that class's form fixtures and helpers; its own tests are blanked
    # so they do not run a second time here.
    locals().update({n: None for n in dir(sva.PendingSmartVaSidsTests) if n.startswith("test_")})

    def _submission(self, name, payload=None, days=None):
        sub = self._make_submission(name)
        if payload is not None:
            get_active_payload_version(sub.va_sid).payload_data = dict(payload)
        sub.va_deceased_age_normalized_days = days
        sub.va_deceased_age_normalized_years = None if days is None else days / Decimal("365.25")
        sub.va_deceased_age_source = "stored"
        db.session.commit()
        return sub

    def _run(self, rows, *extra, apply=False, actor="base.admin@test.local"):
        tmp = tempfile.mkdtemp()
        sids = os.path.join(tmp, "sids.csv")
        with open(sids, "w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["va_sid", "set"])
            writer.writerows(rows)
        args = ["repair", "age-and-smartva", "--sids-file", sids, *extra]
        if apply:
            args += ["--apply", "--backup-out", os.path.join(tmp, "backup.csv")]
        if actor:
            args += ["--actor", actor]
        with patch(MV) as mv:
            result = self.app.test_cli_runner().invoke(args=args)
        return result, mv, os.path.join(tmp, "backup.csv")

    def _audit_rows(self, sid):
        return db.session.scalars(
            sa.select(VaSubmissionsAuditlog).where(
                VaSubmissionsAuditlog.va_sid == sid,
                VaSubmissionsAuditlog.va_audit_action == "va_age_normalization_repaired",
            )
        ).all()

    def _smartva_frame(self, sid, cause="Pneumonia"):
        return pd.DataFrame([{
            "sid": sid, "age": 5.0, "sex": "male", "cause1": cause, "likelihood1": "High",
            "key_symptom1": "cough", "cause2": None, "likelihood2": None, "key_symptom2": None,
            "cause3": None, "likelihood3": None, "key_symptom3": None, "all_symptoms": "cough",
            "result_for": "for_child", "cause1_icd": "J18", "cause2_icd": None, "cause3_icd": None,
        }])

    def _engine(self, sid, fail=False):
        run = patch("app.utils.va_smartva_runsmartva", side_effect=RuntimeError("boom") if fail else None)
        return (
            patch("app.utils.va_smartva_prepdata"),
            run,
            patch("app.services.smartva_service._read_raw_likelihood_outputs", return_value={}),
            patch("app.utils.va_smartva_formatsmartvaresult", return_value="/fake/output.csv"),
            patch("app.services.smartva_service._read_formatted_results", return_value=self._smartva_frame(sid)),
        )

    # ---- age ----

    def test_dry_run_writes_nothing(self):
        sub = self._submission("uuid:rep-dry", CHILD_PAYLOAD, days=Decimal("0"))
        result, mv, _ = self._run([(sub.va_sid, "age")])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("WOULD AGE CHANGE", result.output)
        self.assertIn("age_changed=1", result.output)
        db.session.expire_all()
        self.assertEqual(db.session.get(VaSubmissions, sub.va_sid).va_deceased_age_normalized_days, Decimal("0"))
        self.assertEqual(self._audit_rows(sub.va_sid), [])
        mv.assert_not_called()

    def test_apply_fixes_child_stored_as_zero_days(self):
        sub = self._submission("uuid:rep-fix", CHILD_PAYLOAD, days=Decimal("0"))
        result, mv, backup = self._run([(sub.va_sid, "age")], apply=True)
        self.assertEqual(result.exit_code, 0, result.output)
        db.session.expire_all()
        fixed = db.session.get(VaSubmissions, sub.va_sid)
        self.assertEqual(fixed.va_deceased_age_normalized_days, Decimal("5") * Decimal("365.25"))
        self.assertEqual(fixed.va_deceased_age_source, "age_child_years")
        audits = self._audit_rows(sub.va_sid)
        self.assertEqual(len(audits), 1)
        self.assertEqual(audits[0].va_audit_byrole, "vaadmin")
        self.assertEqual(audits[0].va_audit_by, self.base_admin_user.user_id)
        self.assertIn("1826.25", audits[0].va_audit_note)
        with open(backup) as handle:
            saved = list(csv.DictReader(handle))
        self.assertEqual(saved[0]["va_sid"], sub.va_sid)
        self.assertEqual(Decimal(saved[0]["va_deceased_age_normalized_days"]), Decimal("0"))
        mv.assert_called_once()

    def test_refuses_none_over_stored_value(self):
        sub = self._submission("uuid:rep-refuse", {}, days=Decimal("100"))
        result, _, _ = self._run([(sub.va_sid, "age")], apply=True)
        self.assertIn("AGE REFUSED", result.output)
        self.assertIn("age_refused=1", result.output)
        db.session.expire_all()
        self.assertEqual(db.session.get(VaSubmissions, sub.va_sid).va_deceased_age_normalized_days, Decimal("100"))
        self.assertEqual(self._audit_rows(sub.va_sid), [])

    def test_unchanged_row_is_skipped(self):
        sub = self._submission("uuid:rep-same", CHILD_PAYLOAD, days=Decimal("5") * Decimal("365.25"))
        sub.va_deceased_age = 0
        sub.va_deceased_age_normalized_years = Decimal("5")
        sub.va_deceased_age_source = "age_child_years"
        db.session.commit()
        result, mv, _ = self._run([(sub.va_sid, "age")], apply=True)
        self.assertIn("AGE UNCHANGED", result.output)
        self.assertIn("age_unchanged=1", result.output)
        self.assertEqual(self._audit_rows(sub.va_sid), [])
        mv.assert_not_called()

    def test_unknown_sid_and_bad_set_are_skipped(self):
        sub = self._submission("uuid:rep-known", CHILD_PAYLOAD, days=Decimal("0"))
        result, _, _ = self._run([("nope-sid", "age"), (sub.va_sid, "everything")])
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("SKIP unknown nope-sid", result.output)
        self.assertIn("SKIP bad set", result.output)
        self.assertIn("skipped=2", result.output)

    def test_apply_needs_an_admin_actor(self):
        sub = self._submission("uuid:rep-actor", CHILD_PAYLOAD, days=Decimal("0"))
        for actor in (None, self.base_coder_user.email, "nobody@test.local"):
            result, _, _ = self._run([(sub.va_sid, "age")], apply=True, actor=actor)
            self.assertNotEqual(result.exit_code, 0, actor)
        db.session.expire_all()
        self.assertEqual(db.session.get(VaSubmissions, sub.va_sid).va_deceased_age_normalized_days, Decimal("0"))
        self.assertEqual(self._audit_rows(sub.va_sid), [])

    # ---- SmartVA ----

    def _finalized_case(self, name):
        sub = self._submission(name, CHILD_PAYLOAD, days=Decimal("0"))
        old = self._add_active_smartva_result(sub.va_sid)
        final = VaFinalAssessments(
            va_sid=sub.va_sid,
            payload_version_id=sub.active_payload_version_id,
            va_finassess_by=self.base_coder_user.user_id,
            va_conclusive_cod="ICD-11 test code",
            va_finassess_status=VaStatuses.active,
        )
        db.session.add(final)
        set_submission_workflow_state(sub.va_sid, WORKFLOW_CODER_FINALIZED, reason="test", by_role="test")
        db.session.commit()
        return sub, old, final

    def test_force_regenerate_on_finalized_case_keeps_final_cod(self):
        sub, old, final = self._finalized_case("uuid:rep-force")
        p = self._engine(sub.va_sid)
        with p[0], p[1], p[2], p[3], p[4]:
            result, _, _ = self._run([(sub.va_sid, "smartva")], apply=True)
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("SMARTVA REGENERATED", result.output)
        self.assertIn("smartva_regenerated=1", result.output)
        db.session.expire_all()
        active = db.session.scalars(
            sa.select(VaSmartvaResults).where(
                VaSmartvaResults.va_sid == sub.va_sid,
                VaSmartvaResults.va_smartva_status == VaStatuses.active,
            )
        ).all()
        self.assertEqual(len(active), 1)
        self.assertEqual(active[0].va_smartva_cause1, "Pneumonia")
        self.assertNotEqual(active[0].va_smartva_id, old.va_smartva_id)
        self.assertEqual(db.session.get(VaSmartvaResults, old.va_smartva_id).va_smartva_status, VaStatuses.deactive)
        self.assertEqual(db.session.get(VaFinalAssessments, final.va_finassess_id).va_finassess_status, VaStatuses.active)
        self.assertEqual(db.session.get(VaFinalAssessments, final.va_finassess_id).va_conclusive_cod, "ICD-11 test code")
        self.assertEqual(get_submission_workflow_state(sub.va_sid), WORKFLOW_CODER_FINALIZED)

    def test_failed_regenerate_keeps_old_result(self):
        sub, old, _ = self._finalized_case("uuid:rep-fail")
        p = self._engine(sub.va_sid, fail=True)
        with p[0], p[1], p[2], p[3], p[4]:
            result, _, _ = self._run([(sub.va_sid, "smartva")], apply=True)
        self.assertEqual(result.exit_code, 0, result.output)
        self.assertIn("SMARTVA FAILED", result.output)
        self.assertIn("smartva_failed=1", result.output)
        db.session.expire_all()
        self.assertEqual(db.session.get(VaSmartvaResults, old.va_smartva_id).va_smartva_status, VaStatuses.active)
