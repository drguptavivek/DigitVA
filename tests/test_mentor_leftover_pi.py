"""A member's leftover project_pi confers nothing; nobody but an admin places
or grants themself (owner 2026-11-30, security audit, digitva-yg9j).

docs/policy/access-control-model.md: "A member's leftover project_pi confers
nothing" and "No self-placement". Each refusal is shown next to the same
request succeeding for someone it is not refused to (presence before absence).
"""
import uuid
from datetime import UTC, datetime

import sqlalchemy as sa

from app import db, limiter
from app.models import (
    MapProjectMember,
    MasOrgUnitWorker,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaProjectMaster,
    VaStatuses,
    VaUserAccessGrants,
    VaUsers,
)
from app.services import authz
from app.services import mentor_institute_service as mentors
from app.services import organization_service as org
from tests.base import BaseTestCase

R = VaAccessRoles
P = VaAccessScopeTypes.project
PI_GRANTS = "/admin/api/access-grants"
DM_GRANTS = "/data-management/api/access-grants"


class _RosterFixture:
    """One organization-mode project with a district tree (cadre MO, default
    role coder at district level) and staff holding project-scope grants."""

    PROJECT = None

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        now = datetime.now(UTC)
        db.session.add(VaProjectMaster(
            project_id=cls.PROJECT, project_code=cls.PROJECT, project_name=f"Self {cls.PROJECT}",
            project_nickname=cls.PROJECT, project_status=VaStatuses.active,
            project_registered_at=now, project_updated_at=now, project_structure_mode="organization",
        ))
        db.session.flush()
        org.seed_default_organization(cls.PROJECT)
        level = next(lv for lv in org.list_levels(cls.PROJECT) if lv.level_code == "district")
        cadre = next(c for c in org.list_cadres(cls.PROJECT) if c.cadre_code == "MO")
        org.upsert_level_cadre(
            cls.PROJECT, org_level_id=level.org_level_id, cadre_id=cadre.cadre_id,
            allowed_roles=["coder"], default_roles=["coder"],
        )
        unit = org.create_unit(
            cls.PROJECT, org_level_id=level.org_level_id,
            unit_code=f"{cls.PROJECT}D1", unit_name="District 1",
        )
        cls.cadre_id, cls.unit_id = str(cadre.cadre_id), str(unit.org_unit_id)
        db.session.commit()

    @classmethod
    def _staff(cls, name, role):
        user = cls._make_user(f"{cls.PROJECT.lower()}.{name}@test.local", "Staff123!x")
        db.session.add(VaUserAccessGrants(
            user_id=user.user_id, role=role, scope_type=P, project_id=cls.PROJECT,
            grant_status=VaStatuses.active,
        ))
        return user

    def setUp(self):
        super().setUp()
        limiter.reset()

    def _roster_person(self):
        """An active account on the roster (a membership row), no grant."""
        user = self._make_user(f"{self.PROJECT.lower()}.{uuid.uuid4().hex[:8]}@test.local", "Person123!x")
        db.session.add(MapProjectMember(project_id=self.PROJECT, user_id=user.user_id))
        db.session.commit()
        return user

    def _place(self, user):
        return self.client.post(
            f"/admin/api/organization/{self.PROJECT}/workers",
            json={"org_unit_id": self.unit_id, "cadre_id": self.cadre_id,
                  "worker_name": "Placed Person", "user": str(user.user_id)},
            headers=self._csrf_headers(),
        )

    def _grant_collaborator(self, url, user):
        return self.client.post(
            url,
            json={"user_id": str(user.user_id), "role": "collaborator",
                  "scope_type": "project", "project_id": self.PROJECT},
            headers=self._csrf_headers(),
        )

    def _workers_of(self, user):
        return db.session.scalar(sa.select(sa.func.count()).select_from(MasOrgUnitWorker).where(
            MasOrgUnitWorker.user_id == user.user_id))

    def _collaborator_grants_of(self, user):
        return db.session.scalar(sa.select(sa.func.count()).select_from(VaUserAccessGrants).where(
            VaUserAccessGrants.user_id == user.user_id,
            VaUserAccessGrants.role == R.collaborator,
            VaUserAccessGrants.grant_status == VaStatuses.active,
        ))


class NoSelfPlacementTests(_RosterFixture, BaseTestCase):
    PROJECT = "SLFA01"

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.pi = cls._staff("pi", R.project_pi)
        cls.dm = cls._staff("dm", R.data_manager)
        db.session.commit()

    def test_pi_and_project_dm_place_others_but_not_themselves(self):
        for actor in (self.pi, self.dm):
            with self.subTest(actor=actor.email):
                other = self._roster_person()
                self._login(str(actor.user_id))
                placed = self._place(other)
                self.assertEqual(placed.status_code, 201, placed.get_json())
                self.assertEqual(self._workers_of(other), 1)

                refused = self._place(actor)
                self.assertEqual(refused.status_code, 403, refused.get_json())
                self.assertEqual(refused.get_json()["error"], authz.SELF_REFUSAL)
                self.assertEqual(self._workers_of(actor), 0)

    def test_pi_may_not_edit_their_own_worker_record(self):
        other = self._roster_person()
        self._login(str(self.base_admin_id))
        mine = self._place(self.pi)  # an admin places the PI
        theirs = self._place(other)
        self.assertEqual((mine.status_code, theirs.status_code), (201, 201))
        self._login(str(self.pi.user_id))
        url = f"/admin/api/organization/{self.PROJECT}/workers/"
        edited = self.client.patch(url + theirs.get_json()["worker"]["worker_id"],
                                   json={"worker_name": "Renamed"}, headers=self._csrf_headers())
        self.assertEqual(edited.status_code, 200, edited.get_json())
        refused = self.client.patch(url + mine.get_json()["worker"]["worker_id"],
                                    json={"worker_name": "Renamed"}, headers=self._csrf_headers())
        self.assertEqual(refused.status_code, 403, refused.get_json())
        self.assertEqual(refused.get_json()["error"], authz.SELF_REFUSAL)

    def test_unchanged_own_workers_row_reimports_as_a_no_op(self):
        # Review BLOCK (owner 2026-11-30): an unchanged workbook round-trips for
        # a PI with their own worker record; any change to that row refuses.
        from app.services import org_import_export as io_svc

        self._login(str(self.base_admin_id))
        self.assertEqual(self._place(self.pi).status_code, 201)  # an admin places the PI
        rows = io_svc.export_organization_rows(self.PROJECT)["workers"]
        mine = [r for r in rows if str(r.get("user_email") or "").lower() == self.pi.email.lower()]
        self.assertEqual(len(mine), 1)

        plan = io_svc.import_organization(self.PROJECT, {"workers": rows}, dry_run=False, self_user=self.pi)
        self.assertNotIn(mine[0]["worker_code"], plan.updates["workers"])
        self.assertNotIn(mine[0]["worker_code"], plan.creates["workers"])

        self.assertEqual(plan.errors, [])
        self.assertTrue(plan.applied)

        # import_organization reports row errors in plan.errors and rolls back.
        changed = [dict(r, worker_name="Renamed") if r is mine[0] else r for r in rows]
        refused = io_svc.import_organization(self.PROJECT, {"workers": changed}, dry_run=False, self_user=self.pi)
        self.assertFalse(refused.applied)
        self.assertEqual(len(refused.errors), 1)
        self.assertIn(authz.SELF_REFUSAL, refused.errors[0])
        names = {r["worker_code"]: r["worker_name"] for r in io_svc.export_organization_rows(self.PROJECT)["workers"]}
        self.assertNotEqual(names[mine[0]["worker_code"]], "Renamed")

    def test_deactivate_missing_leaves_the_callers_own_worker_alone(self):
        # Security recheck add-on: deactivating is a self-edit too.
        from app.services import org_import_export as io_svc

        other = self._roster_person()
        self._login(str(self.base_admin_id))
        self.assertEqual(self._place(self.pi).status_code, 201)
        self.assertEqual(self._place(other).status_code, 201)
        rows = io_svc.export_organization_rows(self.PROJECT)["workers"]
        emails = {str(r.get("user_email") or "").lower(): r["worker_code"] for r in rows}
        mine, theirs = emails[self.pi.email.lower()], emails[other.email.lower()]

        # Both rows missing from the sheet: the other worker is deactivated
        # (present first), the caller's own is left as it is.
        kept = [r for r in rows if r["worker_code"] not in (mine, theirs)]
        plan = io_svc.import_organization(
            self.PROJECT, {"workers": kept}, dry_run=False, deactivate_missing=True, self_user=self.pi,
        )
        self.assertIn(theirs, plan.deactivates["workers"])
        self.assertNotIn(mine, plan.deactivates["workers"])
        active = {r["worker_code"]: r["is_active"] for r in io_svc.export_organization_rows(self.PROJECT)["workers"]}
        self.assertTrue(active[mine])
        self.assertFalse(active[theirs])

    def test_admin_places_themself(self):
        self._login(str(self.base_admin_id))
        admin = db.session.get(VaUsers, uuid.UUID(self.base_admin_id))
        response = self._place(admin)
        self.assertEqual(response.status_code, 201, response.get_json())
        self.assertEqual(self._workers_of(admin), 1)

    def test_pi_and_project_dm_grant_others_but_not_themselves(self):
        for actor, url in ((self.pi, PI_GRANTS), (self.dm, DM_GRANTS)):
            with self.subTest(actor=actor.email):
                other = self._roster_person()
                self._login(str(actor.user_id))
                granted = self._grant_collaborator(url, other)
                self.assertIn(granted.status_code, (200, 201), granted.get_json())
                self.assertEqual(self._collaborator_grants_of(other), 1)

                refused = self._grant_collaborator(url, actor)
                self.assertEqual(refused.status_code, 403, refused.get_json())
                self.assertEqual(refused.get_json()["error"], authz.SELF_REFUSAL)
                self.assertEqual(self._collaborator_grants_of(actor), 0)

    def test_can_grant_refuses_any_own_grant_to_a_non_admin_only(self):
        target = authz.GrantTarget(role=R.collaborator, scope_type=P, project_id=self.PROJECT)
        other = self._roster_person()
        for actor in (self.pi, self.dm):
            with self.subTest(actor=actor.email):
                self.assertTrue(authz.can_grant(actor, target, grantee_id=other.user_id))
                decision = authz.can_grant(actor, target, grantee_id=actor.user_id)
                self.assertFalse(decision)
                self.assertIs(decision.reason, authz.Reason.SELF)
        admin = db.session.get(VaUsers, uuid.UUID(self.base_admin_id))
        self.assertTrue(authz.can_grant(admin, target, grantee_id=admin.user_id))

    def test_grant_list_leaves_out_the_actors_own_grants(self):
        other = self._roster_person()
        for user in (self.pi, other):
            db.session.add(VaUserAccessGrants(
                user_id=user.user_id, role=R.collaborator, scope_type=P, project_id=self.PROJECT,
                grant_status=VaStatuses.active,
            ))
        db.session.commit()

        def listed(user):
            return db.session.scalars(sa.select(VaUserAccessGrants.role).where(
                VaUserAccessGrants.user_id == user.user_id,
                VaUserAccessGrants.role == R.collaborator,
                authz.grant_list_filter(self.pi),
            )).all()

        self.assertEqual(listed(other), [R.collaborator])
        self.assertEqual(listed(self.pi), [])


class MentorLeftoverProjectPiTests(_RosterFixture, BaseTestCase):
    PROJECT = "SLFB01"

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.pi = cls._staff("pi", R.project_pi)
        cls.member = cls._staff("member", R.project_pi)
        mentors.create_institute("SLFI", "Leftover PI Institute")
        mentors.add_member("SLFI", cls.member.email)
        db.session.commit()

    def test_a_non_member_project_pi_holds_every_management_power(self):
        resolved = authz.resolve_grants(self.pi)
        self.assertIn("project_pi", authz.role_flags(self.pi))
        self.assertTrue(authz.writer_grants(resolved))
        self.assertTrue(resolved.dm_grants())
        self.assertTrue(self.pi.can_manage_project(self.PROJECT))

    def test_a_members_project_pi_confers_nothing(self):
        resolved = authz.resolve_grants(self.member)
        self.assertTrue(resolved.is_mentor_member)
        self.assertNotIn("project_pi", authz.role_flags(self.member))
        self.assertEqual(authz.writer_grants(resolved), [])
        self.assertEqual(resolved.dm_grants(), ())
        self.assertEqual(resolved.dm_projects(), frozenset())
        self.assertFalse(self.member.is_project_pi())
        self.assertFalse(self.member.can_manage_project(self.PROJECT))
        self.assertEqual(self.member.get_project_pi_projects(), set())

    def test_member_cannot_place_or_grant_anyone(self):
        other = self._roster_person()
        # Present first: the non-member PI places and grants the same person.
        self._login(str(self.pi.user_id))
        self.assertEqual(self._place(other).status_code, 201)
        granted = self._grant_collaborator(PI_GRANTS, other)
        self.assertIn(granted.status_code, (200, 201), granted.get_json())

        another = self._roster_person()
        self._login(str(self.member.user_id))
        for user in (another, self.member):
            with self.subTest(user=user.email):
                self.assertEqual(self._place(user).status_code, 403)
                self.assertEqual(self._workers_of(user), 0)
                self.assertEqual(self._grant_collaborator(PI_GRANTS, user).status_code, 403)
                self.assertEqual(self._collaborator_grants_of(user), 0)

    def test_the_grant_acts_again_once_membership_ends(self):
        other = self._roster_person()
        self._login(str(self.member.user_id))
        self.assertEqual(self._place(other).status_code, 403)

        mentors.remove_member("SLFI", self.member.email)
        db.session.commit()

        resolved = authz.resolve_grants(self.member)
        self.assertFalse(resolved.is_mentor_member)
        self.assertTrue(authz.writer_grants(resolved))
        self.assertIn("project_pi", authz.role_flags(self.member))
        self._login(str(self.member.user_id))
        placed = self._place(other)
        self.assertEqual(placed.status_code, 201, placed.get_json())
        self.assertEqual(self._workers_of(other), 1)

    def test_a_members_project_pi_supervises_nothing(self):
        from app.services.authz.supervision import _covering_grants

        def covering(user):
            selects = _covering_grants(user.user_id, (R.project_pi,), self.PROJECT, None, None)
            return [row for select in selects for row in db.session.execute(select).all()]

        self.assertEqual(len(covering(self.pi)), 1)
        self.assertEqual(covering(self.member), [])
