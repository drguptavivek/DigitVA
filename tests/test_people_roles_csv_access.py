"""People & roles CSV is open to an admin, the project PI and an acting data
manager only (owner 2026-11-30, digitva-yg9j; access-control-model.md). The
JSON endpoint stays open to any grant holder. Tree CSC001: D01 > C01 > P01, P02.
"""
from app import db
from app.models import MasOrgUnitWorker, VaAccessRoles
from app.services import mentor_institute_service as mentors
from tests.test_people_roles import PeopleRolesBase

R = VaAccessRoles


class PeopleRolesCsvAccessTests(PeopleRolesBase):
    def _csv(self, user):
        self._login(str(user.user_id))
        return self.client.get(f"/api/v1/projects/{self.PROJECT}/people-roles.csv")

    def _member_dm(self, key, *, backed):
        """A mentoring-institute member's data_manager grant at D01; with a
        cadre and a placed worker record it is worker-backed, else view-only."""
        user = self._grant(key, R.data_manager, self.d1, "SMO" if backed else None)
        if not hasattr(self, "_institute"):
            self._institute = mentors.create_institute("CSVI", "Csv Institute")
        mentors.add_member("CSVI", user.email)
        if backed:
            db.session.add(MasOrgUnitWorker(
                project_id=self.PROJECT, org_unit_id=self.d1.org_unit_id,
                cadre_id=self.cadre["SMO"].cadre_id, worker_code="CSVW", worker_name="Csv Worker",
                user_id=user.user_id,
            ))
            db.session.commit()
        return user

    # -- allowed -----------------------------------------------------------

    def test_admin_pi_and_data_managers_get_the_csv(self):
        self._team()
        cases = {
            "admin": self.base_admin_user,
            "project_pi": self.pi,
            "project_dm": self._grant("pdm", R.data_manager, project_scope=True),
            "unit_dm": self.smo,
            "in_charge": self.cs,
        }
        for label, user in cases.items():
            with self.subTest(label):
                response = self._csv(user)
                self.assertEqual(response.status_code, 200)
                self.assertTrue(response.mimetype.startswith("text/csv"))

    def test_worker_backed_member_data_manager_gets_the_csv(self):
        self._team()
        self.assertEqual(self._csv(self._member_dm("csv_backed", backed=True)).status_code, 200)

    # -- refused -----------------------------------------------------------

    def test_other_roles_and_view_only_member_are_refused(self):
        self._team()
        view_only = self._member_dm("csv_view", backed=False)
        cases = {
            "coder": self.coder1,
            "reviewer": self._grant("rev", R.reviewer, self.p1),
            "collaborator": self._grant("collab", R.collaborator, self.p1),
            "view_only_member_dm": view_only,
        }
        for label, user in cases.items():
            with self.subTest(label):
                self._login(str(user.user_id))
                self.assertEqual(self.client.get(f"/api/v1/projects/{self.PROJECT}/people-roles").status_code, 200)
                response = self.client.get(f"/api/v1/projects/{self.PROJECT}/people-roles.csv")
                self.assertEqual(response.status_code, 403)
                self.assertEqual(response.get_json()["code"], "forbidden")

    # -- a member who kept a project_pi grant from before joining ----------
    # Security audit F1/F2 (owner 2026-11-30, "close both"): mentors never
    # export, so that project_pi opens neither the people CSV nor the
    # organization workbook; a non-member project_pi still does.

    def _member_pi(self):
        user = self._grant("mpi", R.project_pi, project_scope=True)
        if not hasattr(self, "_institute"):
            self._institute = mentors.create_institute("CSVI", "Csv Institute")
        mentors.add_member("CSVI", user.email)
        return user

    def _workbook(self, user, path="export.xlsx"):
        self._login(str(user.user_id))
        return self.client.get(f"/admin/api/organization/{self.PROJECT}/{path}")

    def test_non_member_project_pi_keeps_the_workbook(self):
        self._team()
        response = self._workbook(self.pi)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self._workbook(self.pi, "export/workers.csv").status_code, 200)

    def test_member_with_pre_membership_project_pi_exports_nothing(self):
        self._team()
        self.assertEqual(self._csv(self.pi).status_code, 200)  # the non-member PI does
        member_pi = self._member_pi()
        # Under the leftover-project_pi rule (B) the grant confers nothing, so
        # the member holds no grant in the project: the CSV answers the same
        # 404 as any outsider (no project-existence leak), not a 403.
        csv_refused = self._csv(member_pi)
        self.assertEqual(csv_refused.status_code, 404)
        self.assertEqual(csv_refused.get_json()["code"], "not_found")
        for path in ("export.xlsx", "export/workers.csv"):
            with self.subTest(path):
                refused = self._workbook(member_pi, path)
                self.assertEqual(refused.status_code, 403)
                # The export gate refused it, not role_required.
                self.assertEqual(refused.get_json()["code"], "export_forbidden")
