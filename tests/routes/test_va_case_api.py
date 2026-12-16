"""GET /api/v1/va/<sid>/workspace and /categories/<code> (digitva-xl43 phase 2).

The coding and review workspace content over JSON, with the browser cookie or
a device bearer token alike. The reads are ``case_content_service`` (shared
with the web partials); this covers the gate, the step state, the category
bodies and the section cache key. Device enrolment helpers are reused from
tests/routes/test_device_api.py.
"""
import io
import uuid
from datetime import UTC, datetime
from unittest.mock import patch

import sqlalchemy as sa

from app import cache as flask_cache
from app import db, limiter
from app.models import (
    MasCategoryDisplayConfig,
    MasFieldDisplayConfig,
    MasFormTypes,
    MasSubcategoryOrder,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaAllocation,
    VaAllocations,
    VaCoderReview,
    VaFinalAssessments,
    VaForms,
    VaInitialAssessments,
    VaNarrativeAssessment,
    VaProjectMaster,
    VaReviewerFinalAssessments,
    VaReviewerInitialAssessments,
    VaSmartvaResults,
    VaSocialAutopsyAnalysis,
    VaSocialAutopsyAnalysisOption,
    VaSubmissionsAuditlog,
    VaStatuses,
    VaSubmissions,
    VaSubmissionWorkflow,
    VaUserAccessGrants,
    VaUsernotes,
)
from app.services import case_content_service as case_content
from app.services.authz import invalidate
from app.services.category_rendering_service import get_category_rendering_service
from app.services.final_cod_authority_service import start_recode_episode
from app.services.narrative_qa_service import NARRATIVE_QA_FIELDS
from app.services.social_autopsy_analysis_service import SOCIAL_AUTOPSY_ANALYSIS_QUESTIONS
from app.services.submission_payload_version_service import (
    ensure_active_payload_version,
    get_active_payload_version,
)
from app.services.user_note_service import get_active_note, save_note
from app.services.workflow.definition import (
    WORKFLOW_CODER_FINALIZED,
    WORKFLOW_CODING_IN_PROGRESS,
    WORKFLOW_REVIEWER_CODING_IN_PROGRESS,
)
from tests.base import BaseTestCase
from tests.routes import test_device_api as device_tests

_DEV = device_tests.DeviceApiTests.__dict__
_CODER_EMAIL = "base.coder@test.local"
_CODER_PASSWORD = "BaseCoder123"
_COD = "I24-Other acute ischaemic heart diseases"
BASE = "/api/v1/va"


class VaCaseApiTests(BaseTestCase):
    FORM_TYPE_CODE = "XL43P2_VA"
    FORM_ID = f"{BaseTestCase.BASE_PROJECT_ID}{BaseTestCase.BASE_SITE_ID}P2"
    # The coder signs a device in through an interviewer grant of their own;
    # that project is also the out-of-scope case for coding.
    DEVICE_PROJECT_ID = "XL43D"
    DEVICE_SITE_ID = "XD43"
    DEVICE_FORM_ID = f"{DEVICE_PROJECT_ID}{DEVICE_SITE_ID}01"[:12]
    PROJECT_ID = DEVICE_PROJECT_ID
    SITE_ID = DEVICE_SITE_ID

    _make_project = _DEV["_make_project"]
    _make_site = _DEV["_make_site"]
    _grant = _DEV["_grant"]
    _code = _DEV["_code"]
    _enrol = _DEV["_enrol"]
    _sign_in = _DEV["_sign_in"]
    _session = _DEV["_session"]
    _bearer = _DEV["_bearer"]

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        now = datetime.now(UTC)
        cls._ensure_base_research_project_and_site()
        form_type = db.session.scalar(
            sa.select(MasFormTypes).where(MasFormTypes.form_type_code == cls.FORM_TYPE_CODE)
        )
        if form_type is None:
            form_type = MasFormTypes(
                form_type_code=cls.FORM_TYPE_CODE, form_type_name="Workspace API Form", is_active=True
            )
            db.session.add(form_type)
            db.session.flush()
        cls.form_type_id = form_type.form_type_id
        # cat1 shows to both roles, its fields in a non-alphabetical order;
        # catc to coders only; the narrative category holds the NQA gate.
        for code, label, order, coder, reviewer, mode in (
            ("cat1", "Category One", 1, True, True, "table_sections"),
            ("catc", "Coder Only", 2, True, False, "table_sections"),
            ("vanarrationanddocuments", "Narrative", 3, True, True, "attachments"),
            ("social_autopsy", "Social Autopsy", 4, True, True, "table_sections"),
        ):
            if db.session.scalar(sa.select(MasCategoryDisplayConfig).where(
                MasCategoryDisplayConfig.form_type_id == cls.form_type_id,
                MasCategoryDisplayConfig.category_code == code,
            )) is None:
                db.session.add(MasCategoryDisplayConfig(
                    form_type_id=cls.form_type_id, category_code=code, display_label=label,
                    nav_label=label, display_order=order, render_mode=mode,
                    show_to_coder=coder, show_to_reviewer=reviewer,
                    show_to_site_pi_datamanager=True, always_include=True,
                    is_default_start=code == "cat1", is_active=True,
                ))
        for category, sub in (("cat1", "sub1"), ("catc", "subc")):
            if db.session.scalar(sa.select(MasSubcategoryOrder).where(
                MasSubcategoryOrder.form_type_id == cls.form_type_id,
                MasSubcategoryOrder.category_code == category,
                MasSubcategoryOrder.subcategory_code == sub,
            )) is None:
                db.session.add(MasSubcategoryOrder(
                    form_type_id=cls.form_type_id, category_code=category, subcategory_code=sub,
                    subcategory_name=f"Sub {sub}", display_order=1, is_active=True,
                ))
        for field_id, category, sub, label, is_pii, order in (
            ("FldZ", "cat1", "sub1", "Zulu", False, 1),
            ("FldA", "cat1", "sub1", "Alpha", False, 2),
            ("FldM", "cat1", "sub1", "Mike", False, 3),
            ("FldPii", "cat1", "sub1", "Real Name", True, 4),
            ("survey_district", "cat1", "sub1", "Survey district", True, 5),
            ("survey_state", "cat1", "sub1", "Survey state", True, 6),
            ("FldC", "catc", "subc", "Coder Field", False, 1),
        ):
            if db.session.scalar(sa.select(MasFieldDisplayConfig).where(
                MasFieldDisplayConfig.form_type_id == cls.form_type_id,
                MasFieldDisplayConfig.field_id == field_id,
            )) is None:
                db.session.add(MasFieldDisplayConfig(
                    form_type_id=cls.form_type_id, field_id=field_id, category_code=category,
                    subcategory_code=sub, short_label=label, is_pii=is_pii, is_active=True,
                    display_order=order,
                ))
        db.session.flush()
        if db.session.get(VaForms, cls.FORM_ID) is None:
            db.session.add(VaForms(
                form_id=cls.FORM_ID, project_id=cls.BASE_PROJECT_ID, site_id=cls.BASE_SITE_ID,
                odk_form_id="XL43_P2_FORM", odk_project_id="45", form_type="Workspace API Form",
                form_type_id=cls.form_type_id, form_status=VaStatuses.active,
                form_registered_at=now, form_updated_at=now,
            ))
        if db.session.get(VaProjectMaster, cls.DEVICE_PROJECT_ID) is None:
            cls._make_project(cls.DEVICE_PROJECT_ID, cls.DEVICE_SITE_ID, now)
        cls._grant(cls.base_coder_user, cls.DEVICE_PROJECT_ID)
        cls.reviewer = cls._make_user(f"xl43p2.rev.{uuid.uuid4().hex[:6]}@test.local", "Reviewer123")
        cls.reviewer_id = str(cls.reviewer.user_id)
        db.session.add(VaUserAccessGrants(
            user_id=cls.reviewer.user_id, role=VaAccessRoles.reviewer,
            scope_type=VaAccessScopeTypes.project, project_id=cls.BASE_PROJECT_ID,
            notes="xl43p2", grant_status=VaStatuses.active,
        ))
        db.session.commit()

    def setUp(self):
        super().setUp()
        limiter.reset()
        flask_cache.clear()
        self.addCleanup(flask_cache.clear)
        self.client = device_tests._FreshGClient(self.app, self.app.response_class, use_cookies=True)
        self._device_for = {}
        self._mode()
        invalidate(self.base_coder_user.user_id)
        invalidate(self.reviewer.user_id)

    def _mode(self, masked=False, nqa=False, social_autopsy=False):
        project = db.session.get(VaProjectMaster, self.BASE_PROJECT_ID)
        project.masked_cod_required = masked
        project.icd_classification = "icd10"
        project.cod_entry_mode = "simple"
        project.narrative_qa_enabled = nqa
        project.social_autopsy_enabled = social_autopsy
        project.reviewer_social_autopsy_enabled = social_autopsy
        db.session.commit()

    def _case(
        self,
        *,
        form_id=None,
        payload=None,
        state=WORKFLOW_CODING_IN_PROGRESS,
        allocated_to=None,
        allocation_for=VaAllocation.coding,
    ):
        sid = f"uuid:xl43p2-{uuid.uuid4().hex[:10]}"
        now = datetime.now(UTC)
        submission = VaSubmissions(
            va_sid=sid, va_form_id=form_id or self.FORM_ID, va_submission_date=now,
            va_odk_updatedat=now, va_data_collector="Collector", va_instance_name=sid,
            va_uniqueid_real=sid, va_uniqueid_masked=f"masked-{sid}", va_consent="yes",
            va_narration_language="English", va_deceased_age=60, va_deceased_gender="Male",
            va_summary=[], va_catcount={}, va_category_list=[],
        )
        db.session.add(submission)
        db.session.flush()
        db.session.add(VaSubmissionWorkflow(
            va_sid=sid, workflow_state=state, workflow_reason="test_seed",
            workflow_updated_by_role="vasystem",
        ))
        ensure_active_payload_version(
            submission,
            payload_data=payload or {"FldZ": "z-val", "FldA": "a-val", "FldM": "m-val", "FldC": "c-val"},
            source_updated_at=now, created_by_role="vasystem",
        )
        if allocated_to is not None:
            # One active allocation per user and kind: the newest case holds it.
            db.session.execute(sa.update(VaAllocations).where(
                VaAllocations.va_allocated_to == allocated_to,
                VaAllocations.va_allocation_for == allocation_for,
                VaAllocations.va_allocation_status == VaStatuses.active,
            ).values(va_allocation_status=VaStatuses.deactive))
            db.session.add(VaAllocations(
                va_allocation_id=uuid.uuid4(), va_sid=sid, va_allocated_to=allocated_to,
                va_allocation_for=allocation_for, va_allocation_status=VaStatuses.active,
            ))
        db.session.commit()
        return sid

    def _coding_case(self, **kwargs):
        return self._case(allocated_to=self.base_coder_user.user_id, **kwargs)

    def _reviewing_case(self):
        return self._case(
            state=WORKFLOW_REVIEWER_CODING_IN_PROGRESS,
            allocated_to=self.reviewer.user_id, allocation_for=VaAllocation.reviewing,
        )

    def _get(self, sid, tail, mode="coding", user=None, headers=None):
        if headers is None:
            self._login(user or self.base_coder_id)
        query = {} if mode is None else {"mode": mode}
        return self.client.get(f"{BASE}/{sid}/{tail}", query_string=query, headers=headers or {})

    def _workspace(self, sid, **kwargs):
        response = self._get(sid, "workspace", **kwargs)
        self.assertEqual(response.status_code, 200, response.get_json())
        return response.get_json()

    def _initial(self, sid, user=None, **fields):
        values = {
            "va_immediate_cod": _COD, "va_antecedent_cod": "B20 HIV disease",
            "va_other_conditions": "I10 - Essential Hypertension | E11 - Diabetes", **fields,
        }
        row = VaInitialAssessments(va_sid=sid, va_iniassess_by=user or self.base_coder_user.user_id, **values)
        db.session.add(row)
        db.session.commit()
        return row

    # -- gate ------------------------------------------------------------------

    def test_mode_is_required_and_must_be_known(self):
        sid = self._coding_case()
        self.assertEqual(self._get(sid, "workspace", mode="view").status_code, 200)
        for mode in (None, "bogus", ""):
            response = self._get(sid, "workspace", mode=mode)
            self.assertEqual(
                (response.status_code, response.get_json()["code"]), (400, "invalid_request"), mode
            )
        self.assertEqual(self._get(sid, "categories/cat1", mode="bogus").status_code, 400)

    def test_a_coder_without_an_allocation_is_refused(self):
        sid = self._case()
        # Present: the same caller opens a case they hold.
        self.assertEqual(self._get(self._coding_case(), "workspace").status_code, 200)
        response = self._get(sid, "workspace")
        self.assertEqual((response.status_code, response.get_json()["code"]), (403, "no_allocation"))
        self.assertEqual(self._get(sid, "categories/cat1").status_code, 403)

    def test_an_unknown_case_is_404(self):
        response = self._get("uuid:does-not-exist", "workspace")
        self.assertEqual((response.status_code, response.get_json()["code"]), (404, "not_found"))

    def test_a_case_outside_the_coders_scope_is_refused_despite_an_allocation(self):
        sid = self._coding_case(form_id=self.DEVICE_FORM_ID)
        self.assertIsNotNone(db.session.scalar(sa.select(VaAllocations).where(
            VaAllocations.va_sid == sid, VaAllocations.va_allocation_status == VaStatuses.active)))
        response = self._get(sid, "workspace")
        self.assertEqual((response.status_code, response.get_json()["code"]), (403, "forbidden"))

    def test_the_mode_must_match_the_callers_role(self):
        coding = self._coding_case()
        reviewing = self._reviewing_case()
        self.assertEqual(self._get(reviewing, "workspace", mode="reviewing", user=self.reviewer_id).status_code, 200)
        self.assertEqual(self._get(coding, "workspace", mode="coding").status_code, 200)
        for sid, mode, user in (
            (coding, "reviewing", self.base_coder_id),
            (reviewing, "coding", self.reviewer_id),
        ):
            response = self._get(sid, "workspace", mode=mode, user=user)
            self.assertEqual((response.status_code, response.get_json()["code"]), (403, "forbidden"))

    def test_a_reviewer_without_an_allocation_is_refused(self):
        sid = self._case(state=WORKFLOW_REVIEWER_CODING_IN_PROGRESS)
        response = self._get(sid, "workspace", mode="reviewing", user=self.reviewer_id)
        self.assertEqual((response.status_code, response.get_json()["code"]), (403, "no_allocation"))

    def test_a_bearer_credential_works_and_no_credential_is_401(self):
        sid = self._coding_case()
        _device, tokens = self._session(email=_CODER_EMAIL, password=_CODER_PASSWORD)
        bearer_only = device_tests._FreshGClient(self.app, self.app.response_class, use_cookies=True)
        response = bearer_only.get(
            f"{BASE}/{sid}/workspace", query_string={"mode": "coding"}, headers=self._bearer(tokens)
        )
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertEqual(response.get_json()["case"]["va_sid"], sid)
        anonymous = device_tests._FreshGClient(self.app, self.app.response_class, use_cookies=True)
        self.assertEqual(
            anonymous.get(f"{BASE}/{sid}/workspace", query_string={"mode": "coding"}).status_code, 401
        )

    # -- workspace: step state ------------------------------------------------------

    def test_an_unmasked_project_goes_straight_to_the_final(self):
        sid = self._coding_case()
        response = self._get(sid, "workspace")
        body = response.get_json()
        self.assertEqual(body["step"], "final")
        self.assertEqual(body["case"]["instance_name"], f"masked-{sid}")
        self.assertEqual(body["case"]["form_type_code"], self.FORM_TYPE_CODE)
        self.assertEqual(body["case"]["project_mode"], "unmasked_simple")
        self.assertEqual(body["case"]["workflow_state"], WORKFLOW_CODING_IN_PROGRESS)
        self.assertEqual(body["blocked_by"], [])
        self.assertIsInstance(body["other_conditions_options"], list)
        self.assertTrue(body["other_conditions_options"])
        self.assertEqual(response.headers["Cache-Control"], "private, no-store, max-age=0")

    def test_authorized_workspace_exposes_allocation_linked_coding_timestamps(self):
        sid = self._coding_case()
        allocation = db.session.scalar(sa.select(VaAllocations).where(
            VaAllocations.va_sid == sid,
            VaAllocations.va_allocated_to == self.base_coder_user.user_id,
            VaAllocations.va_allocation_for == VaAllocation.coding,
            VaAllocations.va_allocation_status == VaStatuses.active,
        ))
        self.assertIsNotNone(allocation)
        allocation.va_allocation_createdat = datetime(2026, 10, 28, 9, 0)
        initial = self._initial(sid, va_iniassess_createdat=datetime(2026, 10, 28, 9, 20))
        version = get_active_payload_version(sid).payload_version_id
        final = VaFinalAssessments(
            va_sid=sid,
            va_finassess_by=self.base_coder_user.user_id,
            payload_version_id=version,
            va_conclusive_cod="A16 final result",
            va_finassess_status=VaStatuses.active,
            va_finassess_createdat=datetime(2026, 10, 28, 10, 0),
        )
        db.session.add_all([
            final,
            VaSubmissionsAuditlog(
                va_sid=sid,
                va_audit_byrole="vacoder",
                va_audit_by=self.base_coder_user.user_id,
                va_audit_operation="c",
                va_audit_action="DORIS processing completed",
                va_audit_entityid=allocation.va_allocation_id,
                va_audit_createdat=datetime(2026, 10, 28, 9, 15),
            ),
        ])
        db.session.commit()

        timeline = self._workspace(sid)["codingTimelineV1"]
        self.assertEqual(
            timeline,
            [
                {"event": "coding_allocated", "at": "2026-10-28T09:00:00+00:00"},
                {"event": "doris_processed", "at": "2026-10-28T09:15:00+00:00"},
                {"event": "initial_saved", "at": "2026-10-28T09:20:00+00:00"},
                {"event": "final_saved", "at": "2026-10-28T10:00:00+00:00"},
            ],
        )
        self.assertNotIn("telemetry", self._workspace(sid))
        stranger = self._make_user(f"xl43p2.timeline.{uuid.uuid4().hex[:6]}@test.local", "Other123")
        denied = self._get(sid, "workspace", user=str(stranger.user_id))
        self.assertEqual(denied.status_code, 403)

    def test_masked_step_one_then_final_after_a_saved_step_one(self):
        self._mode(masked=True)
        sid = self._coding_case()
        before = self._workspace(sid)
        self.assertEqual(before["step"], "initial")
        self.assertIsNone(before["assessments"]["initial"])
        self._initial(sid)
        after = self._workspace(sid)
        self.assertEqual(after["step"], "final")
        saved = after["assessments"]["initial"]
        self.assertEqual(saved["immediate_cod"], _COD)
        self.assertEqual(saved["antecedent_cod"], "B20 HIV disease")
        self.assertEqual(saved["other_conditions"], ["I10 - Essential Hypertension", "E11 - Diabetes"])
        self.assertEqual(after["assessments"]["initial_prefill"]["id"], saved["id"])

    def test_code_titles_name_the_saved_icd10_codes(self):
        from app.models.mas_icd10_2019_2 import MasIcd1020192
        code = f"Z{uuid.uuid4().hex[:3].upper()}"
        db.session.add(MasIcd1020192(
            code=code, title="Test title for a saved code", node_type="category",
            semantic_level="detailed_code", source_version="2019-2",
        ))
        db.session.commit()
        self._mode(masked=True)
        sid = self._coding_case()
        self.assertEqual(self._workspace(sid)["code_titles"], {})
        self._initial(sid, va_immediate_cod=code, va_antecedent_cod="not a code")
        after = self._workspace(sid)
        self.assertEqual(after["assessments"]["initial"]["immediate_cod"], code)
        self.assertEqual(after["code_titles"], {code: "Test title for a saved code"})

    def test_another_coders_step_one_is_not_shown_and_does_not_advance_the_step(self):
        self._mode(masked=True)
        sid = self._coding_case()
        other = self._make_user(f"xl43p2.other.{uuid.uuid4().hex[:6]}@test.local", "Other123")
        self._initial(sid, user=other.user_id)
        body = self._workspace(sid)
        self.assertEqual(body["step"], "initial")
        self.assertIsNone(body["assessments"]["initial"])
        self.assertIsNone(body["assessments"]["initial_prefill"])

    def _recoding_own_not_codeable(self):
        """A coder recoding their own Not Codeable (digitva-p0qar): the review
        stays active, a recode episode with no base final is open."""
        sid = self._coding_case()
        db.session.add(VaCoderReview(
            va_sid=sid, va_creview_by=self.base_coder_user.user_id, va_creview_reason="no_info",
        ))
        start_recode_episode(sid, self.base_coder_user.user_id)
        db.session.commit()
        return sid

    def test_recoding_own_not_codeable_offers_the_final_when_unmasked(self):
        self._mode(masked=False)
        body = self._workspace(self._recoding_own_not_codeable())
        self.assertEqual(body["step"], "final")

    def test_recoding_own_not_codeable_offers_step_one_when_masked(self):
        self._mode(masked=True)
        body = self._workspace(self._recoding_own_not_codeable())
        self.assertEqual(body["step"], "initial")

    def test_web_coding_panel_loads_the_cod_form_while_recoding_own_not_codeable(self):
        from pathlib import Path
        from jinja2 import Environment, FileSystemLoader
        self._mode(masked=True)
        sid = self._recoding_own_not_codeable()
        artifacts = case_content.get_case_artifacts(
            va_sid=sid, va_partial="va_cod_assessment", va_action="vacode",
            va_actiontype="varesumecoding", project=None, user_id=self.base_coder_user.user_id,
        )
        self.assertIsNone(artifacts.vaerrexists)
        # Outside a recode the Not Codeable still counts as done.
        done = self._coding_case()
        db.session.add(VaCoderReview(
            va_sid=done, va_creview_by=self.base_coder_user.user_id, va_creview_reason="no_info"))
        db.session.commit()
        self.assertIsNotNone(case_content.get_case_artifacts(
            va_sid=done, va_partial="va_cod_assessment", va_action="vacode",
            va_actiontype="varesumecoding", project=None, user_id=self.base_coder_user.user_id,
        ).vaerrexists)

        env = Environment(loader=FileSystemLoader(str(Path(__file__).resolve().parents[2] / "app" / "templates")))
        rendered = env.get_template("va_formcategory_partials/_va_cod_assessment_panel.html").render(
            va_action="vacode", va_actiontype="varesumecoding", va_sid=sid,
            vaerrexists=artifacts.vaerrexists, vainiexists=artifacts.vainiexists,
            url_for=lambda endpoint, **kw: f"/{kw.get('va_partial')}", csrf_token=lambda: "t",
        )
        self.assertIn('hx-get="/vainitialasses"', rendered)

    def test_a_not_codeable_review_without_a_step_one_is_done(self):
        self._mode(masked=True)
        sid = self._coding_case()
        db.session.add(VaCoderReview(
            va_sid=sid, va_creview_by=self.base_coder_user.user_id, va_creview_reason="no_info",
        ))
        db.session.commit()
        body = self._workspace(sid)
        self.assertEqual(body["step"], "done")
        self.assertEqual(body["assessments"]["not_codeable"]["reason"], "no_info")

    def test_the_recode_resume_prefill_falls_back_to_the_latest_prior_step_one(self):
        sid = self._coding_case()
        uid = self.base_coder_user.user_id
        prior = self._initial(sid, va_iniassess_status=VaStatuses.deactive)
        # Present: the prior draft exists but is not an active Step 1.
        self.assertEqual(prior.va_iniassess_status, VaStatuses.deactive)
        self.assertIsNone(case_content.get_step1_prefill(sid, uid, "vacode", recode_resume=True))
        start_recode_episode(sid, uid)
        db.session.commit()
        self.assertIsNone(case_content.get_step1_prefill(sid, uid, "vacode", recode_resume=False))
        found = case_content.get_step1_prefill(sid, uid, "vacode", recode_resume=True)
        self.assertEqual(found.va_iniassess_id, prior.va_iniassess_id)
        body = self._workspace(sid)
        self.assertIsNone(body["assessments"]["initial"])
        self.assertEqual(body["assessments"]["initial_prefill"]["id"], str(prior.va_iniassess_id))

    # -- workspace: ICD catalogue, NQA and Social Autopsy (xl43.6, xl43.7) -------

    def _set_project(self, **columns):
        project = db.session.get(VaProjectMaster, self.BASE_PROJECT_ID)
        for name, value in columns.items():
            setattr(project, name, value)
        db.session.commit()

    def _post(self, sid, tail, body, user=None):
        self._login(user or self.base_coder_id)
        return self.client.post(f"{BASE}/{sid}/{tail}", json=body, headers=self._csrf_headers())

    def _smartva_get(self, sid, user=None):
        self._login(user or self.base_coder_id)
        return self.client.get(f"/api/v1/coding/submissions/{sid}/smartva")

    def _smartva_post(self, sid, body=None, user=None):
        self._login(user or self.base_coder_id)
        return self.client.post(
            f"/api/v1/coding/submissions/{sid}/smartva",
            json=body or {},
            headers=self._csrf_headers(),
        )

    def test_icd_classification_follows_the_project(self):
        sid = self._coding_case()
        self.assertEqual(self._workspace(sid)["case"]["icd_classification"], "icd10")
        # ICD-11 always pairs with DORIS entry (a table constraint).
        self._set_project(icd_classification="icd11", cod_entry_mode="doris")
        self.assertEqual(self._workspace(sid)["case"]["icd_classification"], "icd11")

    @patch("app.routes.api.icd11.search_icd11_mms", return_value=[])
    @patch("app.routes.api.icd10.search_icd10_2019_2_coding_choices", return_value=[])
    def test_a_bearer_reaches_the_coding_search_of_the_projects_catalogue(self, icd10, icd11):
        sid = self._coding_case()
        _device, tokens = self._session(email=_CODER_EMAIL, password=_CODER_PASSWORD)
        bearer_only = device_tests._FreshGClient(self.app, self.app.response_class, use_cookies=True)
        for classification, entry_mode, url, search in (
            ("icd10", "simple", f"/api/v1/icd10/2019-2/coding-search/{sid}", icd10),
            ("icd11", "doris", f"/api/v1/icd11/coding-search/{sid}", icd11),
        ):
            self._set_project(icd_classification=classification, cod_entry_mode=entry_mode)
            response = bearer_only.get(url, query_string={"q": "fever"}, headers=self._bearer(tokens))
            self.assertEqual(response.status_code, 200, (classification, response.get_json()))
            search.assert_called_once()

    def test_narrative_qa_and_social_autopsy_are_null_when_switched_off(self):
        self._mode(nqa=True, social_autopsy=True)
        sid = self._coding_case()
        on = self._workspace(sid)
        # Present when on ...
        self.assertEqual(on["narrative_qa"]["fields"], NARRATIVE_QA_FIELDS)
        self.assertEqual(on["narrative_qa"]["max_score"], 10)
        self.assertIsNone(on["narrative_qa"]["saved"])
        self.assertEqual(on["social_autopsy"]["questions"], SOCIAL_AUTOPSY_ANALYSIS_QUESTIONS)
        self.assertIsNone(on["social_autopsy"]["saved"])
        # ... and null, not missing, when off.
        self._mode()
        off = self._workspace(sid)
        self.assertIn("narrative_qa", off)
        self.assertIn("social_autopsy", off)
        self.assertIsNone(off["narrative_qa"])
        self.assertIsNone(off["social_autopsy"])

    def test_the_reviewer_social_autopsy_follows_the_reviewer_switch(self):
        self._mode(nqa=True)
        sid = self._reviewing_case()
        self._set_project(social_autopsy_enabled=True, reviewer_social_autopsy_enabled=True)
        body = self._workspace(sid, mode="reviewing", user=self.reviewer_id)
        self.assertEqual(body["social_autopsy"]["questions"], SOCIAL_AUTOPSY_ANALYSIS_QUESTIONS)
        self.assertEqual(body["narrative_qa"]["fields"], NARRATIVE_QA_FIELDS)
        # The project does not collect the social_autopsy layer: reviewer SA
        # is off whatever its own stored switch says (digitva-sapb).
        self._set_project(social_autopsy_enabled=False, reviewer_social_autopsy_enabled=True)
        body = self._workspace(sid, mode="reviewing", user=self.reviewer_id)
        self.assertIn("social_autopsy", body)
        self.assertIsNone(body["social_autopsy"])
        self.assertFalse(body["case"]["social_autopsy_enabled"])
        self._set_project(social_autopsy_enabled=True, reviewer_social_autopsy_enabled=False)
        body = self._workspace(sid, mode="reviewing", user=self.reviewer_id)
        self.assertIn("social_autopsy", body)
        self.assertIsNone(body["social_autopsy"])
        # The coder switch alone governs the coder's workspace.
        coding = self._coding_case()
        self.assertIsNotNone(self._workspace(coding)["social_autopsy"])

    def _sa_answers(self):
        first, *rest = SOCIAL_AUTOPSY_ANALYSIS_QUESTIONS
        codes = [o["option_code"] for o in first["options"] if o["option_code"] != "none"]
        picked = [
            {"delay_level": first["delay_level"], "option_code": code}
            for code in reversed(codes[:2])
        ]
        return picked + [{"delay_level": q["delay_level"], "option_code": "none"} for q in rest]

    def test_the_callers_saved_answers_come_back(self):
        self._mode(nqa=True, social_autopsy=True)
        sid = self._coding_case()
        values = {"length": 2, "pos_symptoms": 3, "neg_symptoms": 1, "chronology": 0,
                  "doc_review": 1, "comorbidity": 0}
        saved = self._post(sid, "narrative-qa", {"va_actiontype": "varesumecoding", **values})
        self.assertEqual(saved.status_code, 200, saved.get_json())
        answers = self._sa_answers()
        saved = self._post(sid, "social-autopsy", {
            "va_actiontype": "varesumecoding", "selected_options": answers, "remark": " why ",
        })
        self.assertEqual(saved.status_code, 200, saved.get_json())
        body = self._workspace(sid)
        self.assertEqual(body["narrative_qa"]["saved"], {
            "cannot_grade": False, "values": values, "score": 7, "rating": "Good",
        })
        expected = sorted((a["delay_level"], a["option_code"]) for a in answers)
        self.assertEqual(
            [(o["delay_level"], o["option_code"]) for o in body["social_autopsy"]["saved"]["selected_options"]],
            expected,
        )
        self.assertEqual(body["social_autopsy"]["saved"]["remark"], "why")
        self.assertEqual(body["blocked_by"], [])

        saved = self._post(sid, "narrative-qa", {"va_actiontype": "varesumecoding", "cannot_grade": True})
        self.assertEqual(saved.status_code, 200, saved.get_json())
        self.assertEqual(self._workspace(sid)["narrative_qa"]["saved"], {
            "cannot_grade": True, "values": dict.fromkeys(values, 0), "score": 0,
            "rating": "Cannot Grade",
        })

    def test_the_reviewers_saved_answers_come_back(self):
        self._mode(nqa=True, social_autopsy=True)
        sid = self._reviewing_case()
        values = {"length": 1, "pos_symptoms": 1, "neg_symptoms": 0, "chronology": 0,
                  "doc_review": 0, "comorbidity": 0}
        for tail, body in (
            ("narrative-qa", values),
            ("social-autopsy", {"selected_options": self._sa_answers()}),
        ):
            saved = self._post(sid, tail, {"va_actiontype": "varesumereviewing", **body}, user=self.reviewer_id)
            self.assertEqual(saved.status_code, 200, (tail, saved.get_json()))
        body = self._workspace(sid, mode="reviewing", user=self.reviewer_id)
        self.assertEqual(body["narrative_qa"]["saved"]["values"], values)
        self.assertEqual(body["narrative_qa"]["saved"]["rating"], "Poor")
        self.assertIsNone(body["social_autopsy"]["saved"]["remark"])
        self.assertEqual(
            len(body["social_autopsy"]["saved"]["selected_options"]), len(self._sa_answers())
        )

    def test_another_users_saved_answers_never_appear(self):
        self._mode(nqa=True, social_autopsy=True)
        sid = self._coding_case()
        other = self._make_user(f"xl43p7.other.{uuid.uuid4().hex[:6]}@test.local", "Other7123")
        version = get_active_payload_version(sid).payload_version_id
        db.session.add(VaNarrativeAssessment(
            va_sid=sid, va_nqa_by=other.user_id, payload_version_id=version, va_nqa_length=3,
            va_nqa_pos_symptoms=3, va_nqa_neg_symptoms=1, va_nqa_chronology=1,
            va_nqa_doc_review=1, va_nqa_comorbidity=1, va_nqa_score=10,
            va_nqa_status=VaStatuses.active,
        ))
        analysis = VaSocialAutopsyAnalysis(
            va_sid=sid, va_saa_by=other.user_id, payload_version_id=version,
            va_saa_remark="not yours", va_saa_status=VaStatuses.active,
        )
        analysis.selected_options.append(VaSocialAutopsyAnalysisOption(
            delay_level=SOCIAL_AUTOPSY_ANALYSIS_QUESTIONS[0]["delay_level"], option_code="none",
        ))
        db.session.add(analysis)
        db.session.commit()
        # Present: both rows exist and are active, the other user's.
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaNarrativeAssessment).where(
            VaNarrativeAssessment.va_sid == sid, VaNarrativeAssessment.va_nqa_status == VaStatuses.active,
        )), 1)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaSocialAutopsyAnalysis).where(
            VaSocialAutopsyAnalysis.va_sid == sid, VaSocialAutopsyAnalysis.va_saa_status == VaStatuses.active,
        )), 1)
        body = self._workspace(sid)
        self.assertIsNotNone(body["narrative_qa"])
        self.assertIsNone(body["narrative_qa"]["saved"])
        self.assertIsNotNone(body["social_autopsy"])
        self.assertIsNone(body["social_autopsy"]["saved"])

    def test_an_nqa_value_outside_the_options_is_still_refused(self):
        self._mode(nqa=True)
        sid = self._coding_case()
        valid = {"va_actiontype": "varesumecoding", "length": 1, "pos_symptoms": 1,
                 "neg_symptoms": 0, "chronology": 0, "doc_review": 0, "comorbidity": 0}
        for key, bad in (("length", 0), ("length", 4), ("pos_symptoms", 4), ("neg_symptoms", 2),
                         ("comorbidity", -1), ("doc_review", "x"), ("chronology", None)):
            response = self._post(sid, "narrative-qa", {**valid, key: bad})
            self.assertEqual(
                (response.status_code, response.get_json()),
                (400, {"error": f"Invalid or missing fields: {key}", "code": "invalid_request"}),
                (key, bad),
            )
        missing = {k: v for k, v in valid.items() if k not in ("length", "comorbidity")}
        response = self._post(sid, "narrative-qa", missing)
        self.assertEqual(response.get_json()["error"], "Invalid or missing fields: length, comorbidity")
        self.assertEqual(self._post(sid, "narrative-qa", valid).status_code, 200)

    def test_narrative_qa_blocks_the_final_until_saved(self):
        self._mode(nqa=True)
        sid = self._coding_case()
        body = self._workspace(sid)
        self.assertTrue(body["case"]["narrative_qa_enabled"])
        self.assertEqual(body["blocked_by"], ["narrative_qa"])
        category = self._get(sid, "categories/vanarrationanddocuments").get_json()
        self.assertEqual(category["blocked_by"], ["narrative_qa"])
        self._mode(nqa=False)
        self.assertEqual(self._workspace(sid)["blocked_by"], [])

    def test_smartva_is_read_live_and_hidden_from_a_masked_step_one(self):
        self._mode(masked=True)
        sid = self._coding_case()
        db.session.add(VaSmartvaResults(
            va_sid=sid, payload_version_id=get_active_payload_version(sid).payload_version_id,
            va_smartva_status=VaStatuses.active, va_smartva_cause1="Stroke",
            va_smartva_cause1icd="I64", va_smartva_likelihood1="0.5", va_smartva_cause2="NaN",
            va_smartva_age="60", va_smartva_allsymptoms="fever; cough",
            va_smartva_outcome=VaSmartvaResults.OUTCOME_SUCCESS,
        ))
        db.session.commit()
        # Present: a result exists, yet blind Step 1 does not carry it.
        self.assertIsNotNone(case_content.get_active_smartva(sid))
        body = self._workspace(sid)
        self.assertIsNone(body["smartva"])
        self.assertEqual(body["smartva_status"], "done")
        self.assertTrue(body["smartva_can_run"])
        self._initial(sid)
        body = self._workspace(sid)
        self.assertEqual(body["smartva_status"], "done")
        self.assertTrue(body["smartva_can_run"])
        smartva = body["smartva"]
        self.assertEqual(smartva["causes"][0]["cause"], "Stroke")
        self.assertEqual(smartva["causes"][0]["icd10"], "I64")
        self.assertIsNone(smartva["causes"][1]["cause"])
        self.assertEqual(smartva["symptoms"], ["fever", "cough"])
        # Key symptoms are rank-aligned (null when empty); an integral age is served whole.
        self.assertEqual(smartva["key_symptoms"], [None, None, None])
        self.assertEqual(smartva["age"], "60")
        # Not cached with the section: a later row shows at once.
        db.session.execute(sa.update(VaSmartvaResults).where(VaSmartvaResults.va_sid == sid).values(
            va_smartva_cause1="Pneumonia"))
        db.session.commit()
        self.assertEqual(self._workspace(sid)["smartva"]["causes"][0]["cause"], "Pneumonia")
        db.session.execute(sa.update(VaSmartvaResults).where(VaSmartvaResults.va_sid == sid).values(
            va_smartva_age="28.0", va_smartva_keysymptom2="Fever", va_smartva_keysymptom1="NaN"))
        db.session.commit()
        served = self._workspace(sid)["smartva"]
        self.assertEqual(served["age"], "28")
        self.assertEqual(served["key_symptoms"], [None, "Fever", None])

    def test_smartva_is_served_to_an_unmasked_coder_from_the_start(self):
        sid = self._coding_case()
        self.assertIsNone(self._workspace(sid)["smartva"])
        db.session.add(VaSmartvaResults(
            va_sid=sid, payload_version_id=get_active_payload_version(sid).payload_version_id,
            va_smartva_status=VaStatuses.active, va_smartva_cause1="Stroke", va_smartva_cause1icd="I64",
            va_smartva_outcome=VaSmartvaResults.OUTCOME_SUCCESS,
        ))
        db.session.commit()
        body = self._workspace(sid)
        self.assertEqual(body["case"]["project_mode"], "unmasked_simple")
        self.assertEqual(body["smartva"]["causes"][0]["cause"], "Stroke")
        self.assertEqual(body["smartva_status"], "done")

    @patch("app.routes.api.coding.smartva_service.enqueue_smartva")
    def test_smartva_status_is_minimal_live_and_never_enqueues(self, enqueue):
        sid = self._coding_case()
        response = self._smartva_get(sid)
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertEqual(set(response.get_json()), {"va_sid", "status", "can_run"})
        self.assertEqual(response.get_json(), {"va_sid": sid, "status": "not_requested", "can_run": True})
        enqueue.assert_not_called()

        db.session.add(VaSmartvaResults(
            va_sid=sid, payload_version_id=get_active_payload_version(sid).payload_version_id,
            va_smartva_status=VaStatuses.active, va_smartva_cause1="Stroke",
            va_smartva_outcome=VaSmartvaResults.OUTCOME_SUCCESS,
        ))
        db.session.commit()
        done = self._smartva_get(sid)
        self.assertEqual(done.status_code, 200, done.get_json())
        self.assertEqual(done.get_json(), {"va_sid": sid, "status": "done", "can_run": True})
        self.assertNotIn("cause", done.get_json())
        enqueue.assert_not_called()

    def test_smartva_status_denies_unknown_out_of_scope_and_view_only_access(self):
        unknown = self._smartva_get("uuid:does-not-exist")
        self.assertEqual((unknown.status_code, unknown.get_json()["code"]), (404, "not_found"))

        outside = self._coding_case(form_id=self.DEVICE_FORM_ID)
        response = self._smartva_get(outside)
        self.assertEqual((response.status_code, response.get_json()["code"]), (403, "forbidden"))

        view_only = self._collaborator()
        response = self._smartva_get(self._case(), user=view_only)
        self.assertEqual((response.status_code, response.get_json()["code"]), (403, "forbidden"))

    @patch("app.routes.api.coding.smartva_service.enqueue_smartva", return_value=True)
    @patch("app.routes.api.coding.smartva_service.smartva_run_allowed", return_value=True)
    @patch("app.routes.api.coding.smartva_service.smartva_status", return_value="not_requested")
    def test_smartva_post_keeps_coding_authorization_and_audit_role(self, status, allowed, enqueue):
        sid = self._coding_case()
        response = self._smartva_post(sid)
        self.assertEqual(response.status_code, 202, response.get_json())
        self.assertEqual(response.get_json(), {"va_sid": sid, "status": "queued"})
        enqueue.assert_called_once_with(
            sid, "coding_page", regenerate=False,
            requested_by=(str(self.base_coder_user.user_id), "vacoder"),
        )

        view_only = self._collaborator()
        denied = self._smartva_post(sid, user=view_only)
        self.assertEqual((denied.status_code, denied.get_json()["code"]), (403, "forbidden"))

    def test_the_reviewer_workspace_shows_the_reviewer_steps(self):
        self._mode(masked=True)
        sid = self._reviewing_case()
        coder_initial = self._initial(sid)
        body = self._workspace(sid, mode="reviewing", user=self.reviewer_id)
        self.assertEqual(body["step"], "initial")
        self.assertIsNone(body["other_conditions_options"])
        self.assertEqual(body["assessments"]["coder_initial"]["id"], str(coder_initial.va_iniassess_id))
        self.assertIsNone(body["assessments"]["initial"])
        self._mode(masked=False)
        self.assertEqual(self._workspace(sid, mode="reviewing", user=self.reviewer_id)["step"], "final")

    def _other_coder_with_final_and_not_codeable(self, sid):
        other = self._make_user(f"xl43p2.a.{uuid.uuid4().hex[:6]}@test.local", "OtherA123")
        db.session.add(VaFinalAssessments(
            va_sid=sid, va_finassess_by=other.user_id,
            payload_version_id=get_active_payload_version(sid).payload_version_id,
            va_conclusive_cod="A16 earlier coder result", va_finassess_remark="earlier remark",
            va_finassess_status=VaStatuses.active,
        ))
        db.session.add(VaCoderReview(
            va_sid=sid, va_creview_by=other.user_id, va_creview_reason="no_info",
        ))
        start_recode_episode(sid, other.user_id)
        db.session.commit()
        return other

    def test_a_masked_step_one_never_sees_another_coders_final_or_not_codeable(self):
        self._mode(masked=True)
        sid = self._coding_case()
        self._other_coder_with_final_and_not_codeable(sid)
        # Present: the earlier coder's final is the case's authoritative one.
        self.assertEqual(
            case_content.get_authoritative_final_cod_record(sid).va_conclusive_cod,
            "A16 earlier coder result",
        )
        body = self._workspace(sid)
        self.assertNotEqual(body["step"], "final")
        self.assertIsNone(body["assessments"]["final"])
        self.assertIsNone(body["assessments"]["not_codeable"])
        # Once the caller's own Step 1 is saved the Step 2 form shows the
        # prior final as its prefill; the other coder's review stays hidden.
        self._initial(sid)
        body = self._workspace(sid)
        self.assertEqual(body["step"], "final")
        self.assertEqual(body["assessments"]["final"]["conclusive_cod"], "A16 earlier coder result")
        self.assertEqual(body["assessments"]["final"]["remark"], "earlier remark")
        self.assertIsNone(body["assessments"]["not_codeable"])

    def test_an_own_not_codeable_review_is_shown_to_the_coder(self):
        self._mode(masked=True)
        sid = self._coding_case()
        db.session.add(VaCoderReview(
            va_sid=sid, va_creview_by=self.base_coder_user.user_id, va_creview_reason="no_info",
        ))
        db.session.commit()
        self.assertEqual(self._workspace(sid)["assessments"]["not_codeable"]["reason"], "no_info")

    def test_another_reviewers_final_neither_shows_nor_completes_the_step(self):
        self._mode(masked=True)
        sid = self._reviewing_case()
        other = self._make_user(f"xl43p2.rev2.{uuid.uuid4().hex[:6]}@test.local", "Reviewer2123")
        version = get_active_payload_version(sid).payload_version_id

        def final(by):
            db.session.add(VaReviewerFinalAssessments(
                va_sid=sid, va_rfinassess_by=by, payload_version_id=version,
                va_conclusive_cod=f"cod by {by}", va_rfinassess_remark="r",
                va_rfinassess_status=VaStatuses.active,
            ))
            db.session.commit()

        final(other.user_id)
        # Present: a reviewer final exists for the case.
        self.assertIsNotNone(db.session.scalar(sa.select(VaReviewerFinalAssessments).where(
            VaReviewerFinalAssessments.va_sid == sid)))
        body = self._workspace(sid, mode="reviewing", user=self.reviewer_id)
        self.assertIsNone(body["assessments"]["reviewer_final"])
        self.assertEqual(body["step"], "initial")
        # One active reviewer final per payload: the other's is superseded.
        db.session.execute(sa.update(VaReviewerFinalAssessments).where(
            VaReviewerFinalAssessments.va_sid == sid).values(va_rfinassess_status=VaStatuses.deactive))
        final(self.reviewer.user_id)
        body = self._workspace(sid, mode="reviewing", user=self.reviewer_id)
        self.assertEqual(body["step"], "done")
        self.assertEqual(
            body["assessments"]["reviewer_final"]["conclusive_cod"], f"cod by {self.reviewer.user_id}"
        )

    # -- workspace: DORIS seeds (xl43.3) -----------------------------------------

    _CERT = {"ICDVersion": "ICD11", "AdministrativeData": {"Sex": 1}, "Part1": [{"Conditions": []}]}
    _RESULTS = {"doris_result": {"status": "ok"}, "codedit_result": {"status": "ok"}}

    def _doris(self, masked):
        self._set_project(masked_cod_required=masked, cod_entry_mode="doris", icd_classification="icd11")

    def test_doris_is_null_outside_a_doris_project(self):
        body = self._workspace(self._coding_case())
        self.assertIn("doris", body)
        self.assertIsNone(body["doris"])
        self._mode(masked=True)
        self.assertIsNone(self._workspace(self._coding_case())["doris"])

    def test_a_masked_doris_step_one_starts_from_the_interview_prefill(self):
        self._doris(masked=True)
        sid = self._coding_case(payload={"Id10019": "female"})
        body = self._workspace(sid)
        self.assertEqual(body["step"], "initial")
        doris = body["doris"]
        self.assertEqual(doris["initial_certificate"]["AdministrativeData"]["Sex"], 2)
        self.assertEqual(doris["prefill_provenance"]["AdministrativeData.Sex"]["sources"], ["Id10019"])
        self.assertIsNone(doris["saved_processing"])
        self.assertIsNone(doris["step1_certificate"])
        self.assertIsNone(doris["step1_processing"])
        # No SmartVA before Step 1, and nothing of it in the DORIS seed.
        self.assertIsNone(body["smartva"])
        self.assertNotIn("smartva", doris)

    # digitva-9cll.22.10, owner 2026-11-17: the full prefill whatever the PII access.
    _PREFILL_PAYLOAD = {"Id10019": "female", "Id10077": "no"}

    def test_a_viewer_without_pii_gets_the_full_prefill(self):
        self._doris(masked=True)
        sid = self._coding_case(payload=self._PREFILL_PAYLOAD)
        with patch("app.routes.api.va_case.should_redact_pii", return_value=True):
            doris = self._workspace(sid)["doris"]
        self.assertEqual(doris["initial_certificate"]["MannerOfDeath"]["MannerOfDeath"], 0)
        self.assertEqual(doris["prefill_provenance"]["MannerOfDeath.MannerOfDeath"]["sources"], ["Id10077"])
        self.assertEqual(doris["reset_certificate"]["MannerOfDeath"]["MannerOfDeath"], 0)
        for certificate in (doris["initial_certificate"], doris["reset_certificate"]):
            self.assertEqual(certificate["AdministrativeData"]["Sex"], 2)
        for provenance in (doris["prefill_provenance"], doris["reset_prefill_provenance"]):
            self.assertIn("AdministrativeData.Sex", provenance)

    def test_a_coder_gets_the_full_prefill_on_web_and_bearer(self):
        self._doris(masked=True)
        sid = self._coding_case(payload=self._PREFILL_PAYLOAD)
        _device, tokens = self._session(email=_CODER_EMAIL, password=_CODER_PASSWORD)
        bearer_only = device_tests._FreshGClient(self.app, self.app.response_class, use_cookies=True)
        bearer = bearer_only.get(
            f"{BASE}/{sid}/workspace", query_string={"mode": "coding"}, headers=self._bearer(tokens)
        )
        self.assertEqual(bearer.status_code, 200, bearer.get_json())
        for label, body in (("web", self._workspace(sid)), ("bearer", bearer.get_json())):
            with self.subTest(surface=label):
                doris = body["doris"]
                self.assertEqual(doris["initial_certificate"]["AdministrativeData"]["Sex"], 2)
                self.assertEqual(doris["initial_certificate"]["MannerOfDeath"]["MannerOfDeath"], 0)
                self.assertIn("AdministrativeData.Sex", doris["prefill_provenance"])

    def test_a_saved_masked_doris_step_one_reopens_with_its_result_and_feeds_step_two(self):
        self._doris(masked=True)
        sid = self._coding_case(payload={"Id10019": "female"})
        self._initial(sid, doris_certificate=self._CERT, **self._RESULTS)
        body = self._workspace(sid)
        self.assertEqual(body["step"], "final")
        doris = body["doris"]
        # The saved certificate is shown as it is: no prefill markers.
        self.assertEqual(doris["initial_certificate"], self._CERT)
        self.assertEqual(doris["prefill_provenance"], {})
        self.assertEqual(doris["saved_processing"], {
            "certificate": self._CERT, "doris": {"status": "ok"}, "codedit": {"status": "ok"},
            "final_choice": "B20 HIV disease", "ucod_parts": [], "who_notes": [],
        })
        self.assertEqual(doris["step1_certificate"], self._CERT)
        self.assertEqual(doris["step1_processing"], {
            "doris": {"status": "ok"}, "codedit": {"status": "ok"}, "ucod_parts": [], "who_notes": [],
        })
        # Display-only: no process token is minted by the read.
        self.assertNotIn("process_token", doris["saved_processing"])

    def test_a_redacted_viewer_reopens_a_saved_step_one_with_its_administrative_data(self):
        self._doris(masked=True)
        sid = self._coding_case(payload={"Id10019": "female"})
        self._initial(sid, doris_certificate=self._CERT, **self._RESULTS)
        with patch("app.routes.api.va_case.should_redact_pii", return_value=True):
            doris = self._workspace(sid)["doris"]
        self.assertEqual(doris["initial_certificate"]["AdministrativeData"], {"Sex": 1})
        self.assertEqual(doris["saved_processing"]["certificate"]["AdministrativeData"], {"Sex": 1})
        self.assertEqual(doris["step1_certificate"]["AdministrativeData"], {"Sex": 1})

    def test_a_step_one_without_a_result_does_not_reopen_as_processed(self):
        self._doris(masked=True)
        sid = self._coding_case()
        self._initial(sid, doris_certificate=self._CERT)
        doris = self._workspace(sid)["doris"]
        self.assertEqual(doris["step1_certificate"], self._CERT)
        self.assertIsNone(doris["saved_processing"])
        self.assertIsNone(doris["step1_processing"])

    def test_another_coders_step_one_certificate_never_seeds_a_masked_step_one(self):
        self._doris(masked=True)
        sid = self._coding_case()
        other = self._make_user(f"xl43p2.o3.{uuid.uuid4().hex[:6]}@test.local", "Other3123")
        self._initial(sid, user=other.user_id, doris_certificate=self._CERT, **self._RESULTS)
        doris = self._workspace(sid)["doris"]
        self.assertEqual(doris["initial_certificate"], {})
        self.assertIsNone(doris["saved_processing"])
        self.assertIsNone(doris["step1_certificate"])

    def test_an_unmasked_doris_final_starts_from_the_prior_authoritative_final(self):
        self._doris(masked=False)
        sid = self._coding_case(payload={"Id10019": "female"})
        # No prior final: the interview prefill.
        doris = self._workspace(sid)["doris"]
        self.assertEqual(set(doris), {"initial_certificate", "prefill_provenance", "reset_certificate", "reset_prefill_provenance"})
        self.assertEqual(doris["initial_certificate"]["AdministrativeData"]["Sex"], 2)
        db.session.add(VaFinalAssessments(
            va_sid=sid, va_finassess_by=self.base_coder_user.user_id,
            payload_version_id=get_active_payload_version(sid).payload_version_id,
            va_conclusive_cod="1B10.Z TB", va_finassess_status=VaStatuses.active,
            doris_certificate=self._CERT,
        ))
        db.session.commit()
        doris = self._workspace(sid)["doris"]
        self.assertEqual(doris["initial_certificate"], self._CERT)
        self.assertEqual(doris["prefill_provenance"], {})
        self.assertEqual(doris["reset_certificate"]["AdministrativeData"]["Sex"], 2)
        self.assertNotIn("Part1", doris["reset_certificate"])

    def test_browser_draft_context_is_stable_and_bound_to_payload_and_allocation(self):
        sid = self._coding_case()
        first = self._workspace(sid)["case"]
        self.assertEqual(len(first["doris_draft_context"]), 64)
        self.assertEqual(first["doris_draft_context"], self._workspace(sid)["case"]["doris_draft_context"])
        self.assertEqual(first["payload_version_id"], str(get_active_payload_version(sid).payload_version_id))
        allocation = db.session.scalar(sa.select(VaAllocations).where(
            VaAllocations.va_sid == sid,
            VaAllocations.va_allocated_to == self.base_coder_id,
            VaAllocations.va_allocation_status == VaStatuses.active,
        ))
        allocation.va_allocation_id = uuid.uuid4()
        db.session.commit()
        second = self._workspace(sid)["case"]
        self.assertNotEqual(first["doris_draft_context"], second["doris_draft_context"])
        submission = db.session.get(VaSubmissions, sid)
        ensure_active_payload_version(submission, payload_data={"changed": "payload"},
                                      source_updated_at=datetime.now(UTC), created_by_role="vasystem")
        db.session.commit()
        third = self._workspace(sid)["case"]
        self.assertNotEqual(second["payload_version_id"], third["payload_version_id"])
        self.assertNotEqual(second["doris_draft_context"], third["doris_draft_context"])

    def test_browser_draft_fingerprint_does_not_grant_access(self):
        sid = self._coding_case()
        fingerprint = self._workspace(sid)["case"]["doris_draft_context"]
        db.session.execute(sa.update(VaAllocations).where(
            VaAllocations.va_sid == sid,
        ).values(va_allocation_status=VaStatuses.deactive))
        db.session.commit()
        response = self.client.get(f"{BASE}/{sid}/workspace", query_string={
            "mode": "coding", "doris_draft_context": fingerprint,
        })
        self.assertEqual(response.status_code, 403)

    def _coder_final_behind_a_step_one(self, sid):
        coder_initial = self._initial(sid, doris_certificate=self._CERT, **self._RESULTS)
        db.session.add(VaFinalAssessments(
            va_sid=sid, va_finassess_by=self.base_coder_user.user_id,
            payload_version_id=get_active_payload_version(sid).payload_version_id,
            va_conclusive_cod="1B10.Z TB", va_finassess_status=VaStatuses.active,
            source_initial_assessment_id=coder_initial.va_iniassess_id,
        ))
        db.session.commit()

    def test_a_masked_doris_reviewer_starts_from_the_coders_step_one_then_their_own(self):
        self._doris(masked=True)
        sid = self._reviewing_case()
        self._coder_final_behind_a_step_one(sid)
        body = self._workspace(sid, mode="reviewing", user=self.reviewer_id)
        self.assertEqual(body["step"], "initial")
        doris = body["doris"]
        self.assertEqual(doris["initial_certificate"], self._CERT)
        self.assertIsNone(doris["saved_processing"])
        self.assertIsNone(doris["step1_certificate"])
        own = {**self._CERT, "Part1": [{"Conditions": [{"Code": "own"}]}]}
        db.session.add(VaReviewerInitialAssessments(
            va_sid=sid, va_riniassess_by=self.reviewer.user_id, va_immediate_cod=_COD,
            payload_version_id=db.session.get(VaSubmissions, sid).active_payload_version_id,
            va_antecedent_cod="B20 HIV disease", doris_certificate=own, **self._RESULTS,
        ))
        db.session.commit()
        doris = self._workspace(sid, mode="reviewing", user=self.reviewer_id)["doris"]
        self.assertEqual(doris["initial_certificate"], own)
        self.assertEqual(doris["saved_processing"]["certificate"], own)
        self.assertEqual(doris["saved_processing"]["final_choice"], "B20 HIV disease")
        self.assertEqual(doris["step1_certificate"], own)
        self.assertEqual(doris["step1_processing"], {
            "doris": {"status": "ok"}, "codedit": {"status": "ok"}, "ucod_parts": [], "who_notes": [],
        })

    def test_an_unmasked_doris_reviewer_starts_from_the_coder_final_then_their_own(self):
        self._doris(masked=False)
        sid = self._reviewing_case()
        db.session.add(VaFinalAssessments(
            va_sid=sid, va_finassess_by=self.base_coder_user.user_id,
            payload_version_id=get_active_payload_version(sid).payload_version_id,
            va_conclusive_cod="1B10.Z TB", va_finassess_status=VaStatuses.active,
            doris_certificate=self._CERT,
        ))
        db.session.commit()
        doris = self._workspace(sid, mode="reviewing", user=self.reviewer_id)["doris"]
        self.assertEqual(doris["initial_certificate"], self._CERT)
        own = {**self._CERT, "Part1": [{"Conditions": [{"Code": "own"}]}]}
        db.session.add(VaReviewerFinalAssessments(
            va_sid=sid, va_rfinassess_by=self.reviewer.user_id,
            payload_version_id=get_active_payload_version(sid).payload_version_id,
            va_conclusive_cod="1B10.Z TB", va_rfinassess_remark="r",
            va_rfinassess_status=VaStatuses.active, doris_certificate=own,
        ))
        db.session.commit()
        doris = self._workspace(sid, mode="reviewing", user=self.reviewer_id)["doris"]
        self.assertEqual(doris["initial_certificate"], own)

    def test_an_unmasked_doris_reviewer_sees_the_coders_doris_codes_only(self):
        self._doris(masked=False)
        sid = self._reviewing_case()
        db.session.add(VaFinalAssessments(
            va_sid=sid, va_finassess_by=self.base_coder_user.user_id,
            payload_version_id=get_active_payload_version(sid).payload_version_id,
            va_conclusive_cod="1B10.Z TB", va_finassess_status=VaStatuses.active,
            doris_certificate=self._CERT,
            doris_result={"status": "completed", "result": {"code": "1B10.Z", "report": "free text"}},
        ))
        db.session.commit()
        final = self._workspace(sid, mode="reviewing", user=self.reviewer_id)["assessments"]["final"]
        self.assertEqual(final["conclusive_cod"], "1B10.Z TB")
        self.assertEqual(final["doris_status"], "completed")
        self.assertEqual(final["doris_code"], "1B10.Z")
        self.assertNotIn("free text", str(final))

    def test_a_masked_doris_reviewer_gets_no_coder_doris_summary(self):
        self._doris(masked=True)
        sid = self._reviewing_case()
        self._coder_final_behind_a_step_one(sid)
        final = self._workspace(sid, mode="reviewing", user=self.reviewer_id)["assessments"]["final"]
        self.assertEqual(final["conclusive_cod"], "1B10.Z TB")
        self.assertNotIn("doris_code", final)

    def test_social_autopsy_blocks_the_final_until_saved(self):
        self._mode(social_autopsy=True)
        sid = self._coding_case()
        body = self._workspace(sid)
        self.assertTrue(body["case"]["social_autopsy_enabled"])
        self.assertIn("social_autopsy", [c["code"] for c in body["categories"]])
        self.assertEqual(body["blocked_by"], ["social_autopsy"])
        category = self._get(sid, "categories/social_autopsy").get_json()
        self.assertEqual(category["blocked_by"], ["social_autopsy"])
        self._mode(social_autopsy=False)
        self.assertEqual(self._workspace(sid)["blocked_by"], [])

    # -- categories --------------------------------------------------------------------

    def test_categories_keep_their_configured_order(self):
        sid = self._coding_case()
        workspace = self._workspace(sid)
        self.assertEqual(
            [c["code"] for c in workspace["categories"]][:3], ["cat1", "catc", "vanarrationanddocuments"]
        )
        self.assertEqual(workspace["default_category"], "cat1")
        body = self._get(sid, "categories/cat1").get_json()
        labels = [item["label"] for sub in body["subcategories"] for item in sub["items"]]
        self.assertIn("Zulu", labels)
        self.assertEqual(labels[:3], ["Zulu", "Alpha", "Mike"])
        self.assertEqual(body["render_mode"], "table_sections")
        self.assertEqual(body["subcategories"][0]["code"], "sub1")
        self.assertEqual(body["subcategories"][0]["source_category"], "cat1")

    def test_workspace_includes_web_header_metadata_and_category_badges(self):
        sid = self._coding_case()
        submission = db.session.get(VaSubmissions, sid)
        project = db.session.get(VaProjectMaster, self.BASE_PROJECT_ID)
        cat1 = db.session.scalar(sa.select(MasCategoryDisplayConfig).where(
            MasCategoryDisplayConfig.form_type_id == self.form_type_id,
            MasCategoryDisplayConfig.category_code == "cat1",
        ))
        old_icon = cat1.icon_name
        submission.va_deceased_age = 42
        submission.va_deceased_gender = "Female"
        submission.va_catcount = {"cat1": {"count": 3}, "catc": {"count": -1}}
        cat1.icon_name = "fa-user"
        db.session.commit()
        get_category_rendering_service().clear_cache()

        def restore():
            current_cat1 = db.session.scalar(sa.select(MasCategoryDisplayConfig).where(
                MasCategoryDisplayConfig.form_type_id == self.form_type_id,
                MasCategoryDisplayConfig.category_code == "cat1",
            ))
            if current_cat1 is not None:
                current_cat1.icon_name = old_icon
            db.session.commit()
            get_category_rendering_service().clear_cache()

        self.addCleanup(restore)
        with (
            patch("app.routes.api.va_case.is_demo_training_project", return_value=True),
            patch("app.routes.api.va_case._count_attachments_per_category", return_value={"cat1": 2}),
        ):
            body = self._workspace(sid)

        self.assertEqual(body["case"]["project_code"], project.project_code)
        self.assertEqual(body["case"]["site_code"], self.BASE_SITE_ID)
        self.assertEqual(body["case"]["age"], 42)
        self.assertEqual(body["case"]["gender"], "Female")
        self.assertTrue(body["case"]["is_demo_project"])
        categories = {item["code"]: item for item in body["categories"]}
        self.assertEqual(categories["cat1"]["icon_name"], "fa-user")
        self.assertEqual(categories["cat1"]["count"], 3)
        self.assertEqual(categories["cat1"]["attachment_count"], 2)
        self.assertIsNone(categories["catc"]["icon_name"])
        self.assertEqual(categories["catc"]["count"], 0)
        self.assertEqual(categories["catc"]["attachment_count"], 0)
        self.assertEqual(categories["social_autopsy"]["count"], 0)

    def test_workspace_header_name_is_null_for_a_coder_without_name_access(self):
        # tests/test_coding_names.py covers who does see it.
        sid = self._coding_case()
        self.assertIn("deceased_name", self._workspace(sid)["case"])
        self.assertIsNone(self._workspace(sid)["case"]["deceased_name"])

    def test_workspace_header_name_is_null_outside_coding_mode(self):
        # The sealed name is only ever opened for the coding header.
        reviewing = self._reviewing_case()
        body = self._workspace(reviewing, mode="reviewing", user=self.reviewer_id)
        self.assertIsNone(body["case"]["deceased_name"])
        sid = self._coding_case()
        self.assertIsNone(self._workspace(sid, mode="view")["case"]["deceased_name"])

    def test_a_category_the_role_does_not_see_is_404(self):
        coding = self._coding_case()
        reviewing = self._reviewing_case()
        present = self._get(coding, "categories/catc")
        self.assertEqual(present.status_code, 200)
        self.assertEqual(present.get_json()["subcategories"][0]["items"][0]["value"], "c-val")
        for sid, mode, user, code in (
            (reviewing, "reviewing", self.reviewer_id, "catc"),
            (reviewing, "reviewing", self.reviewer_id, "no_such_category"),
            (coding, "coding", None, "no_such_category"),
        ):
            response = self._get(sid, f"categories/{code}", mode=mode, user=user)
            self.assertEqual(
                (response.status_code, response.get_json()["code"]), (404, "not_found"), (mode, code)
            )

    def test_every_category_reply_is_private_and_never_stored(self):
        sid = self._coding_case()
        data = self._get(sid, "categories/cat1")
        self.assertEqual(data.headers["Cache-Control"], "private, no-store, max-age=0")
        user_specific = self._get(sid, "categories/vanarrationanddocuments")
        self.assertEqual(user_specific.headers["Cache-Control"], "private, no-store, max-age=0")

    def test_the_coder_path_renders_unredacted_and_caches_nothing(self):
        # Only the redacted variant is ever cached (PII policy OD6): the
        # coder's render holds PII, so it is computed fresh and not stored.
        sid = self._coding_case(payload={"FldZ": "z-val", "FldPii": "Jane Realname"})
        version = get_active_payload_version(sid).payload_version_id
        body = self._get(sid, "categories/cat1").get_json()
        values = {i["value"] for sub in body["subcategories"] for i in sub["items"]}
        self.assertEqual(values, {"z-val", "Jane Realname"})
        plain = case_content.section_data_cache_key(sid, version, "coder", "cat1")
        self.assertIsNone(flask_cache.get(plain))
        self.assertIsNone(flask_cache.get(f"{plain}:nopii"))
        # A redacting viewer gets the other variant and not the PII value.
        with patch("app.services.case_content_service.should_redact_pii", return_value=True):
            body = self._get(sid, "categories/cat1").get_json()
        values = {i["value"] for sub in body["subcategories"] for i in sub["items"]}
        self.assertIn("z-val", values)
        self.assertNotIn("Jane Realname", values)
        self.assertIsNotNone(flask_cache.get(f"{plain}:nopii"))

    def test_pii_is_decided_per_project_in_the_workspace(self):
        """digitva-ssg7.3: a data manager in the device project (PII there) and
        a plain collaborator in the base project sees PII on the device
        project's case only: categories and the workspace header."""
        now = datetime.now(UTC)
        device_form = f"{self.DEVICE_PROJECT_ID}{self.DEVICE_SITE_ID}P2"
        if db.session.get(VaForms, device_form) is None:
            db.session.add(VaForms(
                form_id=device_form, project_id=self.DEVICE_PROJECT_ID, site_id=self.DEVICE_SITE_ID,
                odk_form_id="XL43_P2_DEV", odk_project_id="46", form_type="Workspace API Form",
                form_type_id=self.form_type_id, form_status=VaStatuses.active,
                form_registered_at=now, form_updated_at=now,
            ))
        viewer = self._make_user(f"xl43p2.both.{uuid.uuid4().hex[:6]}@test.local", "Viewer123")
        for role, project_id in ((VaAccessRoles.data_manager, self.DEVICE_PROJECT_ID),
                                 (VaAccessRoles.collaborator, self.BASE_PROJECT_ID)):
            db.session.add(VaUserAccessGrants(
                user_id=viewer.user_id, role=role, scope_type=VaAccessScopeTypes.project,
                project_id=project_id, notes="ssg7.3", grant_status=VaStatuses.active,
            ))
        db.session.commit()
        payload = {"FldZ": "z-val", "FldPii": "Jane Realname", "survey_district": "Dist One"}
        pii_sid = self._case(form_id=device_form, payload=payload, state="coder_finalized")
        blind_sid = self._case(payload=payload, state="coder_finalized")

        def values(sid):
            response = self._get(sid, "categories/cat1", mode="view", user=str(viewer.user_id))
            self.assertEqual(response.status_code, 200, response.get_json())
            return {i["value"] for sub in response.get_json()["subcategories"] for i in sub["items"]}

        self.assertIn("Jane Realname", values(pii_sid))  # the PII project first
        blind = values(blind_sid)
        self.assertIn("z-val", blind)
        self.assertNotIn("Jane Realname", blind)
        shown = self._workspace(pii_sid, mode="view", user=str(viewer.user_id))["case"]
        hidden = self._workspace(blind_sid, mode="view", user=str(viewer.user_id))["case"]
        self.assertEqual(shown["survey_district"], "Dist One")
        self.assertIsNone(hidden["survey_district"])

    def test_the_reviewing_mode_serves_a_category_its_role_sees(self):
        sid = self._reviewing_case()
        response = self._get(sid, "categories/cat1", mode="reviewing", user=self.reviewer_id)
        self.assertEqual(response.status_code, 200, response.get_json())
        body = response.get_json()
        labels = [item["label"] for sub in body["subcategories"] for item in sub["items"]]
        self.assertEqual(labels[:3], ["Zulu", "Alpha", "Mike"])
        self.assertEqual(response.headers["Cache-Control"], "private, no-store, max-age=0")
        # The reviewer's bucket is its own cache entry, not the coder's (the
        # redacted variant: the only one cached).
        version = get_active_payload_version(sid).payload_version_id
        with patch("app.services.case_content_service.should_redact_pii", return_value=True):
            self._get(sid, "categories/cat1", mode="reviewing", user=self.reviewer_id)
        self.assertIsNotNone(flask_cache.get(
            case_content.section_data_cache_key(sid, version, "reviewer", "cat1", redacted=True)))
        self.assertIsNone(flask_cache.get(
            case_content.section_data_cache_key(sid, version, "coder", "cat1", redacted=True)))
        nav = self._workspace(sid, mode="reviewing", user=self.reviewer_id)["categories"]
        self.assertNotIn("catc", [c["code"] for c in nav])

    def test_the_workflow_panel_carries_the_evidence_subcategories(self):
        sid = self._coding_case()
        section = {
            "summary_items": [],
            "va_processedcategorydata": {},
            "cod_attachments_data": {"attachments": {"Audio": "narration"}},
            "cod_attachments_labels": {},
            "cod_attachments_render_modes": {},
            "cod_health_history_data": {"medical_history": {"Tuberculosis": "Yes"}},
            "cod_health_history_labels": {},
        }
        with patch("app.routes.api.va_case.get_section_data", return_value=section):
            body = self._get(sid, "categories/vacodassessment").get_json()
        self.assertEqual(body["render_mode"], "workflow_panel")
        self.assertIn("summary_items", body)
        self.assertIsInstance(body["subcategories"], list)
        self.assertEqual(
            {item["source_category"] for item in body["subcategories"]},
            {"vanarrationanddocuments", "vahealthhistorydetails"},
        )

    # -- section cache key -------------------------------------------------------------

    def test_roles_do_not_share_a_cached_section(self):
        sid = self._coding_case()
        submission = db.session.get(VaSubmissions, sid)
        version = get_active_payload_version(sid)
        category_service = get_category_rendering_service()
        visible = case_content.get_visible_category_codes(version.payload_data, submission.va_form_id)

        def section(action):
            return case_content.get_section_data(
                va_submission=submission, active_version=version,
                form_type_code=self.FORM_TYPE_CODE, va_action=action, va_partial="cat1",
                category_config=category_service.get_category_config(self.FORM_TYPE_CODE, action, "cat1"),
                visible_category_codes=visible, user=self.base_coder_user,
                project_id=self.BASE_PROJECT_ID,
            )

        # The redacted variant, the only one cached; FldZ is not PII.
        with self.app.test_request_context(), patch(
            "app.services.case_content_service.should_redact_pii", return_value=True
        ):
            coder = section("vacode")
            self.assertIn("sub1", coder["va_processedcategorydata"])
            coder_key = case_content.section_data_cache_key(
                sid, version.payload_version_id, "coder", "cat1", redacted=True
            )
            cached = flask_cache.get(coder_key)
            self.assertIsNotNone(cached)
            # Poison the coder entry: only the coder bucket may see it.
            cached["va_processedcategorydata"] = {"sub1": {"POISON": "x"}}
            flask_cache.set(coder_key, cached)
            self.assertIn("POISON", section("vacode")["va_processedcategorydata"]["sub1"])
            data_manager = section("vadata")
            self.assertNotIn("POISON", data_manager["va_processedcategorydata"]["sub1"])
            self.assertIn("Zulu", data_manager["va_processedcategorydata"]["sub1"])
            self.assertIsNotNone(flask_cache.get(
                case_content.section_data_cache_key(
                    sid, version.payload_version_id, "data_manager", "cat1", redacted=True
                )
            ))

    def test_a_new_active_payload_version_is_not_served_the_old_cached_section(self):
        sid = self._coding_case(payload={"FldZ": "first-answer"})

        def zulu():
            # Redacted: the only variant cached. FldZ is not PII.
            with patch("app.services.case_content_service.should_redact_pii", return_value=True):
                body = self._get(sid, "categories/cat1").get_json()
            return [i["value"] for sub in body["subcategories"] for i in sub["items"]]

        self.assertEqual(zulu(), ["first-answer"])
        old_version = get_active_payload_version(sid).payload_version_id
        submission = db.session.get(VaSubmissions, sid)
        ensure_active_payload_version(
            submission, payload_data={"FldZ": "revised-answer"}, created_by_role="vasystem"
        )
        db.session.commit()
        self.assertNotEqual(get_active_payload_version(sid).payload_version_id, old_version)
        self.assertEqual(zulu(), ["revised-answer"])
        # Dropping the entries removes every variant of the current version.
        key = case_content.section_data_cache_key(
            sid, get_active_payload_version(sid).payload_version_id, "coder", "cat1", redacted=True
        )
        self.assertIsNotNone(flask_cache.get(key))
        case_content.invalidate_section_data_cache(sid)
        self.assertIsNone(flask_cache.get(key))


    def test_a_non_redacted_render_is_never_stored_and_a_redacted_one_is(self):
        sid = self._coding_case(payload={"FldZ": "z-val", "FldPii": "Jane Realname"})

        def section_sets(spy):
            return [c.args[0] for c in spy.call_args_list if str(c.args[0]).startswith("form_data3:")]

        with patch.object(case_content.flask_cache, "set", wraps=case_content.flask_cache.set) as spy:
            body = self._get(sid, "categories/cat1").get_json()
            values = {i["value"] for sub in body["subcategories"] for i in sub["items"]}
            self.assertIn("Jane Realname", values)
            self.assertEqual(section_sets(spy), [])
            with patch("app.services.case_content_service.should_redact_pii", return_value=True):
                self._get(sid, "categories/cat1")
            stored = section_sets(spy)
        self.assertTrue(stored)
        self.assertTrue(all(key.endswith(":nopii") for key in stored), stored)

    def test_flush_deletes_every_section_key_and_nothing_else(self):
        prefix = self.app.config.get("CACHE_KEY_PREFIX", "")

        class FakeRedis:
            def __init__(self):
                self.keys = {f"{prefix}form_data3:a:1:coder:cat1:nopii", f"{prefix}form_data3:b:2:viewer:cat2",
                             f"{prefix}analytics:1:kpi"}

            def scan_iter(self, match, count):
                stem = match.rstrip("*")
                return [k for k in list(self.keys) if k.startswith(stem)]

            def delete(self, *keys):
                self.keys -= set(keys)
                return len(keys)

        fake = FakeRedis()
        with patch.object(case_content.flask_cache.cache, "_write_client", fake, create=True):
            self.assertEqual(case_content.flush_section_data_cache(), 2)
        self.assertEqual(fake.keys, {f"{prefix}analytics:1:kpi"})

    # -- private note ---------------------------------------------------------------

    def _note_get(self, sid, mode="coding", user=None, headers=None):
        return self._get(sid, "note", mode=mode, user=user, headers=headers)

    def _note_put(self, sid, body, mode="coding", user=None, raw=None):
        self._login(user or self.base_coder_id)
        kwargs = {"data": raw, "content_type": "application/json"} if raw is not None else {"json": body}
        return self.client.put(
            f"{BASE}/{sid}/note", query_string={"mode": mode}, headers=self._csrf_headers(), **kwargs
        )

    def test_a_note_is_saved_updated_and_read_back_privately(self):
        sid = self._coding_case()
        empty = self._note_get(sid)
        self.assertEqual(empty.status_code, 200)
        self.assertEqual(empty.get_json(), {"va_sid": sid, "content": None, "updated_at": None})
        saved = self._note_put(sid, {"content": "first thought"})
        self.assertEqual(saved.status_code, 200, saved.get_json())
        body = saved.get_json()
        self.assertEqual((body["va_sid"], body["content"]), (sid, "first thought"))
        self.assertIsNotNone(body["updated_at"])
        self.assertEqual(self._note_put(sid, {"content": "second thought"}).get_json()["content"], "second thought")
        read = self._note_get(sid)
        self.assertEqual(read.get_json()["content"], "second thought")
        self.assertIn("no-store", read.headers["Cache-Control"])
        self.assertIn("private", read.headers["Cache-Control"])
        rows = db.session.scalars(sa.select(VaUsernotes).where(
            VaUsernotes.note_vasubmission == sid, VaUsernotes.note_status == VaStatuses.active)).all()
        self.assertEqual([row.note_content for row in rows], ["second thought"])

    def test_the_note_is_one_row_shared_with_the_web_branch_and_both_modes(self):
        coding = self._coding_case()
        self.assertEqual(self._note_put(coding, {"content": "via api"}).status_code, 200)
        self._login(self.base_coder_id)
        self.assertEqual(get_active_note(self.base_coder_user.user_id, coding).note_content, "via api")
        # The web saves through the same service; the API reads what it wrote.
        save_note(self.base_coder_user.user_id, coding, "via web")
        self.assertEqual(self._note_get(coding).get_json()["content"], "via web")
        # A user who codes and reviews one case has one note across both modes.
        reviewing = self._reviewing_case()
        self.assertEqual(self._note_put(reviewing, {"content": "r"}, mode="reviewing", user=self.reviewer_id).status_code, 200)
        self.assertEqual(self._note_get(reviewing, mode="reviewing", user=self.reviewer_id).get_json()["content"], "r")
        # Another user's note on the same case is not read.
        self.assertIsNone(get_active_note(self.reviewer.user_id, coding))

    def test_a_note_needs_the_mode_the_role_and_the_allocation(self):
        sid = self._coding_case()
        # Present: the holder reads and writes.
        self.assertEqual(self._note_get(sid).status_code, 200)
        self.assertEqual(self._note_put(sid, {"content": "mine"}).status_code, 200)
        for call in (self._note_get, lambda s, **k: self._note_put(s, {"content": "x"}, **k)):
            response = call(sid, mode="view")
            self.assertEqual((response.status_code, response.get_json()["code"]), (400, "invalid_request"))
            response = call(sid, mode="reviewing")
            self.assertEqual((response.status_code, response.get_json()["code"]), (403, "forbidden"))
            response = call(self._case())
            self.assertEqual((response.status_code, response.get_json()["code"]), (403, "no_allocation"))
            response = call(
                self._case(state=WORKFLOW_REVIEWER_CODING_IN_PROGRESS), mode="reviewing", user=self.reviewer_id
            )
            self.assertEqual((response.status_code, response.get_json()["code"]), (403, "no_allocation"))
            # A reviewer's allocation grants a coder nothing, in either mode.
            response = call(self._reviewing_case(), mode="coding")
            self.assertEqual((response.status_code, response.get_json()["code"]), (403, "no_allocation"))
        # Nothing was written for the refused case.
        self.assertEqual(get_active_note(self.base_coder_user.user_id, sid).note_content, "mine")

    def test_a_note_needs_a_credential(self):
        sid = self._coding_case()
        _device, tokens = self._session(email=_CODER_EMAIL, password=_CODER_PASSWORD)
        bearer_only = device_tests._FreshGClient(self.app, self.app.response_class, use_cookies=True)
        put = bearer_only.put(
            f"{BASE}/{sid}/note", query_string={"mode": "coding"},
            json={"content": "bearer note"}, headers=self._bearer(tokens),
        )
        self.assertEqual(put.status_code, 200, put.get_json())
        get = bearer_only.get(f"{BASE}/{sid}/note", query_string={"mode": "coding"}, headers=self._bearer(tokens))
        self.assertEqual(get.get_json()["content"], "bearer note")
        anonymous = device_tests._FreshGClient(self.app, self.app.response_class, use_cookies=True)
        self.assertEqual(anonymous.get(f"{BASE}/{sid}/note", query_string={"mode": "coding"}).status_code, 401)

    def test_a_note_body_is_bounded_and_must_be_text(self):
        sid = self._coding_case()
        self.assertEqual(self._note_put(sid, {"content": "x" * 20_000}).status_code, 200)
        for body in ({"content": ""}, {"content": "  \n "}, {"content": 5}, {"content": None}, {}, ["x"]):
            response = self._note_put(sid, body)
            self.assertEqual((response.status_code, response.get_json()["code"]), (400, "invalid_request"), body)
        response = self._note_put(sid, None, raw="not json")
        self.assertEqual(response.status_code, 400)
        response = self._note_put(sid, {"content": "x" * 20_001})
        self.assertEqual((response.status_code, response.get_json()["code"]), (422, "invalid_request"))
        # The 64 KB cap answers before any lookup, even for a case not held.
        response = self._note_put(self._case(), {"content": "x" * 70_000})
        self.assertEqual((response.status_code, response.get_json()["code"]), (413, "payload_too_large"))
        self.assertEqual(get_active_note(self.base_coder_user.user_id, sid).note_content, "x" * 20_000)


    def test_a_note_body_without_a_content_length_is_refused_unread(self):
        sid = self._coding_case()
        self._login(self.base_coder_id)
        # A chunked body carries no Content-Length: it must not be buffered.
        response = self.client.put(
            f"{BASE}/{sid}/note", query_string={"mode": "coding"}, headers=self._csrf_headers(),
            input_stream=io.BytesIO(b'{"content": "chunked"}'), content_type="application/json",
            environ_overrides={"CONTENT_LENGTH": "", "HTTP_TRANSFER_ENCODING": "chunked"},
        )
        self.assertIsNone(response.request.content_length)
        self.assertEqual((response.status_code, response.get_json()["code"]), (413, "payload_too_large"))
        # Present: the same body with a length is saved.
        self.assertEqual(self._note_put(sid, {"content": "sized"}).status_code, 200)
        self.assertEqual(get_active_note(self.base_coder_user.user_id, sid).note_content, "sized")

    def test_a_note_with_a_nul_character_is_400_not_500(self):
        sid = self._coding_case()
        self.assertEqual(self._note_put(sid, {"content": "fine"}).status_code, 200)
        response = self._note_put(sid, {"content": "a\x00b"})
        self.assertEqual((response.status_code, response.get_json()["code"]), (400, "invalid_request"))
        self.assertEqual(get_active_note(self.base_coder_user.user_id, sid).note_content, "fine")

    def test_timestamps_carry_an_explicit_utc_offset(self):
        self._mode(masked=True)
        sid = self._coding_case()
        self._initial(sid)
        created = self._workspace(sid)["assessments"]["initial"]["created_at"]
        self.assertTrue(created.endswith("+00:00"), created)
        self.assertIsNotNone(datetime.fromisoformat(created).utcoffset())
        updated = self._note_put(sid, {"content": "n"}).get_json()["updated_at"]
        self.assertTrue(updated.endswith("+00:00"), updated)
        # The value is what was stored (naive UTC), not shifted.
        stored = get_active_note(self.base_coder_user.user_id, sid).note_updated_at
        self.assertEqual(datetime.fromisoformat(updated).replace(tzinfo=None), stored)

    def test_a_note_saved_through_the_web_form_is_read_by_the_api_and_prefills_the_web(self):
        sid = self._coding_case()
        url = f"/vaform/{sid}/vausernote"
        query = {"action": "vacode", "actiontype": "varesumecoding"}
        self._login(self.base_coder_id)
        saved = self.client.post(
            url, query_string=query, data={"va_note_content": "from the web form"},
            headers=self._csrf_headers(),
        )
        self.assertEqual(saved.status_code, 200, saved.get_data(as_text=True))
        self.assertIn("Note Saved!", saved.get_data(as_text=True))
        self.assertEqual(self._note_get(sid).get_json()["content"], "from the web form")
        # The API writes; the web page opens with it.
        self.assertEqual(self._note_put(sid, {"content": "from the api"}).status_code, 200)
        page = self.client.get(url, query_string=query)
        self.assertEqual(page.status_code, 200)
        self.assertIn("from the api", page.get_data(as_text=True))
        rows = db.session.scalars(sa.select(VaUsernotes).where(
            VaUsernotes.note_vasubmission == sid, VaUsernotes.note_by == self.base_coder_user.user_id
        )).all()
        self.assertEqual(len(rows), 1)

    def test_another_users_note_is_never_read_and_a_case_held_by_another_coder_is_refused(self):
        sid = self._coding_case()
        save_note(self.reviewer.user_id, sid, "the reviewer's own note")
        self.assertEqual(self._note_put(sid, {"content": "coder note"}).status_code, 200)
        self.assertEqual(self._note_get(sid).get_json()["content"], "coder note")
        self._login(self.reviewer_id)
        # Present: the reviewer's own row exists and is theirs alone.
        self.assertEqual(
            get_active_note(self.reviewer.user_id, sid).note_content, "the reviewer's own note"
        )
        self.assertEqual(self._note_get(sid).get_json()["content"], "coder note")
        other = self._make_user(f"xl43p3a.other.{uuid.uuid4().hex[:6]}@test.local", "OtherCoder123")
        held_elsewhere = self._case(allocated_to=other.user_id)
        save_note(other.user_id, held_elsewhere, "not for the coder")
        for response in (
            self._note_get(held_elsewhere),
            self._note_put(held_elsewhere, {"content": "intruder"}),
        ):
            self.assertEqual(
                (response.status_code, response.get_json()["code"]), (403, "no_allocation")
            )
        self.assertEqual(
            get_active_note(other.user_id, held_elsewhere).note_content, "not for the coder"
        )
        self.assertIsNone(get_active_note(self.base_coder_user.user_id, held_elsewhere))


    # -- mode=view (xl43.8) -------------------------------------------------------

    def _collaborator(self, role=VaAccessRoles.collaborator):
        user = self._make_user(f"xl43p8.collab.{uuid.uuid4().hex[:6]}@test.local", "Collab123")
        db.session.add(VaUserAccessGrants(
            user_id=user.user_id, role=role, scope_type=VaAccessScopeTypes.project,
            project_id=self.BASE_PROJECT_ID, notes="xl43p8", grant_status=VaStatuses.active,
        ))
        db.session.commit()
        invalidate(user.user_id)
        return str(user.user_id)

    def test_a_view_needs_no_allocation_for_a_coder_or_reviewer_in_scope(self):
        sid = self._case()
        self.assertEqual(self._get(sid, "workspace").status_code, 403)  # coding: no allocation
        for user, mode_roles in ((self.base_coder_id, "coder"), (self.reviewer_id, "reviewer")):
            body = self._workspace(sid, mode="view", user=user)
            self.assertEqual(body["step"], "view", mode_roles)
            self.assertEqual(body["blocked_by"], [])
            for key in ("doris", "narrative_qa", "social_autopsy", "other_conditions_options"):
                self.assertIsNone(body[key], key)
            self.assertIsNone(body["assessments"]["initial"])
            self.assertIsNone(body["assessments"]["initial_prefill"])
            response = self._get(sid, "categories/cat1", mode="view", user=user)
            self.assertEqual(response.status_code, 200, response.get_json())
            self.assertEqual(response.headers["Cache-Control"], "private, no-store, max-age=0")

    def test_a_view_outside_the_callers_scope_or_of_a_missing_case_is_refused(self):
        # Present: the reviewer views a case inside their project.
        self.assertEqual(self._get(self._case(), "workspace", mode="view", user=self.reviewer_id).status_code, 200)
        outside = self._case(form_id=self.DEVICE_FORM_ID)
        for tail in ("workspace", "categories/cat1"):
            response = self._get(outside, tail, mode="view", user=self.reviewer_id)
            self.assertEqual((response.status_code, response.get_json()["code"]), (403, "forbidden"), tail)
        response = self._get("uuid:does-not-exist", "workspace", mode="view", user=self.reviewer_id)
        self.assertEqual((response.status_code, response.get_json()["code"]), (404, "not_found"))

    def test_a_view_needs_a_credential_and_a_viewing_role(self):
        sid = self._case()
        self.assertEqual(self.client.get(f"{BASE}/{sid}/workspace?mode=view").status_code, 401)
        stranger = self._make_user(f"xl43p8.none.{uuid.uuid4().hex[:6]}@test.local", "None123")
        self.assertEqual(self._get(sid, "workspace", mode="view", user=str(stranger.user_id)).status_code, 403)

    def test_a_plain_collaborator_views_redacted_categories_and_no_doris(self):
        sid = self._case(payload={"FldZ": "z-val", "FldPii": "Jane Realname"})
        collaborator = self._collaborator()

        def values(user):
            response = self._get(sid, "categories/cat1", mode="view", user=user)
            self.assertEqual(response.status_code, 200, response.get_json())
            return {i["value"] for sub in response.get_json()["subcategories"] for i in sub["items"]}

        # Present: the unredacted viewer sees the personal value on the same case.
        self.assertEqual(values(self.base_coder_id), {"z-val", "Jane Realname"})
        self.assertEqual(values(collaborator), {"z-val"})
        body = self._workspace(sid, mode="view", user=collaborator)
        self.assertEqual((body["step"], body["doris"]), ("view", None))
        self.assertNotIn("Jane Realname", str(body))
        # The viewer role's categories: no coder-only category, no COD panel.
        codes = [c["code"] for c in body["categories"]]
        self.assertIn("cat1", codes)
        self.assertNotIn("vacodassessment", codes)
        # collaborator_pii sees the value.
        self.assertEqual(values(self._collaborator(VaAccessRoles.collaborator_pii)), {"z-val", "Jane Realname"})

    def test_the_header_survey_state_follows_the_district_and_the_tables_redaction(self):
        sid = self._case(payload={"FldZ": "z-val", "survey_state": " Madhya Pradesh "})
        self.assertEqual(self._workspace(sid, mode="view", user=self.base_coder_id)["case"]["survey_state"], "Madhya Pradesh")
        body = self._workspace(sid, mode="view", user=self._collaborator())
        self.assertIsNone(body["case"]["survey_state"])
        self.assertNotIn("Madhya Pradesh", str(body))
        coded = self._case(payload={"FldZ": "z-val", "survey_state": "23"})
        with patch("app.routes.api.va_case.get_mapping_service") as svc:
            svc.return_value.get_choices.return_value = {"survey_state": {"23": "Madhya Pradesh"}}
            self.assertEqual(self._workspace(coded, mode="view", user=self.base_coder_id)["case"]["survey_state"], "Madhya Pradesh")
        blank = self._case(payload={"FldZ": "z-val"})
        self.assertIsNone(self._workspace(blank, mode="view", user=self.base_coder_id)["case"]["survey_state"])

    def test_the_header_survey_district_follows_the_tables_redaction(self):
        sid = self._case(payload={"FldZ": "z-val", "survey_district": " Raisen "})
        # Present: the unredacted viewer sees it, trimmed.
        self.assertEqual(self._workspace(sid, mode="view", user=self.base_coder_id)["case"]["survey_district"], "Raisen")
        body = self._workspace(sid, mode="view", user=self._collaborator())
        self.assertIsNone(body["case"]["survey_district"])
        self.assertNotIn("Raisen", str(body))
        self.assertEqual(
            self._workspace(sid, mode="view", user=self._collaborator(VaAccessRoles.collaborator_pii))["case"]["survey_district"],
            "Raisen",
        )
        # A code is shown as the table shows it: its choice label.
        coded = self._case(payload={"FldZ": "z-val", "survey_district": "313"})
        with patch(
            "app.routes.api.va_case.get_mapping_service"
        ) as svc:
            svc.return_value.get_choices.return_value = {"survey_district": {"313": "Raisen"}}
            self.assertEqual(self._workspace(coded, mode="view", user=self.base_coder_id)["case"]["survey_district"], "Raisen")
        # Absent or blank in the payload: null.
        blank = self._case(payload={"FldZ": "z-val", "survey_district": "  "})
        self.assertIsNone(self._workspace(blank, mode="view", user=self.base_coder_id)["case"]["survey_district"])

    def test_the_header_survey_location_hides_with_its_category_and_filters_once(self):
        sid = self._case(payload={"FldZ": "z-val", "survey_district": "Raisen", "survey_state": "Bhopalstate"})
        # Present: the category is visible, both values are served.
        case = self._workspace(sid, mode="view", user=self.base_coder_id)["case"]
        self.assertEqual((case["survey_district"], case["survey_state"]), ("Raisen", "Bhopalstate"))
        # Hidden category: the tables omit the fields, so the header does too.
        svc = get_category_rendering_service()
        real_nav = svc.get_category_nav
        with patch.object(
            svc, "get_category_nav",
            side_effect=lambda *a, **k: [i for i in real_nav(*a, **k) if i.category_code != "cat1"],
        ):
            body = self._workspace(sid, mode="view", user=self.base_coder_id)
        self.assertIsNone(body["case"]["survey_district"])
        self.assertIsNone(body["case"]["survey_state"])
        self.assertNotIn("Raisen", str(body))
        self.assertNotIn("Bhopalstate", str(body))
        # One payload_for_viewer call per request.
        with patch("app.routes.api.va_case.payload_for_viewer", wraps=case_content.payload_for_viewer) as spy:
            self._workspace(sid, mode="view", user=self._collaborator())
        self.assertEqual(spy.call_count, 1)

    def test_the_unconfirmed_pii_set_logs_once_per_workspace_request(self):
        sid = self._case(payload={"FldZ": "z-val", "survey_district": "Raisen"})
        with patch.object(case_content.current_app.logger.__class__, "warning") as warn:
            self._workspace(sid, mode="view", user=self._collaborator())
        logged = [c for c in warn.call_args_list if "pii set unconfirmed" in str(c)]
        self.assertLessEqual(len(logged), 1)

    def test_a_view_never_returns_editable_blocks(self):
        self._mode(nqa=True, social_autopsy=True)
        sid = self._coding_case()
        # Present: the coding workspace holds the NQA and SA forms and blocks.
        coding = self._workspace(sid)
        self.assertIsNotNone(coding["narrative_qa"])
        self.assertIsNotNone(coding["social_autopsy"])
        self.assertTrue(self._get(sid, "categories/vanarrationanddocuments").get_json()["blocked_by"])
        self.assertTrue(self._get(sid, "categories/social_autopsy").get_json()["blocked_by"])
        body = self._workspace(sid, mode="view")
        self.assertEqual((body["narrative_qa"], body["social_autopsy"], body["blocked_by"]), (None, None, []))
        self.assertFalse(body["case"]["narrative_qa_enabled"])
        self.assertFalse(body["case"]["social_autopsy_enabled"])
        for code in ("vanarrationanddocuments", "social_autopsy"):
            response = self._get(sid, f"categories/{code}", mode="view")
            self.assertEqual(response.status_code, 200, code)
            self.assertEqual(response.get_json()["blocked_by"], [], code)

    def test_a_view_shows_the_saved_assessments_and_smartva_as_reference(self):
        self._mode(masked=True)
        sid = self._case(state=WORKFLOW_CODER_FINALIZED)
        other = self._make_user(f"xl43p8.a.{uuid.uuid4().hex[:6]}@test.local", "OtherA123")
        version = get_active_payload_version(sid).payload_version_id
        coder_final = VaFinalAssessments(
            va_sid=sid, va_finassess_by=other.user_id, payload_version_id=version,
            va_conclusive_cod="A16 coder result", va_finassess_remark="coder remark",
            va_finassess_status=VaStatuses.active,
        )
        db.session.add(coder_final)
        db.session.flush()
        db.session.add(VaReviewerFinalAssessments(
            va_sid=sid, va_rfinassess_by=self.reviewer.user_id, payload_version_id=version,
            va_conclusive_cod="B20 reviewer result", va_rfinassess_remark="r",
            va_rfinassess_status=VaStatuses.active,
            supersedes_coder_final_assessment_id=coder_final.va_finassess_id,
        ))
        self._initial(sid, user=other.user_id)
        db.session.add(VaSmartvaResults(
            va_sid=sid, payload_version_id=version,
            va_smartva_status=VaStatuses.active, va_smartva_cause1="Stroke",
            va_smartva_outcome=VaSmartvaResults.OUTCOME_SUCCESS,
        ))
        db.session.commit()
        for user in (self.base_coder_id, self._collaborator()):
            assessments = self._workspace(sid, mode="view", user=user)["assessments"]
            self.assertEqual(assessments["final"]["conclusive_cod"], "A16 coder result")
            self.assertEqual(assessments["reviewer_final"]["conclusive_cod"], "B20 reviewer result")
            self.assertEqual(assessments["coder_initial"]["immediate_cod"], _COD)
            self.assertIsNone(assessments["initial"])
        # Staff free text: present for the coder, withheld from a redacted viewer.
        coder_view = self._workspace(sid, mode="view")["assessments"]
        self.assertEqual((coder_view["final"]["remark"], coder_view["reviewer_final"]["remark"]),
                         ("coder remark", "r"))
        redacted = self._workspace(sid, mode="view", user=self._collaborator())["assessments"]
        self.assertEqual((redacted["final"]["remark"], redacted["reviewer_final"]["remark"]), (None, None))
        # Masked project, caller without a Step 1: SmartVA is still shown.
        view = self._workspace(sid, mode="view")
        self.assertEqual(view["smartva"]["causes"][0]["cause"], "Stroke")
        self.assertEqual(view["smartva_status"], "done")
        self.assertFalse(view["smartva_can_run"])
        # Nothing in the view carries a user id.
        self.assertNotIn(str(other.user_id), str(self._workspace(sid, mode="view")))
        self.assertNotIn(str(self.reviewer.user_id), str(self._workspace(sid, mode="view")))

    def _seed_cod_reference(self, sid):
        """A coder final, a Step 1 and a SmartVA result on *sid*."""
        other = self._make_user(f"xl43p8.b.{uuid.uuid4().hex[:6]}@test.local", "OtherB123")
        db.session.add(VaFinalAssessments(
            va_sid=sid, va_finassess_by=other.user_id,
            payload_version_id=get_active_payload_version(sid).payload_version_id,
            va_conclusive_cod="A16 coder result", va_finassess_remark="x",
            va_finassess_status=VaStatuses.active,
        ))
        self._initial(sid, user=other.user_id)
        db.session.add(VaSmartvaResults(
            va_sid=sid, va_smartva_status=VaStatuses.active, va_smartva_cause1="Stroke",
        ))
        db.session.commit()

    def test_a_view_withholds_the_cod_reference_until_coding_is_finished(self):
        self._mode(masked=True)
        finished = self._case(state=WORKFLOW_CODER_FINALIZED)
        in_coding = self._case(state=WORKFLOW_CODING_IN_PROGRESS)
        for sid in (finished, in_coding):
            self._seed_cod_reference(sid)
        # Present: a finished case shows the reference.
        body = self._workspace(finished, mode="view")
        self.assertEqual(body["assessments"]["final"]["conclusive_cod"], "A16 coder result")
        self.assertIsNotNone(body["assessments"]["coder_initial"])
        self.assertIsNotNone(body["smartva"])
        # The same rows on a case still in coding are not served.
        body = self._workspace(in_coding, mode="view")
        for key in ("final", "coder_initial", "reviewer_final", "not_codeable"):
            self.assertIsNone(body["assessments"][key], key)
        self.assertIsNone(body["smartva"])
        # Category content is unaffected.
        self.assertEqual(self._get(in_coding, "categories/cat1", mode="view").status_code, 200)

    def test_a_view_withholds_the_cod_reference_from_a_caller_holding_an_allocation(self):
        self._mode(masked=True)
        held = self._case(state=WORKFLOW_CODER_FINALIZED, allocated_to=self.base_coder_user.user_id)
        self._seed_cod_reference(held)
        body = self._workspace(held, mode="view")
        for key in ("final", "coder_initial", "reviewer_final", "not_codeable"):
            self.assertIsNone(body["assessments"][key], key)
        self.assertIsNone(body["smartva"])
        # Present: a caller without an allocation on the same case sees it.
        body = self._workspace(held, mode="view", user=self.reviewer_id)
        self.assertEqual(body["assessments"]["final"]["conclusive_cod"], "A16 coder result")
        self.assertIsNotNone(body["smartva"])
        # A reviewing allocation withholds it too.
        reviewing = self._case(
            state=WORKFLOW_CODER_FINALIZED,
            allocated_to=self.reviewer.user_id, allocation_for=VaAllocation.reviewing,
        )
        self._seed_cod_reference(reviewing)
        self.assertIsNone(self._workspace(reviewing, mode="view", user=self.reviewer_id)["smartva"])
        self.assertIsNotNone(self._workspace(reviewing, mode="view")["smartva"])

    def test_the_note_routes_refuse_a_view(self):
        sid = self._case()
        self.assertEqual(self._get(sid, "workspace", mode="view").status_code, 200)
        for response in (self._note_get(sid, mode="view"), self._note_put(sid, {"content": "x"}, mode="view")):
            self.assertEqual((response.status_code, response.get_json()["code"]), (400, "invalid_request"))
        self.assertIsNone(get_active_note(self.base_coder_user.user_id, sid))


class CaseStepStateTests(BaseTestCase):
    """The pure step rules, as the COD panel picks them."""

    def test_coding_step(self):
        step = case_content.coding_step
        self.assertEqual(step(masked=True, has_initial=False, has_not_codeable=False), "initial")
        self.assertEqual(step(masked=False, has_initial=False, has_not_codeable=False), "final")
        self.assertEqual(step(masked=True, has_initial=True, has_not_codeable=False), "final")
        self.assertEqual(step(masked=True, has_initial=False, has_not_codeable=True), "done")
        self.assertEqual(step(masked=False, has_initial=False, has_not_codeable=True), "done")
        self.assertEqual(step(masked=True, has_initial=True, has_not_codeable=True), "final")

    def test_reviewing_step(self):
        step = case_content.reviewing_step
        self.assertEqual(step(masked=True, has_initial=False, has_final=False), "initial")
        self.assertEqual(step(masked=True, has_initial=True, has_final=False), "final")
        self.assertEqual(step(masked=False, has_initial=False, has_final=False), "final")
        self.assertEqual(step(masked=True, has_initial=True, has_final=True), "done")
