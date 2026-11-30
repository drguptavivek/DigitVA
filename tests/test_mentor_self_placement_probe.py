"""Probe: can a mentoring member self-escalate through a pre-membership
project_pi grant? (Security audit, owner 2026-11-30: "Prove it, then decide".)

Traced path: the member's leftover project_pi passes POST .../workers
(_guard -> can_manage_project); they create a worker record for their OWN
account with a cadre at a unit; the worker is created before the cadre's
default grants, so check_mentor_grant sees those grants as placement-backed
(Tier 3, PII); the member then exports cases, around "mentors never export".

This test asserts the SAFE outcome. It fails if the escalation is real.
"""
from datetime import UTC, datetime

import sqlalchemy as sa

import tests.test_admin_organization_api as orgapi
from app import db, limiter
from app.models import (
    VaAccessRoles,
    VaAccessScopeTypes,
    VaProjectMaster,
    VaStatuses,
    VaUserAccessGrants,
)
from app.models.mas_languages import MasLanguages
from app.services import organization_service as org
from tests.base import BaseTestCase

R = VaAccessRoles


class MentorSelfPlacementProbe(BaseTestCase):
    PROJECT = "ORGP01"
    # Borrowed helpers (module import, so pytest does not collect that class here).
    _url = orgapi.AdminOrganizationApiTests._url
    _mentoring_fixture = orgapi.AdminOrganizationApiTests._mentoring_fixture

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        now = datetime.now(UTC)
        db.session.add(VaProjectMaster(
            project_id=cls.PROJECT, project_code=cls.PROJECT, project_name="Self placement probe",
            project_nickname="SelfProbe", project_status=VaStatuses.active,
            project_registered_at=now, project_updated_at=now, project_structure_mode="organization",
        ))
        if db.session.get(MasLanguages, "en") is None:
            db.session.add(MasLanguages(language_code="en", language_name="English", is_active=True))
        db.session.commit()

    def _cadre_grants(self, user):
        return db.session.scalars(sa.select(VaUserAccessGrants).where(
            VaUserAccessGrants.user_id == user.user_id,
            VaUserAccessGrants.cadre_id.is_not(None),
            VaUserAccessGrants.grant_status == VaStatuses.active,
        )).all()

    def test_member_with_leftover_project_pi_cannot_place_themself_or_export(self):
        d1, d2, c1, users, _ = self._mentoring_fixture()
        member = users["solo"]
        # A project_pi grant held from before joining (written directly: the
        # mentor guard would refuse a new one).
        db.session.add(VaUserAccessGrants(
            user_id=member.user_id, role=R.project_pi, scope_type=VaAccessScopeTypes.project,
            project_id=self.PROJECT, grant_status=VaStatuses.active,
        ))
        # A signed-in account past the terms gate (first run stopped at
        # 403 terms_required before reaching placement: a vacuous pass).
        member.pw_reset_t_and_c = True
        db.session.commit()
        cadre = {c.cadre_code: c for c in org.list_cadres(self.PROJECT)}["CS"]

        self.assertEqual(self._cadre_grants(member), [])  # no PII grant before

        # The member, acting on their own leftover project_pi, places themself.
        self._login(str(member.user_id))
        res = self.client.post(self._url("/workers"), json={
            "org_unit_id": str(d1.org_unit_id), "cadre_id": str(cadre.cadre_id),
            "worker_name": "Self placed", "user": str(member.user_id),
        }, headers=self._csrf_headers())
        db.session.expire_all()
        gained = self._cadre_grants(member)
        # Where the chain stopped (read with pytest -s): the probe's evidence.
        print(f"PROBE self-placement status={res.status_code} body={res.get_json()} cadre_grants={len(gained)}")
        # The request must reach the placement code for the probe to mean anything.
        self.assertNotEqual((res.get_json() or {}).get("code"), "terms_required")
        # SAFE: the self-placement is refused, or at least yields no PII grant.
        self.assertFalse(
            res.status_code == 201 and gained,
            f"self-placement went through: status={res.status_code} "
            f"cadre_grants={[(g.role.value, str(g.org_unit_id)) for g in gained]}",
        )

        # SAFE: the member still cannot export cases.
        limiter.reset()
        export = self.client.get("/api/v1/cases/export.csv")
        self.assertEqual(export.status_code, 403, export.get_data(as_text=True)[:300])
