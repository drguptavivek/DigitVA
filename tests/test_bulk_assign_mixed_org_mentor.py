"""A bulk assign leaves a mentor-member's in-system grants and PII tier alone (digitva-1bfhj).

One person is both a health-system worker (org-tree, cadre-backed grant) and a
mentoring-institute member (cadreless mentor grant on another unit). Assigning
a further role must not drop either grant, and the grid's PII tier, where the
in-system grant wins, stays what it was.

On HEAD before digitva-1bfhj both tests fail in the setup step
``_apply("data_manager", "own")``: that assign replaced the role and revoked
the mentor grant, so the tests assert the mentor grant survives that step.
"""

import uuid
from datetime import UTC, datetime

import sqlalchemy as sa

from app import db
from app.models import (
    MasOrgUnitWorker,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaProjectMaster,
    VaStatuses,
    VaUserAccessGrants,
    VaUsers,
)
from app.services import mentor_institute_service as mentors
from app.services import organization_service as org
from tests.base import BaseTestCase

R = VaAccessRoles


class BulkAssignMixedOrgMentorTests(BaseTestCase):
    PROJECT = "MIXP01"

    def setUp(self):
        super().setUp()
        now = datetime.now(UTC)
        db.session.add(VaProjectMaster(
            project_id=self.PROJECT, project_code=self.PROJECT, project_name="Mixed PII",
            project_nickname=self.PROJECT, project_status=VaStatuses.active,
            project_registered_at=now, project_updated_at=now, project_structure_mode="organization",
        ))
        db.session.flush()
        org.seed_default_organization(self.PROJECT)
        levels = {lv.level_code: lv for lv in org.list_levels(self.PROJECT)}
        mo = {c.cadre_code: c for c in org.list_cadres(self.PROJECT)}["MO"]
        org.upsert_level_cadre(self.PROJECT, org_level_id=levels["chc"].org_level_id,
                               cadre_id=mo.cadre_id, allowed_roles=["coder", "reviewer", "data_manager"])
        self.dist = org.create_unit(self.PROJECT, org_level_id=levels["district"].org_level_id,
                                    unit_code="MD1", unit_name="Mix D1")
        self.home = org.create_unit(self.PROJECT, org_level_id=levels["chc"].org_level_id,
                                    parent_org_unit_id=self.dist.org_unit_id, unit_code="MC1", unit_name="Mix C1")
        self.other = org.create_unit(self.PROJECT, org_level_id=levels["chc"].org_level_id,
                                     parent_org_unit_id=self.dist.org_unit_id, unit_code="MC2", unit_name="Mix C2")
        self.admin = db.session.get(VaUsers, uuid.UUID(str(self.base_admin_id)))
        self.user = self._get_or_make_user("mix.pii.u1@test.local", "MixPii123")
        db.session.add(MasOrgUnitWorker(
            project_id=self.PROJECT, org_unit_id=self.home.org_unit_id, cadre_id=mo.cadre_id,
            user_id=self.user.user_id, worker_code="MW1", worker_name="MW1", is_active=True,
        ))
        mentors.create_institute("MIX", "Mixed Institute")
        mentors.attach_district("MIX", self.PROJECT, "MD1")
        mentors.add_member("MIX", "mix.pii.u1@test.local")
        # The mentor grant: cadreless, on the unit the worker is not placed at.
        db.session.add(VaUserAccessGrants(
            user_id=self.user.user_id, role=R.data_manager, scope_type=VaAccessScopeTypes.org_unit,
            org_unit_id=self.other.org_unit_id, grant_status=VaStatuses.active, cadre_id=None,
        ))
        db.session.flush()

    def _apply(self, operation, scope_mode="own", **extra):
        payload = {"user_ids": [str(self.user.user_id)], "operation": operation,
                   "scope_mode": scope_mode, **extra}
        result = org.bulk_apply_project_users_grid(self.PROJECT, payload, actor=self.admin)
        db.session.flush()
        return result

    def _active(self):
        rows = db.session.scalars(sa.select(VaUserAccessGrants).where(
            VaUserAccessGrants.user_id == self.user.user_id,
            VaUserAccessGrants.grant_status == VaStatuses.active)).all()
        return {(g.role.value, g.org_unit_id, g.cadre_id is None) for g in rows}

    def _tier(self):
        grid = org.get_project_users_grid(self.PROJECT, self.admin)
        row = next(u for u in grid["users"] if u["user_id"] == str(self.user.user_id))
        return row["pii_status"]["tier"]

    def test_in_system_assign_keeps_the_mentor_grant_and_the_pii_tier(self):
        self._apply("data_manager", "own")  # the in-system, cadre-backed grant at the home unit
        before_grants, before_tier = self._active(), self._tier()
        self.assertIn(("data_manager", self.home.org_unit_id, False), before_grants)
        self.assertIn(("data_manager", self.other.org_unit_id, True), before_grants)  # subject present
        self.assertEqual(before_tier, "full_pii")
        summary, _ = self._apply("coder", "custom", custom_unit_ids=[str(self.other.org_unit_id)])
        self.assertEqual(summary["grants_revoked"], 0)
        self.assertTrue(before_grants <= self._active())
        self.assertEqual(self._tier(), before_tier)

    def test_mentor_unit_assign_keeps_the_in_system_grant(self):
        self._apply("data_manager", "own")
        self.assertIn(("data_manager", self.other.org_unit_id, True), self._active())  # survives the setup step
        summary, _ = self._apply("reviewer", "custom", custom_unit_ids=[str(self.other.org_unit_id)])
        self.assertEqual(summary["grants_revoked"], 0)
        self.assertIn(("data_manager", self.home.org_unit_id, False), self._active())
        self.assertIn(("data_manager", self.other.org_unit_id, True), self._active())
        self.assertEqual(self._tier(), "full_pii")
