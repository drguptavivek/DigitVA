"""Mentors never export data (owner 2026-11-30, digitva-yg9j).

docs/policy/access-control-model.md: no mentor grant of any role opens a
data export; only a grant the member's own worker record backs
(``Grant.worker_backed``) does, and the export's rows then come from that
placement only. Non-members and admins are unchanged. Tree CSC001:
D01 > C01 > P01, P02.
"""
import csv
import io
import tempfile
import uuid
from datetime import date
from unittest import mock

import sqlalchemy as sa
from cachelib import SimpleCache

from app import db, limiter
from app.models import (
    MasCodBucketScheme,
    MasOrgUnitWorker,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaDeathRegister,
    VaStatuses,
    VaUserAccessGrants,
)
from app.services import area_dashboard_service as area
from app.services import authz
from app.services import mentor_institute_service as mentors
from app.services import organization_service as org
from app.services.authz import EXPORT_REFUSED
from tests.background_jobs import run_job, start_job
from tests.base import BaseTestCase
from tests.routes.test_data_manager_dashboard import DataManagerDashboardTests
from tests.test_unit_scoped_dm_tester import UnitScopeFixture

R = VaAccessRoles
_U = VaAccessScopeTypes.org_unit
DM = "/api/v1/data-management/submissions"
DM_EXPORTS = (
    f"{DM}/export.csv",
    f"{DM}/export-smartva-input.csv",
    f"{DM}/export-smartva-input.csv?for_processing=1",
    f"{DM}/export-smartva-results.csv",
    f"{DM}/export-smartva-likelihoods.csv",
    f"{DM}/export-coded-cod-snapshot.csv",
    "/api/v1/cases/export.csv",
    "/api/v1/cod-buckets/export.csv?scheme_code=YGX_SCHEME",
)


class MentorNoExportTests(UnitScopeFixture, BaseTestCase):
    def setUp(self):
        super().setUp()
        _, self.d1, self.chc, self.phc_a, self.phc_b = self._tree()
        self._sub("yg-a", unit=self.phc_a)
        self._sub("yg-b", unit=self.phc_b)
        mentors.create_institute("YGX", "No Export Institute")
        mentors.attach_district("YGX", self.PROJECT, "D01")
        self.cadre = org.list_cadres(self.PROJECT)[0]
        self.mentor_dm = self._member("ygx.dm@test.local", R.data_manager)
        self.mentor_coder = self._member("ygx.coder@test.local", R.coder)
        self.mentor_viewer = self._member("ygx.viewer@test.local", R.collaborator)
        # A mentor data_manager at D01 and a worker-backed one at P01.
        self.placed = self._member("ygx.placed@test.local", R.data_manager)
        self._grant(self.placed, R.data_manager, self.phc_a, backed=True)
        self.plain = self._user_with("ygx.plain@test.local", R.data_manager, self.d1)
        # The area summary and the dashboard read the analytics MVs.
        DataManagerDashboardTests._create_analytics_mvs(self, "ix_test_ygx")
        if not db.session.scalar(sa.select(sa.exists().where(
            MasCodBucketScheme.scheme_code == "YGX_SCHEME"
        ))):
            db.session.add(MasCodBucketScheme(
                scheme_code="YGX_SCHEME", scheme_name="YGX", mapping_version=1, is_active=True,
            ))
            db.session.commit()

    def _grant(self, user, role, unit, *, backed=False):
        if backed:
            db.session.add(MasOrgUnitWorker(
                project_id=self.PROJECT, org_unit_id=unit.org_unit_id,
                cadre_id=self.cadre.cadre_id, worker_code=f"YGX{unit.unit_code}",
                worker_name="Placed Worker", user_id=user.user_id,
            ))
        db.session.add(VaUserAccessGrants(
            user_id=user.user_id, role=role, scope_type=_U, org_unit_id=unit.org_unit_id,
            grant_status=VaStatuses.active, cadre_id=self.cadre.cadre_id if backed else None,
        ))
        db.session.commit()

    def _member(self, email, role):
        user = self._get_or_make_user(email, "UnitScope123")
        mentors.add_member("YGX", email)
        self._grant(user, role, self.d1)
        return user

    def _get(self, user, url):
        self._login(str(user.user_id))
        return self.client.get(url)

    def _area_csv(self, user):
        return self._get(user, f"/api/v1/area/summary?project={self.PROJECT}&format=csv")

    def _refused(self, response):
        self.assertEqual(response.status_code, 403, response.get_data(as_text=True)[:300])
        self.assertEqual(response.get_json()["error"], EXPORT_REFUSED)

    # -- the rule ----------------------------------------------------------

    def test_export_projection_keeps_only_worker_backed_grants_of_a_member(self):
        placed = authz.resolve_grants(self.placed)
        self.assertEqual(len(placed.grants), 2)
        (kept,) = placed.export_projection().grants
        self.assertEqual(kept.org_unit_id, self.phc_a.org_unit_id)
        self.assertEqual(authz.resolve_grants(self.mentor_dm).export_projection().grants, ())
        plain = authz.resolve_grants(self.plain)
        self.assertIs(plain.export_projection(), plain)

    # -- refused -----------------------------------------------------------

    def test_a_mentor_data_manager_exports_nothing_but_still_views(self):
        # Present first: the same grant shape exports for a non-member.
        for url in DM_EXPORTS:
            with self.subTest(user="plain", url=url):
                self.assertEqual(self._get(self.plain, url).status_code, 200)
        for url in DM_EXPORTS:
            with self.subTest(user="mentor", url=url):
                self._refused(self._get(self.mentor_dm, url))
        self._refused(self._area_csv(self.mentor_dm))
        # Viewing stays: the grid and the area JSON.
        grid = self._get(self.mentor_dm, f"{DM}?size=100").get_json()["data"]
        self.assertIn("yg-b", {row["va_sid"] for row in grid})
        self.assertEqual(
            self._get(self.mentor_dm, f"/api/v1/area/summary?project={self.PROJECT}").status_code, 200
        )

    def test_a_mentor_coder_or_viewer_gets_no_area_csv(self):
        for user in (self.mentor_coder, self.mentor_viewer):
            with self.subTest(user=user.email):
                self.assertEqual(
                    self._get(user, f"/api/v1/area/summary?project={self.PROJECT}").status_code, 200
                )
                self._refused(self._area_csv(user))
        self.assertEqual(self._area_csv(self.plain).status_code, 200)

    def test_the_project_roster_and_training_reports_refuse_every_member(self):
        roster = f"/admin/api/projects/{self.PROJECT}/users-grid/members/export.csv"
        for user in (self.plain, self.placed):
            db.session.add(VaUserAccessGrants(
                user_id=user.user_id, role=R.data_manager,
                scope_type=VaAccessScopeTypes.project, project_id=self.PROJECT,
                grant_status=VaStatuses.active,
            ))
        db.session.commit()
        self.assertEqual(self._get(self.plain, roster).status_code, 200)
        self._refused(self._get(self.placed, roster))
        # A stand-in report: a non-member downloads it, a member is refused.
        report = {"session": {"session_code": "S1"}}
        with mock.patch("app.routes.dm_training.report_service") as service:
            service.training_session_report.return_value = report
            service.coders_csv.return_value = service.cases_csv.return_value = "a\r\n"
            for kind in ("coders", "cases"):
                with self.subTest(kind=kind):
                    url = f"/data-management/training/S1/{kind}.csv"
                    self.assertEqual(self._get(self.plain, url).status_code, 200)
                    service.training_session_report.reset_mock()
                    self.assertEqual(self._get(self.placed, url).status_code, 403)
                    service.training_session_report.assert_not_called()

    # -- narrowed ----------------------------------------------------------

    def test_a_placed_member_exports_only_the_placement(self):
        self.assertIn("yg-b", self._get(self.plain, f"{DM}/export.csv").get_data(as_text=True))
        response = self._get(self.placed, f"{DM}/export.csv")
        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        self.assertIn("yg-a", body)
        self.assertNotIn("yg-b", body)
        # The case export lists death-register cases (none here): it opens.
        self.assertEqual(self._get(self.placed, "/api/v1/cases/export.csv").status_code, 200)
        self.assertEqual(self._get(self.placed, "/api/v1/cod-buckets/export.csv?scheme_code=YGX_SCHEME").status_code, 200)
        self.assertEqual(self._area_csv(self.placed).status_code, 200)

    def test_a_placed_members_export_job_keeps_to_the_placement(self):
        """The worker replays @export_required's export mode, so the job's
        CSV narrows like the synchronous one; a mentor DM's job is refused."""
        def job_csv(user):
            self._login(str(user.user_id))
            response, job_id = start_job(lambda: self.client.post(
                "/api/v1/data-management/submissions/export-jobs?kind=data", headers=self._csrf_headers()))
            if response.status_code != 202:
                return response
            self.assertEqual(run_job(job_id), "done")
            status = self.client.get(response.get_json()["status_url"]).get_json()
            return self.client.get(status["download_url"])

        with tempfile.TemporaryDirectory() as tmpdir, mock.patch.dict(self.app.config, APP_DATA=tmpdir):
            self.assertIn("yg-b", job_csv(self.plain).get_data(as_text=True))
            body = job_csv(self.placed).get_data(as_text=True)
            self.assertIn("yg-a", body)
            self.assertNotIn("yg-b", body)
            self._refused(job_csv(self.mentor_dm))

    def test_the_area_csv_never_reuses_the_wider_cached_view(self):
        """JSON then CSV inside the cache TTL, and the reverse: each is its
        own entry, so the CSV keeps to the placement and the JSON stays wide."""
        district, placement = self.d1.unit_code, self.phc_a.unit_code
        for order in (("json", "csv"), ("csv", "json")):
            # conftest stubs the area cache out: a live one, empty per order.
            with self.subTest(order=order), mock.patch.object(area, "cache", SimpleCache()):
                for output in order:
                    url = f"/api/v1/area/summary?project={self.PROJECT}"
                    if output == "json":
                        body = self._get(self.placed, url).get_json()
                        self.assertEqual({row["code"] for row in body["rows"]}, {district})
                    else:
                        response = self._get(self.placed, f"{url}&format=csv")
                        self.assertEqual(response.status_code, 200)
                        rows = {
                            line[1] for line in csv.reader(io.StringIO(response.get_data(as_text=True)))
                            if line and line[0] == "row"
                        }
                        self.assertIn(placement, rows)
                        self.assertNotIn(district, rows)

    def test_the_case_export_supervises_only_through_the_placement(self):
        """A project_pi grant held from before membership confers nothing
        (digitva-yg9j): the export opens only the placement's row."""
        db.session.add(VaUserAccessGrants(
            user_id=self.placed.user_id, role=R.project_pi,
            scope_type=VaAccessScopeTypes.project, project_id=self.PROJECT,
            grant_status=VaStatuses.active,
        ))
        db.session.commit()
        placed_case = self._death(self.phc_a, "YGX-PLACED")
        mentor_case = self._death(self.phc_b, "YGX-MENTOR")
        # Present first: a non-member data manager at D01 reaches both cases.
        self._login(str(self.plain.user_id))
        listed = self.client.get(f"/api/v1/cases?project_id={self.PROJECT}&limit=100").get_json()
        self.assertTrue({placed_case, mentor_case} <= {c["death_id"] for c in listed["cases"]})
        self._login(str(self.placed.user_id))
        listed = self.client.get(f"/api/v1/cases?project_id={self.PROJECT}&limit=100").get_json()
        self.assertIn(placed_case, {c["death_id"] for c in listed["cases"]})

        limiter.reset()
        response = self.client.get(f"/api/v1/cases/export.csv?project_id={self.PROJECT}")
        self.assertEqual(response.status_code, 200, response.get_data(as_text=True)[:300])
        body = response.get_data(as_text=True)
        self.assertIn("YGX-PLACED", body)
        self.assertNotIn("YGX-MENTOR", body)

    def _death(self, unit, unique_id):
        death = VaDeathRegister(
            project_id=self.PROJECT, site_id=self.SITE, org_unit_id=unit.org_unit_id,
            death_number=uuid.uuid4().int % 10**9, unique_id=unique_id,
            deceased_name="Export Case", deceased_sex="female", date_of_death=date(2026, 1, 1),
            registered_by=self.plain.user_id, source="register", status="registered",
        )
        db.session.add(death)
        db.session.commit()
        return str(death.death_id)

    def test_the_dashboard_offers_export_only_to_who_may(self):
        with mock.patch("app.routes.expo_client.export_ready", return_value=False):
            for user, offered in ((self.plain, True), (self.placed, True), (self.mentor_dm, False)):
                with self.subTest(user=user.email):
                    page = self._get(user, "/data-management/")
                    self.assertEqual(page.status_code, 200)
                    self.assertEqual(b"dm-export-dropdown-btn" in page.data, offered)
