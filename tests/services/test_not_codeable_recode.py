"""A coder recodes their own Not Codeable within the recode window (digitva-p0qar).

Policy: docs/policy/coding-workflow-state-machine.md, "Coder recodes their own
Not Codeable"; docs/policy/not-codeable-odk-central-sync.md.
"""
import uuid
from datetime import UTC, datetime, timedelta
from types import SimpleNamespace
from unittest import mock

import sqlalchemy as sa

from app import db
from app.models import (
    MasIcd1020192,
    VaFinalAssessments,
    VaFinalCodAuthority,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaAllocation,
    VaAllocations,
    VaCoderReview,
    VaCodingEpisode,
    VaForms,
    VaProjectMaster,
    VaProjectSites,
    VaStatuses,
    VaSubmissions,
    VaSubmissionsAuditlog,
    VaSubmissionWorkflow,
    VaUserAccessGrants,
)
from app.services import odk_review_service
from app.services.authz import invalidate
from app.services.coder_cod_service import (
    submit_coder_final_cod,
    submit_coder_initial_cod,
    submit_coder_not_codeable,
)
from app.services.coder_dashboard_service import get_coder_history_page, get_coder_recodeable_sids
from app.services.queue_card_service import QueueFilters
from app.services.coder_workflow_service import AllocationError, start_recode_allocation
from app.services.coding_allocation_service import release_stale_coding_allocations
from app.services.final_cod_authority_service import (
    get_authoritative_final_assessment,
    EPISODE_STATUS_ABANDONED,
    EPISODE_STATUS_ACTIVE,
    EPISODE_STATUS_COMPLETED,
)
from app.services.submission_payload_version_service import ensure_active_payload_version
from app.services.workflow.definition import (
    WORKFLOW_CODER_FINALIZED,
    WORKFLOW_CODER_STEP1_SAVED,
    WORKFLOW_CODING_IN_PROGRESS,
    WORKFLOW_NOT_CODEABLE_BY_CODER,
)
from tests.base import BaseTestCase

_COD = "I24-Other acute ischaemic heart diseases"
_ODK_OK = SimpleNamespace(success=True, review_state="hasIssues", error_message=None, skipped=False)
_SKIPPED = odk_review_service.OdkReviewSyncResult(success=False, skipped=True)


class TestNotCodeableRecode(BaseTestCase):
    FORM_ID = f"{BaseTestCase.BASE_PROJECT_ID}{BaseTestCase.BASE_SITE_ID}P0"

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        now = datetime.now(UTC)
        cls._ensure_base_research_project_and_site()
        if db.session.get(VaForms, cls.FORM_ID) is None:
            db.session.add(VaForms(
                form_id=cls.FORM_ID, project_id=cls.BASE_PROJECT_ID,
                site_id=cls.BASE_SITE_ID, odk_form_id="P0QAR_FORM", odk_project_id="7",
                form_type="WHO_2022_VA", form_status=VaStatuses.active,
                form_registered_at=now, form_updated_at=now,
            ))
        db.session.merge(MasIcd1020192(
            code="I24", title="Other acute ischaemic heart diseases",
            node_type="category", semantic_level="three_character", sort_order=1,
            parent_code=None, chapter_code="IX",
            chapter_title="Diseases of the circulatory system",
            block_code="I20-I25", block_title="Ischaemic heart diseases",
            three_character_code="I24",
            three_character_title="Other acute ischaemic heart diseases",
            has_children=False, is_leaf=True, is_three_character_code=True,
            is_detailed_code=False, is_coding_selectable=True, sex_selectable="both",
            age_group_selectable="all", policy_status="unreviewed",
            source_version="ICD-10-2019", source_path="test", is_active=True,
            created_at=now, updated_at=now,
        ))
        project_site_id = db.session.scalar(sa.select(VaProjectSites.project_site_id).where(
            VaProjectSites.project_id == cls.BASE_PROJECT_ID,
            VaProjectSites.site_id == cls.BASE_SITE_ID,
        ))
        cls.coder = cls.base_coder_user
        cls.other = cls._make_user(f"p0qar.other.{uuid.uuid4().hex[:6]}@test.local", "Other123")
        db.session.add(VaUserAccessGrants(
            user_id=cls.other.user_id, role=VaAccessRoles.coder,
            scope_type=VaAccessScopeTypes.project_site, project_site_id=project_site_id,
            notes="p0qar", grant_status=VaStatuses.active,
        ))
        db.session.commit()

    def setUp(self):
        super().setUp()
        project = db.session.get(VaProjectMaster, self.BASE_PROJECT_ID)
        project.masked_cod_required = False
        project.icd_classification = "icd10"
        project.cod_entry_mode = "simple"
        project.narrative_qa_enabled = False
        project.social_autopsy_enabled = False
        project.recode_window_minutes = 60
        db.session.commit()
        for user in (self.coder, self.other):
            invalidate(user.user_id)
            # One active coding allocation per coder.
            db.session.execute(sa.update(VaAllocations).where(
                VaAllocations.va_allocated_to == user.user_id,
                VaAllocations.va_allocation_status == VaStatuses.active,
            ).values(va_allocation_status=VaStatuses.deactive))
        db.session.commit()

    # -- helpers ----------------------------------------------------------

    def _case(self):
        sid = f"uuid:p0qar-{uuid.uuid4().hex[:10]}"
        now = datetime.now(UTC)
        submission = VaSubmissions(
            va_sid=sid, va_form_id=self.FORM_ID, va_submission_date=now,
            va_odk_updatedat=now.replace(tzinfo=None), va_data_collector="Collector",
            va_instance_name=sid, va_uniqueid_real=sid, va_uniqueid_masked=sid,
            va_consent="yes", va_narration_language="English",
            va_deceased_age=60, va_deceased_gender="Male",
            va_summary=[], va_catcount={}, va_category_list=[],
        )
        db.session.add(submission)
        db.session.flush()
        db.session.add(VaSubmissionWorkflow(
            va_sid=sid, workflow_state=WORKFLOW_CODING_IN_PROGRESS,
            workflow_reason="test_seed", workflow_updated_by_role="vasystem",
        ))
        ensure_active_payload_version(
            submission, payload_data={}, source_updated_at=now, created_by_role="vasystem",
        )
        db.session.add(VaAllocations(
            va_allocation_id=uuid.uuid4(), va_sid=sid, va_allocated_to=self.coder.user_id,
            va_allocation_for=VaAllocation.coding, va_allocation_status=VaStatuses.active,
        ))
        db.session.commit()
        return sid

    def _not_codeable(self, sid, minutes_ago=5, reason="no_info"):
        with mock.patch(
            "app.services.coder_cod_service.sync_not_codeable_review_state", return_value=_ODK_OK
        ):
            submit_coder_not_codeable(self.coder, sid, reason=reason, actiontype="")
        review = self._reviews(sid)[-1]
        review.va_creview_createdat = (datetime.now(UTC) - timedelta(minutes=minutes_ago)).replace(
            tzinfo=None)
        db.session.commit()
        return review

    def _reviews(self, sid):
        db.session.expire_all()
        return list(db.session.scalars(
            sa.select(VaCoderReview).where(VaCoderReview.va_sid == sid)
            .order_by(VaCoderReview.va_creview_createdat)
        ))

    def _state(self, sid):
        db.session.expire_all()
        return db.session.scalar(sa.select(VaSubmissionWorkflow.workflow_state).where(
            VaSubmissionWorkflow.va_sid == sid))

    def _episode(self, sid):
        db.session.expire_all()
        return db.session.scalar(sa.select(VaCodingEpisode).where(VaCodingEpisode.va_sid == sid))

    def _audit(self, sid):
        db.session.expire_all()
        return list(db.session.scalars(
            sa.select(VaSubmissionsAuditlog.va_audit_action).where(
                VaSubmissionsAuditlog.va_sid == sid)
        ))

    def _recodeable(self, user, sid):
        return sid in get_coder_recodeable_sids(user, [self.FORM_ID], sids=[sid])

    # -- eligibility --------------------------------------------------------

    def test_own_not_codeable_is_recodeable_inside_the_window_only(self):
        inside = self._case()
        self._not_codeable(inside, minutes_ago=59)
        outside = self._case()
        self._not_codeable(outside, minutes_ago=61)

        self.assertTrue(self._recodeable(self.coder, inside))
        self.assertFalse(self._recodeable(self.coder, outside))
        self.assertFalse(self._recodeable(self.other, inside))

        with self.assertRaises(AllocationError) as ctx:
            start_recode_allocation(self.coder, outside)
        self.assertEqual(
            ctx.exception.message,
            "Re-coding is only allowed within 60 minutes of VA form finalisation.",
        )
        self.assertEqual(self._state(outside), WORKFLOW_NOT_CODEABLE_BY_CODER)

    def test_history_row_flag_deadline_and_recodeable_filter(self):
        sid = self._case()
        review = self._not_codeable(sid, minutes_ago=10)
        closed = self._case()
        self._not_codeable(closed, minutes_ago=61)

        def rows(filters=QueueFilters()):
            page, _, _ = get_coder_history_page(
                self.coder, [self.FORM_ID], limit=500, offset=0, project_id=self.BASE_PROJECT_ID,
                filters=filters)
            return {row["va_sid"]: row for row in page}

        all_rows = rows()
        self.assertIn(sid, all_rows)
        self.assertEqual(all_rows[sid]["va_code_status"], "Not Codeable")
        self.assertTrue(all_rows[sid]["recodeable"])
        until = datetime.fromisoformat(all_rows[sid]["recode_until"])
        expected = review.va_creview_createdat.replace(tzinfo=UTC) + timedelta(minutes=60)
        self.assertLess(abs((until - expected).total_seconds()), 1)
        self.assertIn(closed, all_rows)
        self.assertFalse(all_rows[closed]["recodeable"])
        self.assertIsNotNone(all_rows[closed]["recode_until"])

        only = rows(QueueFilters(recodeable=True))
        self.assertIn(sid, only)
        self.assertNotIn(closed, only)

    def test_another_coder_cannot_recode_it(self):
        sid = self._case()
        self._not_codeable(sid)
        with self.assertRaises(AllocationError) as ctx:
            start_recode_allocation(self.other, sid)
        self.assertEqual(ctx.exception.message, "You can only re-code VA forms you initially coded.")
        self.assertEqual(self._state(sid), WORKFLOW_NOT_CODEABLE_BY_CODER)
        self.assertIsNone(self._episode(sid))

    # -- the recode ---------------------------------------------------------

    def test_recode_reopens_the_case_and_keeps_the_not_codeable_operative(self):
        sid = self._case()
        review = self._not_codeable(sid)

        result = start_recode_allocation(self.coder, sid)

        self.assertEqual((result.va_sid, result.actiontype), (sid, "varesumecoding"))
        self.assertEqual(self._state(sid), WORKFLOW_CODING_IN_PROGRESS)
        self.assertEqual(self._reviews(sid)[0].va_creview_status, VaStatuses.active)
        self.assertEqual(self._reviews(sid)[0].va_creview_id, review.va_creview_id)
        episode = self._episode(sid)
        self.assertEqual(episode.episode_status, EPISODE_STATUS_ACTIVE)
        self.assertIsNone(episode.base_final_assessment_id)
        allocation = db.session.scalar(sa.select(VaAllocations).where(
            VaAllocations.va_sid == sid, VaAllocations.va_allocation_status == VaStatuses.active))
        self.assertEqual(allocation.va_allocation_kind, "recode")
        audit = self._audit(sid)
        self.assertIn("form allocated to coder for recoding", audit)
        self.assertIn("recode episode started", audit)

    def test_a_final_cod_supersedes_the_not_codeable_and_clears_odk(self):
        sid = self._case()
        review = self._not_codeable(sid)
        start_recode_allocation(self.coder, sid)
        cleared = odk_review_service.OdkReviewSyncResult(success=True, review_state="approved")

        with mock.patch(
            "app.services.coder_cod_service.clear_has_issues_after_coding", return_value=cleared
        ) as clear:
            submit_coder_final_cod(
                self.coder, sid, conclusive_cod=_COD, immediate_cod=_COD, actiontype="varecode")

        clear.assert_called_once()
        self.assertEqual(clear.call_args.args[0], sid)
        self.assertEqual(self._state(sid), WORKFLOW_CODER_FINALIZED)
        self.assertEqual(self._reviews(sid)[0].va_creview_status, VaStatuses.deactive)
        self.assertEqual(self._episode(sid).episode_status, EPISODE_STATUS_COMPLETED)
        audit = db.session.scalars(sa.select(VaSubmissionsAuditlog).where(
            VaSubmissionsAuditlog.va_sid == sid,
            VaSubmissionsAuditlog.va_audit_action == "not codeable superseded by final cod",
        )).all()
        self.assertEqual([row.va_audit_entityid for row in audit], [review.va_creview_id])
        self.assertIn("odk review state set to approved", self._audit(sid))

    def test_a_new_not_codeable_replaces_the_old_one(self):
        sid = self._case()
        old = self._not_codeable(sid, reason="no_info")
        start_recode_allocation(self.coder, sid)

        self._not_codeable(sid, minutes_ago=0, reason="form_is_empty")

        reviews = {r.va_creview_id: r for r in self._reviews(sid)}
        self.assertEqual(len(reviews), 2)
        self.assertEqual(reviews[old.va_creview_id].va_creview_status, VaStatuses.deactive)
        active = [r for r in reviews.values() if r.va_creview_status == VaStatuses.active]
        self.assertEqual([r.va_creview_reason for r in active], ["form_is_empty"])
        self.assertEqual(self._state(sid), WORKFLOW_NOT_CODEABLE_BY_CODER)
        self.assertEqual(self._episode(sid).episode_status, EPISODE_STATUS_COMPLETED)
        self.assertIn("not codeable superseded by new not codeable", self._audit(sid))
        # The window still runs from the first mark: recoding never extends it.
        self.assertTrue(self._recodeable(self.coder, sid))

    def test_an_abandoned_recode_returns_to_not_codeable(self):
        sid = self._case()
        review = self._not_codeable(sid)
        start_recode_allocation(self.coder, sid)
        db.session.execute(sa.update(VaAllocations).where(
            VaAllocations.va_sid == sid, VaAllocations.va_allocation_status == VaStatuses.active,
        ).values(va_allocation_createdat=datetime.now(UTC) - timedelta(hours=2)))
        db.session.commit()

        self.assertEqual(release_stale_coding_allocations(timeout_hours=1), 1)

        self.assertEqual(self._state(sid), WORKFLOW_NOT_CODEABLE_BY_CODER)
        reviews = self._reviews(sid)
        self.assertEqual([r.va_creview_id for r in reviews], [review.va_creview_id])
        self.assertEqual(reviews[0].va_creview_status, VaStatuses.active)
        self.assertEqual(self._episode(sid).episode_status, EPISODE_STATUS_ABANDONED)
        self.assertTrue(self._recodeable(self.coder, sid))


    def test_masked_step1_during_the_recode_then_abandon_returns_to_not_codeable(self):
        project = db.session.get(VaProjectMaster, self.BASE_PROJECT_ID)
        project.masked_cod_required = True
        db.session.commit()
        sid = self._case()
        self._not_codeable(sid)
        start_recode_allocation(self.coder, sid)

        submit_coder_initial_cod(
            self.coder, sid, immediate_cod=_COD, antecedent_cod=_COD, actiontype="varecode")
        self.assertEqual(self._state(sid), WORKFLOW_CODER_STEP1_SAVED)

        db.session.execute(sa.update(VaAllocations).where(
            VaAllocations.va_sid == sid, VaAllocations.va_allocation_status == VaStatuses.active,
        ).values(va_allocation_createdat=datetime.now(UTC) - timedelta(hours=2)))
        db.session.commit()
        self.assertEqual(release_stale_coding_allocations(timeout_hours=1), 1)
        self.assertEqual(self._state(sid), WORKFLOW_NOT_CODEABLE_BY_CODER)
        self.assertEqual(self._reviews(sid)[0].va_creview_status, VaStatuses.active)

    def test_masked_step1_then_final_during_the_recode(self):
        project = db.session.get(VaProjectMaster, self.BASE_PROJECT_ID)
        project.masked_cod_required = True
        db.session.commit()
        sid = self._case()
        self._not_codeable(sid)
        start_recode_allocation(self.coder, sid)
        submit_coder_initial_cod(
            self.coder, sid, immediate_cod=_COD, antecedent_cod=_COD, actiontype="varecode")
        with mock.patch(
            "app.services.coder_cod_service.clear_has_issues_after_coding", return_value=_SKIPPED
        ):
            submit_coder_final_cod(self.coder, sid, conclusive_cod=_COD, actiontype="varecode")
        self.assertEqual(self._state(sid), WORKFLOW_CODER_FINALIZED)
        self.assertEqual(self._reviews(sid)[0].va_creview_status, VaStatuses.deactive)

    def test_the_api_recode_route_and_the_allocation_the_app_reads_next(self):
        sid = self._case()
        self._not_codeable(sid)

        self._login(str(self.other.user_id))
        refused = self.client.post(f"/api/v1/coding/recode/{sid}", headers=self._csrf_headers())
        self.assertGreaterEqual(refused.status_code, 400)
        self.assertEqual(self._state(sid), WORKFLOW_NOT_CODEABLE_BY_CODER)

        self._login(str(self.coder.user_id))
        started = self.client.post(f"/api/v1/coding/recode/{sid}", headers=self._csrf_headers())
        self.assertEqual(started.status_code, 201, started.get_data(as_text=True))
        self.assertEqual(started.get_json()["actiontype"], "varesumecoding")
        allocation = self.client.get("/api/v1/coding/allocation").get_json()["allocation"]
        self.assertIsNotNone(allocation)
        self.assertEqual(allocation["va_sid"], sid)


    def test_a_recode_of_a_final_that_ends_in_not_codeable_retires_the_final(self):
        """Owner 2026-12-16: the Not Codeable is the case's current outcome."""
        sid = self._case()
        with mock.patch(
            "app.services.coder_cod_service.clear_has_issues_after_coding", return_value=_SKIPPED
        ):
            final = submit_coder_final_cod(
                self.coder, sid, conclusive_cod=_COD, immediate_cod=_COD, actiontype="").assessment
        self.assertEqual(get_authoritative_final_assessment(sid).va_finassess_id, final.va_finassess_id)
        start_recode_allocation(self.coder, sid)

        self._not_codeable(sid, minutes_ago=0)

        db.session.expire_all()
        self.assertEqual(self._state(sid), WORKFLOW_NOT_CODEABLE_BY_CODER)
        self.assertEqual(
            db.session.get(VaFinalAssessments, final.va_finassess_id).va_finassess_status,
            VaStatuses.deactive,
        )
        self.assertIsNone(get_authoritative_final_assessment(sid))
        authority = db.session.scalar(sa.select(VaFinalCodAuthority).where(
            VaFinalCodAuthority.va_sid == sid))
        self.assertEqual(authority.authority_reason, "recode_ended_not_codeable")
        superseded = db.session.scalars(sa.select(VaSubmissionsAuditlog.va_audit_entityid).where(
            VaSubmissionsAuditlog.va_sid == sid,
            VaSubmissionsAuditlog.va_audit_action == "superseded authoritative final cod",
        )).all()
        self.assertEqual(superseded, [final.va_finassess_id])
        self.assertEqual(self._episode(sid).episode_status, EPISODE_STATUS_COMPLETED)
        # The history shows the Not Codeable, not the old final, and it is recodeable.
        page, _, _ = get_coder_history_page(
            self.coder, [self.FORM_ID], limit=500, offset=0, project_id=self.BASE_PROJECT_ID)
        statuses = [row["va_code_status"] for row in page if row["va_sid"] == sid]
        self.assertEqual(statuses, ["Not Codeable"])
        self.assertTrue(self._recodeable(self.coder, sid))


    def test_a_busy_central_slot_never_holds_or_fails_the_save(self):
        """Owner 2026-12-16: the DigitVA save never waits on Central."""
        import time
        from app.services.odk_connection_guard_service import OdkRequestSlotBusyError

        calls = []

        def busy(callback, *, client=None, max_wait_seconds=None, **_):
            calls.append(max_wait_seconds)
            raise OdkRequestSlotBusyError("central-test", 30.0)

        sid = self._case()
        with mock.patch.object(odk_review_service, "guarded_odk_call", side_effect=busy), \
                mock.patch.object(odk_review_service, "va_odk_clientsetup"), \
                self.assertLogs("app.services.odk_review_service", level="WARNING") as logs:
            started = time.monotonic()
            result = submit_coder_not_codeable(self.coder, sid, reason="no_info", actiontype="")
            # The flag never landed in Central; mark the cache as if it had, to
            # exercise the clear on the final too.
            db.session.get(VaSubmissions, sid).va_odk_reviewstate = "hasIssues"
            db.session.commit()
            start_recode_allocation(self.coder, sid)
            final = submit_coder_final_cod(
                self.coder, sid, conclusive_cod=_COD, immediate_cod=_COD, actiontype="varecode")
            elapsed = time.monotonic() - started

        self.assertLess(elapsed, 5)
        self.assertEqual(calls, [5, 5])
        self.assertFalse(result.odk_synced)
        self.assertEqual(final.assessment.va_finassess_status, VaStatuses.active)
        self.assertEqual(self._state(sid), WORKFLOW_CODER_FINALIZED)
        self.assertEqual(self._audit(sid).count("odk review state update failed"), 2)
        self.assertEqual(len(logs.output), 2)
        self.assertTrue(all("OdkRequestSlotBusyError" in line for line in logs.output), logs.output)
        self.assertTrue(all("central-test" not in line for line in logs.output))


    def test_supersede_touches_only_the_coders_own_review(self):
        from app.services.final_cod_authority_service import supersede_coder_not_codeable
        sid = self._case()
        own = self._not_codeable(sid)
        theirs = VaCoderReview(
            va_creview_id=uuid.uuid4(), va_sid=sid, va_creview_by=self.other.user_id,
            va_creview_reason="no_info", va_creview_status=VaStatuses.active, is_tester=False,
        )
        db.session.add(theirs)
        db.session.commit()

        supersede_coder_not_codeable(sid, by_user_id=self.coder.user_id, audit_action="t")
        db.session.commit()

        status = {r.va_creview_id: r.va_creview_status for r in self._reviews(sid)}
        self.assertEqual(status[own.va_creview_id], VaStatuses.deactive)
        self.assertEqual(status[theirs.va_creview_id], VaStatuses.active)


    def _flagged_final(self, clear):
        sid = self._case()
        db.session.get(VaSubmissions, sid).va_odk_reviewstate = "hasIssues"
        db.session.commit()
        with mock.patch("app.services.coder_cod_service.clear_has_issues_after_coding", **clear):
            final = submit_coder_final_cod(
                self.coder, sid, conclusive_cod=_COD, immediate_cod=_COD, actiontype="").assessment
        db.session.expire_all()
        self.assertEqual(
            db.session.get(VaFinalAssessments, final.va_finassess_id).va_finassess_status,
            VaStatuses.active)
        self.assertEqual(self._state(sid), WORKFLOW_CODER_FINALIZED)
        return sid

    def test_the_final_stays_committed_when_the_clear_raises(self):
        sid = self._flagged_final({"side_effect": RuntimeError("boom")})
        self.assertIn("odk review state update failed", self._audit(sid))

    def test_the_final_stays_committed_when_the_clear_fails(self):
        failed = odk_review_service.OdkReviewSyncResult(success=False, error_message="down")
        sid = self._flagged_final({"return_value": failed})
        self.assertIn("odk review state update failed", self._audit(sid))

    def test_a_demo_final_never_calls_the_clear(self):
        from app.services.coder_cod_service import DEMO_ACTIONTYPE, clear_odk_has_issues_after_final
        sid = self._case()
        with mock.patch("app.services.coder_cod_service.clear_has_issues_after_coding") as clear:
            clear_odk_has_issues_after_final(self.coder, sid, None, actiontype=DEMO_ACTIONTYPE)
            with mock.patch("app.services.coder_cod_service.is_demo_training_submission",
                            return_value=True):
                clear_odk_has_issues_after_final(self.coder, sid, None, actiontype="")
        clear.assert_not_called()


    def test_a_stale_legacy_episode_is_closed_so_abandon_returns_to_not_codeable(self):
        """Old data: a recode of a final ended in Not Codeable before this change,
        leaving its episode (with a base final) open."""
        from app.services.workflow.state_store import set_submission_workflow_state
        sid = self._case()
        with mock.patch(
            "app.services.coder_cod_service.clear_has_issues_after_coding", return_value=_SKIPPED
        ):
            submit_coder_final_cod(
                self.coder, sid, conclusive_cod=_COD, immediate_cod=_COD, actiontype="")
        start_recode_allocation(self.coder, sid)
        stale = self._episode(sid)
        self.assertIsNotNone(stale.base_final_assessment_id)
        # Seed the legacy end state: Not Codeable, episode still open, no allocation.
        db.session.execute(sa.update(VaAllocations).where(
            VaAllocations.va_sid == sid, VaAllocations.va_allocation_status == VaStatuses.active,
        ).values(va_allocation_status=VaStatuses.deactive))
        db.session.add(VaCoderReview(
            va_creview_id=uuid.uuid4(), va_sid=sid, va_creview_by=self.coder.user_id,
            va_creview_reason="no_info", va_creview_status=VaStatuses.active, is_tester=False,
        ))
        set_submission_workflow_state(sid, WORKFLOW_NOT_CODEABLE_BY_CODER, reason="test_seed")
        db.session.commit()

        start_recode_allocation(self.coder, sid)
        db.session.expire_all()
        self.assertEqual(db.session.get(VaCodingEpisode, stale.episode_id).episode_status,
                         EPISODE_STATUS_ABANDONED)
        self.assertIn("stale recode episode closed before not codeable recode", self._audit(sid))
        fresh = db.session.scalar(sa.select(VaCodingEpisode).where(
            VaCodingEpisode.va_sid == sid, VaCodingEpisode.episode_status == EPISODE_STATUS_ACTIVE))
        self.assertIsNone(fresh.base_final_assessment_id)

        db.session.execute(sa.update(VaAllocations).where(
            VaAllocations.va_sid == sid, VaAllocations.va_allocation_status == VaStatuses.active,
        ).values(va_allocation_createdat=datetime.now(UTC) - timedelta(hours=2)))
        db.session.commit()
        self.assertEqual(release_stale_coding_allocations(timeout_hours=1), 1)
        self.assertEqual(self._state(sid), WORKFLOW_NOT_CODEABLE_BY_CODER)


class TestOdkHasIssuesClear(BaseTestCase):
    """``clear_has_issues_after_coding`` and the non-ODK skip, Central mocked."""

    def _submission(self, *, review_state="hasIssues", source="odk"):
        form = SimpleNamespace(
            form_id="F", project_id="P", odk_form_id="FORM", odk_project_id="3",
            form_source=source,
        )
        submission = SimpleNamespace(va_form_id="F", va_odk_reviewstate=review_state)
        return form, submission

    def _get(self, form, submission):
        def get(model, key):
            return submission if model is VaSubmissions else form
        return mock.patch.object(odk_review_service.db.session, "get", side_effect=get)

    def test_skips_a_submission_not_flagged(self):
        form, submission = self._submission(review_state=None)
        with self._get(form, submission), mock.patch.object(
            odk_review_service, "va_odk_clientsetup"
        ) as client:
            result = odk_review_service.clear_has_issues_after_coding("uuid:x", "2026-12-16")
        self.assertTrue(result.skipped)
        client.assert_not_called()

    def test_skips_web_and_collect_forms(self):
        form, submission = self._submission(source="web")
        with self._get(form, submission), mock.patch.object(
            odk_review_service, "va_odk_clientsetup"
        ) as client:
            cleared = odk_review_service.clear_has_issues_after_coding("uuid:x", "2026-12-16")
            marked = odk_review_service.sync_not_codeable_review_state("uuid:x", "no_info")
        self.assertTrue(cleared.skipped)
        self.assertTrue(marked.skipped)
        client.assert_not_called()

    def test_approves_with_a_comment_and_sets_the_local_cache(self):
        form, submission = self._submission()
        client = mock.MagicMock()
        with self._get(form, submission), \
                mock.patch.object(odk_review_service, "va_odk_clientsetup", return_value=client), \
                mock.patch.object(odk_review_service, "guarded_odk_call", side_effect=lambda f, client, max_wait_seconds=None: f()):
            result = odk_review_service.clear_has_issues_after_coding("uuid:x", "2026-12-16")
        self.assertTrue(result.success)
        client.submissions.review.assert_called_once_with(
            instance_id="uuid:x", review_state="approved", form_id="FORM", project_id=3,
            comment="Coded in DigitVA on 2026-12-16.",
        )
        self.assertEqual(submission.va_odk_reviewstate, "approved")

    def test_review_state_is_not_part_of_the_synced_answers(self):
        # Why the approve never syncs back as an upstream change (digitva-9xn9.2).
        from app.services.submission_payload_version_service import VOLATILE_PAYLOAD_KEYS
        self.assertTrue({"ReviewState", "updatedAt", "OdkReviewComments"} <= VOLATILE_PAYLOAD_KEYS)

    def test_a_central_failure_is_reported_not_raised(self):
        form, submission = self._submission()
        with self._get(form, submission), mock.patch.object(
            odk_review_service, "va_odk_clientsetup", side_effect=RuntimeError("down")
        ):
            result = odk_review_service.clear_has_issues_after_coding("uuid:x", "2026-12-16")
        self.assertFalse(result.success)
        self.assertFalse(result.skipped)
        self.assertEqual(result.error_message, "down")
        self.assertEqual(submission.va_odk_reviewstate, "hasIssues")
