import uuid
from datetime import datetime, timedelta, timezone

from app import db
from app.models import (
    VaAccessRoles,
    VaAccessScopeTypes,
    VaCoderReview,
    VaFinalAssessments,
    VaForms,
    VaProjectMaster,
    VaResearchProjects,
    VaSites,
    VaStatuses,
    VaSubmissions,
    VaUserAccessGrants,
)
from app.services.coder_dashboard_service import (
    get_coder_demo_history,
    bust_coder_dashboard_cache,
    get_coder_completed_count,
    get_coder_completed_history,
    get_coder_not_codeable_count,
    get_coder_output_summary,
    get_coder_recodeable_sids,
    set_recode_until,
)
from app.services.odk_retirement_service import MISSING_IN_ODK
from app.services.workflow.definition import (
    WORKFLOW_CODER_FINALIZED,
    WORKFLOW_NOT_CODEABLE_BY_CODER,
    WORKFLOW_READY_FOR_CODING,
    WORKFLOW_REVIEWER_ELIGIBLE,
)
from app.services.workflow.state_store import (
    set_submission_workflow_state,
)
from app.utils.va_permission.va_permission_05_validaterecodelimits import (
    recode_limit_error,
)
from tests.base import BaseTestCase


_RUN_SUFFIX = uuid.uuid4().hex[:4].upper()


class TestCoderDashboardService(BaseTestCase):
    BASE_PROJECT_ID = f"CD{_RUN_SUFFIX}"
    BASE_SITE_ID = f"C{_RUN_SUFFIX[:3]}"
    FORM_ID = f"C{_RUN_SUFFIX}000001"
    OTHER_FORM_ID = f"C{_RUN_SUFFIX}000002"
    DEMO_PROJECT_ID = f"DD{_RUN_SUFFIX}"
    DEMO_SITE_ID = f"D{_RUN_SUFFIX[:3]}"
    DEMO_FORM_ID = f"D{_RUN_SUFFIX}000003"
    USER_EMAIL_SUFFIX = f"+coderdash{_RUN_SUFFIX.lower()}"

    @classmethod
    def _make_user(cls, email, password):
        local_part, domain = email.split("@", 1)
        return super()._make_user(
            f"{local_part}{cls.USER_EMAIL_SUFFIX}@{domain}",
            password,
        )

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._ensure_base_research_project_and_site()
        db.session.commit()
        db.session.add_all(
            [
                VaForms(
                    form_id=cls.FORM_ID,
                    project_id=cls.BASE_PROJECT_ID,
                    site_id=cls.BASE_SITE_ID,
                    odk_form_id="CODER_DASHBOARD_FORM",
                    odk_project_id="1",
                    form_type="WHO_2022_VA",
                    form_status=VaStatuses.active,
                ),
                VaForms(
                    form_id=cls.OTHER_FORM_ID,
                    project_id=cls.BASE_PROJECT_ID,
                    site_id=cls.BASE_SITE_ID,
                    odk_form_id="CODER_DASHBOARD_OTHER",
                    odk_project_id="1",
                    form_type="WHO_2022_VA",
                    form_status=VaStatuses.active,
                ),
            ]
        )
        db.session.commit()
        db.session.add(
            VaProjectMaster(
                project_id=cls.DEMO_PROJECT_ID,
                project_code=cls.DEMO_PROJECT_ID,
                project_name="Coder Dashboard Demo Project",
                project_nickname="CoderDashDemo",
                project_status=VaStatuses.active,
                demo_training_enabled=True,
            )
        )
        db.session.add(
            VaResearchProjects(
                project_id=cls.DEMO_PROJECT_ID,
                project_code=cls.DEMO_PROJECT_ID,
                project_name="Coder Dashboard Demo Project",
                project_nickname="CoderDashDemo",
                project_status=VaStatuses.active,
            )
        )
        db.session.commit()
        db.session.add(
            VaSites(
                site_id=cls.DEMO_SITE_ID,
                project_id=cls.DEMO_PROJECT_ID,
                site_name="Coder Dashboard Demo Site",
                site_abbr=cls.DEMO_SITE_ID,
                site_status=VaStatuses.active,
            )
        )
        db.session.commit()
        db.session.add(
            VaForms(
                form_id=cls.DEMO_FORM_ID,
                project_id=cls.DEMO_PROJECT_ID,
                site_id=cls.DEMO_SITE_ID,
                odk_form_id="CODER_DASHBOARD_DEMO",
                odk_project_id="2",
                form_type="WHO_2022_VA",
                form_status=VaStatuses.active,
            )
        )
        db.session.commit()

    def _add_submission(self, sid: str, form_id: str | None = None):
        now = datetime.now(timezone.utc)
        db.session.add(
            VaSubmissions(
                va_sid=sid,
                va_form_id=form_id or self.FORM_ID,
                va_submission_date=now,
                va_odk_updatedat=now,
                va_data_collector="tester",
                va_odk_reviewstate=None,
                va_instance_name=sid,
                va_uniqueid_real=None,
                va_uniqueid_masked=sid,
                va_consent="yes",
                va_narration_language="English",
                va_deceased_age=42,
                va_deceased_gender="male",
                va_summary=[],
                va_catcount={},
                va_category_list=[],
            )
        )
        db.session.commit()

    def setUp(self):
        super().setUp()
        self.dashboard_user = self._make_user(
            f"coder.dashboard.{uuid.uuid4().hex[:8]}@test.local",
            "CoderDash123",
        )
        # History and recodeable are scoped by authz (VIEW / RECODE).
        db.session.add(VaUserAccessGrants(
            user_id=self.dashboard_user.user_id,
            role=VaAccessRoles.coder,
            scope_type=VaAccessScopeTypes.project,
            project_id=self.BASE_PROJECT_ID,
            grant_status=VaStatuses.active,
        ))
        db.session.commit()
        bust_coder_dashboard_cache(self.dashboard_user.user_id)

    def test_output_summary_counts_authored_finals_and_not_codeable_separately(self):
        final_sid = "uuid:coderdash-final"
        review_sid = "uuid:coderdash-review"
        ready_sid = "uuid:coderdash-ready"
        demo_sid = "uuid:coderdash-demo"

        self._add_submission(final_sid)
        self._add_submission(review_sid)
        self._add_submission(ready_sid)
        self._add_submission(demo_sid, form_id=self.DEMO_FORM_ID)

        db.session.add(
            VaFinalAssessments(
                va_sid=final_sid,
                va_finassess_by=self.dashboard_user.user_id,
                va_conclusive_cod="R99",
                va_finassess_status=VaStatuses.active,
            )
        )
        db.session.add(
            VaCoderReview(
                va_sid=review_sid,
                va_creview_by=self.dashboard_user.user_id,
                va_creview_reason="form_is_empty",
                va_creview_other=None,
                va_creview_status=VaStatuses.active,
            )
        )
        db.session.add(
            VaFinalAssessments(
                va_sid=demo_sid,
                va_finassess_by=self.dashboard_user.user_id,
                va_conclusive_cod="R99",
                va_finassess_status=VaStatuses.active,
            )
        )
        db.session.commit()

        set_submission_workflow_state(
            final_sid,
            WORKFLOW_REVIEWER_ELIGIBLE,
            by_user_id=self.dashboard_user.user_id,
            by_role="vacoder",
        )
        set_submission_workflow_state(
            review_sid,
            WORKFLOW_NOT_CODEABLE_BY_CODER,
            by_user_id=self.dashboard_user.user_id,
            by_role="vacoder",
        )
        set_submission_workflow_state(
            ready_sid,
            WORKFLOW_READY_FOR_CODING,
            by_user_id=self.dashboard_user.user_id,
            by_role="vacoder",
        )
        db.session.commit()

        summary = get_coder_output_summary(self.dashboard_user.user_id)
        self.assertEqual(summary["completed"], 1)
        self.assertEqual(summary["not_codeable"], 1)
        self.assertEqual(get_coder_completed_count(self.dashboard_user.user_id, [self.FORM_ID]), 1)
        self.assertEqual(get_coder_not_codeable_count(self.dashboard_user.user_id, [self.FORM_ID]), 1)

    def test_demo_history_lists_only_unexpired_demo_finals(self):
        now = datetime.now(timezone.utc).replace(tzinfo=None)
        live_sid, expired_sid, normal_sid = (
            f"uuid:coderdash-demo-{name}-{uuid.uuid4().hex[:6]}" for name in ("live", "expired", "normal")
        )
        self._add_submission(live_sid, form_id=self.DEMO_FORM_ID)
        self._add_submission(expired_sid, form_id=self.DEMO_FORM_ID)
        self._add_submission(normal_sid)
        for sid, expires in (
            (live_sid, now + timedelta(minutes=20)),
            (expired_sid, now - timedelta(minutes=1)),
            (normal_sid, None),
        ):
            db.session.add(
                VaFinalAssessments(
                    va_sid=sid,
                    va_finassess_by=self.dashboard_user.user_id,
                    va_conclusive_cod="R99",
                    va_finassess_status=VaStatuses.active,
                    demo_expires_at=expires,
                )
            )
        db.session.commit()

        rows = get_coder_demo_history(self.dashboard_user.user_id)

        self.assertEqual([row["va_sid"] for row in rows], [live_sid])
        self.assertTrue(rows[0]["is_demo"])
        self.assertTrue(rows[0]["demo_expires_at"].endswith("Z"))
        self.assertEqual(rows[0]["project_id"], self.DEMO_PROJECT_ID)

    def test_completed_history_uses_workflow_state_to_label_rows(self):
        final_sid = "uuid:coderdash-history-final"
        review_sid = "uuid:coderdash-history-review"

        self._add_submission(final_sid)
        self._add_submission(review_sid)

        final_row = VaFinalAssessments(
            va_sid=final_sid,
            va_finassess_by=self.dashboard_user.user_id,
            va_conclusive_cod="R99",
            va_finassess_status=VaStatuses.active,
        )
        review_row = VaCoderReview(
            va_sid=review_sid,
            va_creview_by=self.dashboard_user.user_id,
            va_creview_reason="form_is_empty",
            va_creview_other=None,
            va_creview_status=VaStatuses.active,
        )
        db.session.add_all([final_row, review_row])
        db.session.commit()

        set_submission_workflow_state(
            final_sid,
            WORKFLOW_CODER_FINALIZED,
            by_user_id=self.dashboard_user.user_id,
            by_role="vacoder",
        )
        set_submission_workflow_state(
            review_sid,
            WORKFLOW_NOT_CODEABLE_BY_CODER,
            by_user_id=self.dashboard_user.user_id,
            by_role="vacoder",
        )
        db.session.commit()

        rows = get_coder_completed_history(
            self.dashboard_user,
            [self.FORM_ID, self.DEMO_FORM_ID],
        )
        labels = {row["va_sid"]: row["va_code_status"] for row in rows}
        row_by_sid = {row["va_sid"]: row for row in rows}

        self.assertEqual(labels[final_sid], "VA Coding Completed")
        self.assertEqual(labels[review_sid], "Not Codeable")
        self.assertEqual(row_by_sid[final_sid]["project_id"], self.BASE_PROJECT_ID)
        self.assertEqual(row_by_sid[final_sid]["site_id"], self.BASE_SITE_ID)
        self.assertIn("T", row_by_sid[final_sid]["va_coding_date"])

    def test_output_summary_cache_requires_bust_after_new_submission(self):
        sid_one = "uuid:coderdash-cache-one"
        sid_two = "uuid:coderdash-cache-two"

        self._add_submission(sid_one)
        self._add_submission(sid_two)

        db.session.add(
            VaFinalAssessments(
                va_sid=sid_one,
                va_finassess_by=self.dashboard_user.user_id,
                va_conclusive_cod="R99",
                va_finassess_status=VaStatuses.active,
            )
        )
        db.session.commit()

        initial = get_coder_output_summary(self.dashboard_user.user_id)
        self.assertEqual(initial["completed"], 1)

        db.session.add(
            VaFinalAssessments(
                va_sid=sid_two,
                va_finassess_by=self.dashboard_user.user_id,
                va_conclusive_cod="R99",
                va_finassess_status=VaStatuses.active,
            )
        )
        db.session.commit()

        cached = get_coder_output_summary(self.dashboard_user.user_id)
        self.assertEqual(cached["completed"], 1)

        bust_coder_dashboard_cache(self.dashboard_user.user_id)
        refreshed = get_coder_output_summary(self.dashboard_user.user_id)
        self.assertEqual(refreshed["completed"], 2)

    def test_recodeable_sids_require_recent_matching_terminal_state(self):
        recent_final_sid = "uuid:coderdash-recode-final"
        old_review_sid = "uuid:coderdash-recode-review"
        mismatched_sid = "uuid:coderdash-recode-mismatch"

        self._add_submission(recent_final_sid)
        self._add_submission(old_review_sid)
        self._add_submission(mismatched_sid)

        recent_final = VaFinalAssessments(
            va_sid=recent_final_sid,
            va_finassess_by=self.dashboard_user.user_id,
            va_conclusive_cod="R99",
            va_finassess_status=VaStatuses.active,
        )
        old_review = VaCoderReview(
            va_sid=old_review_sid,
            va_creview_by=self.dashboard_user.user_id,
            va_creview_reason="form_is_empty",
            va_creview_other=None,
            va_creview_status=VaStatuses.active,
        )
        mismatched_review = VaCoderReview(
            va_sid=mismatched_sid,
            va_creview_by=self.dashboard_user.user_id,
            va_creview_reason="form_is_empty",
            va_creview_other=None,
            va_creview_status=VaStatuses.active,
        )
        db.session.add_all([recent_final, old_review, mismatched_review])
        db.session.commit()

        old_review.va_creview_createdat = datetime.now(timezone.utc) - timedelta(days=2)
        db.session.commit()

        set_submission_workflow_state(
            recent_final_sid,
            WORKFLOW_CODER_FINALIZED,
            by_user_id=self.dashboard_user.user_id,
            by_role="vacoder",
        )
        set_submission_workflow_state(
            old_review_sid,
            WORKFLOW_NOT_CODEABLE_BY_CODER,
            by_user_id=self.dashboard_user.user_id,
            by_role="vacoder",
        )
        set_submission_workflow_state(
            mismatched_sid,
            WORKFLOW_CODER_FINALIZED,
            by_user_id=self.dashboard_user.user_id,
            by_role="vacoder",
        )
        db.session.commit()

        recodeable = get_coder_recodeable_sids(
            self.dashboard_user,
            [self.FORM_ID],
        )

        self.assertIn(recent_final_sid, recodeable)
        self.assertNotIn(old_review_sid, recodeable)
        self.assertNotIn(mismatched_sid, recodeable)

    def test_recodeable_sids_exclude_retired_submissions(self):
        """A recode creates a new allocation, so retired cases are not offered.

        Policy: docs/policy/odk-retired-submissions.md.
        """
        sid = "uuid:coderdash-recode-retired"
        self._add_submission(sid)
        db.session.add(
            VaFinalAssessments(
                va_sid=sid,
                va_finassess_by=self.dashboard_user.user_id,
                va_conclusive_cod="R99",
                va_finassess_status=VaStatuses.active,
            )
        )
        db.session.commit()
        set_submission_workflow_state(
            sid,
            WORKFLOW_CODER_FINALIZED,
            by_user_id=self.dashboard_user.user_id,
            by_role="vacoder",
        )
        db.session.commit()

        self.assertIn(
            sid,
            get_coder_recodeable_sids(self.dashboard_user, [self.FORM_ID]),
        )

        db.session.get(VaSubmissions, sid).va_sync_issue_code = MISSING_IN_ODK
        db.session.commit()

        self.assertNotIn(
            sid,
            get_coder_recodeable_sids(self.dashboard_user, [self.FORM_ID]),
        )

    def _add_finals(self, sid, minutes_ago):
        """The coder's finals on *sid*, one per age; the youngest stays active."""
        finals = []
        for age in sorted(minutes_ago, reverse=True):
            final = VaFinalAssessments(
                va_sid=sid,
                va_finassess_by=self.dashboard_user.user_id,
                va_conclusive_cod="R99",
                va_finassess_status=VaStatuses.deactive,
            )
            db.session.add(final)
            db.session.flush()
            final.va_finassess_createdat = (
                datetime.now(timezone.utc) - timedelta(minutes=age)
            ).replace(tzinfo=None)
            finals.append(final)
        finals[-1].va_finassess_status = VaStatuses.active
        db.session.commit()
        set_submission_workflow_state(
            sid,
            WORKFLOW_CODER_FINALIZED,
            by_user_id=self.dashboard_user.user_id,
            by_role="vacoder",
        )
        db.session.commit()
        return finals

    def test_recode_any_number_of_times_inside_the_window(self):
        """digitva-g7xq: the once-only rule is withdrawn; recodes repeat in the window."""
        sid = "uuid:coderdash-recode-many"
        self._add_submission(sid)
        self._add_finals(sid, [120, 90, 60, 30])

        self.assertIsNone(recode_limit_error(self.dashboard_user, sid))
        self.assertIn(sid, get_coder_recodeable_sids(self.dashboard_user, [self.FORM_ID]))

    def test_a_late_recode_does_not_extend_the_window(self):
        """The window runs from the first final; a recode 1 minute ago does not reopen it."""
        sid = "uuid:coderdash-recode-late"
        self._add_submission(sid)
        self._add_finals(sid, [1441, 1])

        self.assertEqual(
            recode_limit_error(self.dashboard_user, sid),
            "Re-coding is only allowed within 24 hours of VA form finalisation.",
        )
        self.assertNotIn(sid, get_coder_recodeable_sids(self.dashboard_user, [self.FORM_ID]))
        row = {
            "va_sid": sid,
            "project_id": self.BASE_PROJECT_ID,
            "va_coding_date": "2099-01-01T00:00:00",
            "va_code_status": "VA Coding Completed",
            "is_tester": False,
        }
        set_recode_until([row], self.dashboard_user.user_id)
        self.assertLess(
            datetime.fromisoformat(row["recode_until"]), datetime.now(timezone.utc)
        )

    def _round_boundary(self, sid, minutes_ago, transition="admin_override_to_recode"):
        """A workflow event of *transition* on *sid*, *minutes_ago* old; the case
        is left coder_finalized as after the new round's final."""
        from app.models import VaSubmissionWorkflowEvent
        from app.services.workflow.transitions import admin_actor, mark_admin_override_to_recode

        if transition == "admin_override_to_recode":
            mark_admin_override_to_recode(sid, actor=admin_actor(self.dashboard_user.user_id))
        else:
            from app.services.workflow.events import record_workflow_event

            record_workflow_event(
                sid, transition_id=transition, previous_state=WORKFLOW_CODER_FINALIZED,
                current_state=WORKFLOW_CODER_FINALIZED, actor_kind="coder",
                actor_role="vacoder", actor_user_id=self.dashboard_user.user_id, reason="test",
            )
        db.session.flush()
        event = db.session.scalars(
            db.select(VaSubmissionWorkflowEvent).where(
                VaSubmissionWorkflowEvent.va_sid == sid,
                VaSubmissionWorkflowEvent.transition_id == transition,
            )
        ).one()
        event.event_created_at = datetime.now(timezone.utc) - timedelta(minutes=minutes_ago)
        set_submission_workflow_state(
            sid, WORKFLOW_CODER_FINALIZED,
            by_user_id=self.dashboard_user.user_id, by_role="vacoder",
        )
        db.session.commit()

    def test_a_new_coding_round_opens_a_fresh_window(self):
        """An admin reopen between the finals: the window runs from the new round's
        first final (30 minutes ago), not the earlier round's (2000 minutes ago)."""
        sid = "uuid:coderdash-recode-new-round"
        self._add_submission(sid)
        self._add_finals(sid, [2000, 30])
        self.assertIsNotNone(recode_limit_error(self.dashboard_user, sid))

        self._round_boundary(sid, 1000)

        self.assertIsNone(recode_limit_error(self.dashboard_user, sid))
        self.assertIn(sid, get_coder_recodeable_sids(self.dashboard_user, [self.FORM_ID]))
        row = {
            "va_sid": sid,
            "project_id": self.BASE_PROJECT_ID,
            "va_coding_date": "2000-01-01T00:00:00",
            "va_code_status": "VA Coding Completed",
            "is_tester": False,
        }
        set_recode_until([row], self.dashboard_user.user_id)
        self.assertGreater(
            datetime.fromisoformat(row["recode_until"]),
            datetime.now(timezone.utc) + timedelta(hours=23),
        )

    def test_a_self_recode_does_not_open_a_new_round(self):
        """The coder's own recode_started between the finals is no round boundary."""
        sid = "uuid:coderdash-recode-self-round"
        self._add_submission(sid)
        self._add_finals(sid, [2000, 30])

        self._round_boundary(sid, 1000, transition="recode_started")

        self.assertEqual(
            recode_limit_error(self.dashboard_user, sid),
            "Re-coding is only allowed within 24 hours of VA form finalisation.",
        )
        self.assertNotIn(sid, get_coder_recodeable_sids(self.dashboard_user, [self.FORM_ID]))

    def test_tester_final_does_not_start_the_window(self):
        """Tester output is never a coding of the case (digitva-ggc3)."""
        sid = "uuid:coderdash-recode-tester-first"
        self._add_submission(sid)
        tester_final, _ = self._add_finals(sid, [2000, 30])
        tester_final.is_tester = True
        db.session.commit()

        self.assertIsNone(recode_limit_error(self.dashboard_user, sid))
        self.assertIn(sid, get_coder_recodeable_sids(self.dashboard_user, [self.FORM_ID]))

    def test_recodeable_sids_follow_the_project_recode_window(self):
        """digitva-yeg3.2: the offer follows the project's window, not 24 hours."""
        sid = "uuid:coderdash-recode-window"
        self._add_submission(sid)
        final = VaFinalAssessments(
            va_sid=sid,
            va_finassess_by=self.dashboard_user.user_id,
            va_conclusive_cod="R99",
            va_finassess_status=VaStatuses.active,
        )
        db.session.add(final)
        db.session.flush()
        final.va_finassess_createdat = datetime.now(timezone.utc) - timedelta(minutes=61)
        db.session.commit()
        set_submission_workflow_state(
            sid,
            WORKFLOW_CODER_FINALIZED,
            by_user_id=self.dashboard_user.user_id,
            by_role="vacoder",
        )
        db.session.commit()
        project = db.session.get(VaProjectMaster, self.BASE_PROJECT_ID)
        self.addCleanup(self._set_recode_window, project.recode_window_minutes)

        self.assertEqual(project.recode_window_minutes, 1440)
        self.assertIn(sid, get_coder_recodeable_sids(self.dashboard_user, [self.FORM_ID]))
        self.assertIsNone(recode_limit_error(self.dashboard_user, sid))

        self._set_recode_window(60)
        self.assertNotIn(sid, get_coder_recodeable_sids(self.dashboard_user, [self.FORM_ID]))
        self.assertEqual(
            recode_limit_error(self.dashboard_user, sid),
            "Re-coding is only allowed within 60 minutes of VA form finalisation.",
        )

    def _set_recode_window(self, minutes):
        db.session.get(VaProjectMaster, self.BASE_PROJECT_ID).recode_window_minutes = minutes
        db.session.commit()

    def test_set_recode_until_adds_the_project_window_to_final_codings(self):
        project = db.session.get(VaProjectMaster, self.BASE_PROJECT_ID)
        self.addCleanup(self._set_recode_window, project.recode_window_minutes)
        base = {
            "va_sid": "no-such-sid",
            "project_id": self.BASE_PROJECT_ID,
            "va_coding_date": "2026-10-22T10:00:00",
        }
        rows = [
            {**base, "va_code_status": "VA Coding Completed", "is_tester": False},
            {**base, "va_code_status": "Not Codeable", "is_tester": False},
            {**base, "va_code_status": "VA Coding Completed", "is_tester": True},
            {**base, "project_id": "NOPE01", "va_code_status": "VA Coding Completed"},
        ]
        set_recode_until(rows, self.dashboard_user.user_id)
        self.assertEqual(
            [row["recode_until"] for row in rows],
            # A Not Codeable row is recodeable too (digitva-p0qar): it has a deadline.
            ["2026-10-23T10:00:00+00:00", "2026-10-23T10:00:00+00:00", None, None],
        )

        self._set_recode_window(60)
        set_recode_until(rows, self.dashboard_user.user_id)
        self.assertEqual(rows[0]["recode_until"], "2026-10-22T11:00:00+00:00")
        set_recode_until([], self.dashboard_user.user_id)
