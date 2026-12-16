import csv
import io
import json
import uuid
import re
import tempfile
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal
from types import SimpleNamespace
from unittest.mock import patch

import sqlalchemy as sa
from sqlalchemy import event
from app import cache, db
from app.models import (
    MapProjectSiteOdk,
    MapProjectOdk,
    MapIcdCodBucket,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaForms,
    MasCodBucketNode,
    MasCodBucketScheme,
    MasCodBucketSchemeAgeBand,
    MasIcd1020192,
    MasOdkConnections,
    MasOrgLevel,
    MasOrgUnit,
    VaProjectMaster,
    VaProjectSites,
    VaResearchProjects,
    VaSiteMaster,
    VaSites,
    VaStatuses,
    VaSubmissionWorkflow,
    VaSubmissionAttachments,
    VaSubmissionWorkflowEvent,
    VaSubmissionUpstreamChange,
    VaSubmissionsAuditlog,
    VaSubmissions,
    VaSyncRun,
    VaUserAccessGrants,
    VaUsers,
    VaFinalAssessments,
    VaSmartvaResults,
    VaSubmissionWorkflow,
    VaDeathRegister,
)
from app.services.workflow.definition import (
    WORKFLOW_CODER_FINALIZED,
    WORKFLOW_NOT_CODEABLE_BY_CODER,
    WORKFLOW_READY_FOR_CODING,
)
from app.services.submission_analytics_mv import refresh_submission_analytics_mv
from app.services.submission_analytics_mv import (
    COD_SNAPSHOT_MV_NAME,
    CORE_MV_NAME,
    COD_MV_NAME,
    DEMOGRAPHICS_MV_NAME,
    build_submission_analytics_core_mv_sql,
    build_submission_analytics_demographics_mv_sql,
    build_submission_cod_detail_mv_sql,
    build_submission_cod_snapshot_mv_sql,
)
from tests.base import BaseTestCase


def _writes(*texts):
    """``side_effect`` for a patched streaming export writer.

    Each call writes the next text to the handle the route passes in, as the
    real writer does, so the route's scratch-file path is what is under test.
    """
    queue = list(texts)

    def write(out, user, **filters):
        out.write(queue.pop(0))

    return write


class DataManagerDashboardTests(BaseTestCase):
    FORM_ID = f"{BaseTestCase.BASE_PROJECT_ID}{BaseTestCase.BASE_SITE_ID}01"
    SID = "uuid:data-manager-dashboard"
    OUT_PROJECT_ID = "DMOUT1"
    OUT_SITE_ID = "DMO1"
    OUT_FORM_ID = "DMOUT1DMO101"
    OUT_SID = "uuid:data-manager-out-of-scope"

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        now = datetime.now(timezone.utc)
        cls._ensure_base_research_project_and_site()
        # FORM_ID is derived from the shared BASE ids, so another class in the
        # same session may already have committed this form.
        if db.session.get(VaForms, cls.FORM_ID) is None:
            db.session.add(
                VaForms(
                    form_id=cls.FORM_ID,
                    project_id=cls.BASE_PROJECT_ID,
                    site_id=cls.BASE_SITE_ID,
                    odk_form_id="DM_DASHBOARD_FORM",
                    odk_project_id="11",
                    form_type="WHO VA 2022",
                    form_status=VaStatuses.active,
                    form_registered_at=now,
                    form_updated_at=now,
                )
            )
            db.session.flush()
        db.session.add(
            MapProjectSiteOdk(
                project_id=cls.BASE_PROJECT_ID,
                site_id=cls.BASE_SITE_ID,
                odk_project_id=11,
                odk_form_id="DM_DASHBOARD_FORM",
                last_synced_at=now,
            )
        )
        odk_connection = MasOdkConnections(
            connection_name="Data Manager Test ODK",
            base_url="https://minerva.example.org",
            username_enc="enc-user",
            username_salt="1234567890abcdef1234567890abcdef",
            password_enc="enc-pass",
            password_salt="abcdef1234567890abcdef1234567890",
            status=VaStatuses.active,
        )
        db.session.add(odk_connection)
        db.session.flush()
        db.session.add(
            MapProjectOdk(
                project_id=cls.BASE_PROJECT_ID,
                connection_id=odk_connection.connection_id,
            )
        )
        db.session.add(
            VaSubmissions(
                va_sid=cls.SID,
                va_form_id=cls.FORM_ID,
                va_submission_date=now,
                va_odk_updatedat=now,
                va_odk_reviewstate="hasIssues",
                va_data_collector="Collector",
                va_instance_name=cls.SID,
                va_uniqueid_real=cls.SID,
                va_uniqueid_masked="masked-id",
                va_consent="no",
                va_odk_reviewcomments=[
                    {"body": "Needs correction from field team."},
                    {"body": "Narrative answer is incomplete."},
                ],
                va_narration_language="English",
                va_deceased_age=42,
                va_deceased_gender="male",
                va_summary=[],
                va_catcount={},
                va_category_list=[],
            )
        )
        db.session.flush()
        db.session.add_all(
            [
                VaSubmissionAttachments(
                    va_sid=cls.SID,
                    filename="narrative1.jpg",
                    local_path="/tmp/narrative1.jpg",
                    mime_type="image/jpeg",
                    etag="etag-1",
                    exists_on_odk=True,
                    last_downloaded_at=now,
                ),
                VaSubmissionAttachments(
                    va_sid=cls.SID,
                    filename="audio1.mp3",
                    local_path="/tmp/audio1.mp3",
                    mime_type="audio/mpeg",
                    etag="etag-2",
                    exists_on_odk=True,
                    last_downloaded_at=now,
                ),
            ]
        )
        db.session.add(
            VaSubmissionWorkflow(
                va_sid=cls.SID,
                workflow_state=WORKFLOW_NOT_CODEABLE_BY_CODER,
                workflow_reason="test_seed",
                workflow_updated_by_role="vasystem",
            )
        )
        db.session.add(
            VaProjectMaster(
                project_id=cls.OUT_PROJECT_ID,
                project_code=cls.OUT_PROJECT_ID,
                project_name="Out Of Scope Project",
                project_nickname="OutScope",
                project_status=VaStatuses.active,
                project_registered_at=now,
                project_updated_at=now,
            )
        )
        db.session.add(
            VaResearchProjects(
                project_id=cls.OUT_PROJECT_ID,
                project_code=cls.OUT_PROJECT_ID,
                project_name="Out Of Scope Project",
                project_nickname="OutScope",
                project_status=VaStatuses.active,
                project_registered_at=now,
                project_updated_at=now,
            )
        )
        db.session.flush()
        db.session.add(
            VaSites(
                site_id=cls.OUT_SITE_ID,
                project_id=cls.OUT_PROJECT_ID,
                site_name="Out Of Scope Site",
                site_abbr=cls.OUT_SITE_ID,
                site_status=VaStatuses.active,
                site_registered_at=now,
                site_updated_at=now,
            )
        )
        db.session.flush()
        db.session.add(
            VaSiteMaster(
                site_id=cls.OUT_SITE_ID,
                site_name="Out Of Scope Site",
                site_abbr=cls.OUT_SITE_ID,
                site_status=VaStatuses.active,
                site_registered_at=now,
                site_updated_at=now,
            )
        )
        db.session.flush()
        db.session.add(
            VaProjectSites(
                project_id=cls.OUT_PROJECT_ID,
                site_id=cls.OUT_SITE_ID,
                project_site_status=VaStatuses.active,
                project_site_registered_at=now,
                project_site_updated_at=now,
            )
        )
        db.session.add(
            VaForms(
                form_id=cls.OUT_FORM_ID,
                project_id=cls.OUT_PROJECT_ID,
                site_id=cls.OUT_SITE_ID,
                odk_form_id="DM_OUT_FORM",
                odk_project_id="12",
                form_type="WHO VA 2022",
                form_status=VaStatuses.active,
                form_registered_at=now,
                form_updated_at=now,
            )
        )
        db.session.flush()
        db.session.add(
            VaSubmissions(
                va_sid=cls.OUT_SID,
                va_form_id=cls.OUT_FORM_ID,
                va_submission_date=now,
                va_odk_updatedat=now,
                va_odk_reviewstate="approved",
                va_data_collector="Collector",
                va_instance_name=cls.OUT_SID,
                va_uniqueid_real=cls.OUT_SID,
                va_uniqueid_masked="masked-out",
                va_consent="yes",
                va_narration_language="English",
                va_deceased_age=41,
                va_deceased_gender="female",
                va_summary=[],
                va_catcount={},
                va_category_list=[],
            )
        )
        db.session.flush()
        db.session.add(
            VaSubmissionWorkflow(
                va_sid=cls.OUT_SID,
                workflow_state=WORKFLOW_READY_FOR_CODING,
                workflow_reason="test_seed",
                workflow_updated_by_role="vasystem",
            )
        )
        db.session.commit()

    @classmethod
    def tearDownClass(cls):
        try:
            db.session.execute(
                sa.text(f"DROP MATERIALIZED VIEW IF EXISTS {COD_SNAPSHOT_MV_NAME} CASCADE")
            )
            db.session.commit()
        finally:
            super().tearDownClass()

    def _stub_celery_extension(self):
        """Make the sync routes think Celery is configured, for this test only.

        ``app.extensions`` lives on the session-scoped app, so a stub left
        behind here would be the Celery every later module sees.
        """
        missing = object()
        previous = self.app.extensions.get("celery", missing)
        self.app.extensions["celery"] = object()

        def restore():
            if previous is missing:
                self.app.extensions.pop("celery", None)
            else:
                self.app.extensions["celery"] = previous

        self.addCleanup(restore)

    def setUp(self):
        super().setUp()
        self._stub_celery_extension()
        suffix = uuid.uuid4().hex[:8]
        self.dm_user = VaUsers(
            user_id=uuid.uuid4(),
            name=f"dm.{suffix}",
            email=f"dm.{suffix}@example.com",
            vacode_language=["English"],
            permission={},
            landing_page="data_manager",
            pw_reset_t_and_c=True,
            email_verified=True,
            user_status=VaStatuses.active,
        )
        self.dm_user.set_password("DataManager123")
        db.session.add(self.dm_user)
        db.session.flush()
        project_site_id = db.session.scalar(
            db.select(VaProjectSites.project_site_id).where(
                VaProjectSites.project_id == self.BASE_PROJECT_ID,
                VaProjectSites.site_id == self.BASE_SITE_ID,
            )
        )
        db.session.add(
            VaUserAccessGrants(
                user_id=self.dm_user.user_id,
                role=VaAccessRoles.data_manager,
                scope_type=VaAccessScopeTypes.project_site,
                project_site_id=project_site_id,
                notes="dm dashboard grant",
                grant_status=VaStatuses.active,
            )
        )
        db.session.commit()
        self.dm_user_id = str(self.dm_user.user_id)

    @patch(
        "app.routes.data_management.get_dm_kpi_from_mv",
        return_value={
            "total_submissions": 1,
            "flagged_submissions": 1,
            "odk_has_issues_submissions": 1,
            "smartva_missing_submissions": 1,
        },
    )
    def test_dashboard_shows_odk_state_and_sync_issue(self, _mocked_kpi):
        self._login(self.dm_user_id)

        response = self.client.get("/data-management/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Has Issues", response.data)
        self.assertIn(b"SmartVA Missing", response.data)
        self.assertIn(b"Needs Field Attention", response.data)
        self.assertIn(b"Not Codeable (DM)", response.data)
        self.assertIn(b"Refresh Dashboard", response.data)
        self.assertIn(b"Submissions by Project / Site", response.data)
        self.assertIn(b"Coder Daily Statistics", response.data)
        self.assertIn(b"Age Groups", response.data)
        self.assertIn(b"Sex Distribution", response.data)
        self.assertIn(b"dm-project-site-submissions-chart", response.data)

    @patch(
        "app.routes.data_management.get_dm_kpi_from_mv",
        return_value={
            "total_submissions": 1,
            "flagged_submissions": 1,
            "odk_has_issues_submissions": 1,
            "smartva_missing_submissions": 1,
        },
    )
    @patch(
        "app.routes.data_management.va_render_serialisedates",
        side_effect=AssertionError(
            "dashboard should not serialise preloaded submission rows"
        ),
        create=True,
    )
    @patch(
        "app.routes.data_management.dm_scoped_forms",
        side_effect=AssertionError(
            "dashboard should not preload scoped forms for the infinite grid"
        ),
        create=True,
    )
    def test_dashboard_does_not_preload_submission_table_data(
        self,
        _mocked_scoped_forms,
        _mocked_render_rows,
        _mocked_kpi,
    ):
        self._login(self.dm_user_id)

        response = self.client.get("/data-management/")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"id=\"dm-table\"", response.data)

    @patch("app.utils.va_odk_delta_count")
    @patch("app.utils.va_odk_fetch_instance_ids")
    @patch("app.utils.va_odk.va_odk_01_clientsetup.va_odk_clientsetup")
    def test_data_manager_can_load_sync_preview(
        self,
        mocked_clientsetup,
        mocked_fetch_instance_ids,
        mocked_delta_count,
    ):
        self._login(self.dm_user_id)
        headers = self._csrf_headers()
        mocked_clientsetup.return_value = object()
        mocked_fetch_instance_ids.return_value = ["uuid:data-manager-dashboard", "uuid:new-remote"]
        mocked_delta_count.return_value = 3

        response = self.client.post(
            "/api/v1/data-management/sync/preview",
            headers=headers,
            json={"project_ids": [self.BASE_PROJECT_ID], "site_ids": [self.BASE_SITE_ID]},
        )

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["totals"]["forms"], 1)
        self.assertEqual(payload["totals"]["new_fetch_candidates"], 2)
        # Earlier tests in this class commit extra submissions on FORM_ID and
        # those commits are not rolled back (docs/policy/test-harness.md,
        # "Caveat"), so compare against the live local count: the route builds
        # expected SIDs as "<instance-id>-<form_id>", so no local row matches
        # and every one must be flagged missing-in-ODK.
        local_submissions = db.session.scalar(
            sa.select(sa.func.count())
            .select_from(VaSubmissions)
            .where(VaSubmissions.va_form_id == self.FORM_ID)
        )
        self.assertGreaterEqual(local_submissions, 1)
        self.assertEqual(payload["totals"]["missing_in_odk_flags"], local_submissions)
        self.assertEqual(payload["totals"]["updated_candidates"], 3)
        self.assertEqual(payload["forms"][0]["preview_status"], "ok")

    def test_data_manager_can_load_recent_sync_runs(self):
        self._login(self.dm_user_id)
        run = VaSyncRun(
            triggered_by="data-manager",
            triggered_user_id=uuid.UUID(self.dm_user_id),
            started_at=datetime.now(timezone.utc),
            finished_at=datetime.now(timezone.utc),
            status="success",
            records_added=2,
            records_updated=1,
            progress_log='[{"ts":"2026-03-18T00:00:00+00:00","msg":"[BASE01BS0101] force-resync started"}]',
        )
        db.session.add(run)
        db.session.commit()

        response = self.client.get("/api/v1/data-management/sync/runs")

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(len(payload["runs"]), 1)
        self.assertEqual(payload["runs"][0]["target"], self.FORM_ID)
        self.assertEqual(payload["runs"][0]["records_added"], 2)

    def test_data_manager_recent_sync_runs_resolve_submission_sid_to_form_target(self):
        self._login(self.dm_user_id)
        run = VaSyncRun(
            triggered_by="data-manager",
            triggered_user_id=uuid.UUID(self.dm_user_id),
            started_at=datetime.now(timezone.utc),
            finished_at=datetime.now(timezone.utc),
            status="error",
            records_added=0,
            records_updated=0,
            # The original literal doubled the closing brace outside the
            # f-string half, so progress_log was invalid JSON and
            # sync_run_target_label() bailed out before resolving the SID.
            progress_log=json.dumps(
                [
                    {
                        "ts": "2026-03-18T00:00:00+00:00",
                        "msg": (
                            f"[{self.SID}] refreshed from ODK: "
                            "+0 added, 0 updated"
                        ),
                    }
                ]
            ),
        )
        db.session.add(run)
        db.session.commit()

        response = self.client.get("/api/v1/data-management/sync/runs")

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        # Sync runs committed by earlier tests in this class survive
        # (docs/policy/test-harness.md, "Caveat"), so pick out this run by id.
        run_payload = next(
            row for row in payload["runs"]
            if row["sync_run_id"] == str(run.sync_run_id)
        )
        self.assertEqual(run_payload["target"], self.FORM_ID)

    def _create_analytics_mvs(self, index_prefix):
        """(Re)create the analytics MVs this test needs.

        Per-test isolation rolls DDL back with everything else, so a test that
        queries the MVs must build them itself instead of relying on another
        test having left them behind (docs/policy/test-harness.md).
        """
        for mv in (COD_MV_NAME, DEMOGRAPHICS_MV_NAME, CORE_MV_NAME):
            db.session.execute(sa.text(f"DROP MATERIALIZED VIEW IF EXISTS {mv} CASCADE"))
        db.session.execute(sa.text(build_submission_analytics_core_mv_sql(include_org_unit=True, project_clock=True)))
        db.session.execute(
            sa.text(f"CREATE UNIQUE INDEX {index_prefix}_core_va_sid ON {CORE_MV_NAME} (va_sid)")
        )
        db.session.execute(sa.text(build_submission_analytics_demographics_mv_sql()))
        db.session.execute(
            sa.text(f"CREATE UNIQUE INDEX {index_prefix}_demo_va_sid ON {DEMOGRAPHICS_MV_NAME} (va_sid)")
        )
        db.session.execute(sa.text(build_submission_cod_detail_mv_sql(include_icd11=True)))
        db.session.execute(
            sa.text(f"CREATE UNIQUE INDEX {index_prefix}_detail_va_sid ON {COD_MV_NAME} (va_sid)")
        )
        db.session.commit()

    def test_data_manager_can_load_project_site_submission_stats(self):
        self._login(self.dm_user_id)
        self._create_analytics_mvs("ix_test_dm_project_site_stats")

        response = self.client.get("/api/v1/data-management/project-site-submissions")

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertTrue(payload["stats"])
        self.assertEqual(payload["stats"][0]["project_id"], self.BASE_PROJECT_ID)
        self.assertEqual(payload["stats"][0]["site_id"], self.BASE_SITE_ID)
        self.assertIn("total_submissions", payload["stats"][0])
        self.assertIn("this_week_submissions", payload["stats"][0])
        self.assertIn("today_submissions", payload["stats"][0])

    def test_project_site_submissions_groups_by_org_unit_when_tree_exists(self):
        """group_by=org_unit switches the response for a project with a
        tree; a project without one keeps the site-grouped response
        (covered by test_data_manager_can_load_project_site_submission_stats).
        """
        district_level = MasOrgLevel(
            project_id=self.BASE_PROJECT_ID,
            level_code="dmdashdistrict",
            level_name="District",
            depth=1,
        )
        db.session.add(district_level)
        db.session.flush()
        district = MasOrgUnit(
            project_id=self.BASE_PROJECT_ID,
            org_level_id=district_level.org_level_id,
            unit_code="DMDASHD01",
            unit_name="Dashboard District",
            path="DMDASHD01",
        )
        db.session.add(district)
        db.session.flush()
        submission = db.session.get(VaSubmissions, self.SID)
        submission.org_unit_id = district.org_unit_id
        submission.org_unit_resolution = "manual"
        db.session.commit()

        self._login(self.dm_user_id)
        self._create_analytics_mvs("ix_test_dm_org_unit_stats")

        response = self.client.get(
            "/api/v1/data-management/project-site-submissions",
            query_string={"group_by": "org_unit", "project": self.BASE_PROJECT_ID},
        )

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["group_by"], "org_unit")
        by_code = {row["org_unit_code"]: row for row in payload["stats"]}
        self.assertIn("DMDASHD01", by_code)
        self.assertEqual(by_code["DMDASHD01"]["total_submissions"], 1)

    def test_project_site_submissions_ignores_group_by_org_unit_without_a_tree(self):
        """A project with no organization tree keeps the site-grouped shape
        even if a caller asks for group_by=org_unit."""
        self._login(self.dm_user_id)
        self._create_analytics_mvs("ix_test_dm_no_tree_group_by")

        response = self.client.get(
            "/api/v1/data-management/project-site-submissions",
            query_string={"group_by": "org_unit", "project": self.BASE_PROJECT_ID},
        )

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["group_by"], "site")
        self.assertEqual(payload["stats"][0]["project_id"], self.BASE_PROJECT_ID)

    def test_data_manager_coder_daily_stats_excludes_recodes_and_out_of_scope(self):
        self._login(self.dm_user_id)

        coder = VaUsers(
            user_id=uuid.uuid4(),
            name="Coder Daily",
            email=f"coder.daily.{uuid.uuid4().hex[:6]}@example.com",
            vacode_language=["English"],
            permission={},
            landing_page="coder",
            pw_reset_t_and_c=True,
            email_verified=True,
            user_status=VaStatuses.active,
        )
        coder.set_password("Coder123")
        db.session.add(coder)
        db.session.flush()

        now = datetime.now(timezone.utc)
        db.session.add_all(
            [
                VaSubmissionWorkflowEvent(
                    va_sid=self.SID,
                    transition_id="coder_finalized",
                    previous_state="coding_in_progress",
                    current_state=WORKFLOW_CODER_FINALIZED,
                    actor_kind="user",
                    actor_role="vacoder",
                    actor_user_id=coder.user_id,
                    transition_reason="test_first_pass_today",
                    event_created_at=now,
                ),
                VaSubmissionWorkflowEvent(
                    va_sid=self.SID,
                    transition_id="coder_finalized",
                    previous_state="coding_in_progress",
                    current_state=WORKFLOW_CODER_FINALIZED,
                    actor_kind="user",
                    actor_role="vacoder",
                    actor_user_id=coder.user_id,
                    transition_reason="test_first_pass_yesterday",
                    event_created_at=now - timedelta(days=1),
                ),
                VaSubmissionWorkflowEvent(
                    va_sid=self.SID,
                    transition_id="recode_finalized",
                    previous_state="coding_in_progress",
                    current_state=WORKFLOW_CODER_FINALIZED,
                    actor_kind="user",
                    actor_role="vacoder",
                    actor_user_id=coder.user_id,
                    transition_reason="test_recode_excluded",
                    event_created_at=now,
                ),
                VaSubmissionWorkflowEvent(
                    va_sid=self.OUT_SID,
                    transition_id="coder_finalized",
                    previous_state="coding_in_progress",
                    current_state=WORKFLOW_CODER_FINALIZED,
                    actor_kind="user",
                    actor_role="vacoder",
                    actor_user_id=coder.user_id,
                    transition_reason="test_out_of_scope_excluded",
                    event_created_at=now,
                ),
            ]
        )
        db.session.commit()

        response = self.client.get(
            f"/api/v1/data-management/coder-daily-stats?project={self.BASE_PROJECT_ID}"
        )

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["window_days"], 7)
        self.assertEqual(len(payload["rows"]), 1)
        row = payload["rows"][0]
        self.assertEqual(row["coder_name"], "Coder Daily")
        self.assertEqual(row["window_total"], 2)
        self.assertEqual(row["cumulative_total"], 2)
        today_key = payload["dates"][-1]["iso"]
        yesterday_key = payload["dates"][-2]["iso"]
        self.assertEqual(row["daily"][today_key], 1)
        self.assertEqual(row["daily"][yesterday_key], 1)

    def test_coded_submissions_api_includes_coded_on_and_coded_by(self):
        self._login(self.dm_user_id)
        now = datetime.now(timezone.utc)
        coded_sid = f"uuid:coded-{uuid.uuid4().hex[:8]}"
        db.session.add(
            VaSubmissions(
                va_sid=coded_sid,
                va_form_id=self.FORM_ID,
                va_submission_date=now,
                va_odk_updatedat=now,
                va_odk_reviewstate="approved",
                va_data_collector="Collector",
                va_instance_name=coded_sid,
                va_uniqueid_real=coded_sid,
                va_uniqueid_masked="coded-masked-id",
                va_consent="yes",
                va_narration_language="English",
                va_deceased_age=50,
                va_deceased_gender="male",
                va_summary=[],
                va_catcount={},
                va_category_list=[],
            )
        )
        db.session.flush()
        db.session.add(
            VaSubmissionWorkflow(
                va_sid=coded_sid,
                workflow_state=WORKFLOW_CODER_FINALIZED,
                workflow_reason="test_seed",
                workflow_updated_by_role="vasystem",
            )
        )
        db.session.add(
            VaFinalAssessments(
                va_sid=coded_sid,
                va_finassess_by=uuid.UUID(self.dm_user_id),
                va_conclusive_cod="A41",
                va_finassess_status=VaStatuses.active,
                va_finassess_createdat=now,
                va_finassess_updatedat=now,
            )
        )
        db.session.commit()

        response = self.client.get("/api/v1/data-management/submissions?workflow=coded")

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        coded_row = next(row for row in payload["data"] if row["va_sid"] == coded_sid)
        self.assertEqual(coded_row["coded_by"], self.dm_user.name)
        self.assertRegex(coded_row["coded_on"], r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}$")

    def test_coded_submissions_api_sorts_by_coded_on(self):
        self._login(self.dm_user_id)
        now = datetime.now(timezone.utc)
        later_submission_earlier_code_sid = f"uuid:coded-sort-{uuid.uuid4().hex[:8]}"
        earlier_submission_later_code_sid = f"uuid:coded-sort-{uuid.uuid4().hex[:8]}"

        rows = [
            (
                later_submission_earlier_code_sid,
                now,
                now - timedelta(days=2),
                "coded-sort-early",
            ),
            (
                earlier_submission_later_code_sid,
                now - timedelta(days=10),
                now - timedelta(days=1),
                "coded-sort-late",
            ),
        ]

        for sid, submitted_at, coded_at, masked_id in rows:
            db.session.add(
                VaSubmissions(
                    va_sid=sid,
                    va_form_id=self.FORM_ID,
                    va_submission_date=submitted_at,
                    va_odk_updatedat=submitted_at,
                    va_odk_reviewstate="approved",
                    va_data_collector="Collector",
                    va_instance_name=sid,
                    va_uniqueid_real=sid,
                    va_uniqueid_masked=masked_id,
                    va_consent="yes",
                    va_narration_language="English",
                    va_deceased_age=50,
                    va_deceased_gender="male",
                    va_summary=[],
                    va_catcount={},
                    va_category_list=[],
                )
            )
            db.session.flush()
            db.session.add(
                VaSubmissionWorkflow(
                    va_sid=sid,
                    workflow_state=WORKFLOW_CODER_FINALIZED,
                    workflow_reason="test_seed",
                    workflow_updated_by_role="vasystem",
                )
            )
            db.session.add(
                VaFinalAssessments(
                    va_sid=sid,
                    va_finassess_by=uuid.UUID(self.dm_user_id),
                    va_conclusive_cod="A41",
                    va_finassess_status=VaStatuses.active,
                    va_finassess_createdat=coded_at,
                    va_finassess_updatedat=coded_at,
                )
            )
        db.session.commit()

        response = self.client.get(
            "/api/v1/data-management/submissions?workflow=coded&sort[0][field]=coded_on&sort[0][dir]=asc"
        )

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        coded_rows = [
            row for row in payload["data"]
            if row["va_sid"] in {later_submission_earlier_code_sid, earlier_submission_later_code_sid}
        ]
        self.assertEqual(
            [row["va_sid"] for row in coded_rows],
            [later_submission_earlier_code_sid, earlier_submission_later_code_sid],
        )

    def test_cod_bucket_reporting_page_renders(self):
        self._login(self.dm_user_id)

        response = self.client.get("/data-management/cod-buckets")

        self.assertEqual(response.status_code, 200)
        # Heading renamed to "Cause of Death Report" in commit 5a94ab1.
        self.assertIn(b"Cause of Death Report", response.data)

    def test_cod_bucket_aggregates_api_respects_dm_scope(self):
        self._login(self.dm_user_id)
        now = datetime.now(timezone.utc)

        self._create_analytics_mvs("ix_test_dm_cod_bucket")

        scheme = MasCodBucketScheme(
            scheme_code=f"TEST_SCOPE_{uuid.uuid4().hex[:8].upper()}",
            scheme_name="Scope Test Scheme",
            mapping_version=1,
            is_active=True,
        )
        db.session.add(scheme)
        db.session.flush()
        db.session.add(
            MasCodBucketSchemeAgeBand(
                scheme_id=scheme.scheme_id,
                age_scope="adult_over5y",
                age_label="Adult / Over 5 Years",
                min_age_value=5,
                min_age_unit="years",
                max_age_value=120,
                max_age_unit="years",
                level_count=1,
                sort_order=1,
                is_active=True,
            )
        )

        in_scope_field = MasCodBucketNode(
            scheme_id=scheme.scheme_id,
            age_scope="adult_over5y",
            node_type="field",
            node_code="scope_field",
            node_label="Scope Field",
            sort_order=1,
        )
        db.session.add(in_scope_field)
        db.session.flush()
        db.session.add(
            MapIcdCodBucket(
                scheme_id=scheme.scheme_id,
                age_scope="adult_over5y",
                icd_code="I21",
                node_id=in_scope_field.node_id,
                is_active=True,
            )
        )
        db.session.merge(
            MasIcd1020192(
                code="I22",
                title="Subsequent myocardial infarction",
                node_type="category",
                semantic_level="three_character",
                sort_order=1,
                parent_code=None,
                chapter_code="IX",
                chapter_title="Diseases of the circulatory system",
                block_code="I20-I25",
                block_title="Ischaemic heart diseases",
                three_character_code="I22",
                three_character_title="Subsequent myocardial infarction",
                has_children=False,
                is_leaf=True,
                is_three_character_code=True,
                is_detailed_code=False,
                is_coding_selectable=True,
                sex_selectable="both",
                age_group_selectable="all",
                policy_status="allowed",
                source_version="2019-test",
                source_path="tests",
                is_active=True,
            )
        )

        in_scope_sid = f"uuid:bucket-scope-{uuid.uuid4().hex[:8]}"
        unmatched_in_scope_sid = f"uuid:bucket-scope-{uuid.uuid4().hex[:8]}"
        out_scope_sid = f"uuid:bucket-scope-{uuid.uuid4().hex[:8]}"
        for sid, form_id in (
            (in_scope_sid, self.FORM_ID),
            (unmatched_in_scope_sid, self.FORM_ID),
            (out_scope_sid, self.OUT_FORM_ID),
        ):
            db.session.add(
                VaSubmissions(
                    va_sid=sid,
                    va_form_id=form_id,
                    va_submission_date=now,
                    va_odk_updatedat=now,
                    va_odk_reviewstate="approved",
                    va_data_collector="Collector",
                    va_instance_name=sid,
                    va_uniqueid_real=sid,
                    va_uniqueid_masked=sid,
                    va_consent="yes",
                    va_narration_language="English",
                    va_deceased_age=50,
                    va_deceased_age_normalized_days=Decimal("18262.5"),
                    va_deceased_age_normalized_years=Decimal("50"),
                    va_deceased_age_source="test",
                    va_deceased_gender="male",
                    va_summary=[],
                    va_catcount={},
                    va_category_list=[],
                )
            )
            db.session.flush()
            db.session.add(
                VaSubmissionWorkflow(
                    va_sid=sid,
                    workflow_state=WORKFLOW_CODER_FINALIZED,
                    workflow_reason="test_seed",
                    workflow_updated_by_role="vasystem",
                )
            )
            db.session.add(
                VaFinalAssessments(
                    va_sid=sid,
                    va_finassess_by=uuid.UUID(self.dm_user_id),
                    va_conclusive_cod="I22" if sid == unmatched_in_scope_sid else "I21",
                    va_finassess_status=VaStatuses.active,
                    va_finassess_createdat=now,
                    va_finassess_updatedat=now,
                )
            )
        db.session.commit()
        refresh_submission_analytics_mv(concurrently=False)

        response = self.client.get(
            f"/api/v1/cod-buckets/aggregates?scheme_code={scheme.scheme_code}"
        )

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(len(payload["data"]), 1)
        self.assertEqual(payload["data"][0]["age_scope"], "adult_over5y")
        self.assertEqual(payload["data"][0]["bucket_field"], "Scope Field")
        self.assertEqual(payload["data"][0]["coded_count"], 1)
        self.assertEqual(payload["data"][0]["male_count"], 1)
        self.assertEqual(payload["data"][0]["female_count"], 0)
        self.assertEqual(payload["data"][0]["unknown_count"], 0)
        self.assertEqual(
            payload["summary"]["unmatched_by_age_scope"],
            [
                {
                    "age_scope": "adult_over5y",
                    "age_scope_label": "Adult / Over 5 Years",
                    "age_scope_sort_order": 1,
                    "unmatched_count": 1,
                }
            ],
        )
        self.assertEqual(
            payload["summary"]["unmatched_icd_breakdown"],
            [
                {
                    "age_scope": "adult_over5y",
                    "age_scope_label": "Adult / Over 5 Years",
                    "age_scope_sort_order": 1,
                    "icd_code": "I22",
                    "icd_classification": "icd10",
                    "unmatched_count": 1,
                    "category": "not_included_in_scheme",
                    "category_label": "ICD codes not included in CoD Categories",
                    "is_master_coding_eligible": True,
                }
            ],
        )
        self.assertEqual(payload["summary"]["scheme_used"], "Scope Test Scheme")
        self.assertEqual(payload["summary"]["matched_total"], 1)
        self.assertEqual(
            payload["summary"]["top_causes"],
            [
                {
                    "rank": 1,
                    "bucket_category": None,
                    "bucket_subcategory": None,
                    "bucket_field": "Scope Field",
                    "display_label": "Scope Field",
                    "coded_count": 1,
                    "percent": 100.0,
                }
            ],
        )
        self.assertEqual(
            payload["summary"]["first_level_counts"],
            [
                {
                    "label": "Scope Field",
                    "coded_count": 1,
                    "percent": 100.0,
                }
            ],
        )

    def test_cod_bucket_api_defaults_to_who_2022_va_2026_when_scheme_omitted(self):
        self._login(self.dm_user_id)
        self._create_analytics_mvs("ix_test_dm_cod_bucket_default")

        scheme = db.session.scalar(
            sa.select(MasCodBucketScheme).where(
                MasCodBucketScheme.scheme_code == "WHO_2022_VA_2026"
            )
        )
        if scheme is None:
            scheme = MasCodBucketScheme(
                scheme_code="WHO_2022_VA_2026",
                scheme_name="WHO 2022 VA (2026 revision)",
                mapping_version=1,
                is_active=True,
            )
            db.session.add(scheme)
        else:
            scheme.is_active = True
        db.session.commit()

        response = self.client.get("/api/v1/cod-buckets/aggregates")

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["filters"]["scheme_code"], "WHO_2022_VA_2026")
        self.assertEqual(payload["summary"]["scheme_used"], scheme.scheme_name)

        export = self.client.get("/api/v1/cod-buckets/export.csv")
        self.assertEqual(export.status_code, 200)
        self.assertEqual(export.mimetype, "text/csv")

    def test_cod_bucket_aggregates_run_with_jit_off_and_put_it_back(self):
        self._login(self.dm_user_id)
        self._create_analytics_mvs("ix_test_dm_cod_bucket_jit")
        scheme = MasCodBucketScheme(
            scheme_code="JIT_TEST", scheme_name="JIT test", mapping_version=1, is_active=True
        )
        db.session.add(scheme)
        db.session.commit()
        scheme_code = scheme.scheme_code
        before = db.session.scalar(sa.text("SELECT current_setting('jit')"))
        found = []

        def record(conn, cursor, statement, *args):
            found.append(statement)

        event.listen(db.engine, "before_cursor_execute", record)
        try:
            response = self.client.get(f"/api/v1/cod-buckets/aggregates?scheme_code={scheme_code}")
        finally:
            event.remove(db.engine, "before_cursor_execute", record)

        self.assertEqual(response.status_code, 200)
        off = next(i for i, s in enumerate(found) if "SET LOCAL jit = off" in s)
        restore = next(i for i, s in enumerate(found) if "set_config('jit'" in s)
        mapping_reads = [i for i, s in enumerate(found) if "map_icd_cod_buckets" in s]
        self.assertTrue(mapping_reads)  # present
        self.assertTrue(all(off < i < restore for i in mapping_reads))
        self.assertEqual(db.session.scalar(sa.text("SELECT current_setting('jit')")), before)

    def test_cod_bucket_export_csv_respects_dm_scope_and_includes_scheme_levels(self):
        self._login(self.dm_user_id)
        now = datetime.now(timezone.utc)

        self._create_analytics_mvs("ix_test_dm_cod_bucket_export")

        scheme = MasCodBucketScheme(
            scheme_code=f"TEST_EXPORT_{uuid.uuid4().hex[:8].upper()}",
            scheme_name="Export Test Scheme",
            mapping_version=1,
            is_active=True,
        )
        db.session.add(scheme)
        db.session.flush()
        db.session.add(
            MasCodBucketSchemeAgeBand(
                scheme_id=scheme.scheme_id,
                age_scope=None,
                age_label="All Ages",
                min_age_value=0,
                min_age_unit="days",
                max_age_value=120,
                max_age_unit="years",
                level_count=2,
                sort_order=1,
                is_active=True,
            )
        )
        category = MasCodBucketNode(
            scheme_id=scheme.scheme_id,
            age_scope=None,
            node_type="category",
            node_code="export_category",
            node_label="Export Category",
            sort_order=1,
        )
        field = MasCodBucketNode(
            scheme_id=scheme.scheme_id,
            age_scope=None,
            node_type="field",
            parent=category,
            node_code="export_field",
            node_label="Export Cause",
            sort_order=1,
        )
        db.session.add_all([category, field])
        db.session.flush()
        db.session.add(
            MapIcdCodBucket(
                scheme_id=scheme.scheme_id,
                age_scope=None,
                icd_code="I21",
                node_id=field.node_id,
                is_active=True,
            )
        )

        in_scope_sid = f"uuid:bucket-export-{uuid.uuid4().hex[:8]}"
        out_scope_sid = f"uuid:bucket-export-{uuid.uuid4().hex[:8]}"
        for sid, form_id in (
            (in_scope_sid, self.FORM_ID),
            (out_scope_sid, self.OUT_FORM_ID),
        ):
            db.session.add(
                VaSubmissions(
                    va_sid=sid,
                    va_form_id=form_id,
                    va_submission_date=now,
                    va_odk_updatedat=now,
                    va_odk_reviewstate="approved",
                    va_data_collector="Collector",
                    va_instance_name=sid,
                    va_uniqueid_real=sid,
                    va_uniqueid_masked=sid,
                    va_consent="yes",
                    va_narration_language="English",
                    va_deceased_age=50,
                    va_deceased_age_normalized_days=Decimal("18262.5"),
                    va_deceased_age_normalized_years=Decimal("50"),
                    va_deceased_age_source="test",
                    va_deceased_gender="male",
                    va_summary=[],
                    va_catcount={},
                    va_category_list=[],
                )
            )
            db.session.flush()
            db.session.add(
                VaSubmissionWorkflow(
                    va_sid=sid,
                    workflow_state=WORKFLOW_CODER_FINALIZED,
                    workflow_reason="test_seed",
                    workflow_updated_by_role="vasystem",
                )
            )
            db.session.add(
                VaFinalAssessments(
                    va_sid=sid,
                    va_finassess_by=uuid.UUID(self.dm_user_id),
                    va_conclusive_cod="I21",
                    va_finassess_status=VaStatuses.active,
                    va_finassess_createdat=now,
                    va_finassess_updatedat=now,
                )
            )
        db.session.commit()
        refresh_submission_analytics_mv(concurrently=False)

        response = self.client.get(
            f"/api/v1/cod-buckets/export.csv?scheme_code={scheme.scheme_code}"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, "text/csv")
        decoded = response.data.decode("utf-8-sig")
        rows = list(csv.DictReader(io.StringIO(decoded)))
        # An MV refresh commits (docs/policy/test-harness.md, "Caveat"), so
        # rows committed by earlier tests in this class survive into this one.
        # Assert on scope membership instead of a global row count.
        sids = [row["SID"] for row in rows]
        self.assertEqual(sids.count(in_scope_sid), 1)
        self.assertNotIn(out_scope_sid, sids)
        row = next(row for row in rows if row["SID"] == in_scope_sid)
        self.assertEqual(row["Final authoritative COD"], "I21")
        self.assertEqual(row["Scheme level 1"], "Export Category")
        self.assertEqual(row["Scheme level 2"], "Export Cause")
        self.assertEqual(row["Project"], self.BASE_PROJECT_ID)
        self.assertEqual(row["Site"], self.BASE_SITE_ID)
        self.assertEqual(row["Form code"], self.FORM_ID)

    @patch(
        "app.routes.api.data_management.get_dm_kpi_from_mv",
        return_value={
            "total_submissions": 1,
            "coded_submissions": 0,
            "pending_submissions": 1,
            "flagged_submissions": 0,
            "odk_has_issues_submissions": 0,
            "smartva_missing_submissions": 0,
            "revoked_submissions": 0,
            "consent_refused_submissions": 0,
            "smartva_pending_submissions": 0,
            "workflow_counts": {},
        },
    )
    @patch("app.services.authz.grant_cache.global_version", return_value="test-version")
    def test_data_manager_kpi_endpoint_uses_cache(self, _version, mocked_get_kpi):
        self._login(self.dm_user_id)
        cache.clear()

        first = self.client.get("/api/v1/data-management/kpi")
        second = self.client.get("/api/v1/data-management/kpi")

        self.assertEqual(first.status_code, 200)
        self.assertEqual(second.status_code, 200)
        self.assertEqual(mocked_get_kpi.call_count, 1)

    def test_upstream_change_details_endpoint_returns_changed_fields(self):
        self._login(self.dm_user_id)
        now = datetime.now(timezone.utc)
        db.session.add(
            VaSubmissionUpstreamChange(
                va_sid=self.SID,
                workflow_state_before="coder_finalized",
                previous_va_data={
                    "Id10120": 10.0,
                    "updatedAt": "2026-03-01T00:00:00Z",
                    "OdkReviewComments": None,
                },
                incoming_va_data={
                    "Id10120": "12",
                    "updatedAt": "2026-03-02T00:00:00Z",
                    "OdkReviewComments": [],
                },
                detected_odk_updatedat=now,
                resolution_status="pending",
            )
        )
        db.session.commit()

        response = self.client.get(
            f"/api/v1/data-management/submissions/{self.SID}/upstream-change-details"
        )

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["changed_field_count"], 1)
        self.assertTrue(payload["has_substantive_changes"])
        self.assertEqual(payload["changed_fields"][0]["field_id"], "Id10120")
        self.assertEqual(payload["changed_fields"][0]["previous_value_display"], "10")
        self.assertEqual(payload["changed_fields"][0]["current_value_display"], "12")
        self.assertEqual(payload["non_substantive_change_count"], 1)
        self.assertEqual(
            [row["field_id"] for row in payload["non_substantive_changed_fields"]],
            ["updatedAt"],
        )

    def test_upstream_change_details_endpoint_ignores_metadata_only_churn(self):
        self._login(self.dm_user_id)
        now = datetime.now(timezone.utc)
        db.session.add(
            VaSubmissionUpstreamChange(
                va_sid=self.SID,
                workflow_state_before="coder_finalized",
                previous_va_data={
                    "Id10120": 10.0,
                    "updatedAt": "2026-03-01T00:00:00Z",
                    "OdkReviewComments": None,
                },
                incoming_va_data={
                    "Id10120": "10",
                    "updatedAt": "2026-03-02T00:00:00Z",
                    "OdkReviewComments": [],
                },
                detected_odk_updatedat=now,
                resolution_status="pending",
            )
        )
        db.session.commit()

        response = self.client.get(
            f"/api/v1/data-management/submissions/{self.SID}/upstream-change-details"
        )

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["changed_field_count"], 0)
        self.assertFalse(payload["has_substantive_changes"])
        self.assertEqual(payload["changed_fields"], [])
        self.assertEqual(payload["formatting_only_change_count"], 1)
        self.assertEqual(
            [row["field_id"] for row in payload["formatting_only_changed_fields"]],
            ["Id10120"],
        )
        self.assertEqual(payload["non_substantive_change_count"], 1)
        self.assertEqual(
            [row["field_id"] for row in payload["non_substantive_changed_fields"]],
            ["updatedAt"],
        )

    def test_data_manager_view_includes_inline_upstream_change_panel(self):
        """The inline View Changes panel is shown for *pending* upstream
        changes only (docs/policy/data-manager-workflow.md, "For pending
        `finalized_upstream_changed` submissions"). The previous version of
        this test mocked ``is_upstream_recode`` and looked for a
        ``dm-upstream-change-panel`` id that only ever existed on the
        unmerged fd81caf branch.
        """
        self._login(self.dm_user_id)
        db.session.add(
            VaSubmissionUpstreamChange(
                va_sid=self.SID,
                workflow_state_before="coder_finalized",
                previous_va_data={"Id10120": 10.0},
                incoming_va_data={"Id10120": 12.0},
                detected_odk_updatedat=datetime.now(timezone.utc),
                resolution_status="pending",
            )
        )
        db.session.commit()

        response = self.client.get(f"/data-management/view/{self.SID}")

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Upstream Changed Fields", response.data)
        self.assertIn(b"dm-open-upstream-changes-modal-btn", response.data)
        self.assertIn(
            f"/api/v1/data-management/submissions/{self.SID}/upstream-change-details".encode(),
            response.data,
        )

    def test_data_manager_can_trigger_scoped_form_sync(self):
        self._login(self.dm_user_id)
        headers = self._csrf_headers()

        with patch(
            "app.tasks.sync_tasks.run_single_form_sync.delay"
        ) as mocked_delay:
            mocked_delay.return_value.id = "task-form-sync"

            response = self.client.post(
                f"/api/v1/data-management/forms/{self.FORM_ID}/sync",
                headers=headers,
            )

        self.assertEqual(response.status_code, 202)
        mocked_delay.assert_called_once()

    def test_data_manager_can_trigger_scoped_submission_sync(self):
        self._login(self.dm_user_id)
        headers = self._csrf_headers()

        with patch(
            "app.tasks.sync_tasks.run_single_submission_sync.delay"
        ) as mocked_delay:
            mocked_delay.return_value.id = "task-submission-sync"

            response = self.client.post(
                f"/api/v1/data-management/submissions/{self.SID}/sync",
                headers=headers,
            )

        self.assertEqual(response.status_code, 202)
        mocked_delay.assert_called_once()
        audit_row = db.session.scalar(
            sa.select(VaSubmissionsAuditlog)
            .where(VaSubmissionsAuditlog.va_sid == self.SID)
            .order_by(VaSubmissionsAuditlog.va_audit_createdat.desc())
        )
        self.assertIsNotNone(audit_row)
        self.assertEqual(
            audit_row.va_audit_action,
            "data_manager_requested_submission_refresh",
        )
        self.assertEqual(audit_row.va_audit_byrole, "data_manager")

    @patch("app.routes.va_form.sync_not_codeable_review_state")
    @patch("app.routes.va_form.get_category_rendering_service")
    def test_dm_not_codeable_posts_odk_review_state_update(
        self,
        mocked_category_service,
        mocked_sync_not_codeable,
    ):
        self._login(self.dm_user_id)
        headers = self._csrf_headers()
        workflow = db.session.scalar(
            sa.select(VaSubmissionWorkflow).where(
                VaSubmissionWorkflow.va_sid == self.SID
            )
        )
        workflow.workflow_state = WORKFLOW_READY_FOR_CODING
        db.session.commit()

        mocked_sync_not_codeable.return_value = SimpleNamespace(
            success=True,
            review_state="hasIssues",
            comment="DigitVA data manager marked this submission as not codeable.",
            error_message=None,
        )
        mocked_category_service.return_value = SimpleNamespace(
            is_category_enabled=lambda *args, **kwargs: True,
            get_category_neighbours=lambda *args, **kwargs: (None, None),
            get_category_config=lambda *args, **kwargs: {},
        )

        response = self.client.post(
            f"/vaform/{self.SID}/vadmtriage?action=vadata&actiontype=vaview",
            data={
                "va_dmreview_reason": "duplicate_submission",
                "va_dmreview_other": "Duplicate in site register.",
                "va_mark_not_codeable": "1",
            },
            headers={**headers, "HX-Request": "true"},
        )

        self.assertEqual(response.status_code, 200)
        mocked_sync_not_codeable.assert_called_once_with(
            self.SID,
            "duplicate_submission",
            "Duplicate in site register.",
            actor_role="data_manager",
        )
        audit_row = db.session.scalar(
            sa.select(VaSubmissionsAuditlog)
            .where(VaSubmissionsAuditlog.va_sid == self.SID)
            .where(
                VaSubmissionsAuditlog.va_audit_action
                == "odk review state set to hasIssues"
            )
            .order_by(VaSubmissionsAuditlog.va_audit_createdat.desc())
        )
        self.assertIsNotNone(audit_row)
        self.assertEqual(audit_row.va_audit_byrole, "data_manager")

    @patch("app.routes.va_form.get_category_rendering_service")
    def test_data_manager_triage_partial_shows_smartva_results_card(
        self,
        mocked_category_service,
    ):
        self._login(self.dm_user_id)
        mocked_category_service.return_value = SimpleNamespace(
            is_category_enabled=lambda *args, **kwargs: True,
            get_category_neighbours=lambda *args, **kwargs: (None, None),
            get_category_config=lambda *args, **kwargs: {},
        )
        now = datetime.now(timezone.utc)
        db.session.add(
            VaSmartvaResults(
                va_sid=self.SID,
                va_smartva_status=VaStatuses.active,
                va_smartva_outcome=VaSmartvaResults.OUTCOME_SUCCESS,
                va_smartva_cause1="Acute myocardial infarction",
                va_smartva_likelihood1="0.78",
                va_smartva_updatedat=now,
            )
        )
        db.session.commit()

        response = self.client.get(
            f"/vaform/{self.SID}/vadmtriage?action=vadata&actiontype=vaview",
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"SmartVA Results", response.data)
        self.assertIn(b"Acute myocardial infarction", response.data)
        self.assertIn(b"Secondary Cause", response.data)

    @patch("app.routes.va_form.get_category_rendering_service")
    def test_data_manager_triage_reconciles_stale_smartva_pending_to_ready_for_coding(
        self,
        mocked_category_service,
    ):
        self._login(self.dm_user_id)
        mocked_category_service.return_value = SimpleNamespace(
            is_category_enabled=lambda *args, **kwargs: True,
            get_category_neighbours=lambda *args, **kwargs: (None, None),
            get_category_config=lambda *args, **kwargs: {},
        )
        now = datetime.now(timezone.utc)
        workflow = db.session.scalar(
            sa.select(VaSubmissionWorkflow).where(VaSubmissionWorkflow.va_sid == self.SID)
        )
        self.assertIsNotNone(workflow)
        workflow.workflow_state = "smartva_pending"
        db.session.add(
            VaSmartvaResults(
                va_sid=self.SID,
                va_smartva_status=VaStatuses.active,
                va_smartva_outcome=VaSmartvaResults.OUTCOME_SUCCESS,
                va_smartva_cause1="Acute myocardial infarction",
                va_smartva_likelihood1="0.78",
                va_smartva_updatedat=now,
            )
        )
        db.session.commit()

        response = self.client.get(
            f"/vaform/{self.SID}/vadmtriage?action=vadata&actiontype=vaview",
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn(
            b"can no longer be triaged by a data manager",
            response.data,
        )
        workflow = db.session.scalar(
            sa.select(VaSubmissionWorkflow).where(VaSubmissionWorkflow.va_sid == self.SID)
        )
        self.assertIsNotNone(workflow)
        self.assertEqual(workflow.workflow_state, "ready_for_coding")

    def test_data_manager_odk_edit_redirect_uses_scoped_submission_mapping(
        self
    ):
        self._login(self.dm_user_id)

        response = self.client.get(
            f"/data-management/submissions/{self.SID}/odk-edit",
            follow_redirects=False,
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            response.headers["Location"],
            "https://minerva.example.org/projects/11/forms/"
            "DM_DASHBOARD_FORM/submissions/uuid%3Adata-manager-dashboard",
        )
        audit_row = db.session.scalar(
            sa.select(VaSubmissionsAuditlog)
            .where(VaSubmissionsAuditlog.va_sid == self.SID)
            .order_by(VaSubmissionsAuditlog.va_audit_createdat.desc())
        )
        self.assertIsNotNone(audit_row)
        self.assertEqual(
            audit_row.va_audit_action,
            "data_manager_opened_odk_edit_link",
        )

    def test_data_manager_read_only_view_writes_audit_row(self):
        self._login(self.dm_user_id)

        response = self.client.get(f"/data-management/view/{self.SID}")

        self.assertEqual(response.status_code, 200)
        audit_row = db.session.scalar(
            sa.select(VaSubmissionsAuditlog)
            .where(VaSubmissionsAuditlog.va_sid == self.SID)
            .order_by(VaSubmissionsAuditlog.va_audit_createdat.desc())
        )
        self.assertIsNotNone(audit_row)
        self.assertEqual(
            audit_row.va_audit_action,
            "data_manager_viewed_submission_read_only",
        )
        self.assertEqual(audit_row.va_audit_byrole, "data_manager")

    @patch("app.routes.api.analytics.refresh_submission_analytics_mv")
    def test_data_manager_can_refresh_analytics_mv(self, refresh_mv):
        self._login(self.dm_user_id)

        response = self.client.post(
            "/api/v1/analytics/mv/refresh",
            headers=self._csrf_headers(),
        )

        self.assertEqual(response.status_code, 200, response.get_data(as_text=True))
        self.assertEqual(
            response.get_json(),
            {"message": "Analytics data refreshed successfully."},
        )
        refresh_mv.assert_called_once_with(concurrently=True)

    def test_submissions_export_csv_includes_payload_and_current_state_fields(self):
        db.session.add(
            VaFinalAssessments(
                va_sid=self.SID,
                va_finassess_by=uuid.UUID(self.dm_user_id),
                va_conclusive_cod="I21",
                va_finassess_remark="Final coder decision",
                va_finassess_status=VaStatuses.active,
            )
        )
        db.session.commit()
        self._login(self.dm_user_id)

        response = self.client.get("/api/v1/data-management/submissions/export.csv")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, "text/csv")
        self.assertIn("attachment; filename=", response.headers["Content-Disposition"])
        body = response.get_data(as_text=True)
        self.assertIn("final_conclusive_cod", body)
        self.assertIn("workflow_state", body)
        self.assertIn("sid", body)
        self.assertIn("uuid:data-manager-dashboard", body)
        self.assertIn("I21", body)

    def _org_tree(self):
        """District > PHC, two units deep, for this class's BASE_PROJECT_ID."""
        from app.models.mas_organization import MasOrgLevel, MasOrgUnit

        district_level = MasOrgLevel(
            project_id=self.BASE_PROJECT_ID,
            level_code="district",
            level_name="District",
            depth=1,
        )
        phc_level = MasOrgLevel(
            project_id=self.BASE_PROJECT_ID,
            level_code="phc",
            level_name="PHC",
            depth=2,
        )
        db.session.add_all([district_level, phc_level])
        db.session.flush()
        district = MasOrgUnit(
            org_unit_id=uuid.uuid4(),
            project_id=self.BASE_PROJECT_ID,
            org_level_id=district_level.org_level_id,
            unit_code="D01",
            unit_name="District One",
            path="D01",
        )
        db.session.add(district)
        db.session.flush()
        phc = MasOrgUnit(
            org_unit_id=uuid.uuid4(),
            project_id=self.BASE_PROJECT_ID,
            org_level_id=phc_level.org_level_id,
            parent_org_unit_id=district.org_unit_id,
            unit_code="P01",
            unit_name="PHC One",
            path="D01.P01",
        )
        db.session.add(phc)
        db.session.flush()
        return district, phc

    def test_submissions_export_csv_includes_org_unit_dimensions_for_routed_submission(self):
        _district, phc = self._org_tree()
        submission = db.session.get(VaSubmissions, self.SID)
        submission.org_unit_id = phc.org_unit_id
        submission.org_unit_resolution = "manual"
        db.session.flush()
        self.addCleanup(lambda: setattr(submission, "org_unit_id", None))
        self._login(self.dm_user_id)

        response = self.client.get("/api/v1/data-management/submissions/export.csv")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        rows = list(csv.DictReader(io.StringIO(body.lstrip("﻿"))))
        header = rows and list(rows[0].keys()) or []
        self.assertIn("org_unit_code", header)
        self.assertIn("org_unit_name", header)
        self.assertIn("org_unit_level_path", header)
        row = next(r for r in rows if r["va_sid"] == self.SID)
        self.assertEqual(row["org_unit_code"], "P01")
        self.assertEqual(row["org_unit_name"], "PHC One")
        self.assertEqual(row["org_unit_level_path"], "District One / PHC One")

    def _extra_submission(self, state, *, unit=None, note=False, died=None):
        """A submission on this class's in-scope form in *state*, optionally
        routed to *unit*, carrying a visit note, and with a case dated *died*."""
        from app.services.submission_payload_version_service import ensure_active_payload_version

        sid = f"uuid:dm-extra-{uuid.uuid4().hex[:8]}"
        now = datetime.now(timezone.utc)
        submission = VaSubmissions(
            va_sid=sid, va_form_id=self.FORM_ID, va_submission_date=now, va_odk_updatedat=now,
            va_data_collector="Collector", va_instance_name=sid, va_uniqueid_real=sid,
            va_uniqueid_masked=f"masked-{sid[-8:]}", va_consent="no" if note else "yes",
            va_narration_language="English", va_deceased_age=40, va_deceased_gender="male",
            va_summary=[], va_catcount={}, va_category_list=[],
            org_unit_id=unit.org_unit_id if unit else None,
            org_unit_resolution="manual" if unit else None,
        )
        db.session.add(submission)
        db.session.flush()
        db.session.add(VaSubmissionWorkflow(
            va_sid=sid, workflow_state=state, workflow_reason="test_seed",
            workflow_updated_by_role="vasystem",
        ))
        if note:
            ensure_active_payload_version(
                submission, payload_data={"visit_date": "2026-10-01", "visit_address": "Hut 1"}
            )
        if died is not None:
            db.session.add(VaDeathRegister(
                project_id=self.BASE_PROJECT_ID, site_id=self.BASE_SITE_ID,
                death_number=int(uuid.uuid4().int % 10**9), unique_id=f"DOD-{sid[-8:]}",
                deceased_name="Test Person", has_deceased_name=True, deceased_sex="male",
                date_of_death=died, registered_by=self.dm_user.user_id,
                status="submitted", source="odk", va_sid=sid,
            ))
        db.session.flush()
        return sid

    def test_kpi_cards_count_exactly_the_states_their_list_filter_shows(self):
        """digitva-l945: Not Codeable (DM) is DM-only and Coded leaves out
        finalized_upstream_changed. Pending is the 6 PENDING_STATES in both."""
        from app.services.workflow.definition import (
            WORKFLOW_FINALIZED_UPSTREAM_CHANGED,
            WORKFLOW_NOT_CODEABLE_BY_DATA_MANAGER,
            WORKFLOW_SCREENING_PENDING,
        )

        # SID (not_codeable_by_coder) is already seeded: the card must skip it.
        self._extra_submission(WORKFLOW_NOT_CODEABLE_BY_DATA_MANAGER)
        self._extra_submission(WORKFLOW_CODER_FINALIZED)
        self._extra_submission(WORKFLOW_FINALIZED_UPSTREAM_CHANGED)
        self._extra_submission(WORKFLOW_SCREENING_PENDING)
        self._extra_submission(WORKFLOW_READY_FOR_CODING)
        db.session.commit()
        self._create_analytics_mvs("ix_test_dm_card_list")
        self._login(self.dm_user_id)

        kpi = self.client.get("/api/v1/data-management/kpi?probe=cards").get_json()
        for card, workflow in (
            ("flagged_submissions", "not_codeable_by_data_manager"),
            ("coded_submissions", "coded"),
        ):
            listed = self.client.get(
                f"/api/v1/data-management/submissions?workflow={workflow}&size=100"
            ).get_json()
            # Subject present first: a zero on both sides would prove nothing.
            self.assertGreaterEqual(listed["total"], 1, workflow)
            self.assertEqual(kpi[card], listed["total"], workflow)
        self.assertEqual(kpi["flagged_submissions"], 1)
        self.assertEqual(kpi["coded_submissions"], 1)

    def test_pending_card_equals_the_pending_coding_list_with_all_six_states(self):
        """Owner decision 2026-10-27: Pending is PENDING_STATES for card and list."""
        from app.services.workflow.definition import PENDING_STATES

        for state in PENDING_STATES:
            self._extra_submission(state)
        db.session.commit()
        self._create_analytics_mvs("ix_test_dm_pending_six")
        self._login(self.dm_user_id)

        kpi = self.client.get("/api/v1/data-management/kpi?probe=pending").get_json()
        listed = self.client.get(
            "/api/v1/data-management/submissions?workflow=pending_coding&size=100"
        ).get_json()
        self.assertGreaterEqual(listed["total"], len(PENDING_STATES))
        self.assertEqual(kpi["pending_submissions"], listed["total"])
        states = {row["workflow_state"] for row in listed["data"] if "workflow_state" in row}
        if states:
            self.assertTrue(set(PENDING_STATES) <= states)

    def test_death_date_filter_reaches_list_cards_and_exports(self):
        """digitva-yeg3.26: death_from/death_to filter list, cards and CSV from the case."""
        inside = self._extra_submission(WORKFLOW_READY_FOR_CODING, died=date(2026, 5, 10))
        before = self._extra_submission(WORKFLOW_READY_FOR_CODING, died=date(2026, 1, 1))
        no_case = self._extra_submission(WORKFLOW_READY_FOR_CODING)
        db.session.commit()
        self._create_analytics_mvs("ix_test_dm_death_filter")
        self._login(self.dm_user_id)
        base = "/api/v1/data-management"
        query = "death_from=2026-05-01&death_to=2026-05-31"

        unfiltered = self.client.get(f"{base}/submissions?size=100").get_json()
        self.assertTrue({inside, before, no_case} <= {r["va_sid"] for r in unfiltered["data"]})
        listed = {r["va_sid"] for r in self.client.get(f"{base}/submissions?{query}&size=100").get_json()["data"]}
        self.assertIn(inside, listed)
        self.assertNotIn(before, listed)
        self.assertNotIn(no_case, listed)
        self.assertEqual(self.client.get(f"{base}/kpi?{query}").get_json()["total_submissions"], 1)

        def exported(q):
            body = self.client.get(f"{base}/submissions/export.csv?{q}").get_data(as_text=True).lstrip("\ufeff")
            return {row.get("va_sid") or row.get("sid") for row in csv.DictReader(io.StringIO(body))}

        self.assertTrue({inside, before, no_case} <= exported("probe=all"))
        found = exported(query)
        self.assertIn(inside, found)
        self.assertNotIn(before, found)
        self.assertNotIn(no_case, found)

    def test_kpi_and_exports_respect_org_unit_subtree_and_visit_note(self):
        """digitva-yeg3.26: org_unit (subtree) and visit_note reach the cards
        and every CSV export through the shared filter builders."""
        district, phc = self._org_tree()
        inside = self._extra_submission(WORKFLOW_READY_FOR_CODING, unit=phc, note=True)
        outside = self._extra_submission(WORKFLOW_READY_FOR_CODING)
        db.session.commit()
        self._create_analytics_mvs("ix_test_dm_unit_filter")
        self._login(self.dm_user_id)
        base = "/api/v1/data-management"

        def sids(path, query):
            response = self.client.get(f"{base}/{path}?{query}")
            self.assertEqual(response.status_code, 200)
            body = response.get_data(as_text=True).lstrip("\ufeff")
            return {row.get("va_sid") or row.get("sid") for row in csv.DictReader(io.StringIO(body))}

        unit_query = f"org_unit={district.org_unit_id}"
        # The unfiltered export holds both, so absence below is meaningful.
        everything = sids("submissions/export.csv", "probe=all")
        self.assertTrue({inside, outside} <= everything)
        for query in (unit_query, "visit_note=1"):
            found = sids("submissions/export.csv", query)
            self.assertIn(inside, found, query)
            self.assertNotIn(outside, found, query)
            self.assertEqual(self.client.get(f"{base}/kpi?{query}").get_json()["total_submissions"], 1, query)
        # An unrelated unit id (nothing routed there) matches nothing.
        other = self.client.get(f"{base}/kpi?org_unit={uuid.uuid4()}").get_json()
        self.assertEqual(other["total_submissions"], 0)
        # The other export kinds take the same filters without error.
        for path in (
            "submissions/export-coded-cod-snapshot.csv",
            "submissions/export-smartva-input.csv",
            "submissions/export-smartva-results.csv",
            "submissions/export-smartva-likelihoods.csv",
        ):
            self.assertEqual(
                self.client.get(f"{base}/{path}?{unit_query}&visit_note=1").status_code, 200, path
            )

    def test_project_site_and_org_unit_stats_narrow_with_visit_note_and_org_unit(self):
        """The chart behind /project-site-submissions takes the same two filters as the cards."""
        district, phc = self._org_tree()
        self._extra_submission(WORKFLOW_READY_FOR_CODING, unit=phc, note=True)
        self._extra_submission(WORKFLOW_READY_FOR_CODING)
        db.session.commit()
        self._create_analytics_mvs("ix_test_dm_stats_filters")
        self._login(self.dm_user_id)
        url = "/api/v1/data-management/project-site-submissions"

        def total(**query):
            stats = self.client.get(url, query_string=query).get_json()["stats"]
            return sum(row["total_submissions"] for row in stats)

        for grouping in ({}, {"group_by": "org_unit", "project": self.BASE_PROJECT_ID}):
            everything = total(**grouping)
            # Subject present: the filter must have something to remove.
            self.assertGreaterEqual(everything, 2, grouping)
            if grouping:
                # org_unit rows count each submission once per ancestor; read the district row.
                stats = self.client.get(url, query_string=grouping).get_json()["stats"]
                self.assertTrue(any(r["org_unit_id"] == str(district.org_unit_id) for r in stats))
            for narrow in ({"visit_note": "1"}, {"org_unit": str(district.org_unit_id)}):
                narrowed = self.client.get(url, query_string={**grouping, **narrow}).get_json()["stats"]
                if grouping:
                    row = next(r for r in narrowed if r["org_unit_id"] == str(district.org_unit_id))
                    self.assertEqual(row["total_submissions"], 1, (grouping, narrow))
                else:
                    self.assertEqual(sum(r["total_submissions"] for r in narrowed), 1, narrow)
                    self.assertLess(1, everything)
            self.assertEqual(total(**{**grouping, "org_unit": str(uuid.uuid4())}), 0)

    def test_filter_options_offer_only_org_units_in_scope(self):
        from app.models.mas_organization import MasOrgLevel, MasOrgUnit

        district, phc = self._org_tree()
        routed = db.session.get(VaSubmissions, self.SID)
        routed.org_unit_id, routed.org_unit_resolution = phc.org_unit_id, "manual"
        out_level = MasOrgLevel(
            project_id=self.OUT_PROJECT_ID, level_code="district", level_name="District", depth=1
        )
        db.session.add(out_level)
        db.session.flush()
        out_unit = MasOrgUnit(
            org_unit_id=uuid.uuid4(), project_id=self.OUT_PROJECT_ID,
            org_level_id=out_level.org_level_id, unit_code="OUT1", unit_name="Out Unit", path="OUT1",
        )
        db.session.add(out_unit)
        db.session.flush()
        out_routed = db.session.get(VaSubmissions, self.OUT_SID)
        out_routed.org_unit_id, out_routed.org_unit_resolution = out_unit.org_unit_id, "manual"
        db.session.commit()
        self._login(self.dm_user_id)

        options = self.client.get("/api/v1/data-management/filter-options").get_json()
        units = options["org_units"]
        self.assertIs(options["org_units_truncated"], False)

        offered = {u["org_unit_id"] for u in units}
        self.assertEqual(offered, {str(district.org_unit_id), str(phc.org_unit_id)})
        self.assertNotIn(str(out_unit.org_unit_id), offered)

        # At the cap the list is cut and says so (two units are offered, the cap is one).
        with patch("app.services.data_management_service._ORG_UNIT_OPTIONS_LIMIT", 1):
            capped = self.client.get("/api/v1/data-management/filter-options").get_json()
        self.assertEqual(len(capped["org_units"]), 1)
        self.assertIs(capped["org_units_truncated"], True)

    def test_submissions_export_csv_leaves_org_unit_columns_blank_when_unrouted(self):
        submission = db.session.get(VaSubmissions, self.SID)
        self.assertIsNone(submission.org_unit_id, "fixture default: this submission is unrouted")
        self._login(self.dm_user_id)

        response = self.client.get("/api/v1/data-management/submissions/export.csv")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        rows = list(csv.DictReader(io.StringIO(body.lstrip("﻿"))))
        row = next(r for r in rows if r["va_sid"] == self.SID)
        self.assertEqual(row["org_unit_code"], "")
        self.assertEqual(row["org_unit_name"], "")
        self.assertEqual(row["org_unit_level_path"], "")

    def test_submissions_export_csv_appends_org_unit_columns_without_reordering(self):
        self._login(self.dm_user_id)

        response = self.client.get("/api/v1/data-management/submissions/export.csv")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        header = next(csv.reader(io.StringIO(body.lstrip("﻿"))))
        # Existing leading columns keep their exact original order.
        self.assertEqual(
            header[:5],
            ["va_sid", "project_id", "site_id", "va_form_id", "va_uniqueid_masked"],
        )
        # The three new dimensions are appended after every existing column,
        # base and payload-derived alike.
        # The case-number columns (digitva-awv5d) come after them, last.
        self.assertEqual(header[-6:-3], ["org_unit_code", "org_unit_name", "org_unit_level_path"])
        self.assertEqual(header[-3:], ["case_number", "interview_seq", "phone_alias"])

    @patch("app.services.authz.grant_cache.global_version", return_value="test-version")
    def test_export_cache_does_not_survive_project_grant_revocation(self, _version):
        pair = db.session.scalar(db.select(VaProjectSites).where(
            VaProjectSites.project_id == self.OUT_PROJECT_ID,
            VaProjectSites.site_id == self.OUT_SITE_ID,
        ))
        grant = VaUserAccessGrants(
            user_id=self.dm_user.user_id,
            role=VaAccessRoles.data_manager,
            scope_type=VaAccessScopeTypes.project_site,
            project_site_id=pair.project_site_id,
            grant_status=VaStatuses.active,
        )
        db.session.add(grant)
        db.session.commit()
        self._login(self.dm_user_id)
        url = "/api/v1/data-management/submissions/export.csv"
        with tempfile.TemporaryDirectory() as tmpdir, patch.dict(self.app.config, {
            "APP_DATA": tmpdir, "DM_EXPORT_CACHE_TTL_SECONDS": 300,
        }):
            first = self.client.get(url)
            self.assertIn(self.OUT_SID, first.get_data(as_text=True))
            self.assertEqual(self.client.get(url).headers["X-Export-Cache"], "HIT")
            grant.grant_status = VaStatuses.deactive
            db.session.commit()
            after = self.client.get(url)
            self.assertIn(self.SID, after.get_data(as_text=True))
            self.assertNotIn(self.OUT_SID, after.get_data(as_text=True))
            self.assertEqual(after.headers["X-Export-Cache"], "MISS")
            self.assertEqual(self.client.get(url).headers["X-Export-Cache"], "HIT")

    @patch("app.services.authz.grant_cache.global_version", return_value="test-version")
    def test_export_cache_does_not_survive_pii_revocation(self, _version):
        pair = db.session.scalar(db.select(VaProjectSites).where(
            VaProjectSites.project_id == self.OUT_PROJECT_ID,
            VaProjectSites.site_id == self.OUT_SITE_ID,
        ))
        grants = [VaUserAccessGrants(
            user_id=self.dm_user.user_id, role=role,
            scope_type=VaAccessScopeTypes.project_site,
            project_site_id=pair.project_site_id, grant_status=VaStatuses.active,
        ) for role in (VaAccessRoles.data_manager, VaAccessRoles.collaborator)]
        db.session.add_all(grants)
        db.session.commit()
        self._login(self.dm_user_id)
        from app.services.viewer_pii_service import pii_scope

        def write(out, user, **filters):
            out.write("case,staff\nretained," + (
                "private-marker" if pii_scope(user).sees(self.OUT_PROJECT_ID) else ""
            ))

        url = "/api/v1/data-management/submissions/export.csv"
        with tempfile.TemporaryDirectory() as tmpdir, patch.dict(self.app.config, {
            "APP_DATA": tmpdir, "DM_EXPORT_CACHE_TTL_SECONDS": 300,
        }), patch("app.routes.api.data_management.write_dm_submissions_export_csv", side_effect=write):
            self.assertIn("private-marker", self.client.get(url).get_data(as_text=True))
            self.assertEqual(self.client.get(url).headers["X-Export-Cache"], "HIT")
            grants[0].grant_status = VaStatuses.deactive
            db.session.commit()
            after = self.client.get(url)
            self.assertIn("retained", after.get_data(as_text=True))
            self.assertNotIn("private-marker", after.get_data(as_text=True))
            self.assertEqual(after.headers["X-Export-Cache"], "MISS")
            self.assertEqual(self.client.get(url).headers["X-Export-Cache"], "HIT")

    @patch("app.services.authz.grant_cache.global_version", return_value="test-version")
    def test_analytics_cache_does_not_survive_project_grant_revocation(self, _version):
        pair = db.session.scalar(db.select(VaProjectSites).where(
            VaProjectSites.project_id == self.OUT_PROJECT_ID,
            VaProjectSites.site_id == self.OUT_SITE_ID,
        ))
        grant = VaUserAccessGrants(
            user_id=self.dm_user.user_id, role=VaAccessRoles.data_manager,
            scope_type=VaAccessScopeTypes.project_site,
            project_site_id=pair.project_site_id, grant_status=VaStatuses.active,
        )
        db.session.add(grant)
        db.session.commit()
        self._login(self.dm_user_id)
        cache.clear()
        from app.services.data_management_service import dm_grant_scope

        def kpi(projects, pairs, **kwargs):
            return {"projects": sorted(p for p, _ in pairs)}

        def daily(user, **kwargs):
            return {"projects": sorted(p for p, _ in dm_grant_scope(user).pairs)}

        with patch("app.routes.api.data_management.get_dm_kpi_from_mv", side_effect=kpi) as kpi_mock, \
                patch("app.routes.api.data_management.dm_coder_daily_statistics", side_effect=daily) as daily_mock:
            urls = ("/api/v1/data-management/kpi", "/api/v1/data-management/coder-daily-stats")
            for url in urls:
                self.assertIn(self.OUT_PROJECT_ID, self.client.get(url).get_json()["projects"])
                self.client.get(url)
            self.assertEqual(kpi_mock.call_count, 1)
            self.assertEqual(daily_mock.call_count, 1)
            grant.grant_status = VaStatuses.deactive
            db.session.commit()
            for url in urls:
                projects = self.client.get(url).get_json()["projects"]
                self.assertIn(self.BASE_PROJECT_ID, projects)
                self.assertNotIn(self.OUT_PROJECT_ID, projects)
            self.assertEqual(kpi_mock.call_count, 2)
            self.assertEqual(daily_mock.call_count, 2)

    @patch("app.services.authz.grant_cache.global_version", return_value="")
    def test_unavailable_scope_version_disables_cache_reuse(self, _version):
        self._login(self.dm_user_id)
        cache.clear()
        with tempfile.TemporaryDirectory() as tmpdir, patch.dict(self.app.config, {
            "APP_DATA": tmpdir, "DM_EXPORT_CACHE_TTL_SECONDS": 300,
        }), patch("app.routes.api.data_management.write_dm_submissions_export_csv",
                  side_effect=_writes("first", "second")) as writer, \
                patch("app.routes.api.data_management.dm_coder_daily_statistics",
                      side_effect=[{"value": 1}, {"value": 2}]) as daily:
            url = "/api/v1/data-management/submissions/export.csv"
            first, second = self.client.get(url), self.client.get(url)
            self.assertEqual(first.headers["X-Export-Cache"], "MISS")
            self.assertEqual(second.headers["X-Export-Cache"], "MISS")
            self.assertIn("first", first.get_data(as_text=True))
            self.assertIn("second", second.get_data(as_text=True))
            self.assertEqual(writer.call_count, 2)
            url = "/api/v1/data-management/coder-daily-stats"
            self.assertEqual(self.client.get(url).get_json()["value"], 1)
            self.assertEqual(self.client.get(url).get_json()["value"], 2)
            self.assertEqual(daily.call_count, 2)

    @patch(
        "app.routes.api.data_management.write_dm_smartva_input_export_csv",
        side_effect=_writes("sid,result\nuuid:data-manager-dashboard,ok\n"),
    )
    def test_smartva_input_export_csv_route_returns_excel_safe_csv(
        self,
        mocked_export,
    ):
        self._login(self.dm_user_id)

        response = self.client.get(
            "/api/v1/data-management/submissions/export-smartva-input.csv"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, "text/csv")
        self.assertIn("attachment; filename=", response.headers["Content-Disposition"])
        self.assertEqual(response.get_data()[:3], b"sid")
        mocked_export.assert_called_once()

    @patch("app.routes.api.data_management.write_dm_smartva_input_export_csv")
    def test_smartva_input_for_processing_flag_requests_raw_cells(self, mocked_export):
        self._login(self.dm_user_id)
        url = "/api/v1/data-management/submissions/export-smartva-input.csv"
        mocked_export.side_effect = _writes("a\n1\n", "a\n2\n")

        self.assertEqual(self.client.get(url).status_code, 200)
        self.assertEqual(self.client.get(url + "?for_processing=1").status_code, 200)

        self.assertNotIn("raw", mocked_export.call_args_list[0].kwargs)
        self.assertIs(mocked_export.call_args_list[1].kwargs["raw"], True)

    @patch(
        "app.routes.api.data_management.write_dm_smartva_input_export_csv",
        side_effect=_writes("sid,result\n1,a\n", "sid,result\n2,b\n"),
    )
    def test_smartva_input_exports_have_no_bom_and_exact_length(self, _export):
        self._login(self.dm_user_id)
        url = "/api/v1/data-management/submissions/export-smartva-input.csv"
        for suffix, body in (("", b"sid,result\n1,a\n"), ("?for_processing=1", b"sid,result\n2,b\n")):
            response = self.client.get(url + suffix)
            self.assertEqual(response.get_data(), body)
            self.assertFalse(response.get_data().startswith(b"\xef\xbb\xbf"))

    @patch("app.routes.api.data_management.write_dm_smartva_input_export_csv")
    def test_smartva_input_both_variants_refuse_a_non_data_manager(self, mocked_export):
        self._login(self.base_coder_user.user_id)
        url = "/api/v1/data-management/submissions/export-smartva-input.csv"

        guarded = self.client.get(url)
        raw = self.client.get(url + "?for_processing=1")

        self.assertEqual(guarded.status_code, raw.status_code)
        self.assertNotEqual(raw.status_code, 200)
        mocked_export.assert_not_called()

    @patch(
        "app.routes.api.data_management.dm_smartva_results_export_csv",
        return_value="va_sid,va_smartva_cause1\nuuid:data-manager-dashboard,Heart attack\n",
    )
    def test_smartva_results_export_csv_route_returns_excel_safe_csv(
        self,
        mocked_export,
    ):
        self._login(self.dm_user_id)

        response = self.client.get(
            "/api/v1/data-management/submissions/export-smartva-results.csv"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, "text/csv")
        self.assertIn("attachment; filename=", response.headers["Content-Disposition"])
        self.assertTrue(
            response.get_data(as_text=True).startswith(
                "\ufeffva_sid,va_smartva_cause1"
            )
        )
        mocked_export.assert_called_once()

    @patch(
        "app.routes.api.data_management.dm_smartva_likelihoods_export_csv",
        return_value="va_sid,output_row_index,likelihood\nuuid:data-manager-dashboard,1,0.95\n",
    )
    def test_smartva_likelihoods_export_csv_route_returns_excel_safe_csv(
        self,
        mocked_export,
    ):
        self._login(self.dm_user_id)

        response = self.client.get(
            "/api/v1/data-management/submissions/export-smartva-likelihoods.csv"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, "text/csv")
        self.assertIn("attachment; filename=", response.headers["Content-Disposition"])
        self.assertTrue(
            response.get_data(as_text=True).startswith(
                "\ufeffva_sid,output_row_index,likelihood"
            )
        )
        mocked_export.assert_called_once()

    @patch(
        "app.routes.api.data_management.dm_coded_cod_snapshot_export_csv",
        return_value="va_sid,authoritative_cod_text\nuuid:data-manager-dashboard,I21-Acute myocardial infarction\n",
    )
    def test_coded_cod_snapshot_export_csv_route_returns_excel_safe_csv(
        self,
        mocked_export,
    ):
        self._login(self.dm_user_id)

        response = self.client.get(
            "/api/v1/data-management/submissions/export-coded-cod-snapshot.csv"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, "text/csv")
        self.assertIn("attachment; filename=", response.headers["Content-Disposition"])
        self.assertTrue(
            response.get_data(as_text=True).startswith(
                "\ufeffva_sid,authoritative_cod_text"
            )
        )
        mocked_export.assert_called_once()

    def test_coded_cod_snapshot_export_csv_returns_real_snapshot_rows(self):
        self._login(self.dm_user_id)

        db.session.execute(
            sa.text(f"DROP MATERIALIZED VIEW IF EXISTS {COD_SNAPSHOT_MV_NAME} CASCADE")
        )
        db.session.commit()

        response = self.client.get(
            "/api/v1/data-management/submissions/export-coded-cod-snapshot.csv"
        )

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        header = next(csv.reader(io.StringIO(body.lstrip("\ufeff"))))
        self.assertNotIn("unique_id", header)
        self.assertIn("survey_block", header)
        self.assertIn("authoritative_cod_text", body)
        self.assertIn("workflow_state", body)
        self.assertIn("nqa_length", body)
        self.assertIn("nqa_pos_symptoms", body)
        self.assertIn("social_autopsy_option_pairs", body)
        self.assertIn("sa01", body)
        self.assertIn("sa_tu14", body)
        self.assertIn("uuid:data-manager-dashboard", body)

    @patch(
        "app.routes.api.data_management.write_dm_smartva_input_export_csv",
        side_effect=_writes(
            "sid,result\nuuid:data-manager-dashboard,first\n",
            "sid,result\nuuid:data-manager-dashboard,second\n",
        ),
    )
    @patch("app.services.authz.grant_cache.global_version", return_value="test-version")
    def test_export_route_reuses_disk_cache_for_same_filters(self, _version, mocked_export):
        self._login(self.dm_user_id)
        with tempfile.TemporaryDirectory() as tmpdir:
            old_app_data = self.app.config.get("APP_DATA")
            old_ttl = self.app.config.get("DM_EXPORT_CACHE_TTL_SECONDS")
            self.app.config["APP_DATA"] = tmpdir
            self.app.config["DM_EXPORT_CACHE_TTL_SECONDS"] = 300
            try:
                response_first = self.client.get(
                    "/api/v1/data-management/submissions/export-smartva-input.csv"
                    "?project=ICMR01&site=ICMR01OD0101"
                )
                response_second = self.client.get(
                    "/api/v1/data-management/submissions/export-smartva-input.csv"
                    "?project=ICMR01&site=ICMR01OD0101"
                )
            finally:
                self.app.config["APP_DATA"] = old_app_data
                self.app.config["DM_EXPORT_CACHE_TTL_SECONDS"] = old_ttl

        self.assertEqual(response_first.status_code, 200)
        self.assertEqual(response_first.headers.get("X-Export-Cache"), "MISS")
        self.assertEqual(response_second.status_code, 200)
        self.assertEqual(response_second.headers.get("X-Export-Cache"), "HIT")
        self.assertEqual(mocked_export.call_count, 1)

    @patch(
        "app.routes.api.data_management.write_dm_smartva_input_export_csv",
        side_effect=_writes(
            "sid,result\nuuid:data-manager-dashboard,first\n",
            "sid,result\nuuid:data-manager-dashboard,second\n",
        ),
    )
    @patch("app.services.authz.grant_cache.global_version", return_value="test-version")
    def test_export_cache_ignores_sort_query_params(self, _version, mocked_export):
        self._login(self.dm_user_id)
        with tempfile.TemporaryDirectory() as tmpdir:
            old_app_data = self.app.config.get("APP_DATA")
            old_ttl = self.app.config.get("DM_EXPORT_CACHE_TTL_SECONDS")
            self.app.config["APP_DATA"] = tmpdir
            self.app.config["DM_EXPORT_CACHE_TTL_SECONDS"] = 300
            try:
                response_first = self.client.get(
                    "/api/v1/data-management/submissions/export-smartva-input.csv"
                    "?project=ICMR01&sort[0][field]=coded_on&sort[0][dir]=asc"
                )
                response_second = self.client.get(
                    "/api/v1/data-management/submissions/export-smartva-input.csv"
                    "?project=ICMR01&sort[0][field]=va_submission_date&sort[0][dir]=desc"
                )
            finally:
                self.app.config["APP_DATA"] = old_app_data
                self.app.config["DM_EXPORT_CACHE_TTL_SECONDS"] = old_ttl

        self.assertEqual(response_first.status_code, 200)
        self.assertEqual(response_first.headers.get("X-Export-Cache"), "MISS")
        self.assertEqual(response_second.status_code, 200)
        self.assertEqual(response_second.headers.get("X-Export-Cache"), "HIT")
        self.assertEqual(mocked_export.call_count, 1)

    @patch(
        "app.routes.api.data_management.write_dm_smartva_input_export_csv",
        side_effect=_writes("sid,result\nuuid:data-manager-dashboard,ok\n"),
    )
    def test_export_route_redirects_to_a_presigned_url_on_the_s3_store(self, _export):
        """The contract data_manager_dashboard.js relies on for an S3 export.

        The button is a plain ``window.location.assign``, so a ``302`` to the
        presigned URL is followed by the browser and the download starts from
        the bucket. Nothing here signs a real URL — that is
        tests/services/test_export_store_service.py under moto; what is asserted
        is that the endpoint redirects, and with what headers.
        """
        self._login(self.dm_user_id)
        signed = "https://bucket.example.invalid/exports/x.csv?X-Amz-Signature=abc"

        with tempfile.TemporaryDirectory() as tmpdir:
            old_app_data = self.app.config.get("APP_DATA")
            self.app.config["APP_DATA"] = tmpdir
            try:
                with patch(
                    "app.routes.api.data_management.export_store.presigned_download_url",
                    return_value=signed,
                ) as presign:
                    response = self.client.get(
                        "/api/v1/data-management/submissions/export-smartva-input.csv"
                        "?project=ICMR01"
                    )
            finally:
                self.app.config["APP_DATA"] = old_app_data

        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.headers["Location"], signed)
        self.assertEqual(response.headers["Cache-Control"], "private, no-store")
        self.assertEqual(response.headers["X-Export-Cache"], "MISS")
        ref, filename = presign.call_args[0]
        self.assertTrue(ref.key.startswith("exports/smartva_input/"))
        self.assertIn(str(self.dm_user_id), ref.key)
        self.assertTrue(filename.endswith(".csv"))

    @patch(
        "app.routes.api.data_management.write_dm_smartva_input_export_csv",
        side_effect=_writes(
            "sid,result\nuuid:data-manager-dashboard,mine\n",
            "sid,result\nuuid:data-manager-dashboard,theirs\n",
        ),
    )
    def test_export_cache_is_scoped_to_the_requesting_user(self, mocked_export):
        """A second data manager never gets the first one's stored export."""
        other = VaUsers(
            user_id=uuid.uuid4(),
            name="dm.other",
            email=f"dm.other.{uuid.uuid4().hex[:8]}@example.com",
            vacode_language=["English"],
            permission={},
            landing_page="data_manager",
            pw_reset_t_and_c=True,
            email_verified=True,
            user_status=VaStatuses.active,
        )
        other.set_password("DataManager123")
        db.session.add(other)
        db.session.flush()
        project_site_id = db.session.scalar(
            db.select(VaProjectSites.project_site_id).where(
                VaProjectSites.project_id == self.BASE_PROJECT_ID,
                VaProjectSites.site_id == self.BASE_SITE_ID,
            )
        )
        db.session.add(
            VaUserAccessGrants(
                user_id=other.user_id,
                role=VaAccessRoles.data_manager,
                scope_type=VaAccessScopeTypes.project_site,
                project_site_id=project_site_id,
                grant_status=VaStatuses.active,
            )
        )
        db.session.commit()

        url = "/api/v1/data-management/submissions/export-smartva-input.csv?project=ICMR01"
        with tempfile.TemporaryDirectory() as tmpdir:
            old_app_data = self.app.config.get("APP_DATA")
            old_ttl = self.app.config.get("DM_EXPORT_CACHE_TTL_SECONDS")
            self.app.config["APP_DATA"] = tmpdir
            self.app.config["DM_EXPORT_CACHE_TTL_SECONDS"] = 300
            try:
                self._login(self.dm_user_id)
                mine = self.client.get(url)
                self._login(str(other.user_id))
                theirs = self.client.get(url)
            finally:
                self.app.config["APP_DATA"] = old_app_data
                self.app.config["DM_EXPORT_CACHE_TTL_SECONDS"] = old_ttl

        self.assertEqual(mine.headers["X-Export-Cache"], "MISS")
        self.assertEqual(theirs.headers["X-Export-Cache"], "MISS")
        self.assertEqual(mocked_export.call_count, 2)
        self.assertIn("mine", mine.get_data(as_text=True))
        self.assertIn("theirs", theirs.get_data(as_text=True))

    @patch(
        "app.routes.api.data_management.write_dm_smartva_input_export_csv",
        side_effect=_writes("sid,result\nuuid:data-manager-dashboard,ok\n"),
    )
    def test_a_store_failure_still_serves_the_csv_inline(self, _export):
        """The CSV is already in hand; only the caching is lost."""
        self._login(self.dm_user_id)

        with patch(
            "app.routes.api.data_management.export_store.write_export",
            side_effect=OSError("disk full"),
        ):
            response = self.client.get(
                "/api/v1/data-management/submissions/export-smartva-input.csv"
            )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.headers["X-Export-Cache"], "BYPASS")
        self.assertEqual(response.headers["Cache-Control"], "private, no-store")
        self.assertEqual(response.get_data()[:3], b"sid")

    def test_single_form_task_revalidates_scope_in_worker(self):
        from app.tasks.sync_tasks import run_single_form_sync

        with patch("app.tasks.sync_tasks._get_single_form_odk_client") as mocked_client:
            with self.assertRaises(PermissionError):
                run_single_form_sync.run(
                    form_id=self.OUT_FORM_ID,
                    triggered_by="manual",
                    user_id=self.dm_user_id,
                )

        mocked_client.assert_not_called()

    def test_single_submission_task_revalidates_scope_in_worker(self):
        from app.tasks.sync_tasks import run_single_submission_sync

        with patch("app.tasks.sync_tasks._get_single_form_odk_client") as mocked_client:
            with self.assertRaises(PermissionError):
                run_single_submission_sync.run(
                    va_sid=self.OUT_SID,
                    triggered_by="manual",
                    user_id=self.dm_user_id,
                )

        mocked_client.assert_not_called()

    # ------------------------------------------------------------------
    # Retired-from-ODK submissions (docs/policy/odk-retired-submissions.md)
    # ------------------------------------------------------------------

    def _add_retired_submission(self) -> str:
        """Add an in-scope submission that sync has flagged as gone from ODK."""
        now = datetime.now(timezone.utc)
        retired_sid = f"uuid:retired-{uuid.uuid4().hex[:8]}"
        db.session.add(
            VaSubmissions(
                va_sid=retired_sid,
                va_form_id=self.FORM_ID,
                va_submission_date=now,
                va_odk_updatedat=now,
                va_odk_reviewstate="approved",
                va_sync_issue_code="missing_in_odk",
                va_sync_issue_detail="absent from the active ODK list",
                va_sync_issue_updated_at=now,
                va_data_collector="Collector",
                va_instance_name=retired_sid,
                va_uniqueid_real=retired_sid,
                va_uniqueid_masked="retired-masked-id",
                va_consent="yes",
                va_narration_language="English",
                va_deceased_age=61,
                va_deceased_gender="female",
                va_summary=[],
                va_catcount={},
                va_category_list=[],
            )
        )
        db.session.flush()
        db.session.add(
            VaSubmissionWorkflow(
                va_sid=retired_sid,
                workflow_state=WORKFLOW_CODER_FINALIZED,
                workflow_reason="test_seed",
                workflow_updated_by_role="vasystem",
            )
        )
        db.session.commit()
        return retired_sid

    def _submission_sids(self, query: str = "") -> set[str]:
        response = self.client.get(f"/api/v1/data-management/submissions{query}")
        self.assertEqual(response.status_code, 200)
        return {row["va_sid"] for row in response.get_json()["data"]}

    def test_submission_list_excludes_retired_submissions_by_default(self):
        self._login(self.dm_user_id)
        retired_sid = self._add_retired_submission()

        sids = self._submission_sids()

        self.assertIn(self.SID, sids)
        self.assertNotIn(retired_sid, sids)

    def test_submission_list_names_the_form_source_so_the_ui_can_hide_odk_actions(self):
        self._login(self.dm_user_id)
        response = self.client.get("/api/v1/data-management/submissions")
        row = next(r for r in response.get_json()["data"] if r["va_sid"] == self.SID)
        self.assertEqual(row["form_source"], "odk")
        form = db.session.get(VaForms, self.FORM_ID)
        form.form_source = "web"
        db.session.commit()
        try:
            row = next(
                r for r in self.client.get("/api/v1/data-management/submissions").get_json()["data"]
                if r["va_sid"] == self.SID
            )
            self.assertEqual(row["form_source"], "web")
        finally:
            form.form_source = "odk"
            db.session.commit()

    def test_submission_list_includes_retired_submissions_when_asked(self):
        self._login(self.dm_user_id)
        retired_sid = self._add_retired_submission()

        all_sids = self._submission_sids("?odk_sync=all")
        missing_sids = self._submission_sids("?odk_sync=missing_in_odk")

        self.assertEqual({self.SID, retired_sid}, all_sids & {self.SID, retired_sid})
        self.assertIn(retired_sid, all_sids)
        self.assertEqual(missing_sids, {retired_sid})

    def test_submissions_export_excludes_retired_submissions_by_default(self):
        self._login(self.dm_user_id)
        retired_sid = self._add_retired_submission()

        response = self.client.get("/api/v1/data-management/submissions/export.csv")

        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        self.assertIn(self.SID, body)
        self.assertNotIn(retired_sid, body)

    def test_read_only_view_stays_reachable_for_retired_submissions(self):
        self._login(self.dm_user_id)
        retired_sid = self._add_retired_submission()

        response = self.client.get(f"/data-management/view/{retired_sid}")

        self.assertEqual(response.status_code, 200)

    # ------------------------------------------------------------------
    # Send-backs and reopens share finalized_upstream_changed with ODK
    # changes; the page and its filters tell them apart (digitva-jcll).
    # ------------------------------------------------------------------

    def _add_revision_cases(self) -> dict[str, str]:
        from tests.revision_request_fixtures import seed_revision_cases

        sids = seed_revision_cases(
            self.FORM_ID, self.base_coder_user.user_id, datetime.now(timezone.utc),
            prefix=f"dmpage{uuid.uuid4().hex[:6]}",
        )
        db.session.commit()
        return sids

    def _rows(self, query: str) -> dict[str, dict]:
        response = self.client.get(f"/api/v1/data-management/submissions?size=200{query}")
        self.assertEqual(response.status_code, 200, response.get_data(as_text=True))
        return {row["va_sid"]: row for row in response.get_json()["data"]}

    def test_rows_carry_revision_requested_and_the_sent_back_label(self):
        self._login(self.dm_user_id)
        sids = self._add_revision_cases()

        rows = self._rows("")

        for name in ("sent_back", "reopened"):
            self.assertIn(sids[name], rows)
            self.assertTrue(rows[sids[name]]["revision_requested"], name)
            self.assertEqual(rows[sids[name]]["workflow_label"], "Sent back for revision")
            self.assertEqual(rows[sids[name]]["workflow_state"], "finalized_upstream_changed")
        for name in ("odk", "legacy", "odk_after"):
            self.assertIn(sids[name], rows)
            self.assertFalse(rows[sids[name]]["revision_requested"], name)
            self.assertEqual(rows[sids[name]]["workflow_label"], "Finalized - ODK Data Changed")
        self.assertFalse(rows[sids["coded"]]["revision_requested"])

    def test_the_two_workflow_filters_split_the_upstream_states(self):
        self._login(self.dm_user_id)
        sids = self._add_revision_cases()
        mine = set(sids.values())

        odk_rows = set(self._rows("&workflow=finalized_upstream_changed")) & mine
        sent_back_rows = set(self._rows("&workflow=sent_back_for_revision")) & mine

        self.assertEqual(odk_rows, {sids["odk"], sids["legacy"], sids["odk_after"]})
        self.assertEqual(sent_back_rows, {sids["sent_back"], sids["reopened"]})
