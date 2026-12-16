"""Worker panel unit sync: one tick list per role, writes only on ticks (digitva-v84xl)."""

import uuid
from datetime import UTC, datetime

from app import db
from app.models import (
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


class WorkerUnitScopeReproTests(BaseTestCase):
    PROJECT = "WUSR01"

    def setUp(self):
        super().setUp()
        now = datetime.now(UTC)
        db.session.add(VaProjectMaster(
            project_id=self.PROJECT, project_code=self.PROJECT, project_name="Worker unit scope",
            project_nickname=self.PROJECT, project_status=VaStatuses.active,
            project_registered_at=now, project_updated_at=now, project_structure_mode="organization",
        ))
        db.session.flush()
        org.seed_default_organization(self.PROJECT)
        levels = {lv.level_code: lv for lv in org.list_levels(self.PROJECT)}
        self.mo = {c.cadre_code: c for c in org.list_cadres(self.PROJECT)}["MO"]
        org.upsert_level_cadre(self.PROJECT, org_level_id=levels["chc"].org_level_id, cadre_id=self.mo.cadre_id,
                               allowed_roles=["coder", "reviewer", "coding_tester", "interview_supervisor"],
                               default_roles=[])
        self.dist = org.create_unit(self.PROJECT, org_level_id=levels["district"].org_level_id,
                                    unit_code="WD1", unit_name="W D1")
        self.a, self.b, self.c = (
            org.create_unit(self.PROJECT, org_level_id=levels["chc"].org_level_id,
                            parent_org_unit_id=self.dist.org_unit_id, unit_code=f"WC{i}", unit_name=f"W C{i}")
            for i in (1, 2, 3)
        )
        self.admin = db.session.get(VaUsers, uuid.UUID(str(self.base_admin_id)))
        self.user = self._get_or_make_user("wus.u1@test.local", "WusUser123")
        self.worker = org.create_worker(self.PROJECT, org_unit_id=self.a.org_unit_id, cadre_id=self.mo.cadre_id,
                                        worker_name="WUS One", user=str(self.user.user_id))
        db.session.flush()

    def _grant(self, role, unit, cadre_id="worker"):
        g = VaUserAccessGrants(
            user_id=self.user.user_id, role=role, scope_type=VaAccessScopeTypes.org_unit,
            org_unit_id=unit.org_unit_id, grant_status=VaStatuses.active,
            cadre_id=self.mo.cadre_id if cadre_id == "worker" else cadre_id,
        )
        db.session.add(g)
        db.session.flush()
        return g

    def _row(self):
        return next(w for w in org.list_workers(self.PROJECT) if w["worker_id"] == str(self.worker.worker_id))

    def _active(self):
        return sorted(
            (g.role.value, g.org_unit_id == self.a.org_unit_id and "A" or g.org_unit_id == self.b.org_unit_id
             and "B" or "C", g.cadre_id is not None)
            for g in db.session.query(VaUserAccessGrants).filter_by(user_id=self.user.user_id,
                                                                     grant_status=VaStatuses.active)
        )

    @staticmethod
    def _ch(add=(), remove=()):
        return {"add": [str(u.org_unit_id) for u in add], "remove": [str(u.org_unit_id) for u in remove]}

    def _sync(self, coding=None, supervision=None):
        changed = org.sync_worker_unit_scope_grants(
            self.PROJECT, self.worker, coding_unit_changes=coding,
            supervision_unit_changes=supervision, actor=self.admin)
        db.session.flush()
        return changed

    def _round_trip(self):
        """A panel save with no tick changed: it loads the row and sends the empty diff."""
        row = self._row()
        self.assertIn("coding_unit_ids_by_role", row)
        return self._sync(coding={r: self._ch() for r in row["coding_unit_ids_by_role"]},
                          supervision=self._ch())

    def _snapshot(self):
        return sorted(
            (str(g.grant_id), g.role.value, str(g.org_unit_id), g.grant_status.value, str(g.cadre_id))
            for g in db.session.query(VaUserAccessGrants).filter_by(user_id=self.user.user_id)
        )

    def test_unchanged_save_with_roles_at_different_units_changes_nothing(self):
        self._grant(R.coder, self.a)
        self._grant(R.reviewer, self.b)
        row = self._row()
        self.assertEqual(row["coding_unit_ids_by_role"]["coder"], [str(self.a.org_unit_id)])  # subject present
        self.assertEqual(row["coding_unit_ids_by_role"]["reviewer"], [str(self.b.org_unit_id)])
        before = self._snapshot()
        self.assertEqual(self._round_trip(), [])
        self.assertEqual(self._snapshot(), before)

    def test_untick_drops_only_that_role_at_that_unit(self):
        self._grant(R.coder, self.a)
        self._grant(R.reviewer, self.a)
        self._grant(R.coder, self.b)
        changed = self._sync(coding={"coder": self._ch(remove=[self.a])})
        self.assertEqual([(g["role"], a) for g, a in changed], [("coder", "grant_revoked")])
        self.assertEqual(self._active(), [("coder", "B", True), ("reviewer", "A", True)])

    def test_tick_creates_only_that_role(self):
        self._grant(R.coder, self.a)
        changed = self._sync(coding={"reviewer": self._ch(add=[self.b])})
        self.assertEqual([(g["role"], a) for g, a in changed], [("reviewer", "grant_created")])
        self.assertEqual(self._active(), [("coder", "A", True), ("reviewer", "B", True)])

    def test_grant_added_after_load_survives_a_save_that_did_not_untick_it(self):
        self._grant(R.coder, self.a)
        loaded = self._row()["coding_unit_ids_by_role"]["coder"]
        self._grant(R.coder, self.c)  # added by someone else after the panel loaded
        self.assertEqual(loaded, [str(self.a.org_unit_id)])
        changed = self._sync(coding={"coder": self._ch(add=[self.b])})
        self.assertEqual([(g["role"], a) for g, a in changed], [("coder", "grant_created")])
        self.assertEqual(self._active(), [("coder", "A", True), ("coder", "B", True), ("coder", "C", True)])

    def test_remove_of_unit_with_no_active_grant_is_a_noop(self):
        self._grant(R.reviewer, self.b)
        before = self._snapshot()
        self.assertEqual(self._sync(coding={"coder": self._ch(remove=[self.b, self.c])}), [])
        self.assertEqual(self._snapshot(), before)

    def test_unit_in_both_lists_refused(self):
        with self.assertRaises(org.OrganizationError):
            self._sync(coding={"coder": self._ch(add=[self.a], remove=[self.a])})
        self.assertEqual(self._active(), [])

    def test_no_tick_no_grant_for_worker_without_coding_grants(self):
        self.assertEqual(self._row()["coding_unit_ids_by_role"]["coder"], [])  # subject present, empty
        self.assertEqual(self._sync(coding={"coder": self._ch()}), [])
        self.assertEqual(self._active(), [])

    def test_non_coding_role_key_refused(self):
        with self.assertRaises(org.OrganizationError):
            self._sync(coding={"data_manager": self._ch(add=[self.a])})

    def test_unit_off_the_workers_level_refused(self):
        with self.assertRaises(org.OrganizationError):
            self._sync(coding={"coder": self._ch(add=[self.dist])})

    def test_mixed_worker_and_mentor_member(self):
        mentors.create_institute("WUS", "WUS Institute")
        mentors.attach_district("WUS", self.PROJECT, "WD1")
        mentors.add_member("WUS", "wus.u1@test.local")
        self._grant(R.coder, self.a)
        mentor = self._grant(R.coder, self.b, cadre_id=None)  # cadreless mentor grant on a same-level unit
        row = self._row()
        self.assertEqual(row["coding_unit_ids_by_role"]["coder"], [str(self.a.org_unit_id)])
        self.assertNotIn(str(self.b.org_unit_id), row["coding_unit_ids"])
        self.assertIn("coder", row["active_roles"])
        before = self._snapshot()
        self.assertEqual(self._round_trip(), [])
        self.assertEqual(self._snapshot(), before)
        # Removing or adding the mentor grant's unit neither drops nor re-cadres it.
        self.assertEqual(self._sync(coding={"coder": self._ch(remove=[self.b])}), [])
        self.assertEqual(self._sync(coding={"coder": self._ch(add=[self.b])}), [])
        self.assertIsNone(db.session.get(VaUserAccessGrants, mentor.grant_id).cadre_id)
        self.assertEqual(self._active(), [("coder", "A", True), ("coder", "B", False)])
        # Unticking the worker's own grant leaves the mentor grant alone.
        self._sync(coding={"coder": self._ch(remove=[self.a])})
        self.assertEqual(self._active(), [("coder", "B", False)])

    # --- malformed payloads, mentor rows, authz, reactivation, routes -------------

    def test_malformed_changes_refused(self):
        a = str(self.a.org_unit_id)
        for bad in (
            dict(coding={"coder": ["x"]}),
            dict(coding={"coder": {"add": a}}),
            dict(coding={"coder": {"remove": {"k": a}}}),
            dict(coding=[a]),
            dict(coding="coder"),
            dict(supervision=[a]),
            dict(supervision={"add": "x"}),
        ):
            with self.subTest(bad=bad), self.assertRaises(org.OrganizationError):
                self._sync(**bad)
        self.assertEqual(self._active(), [])

    def test_add_over_inactive_mentor_grant_refused_and_row_unchanged(self):
        mentor = self._grant(R.coder, self.b, cadre_id=None)
        mentor.grant_status = VaStatuses.deactive
        db.session.flush()
        with self.assertRaises(org.OrganizationError) as cm:
            self._sync(coding={"coder": self._ch(add=[self.b])})
        self.assertIn("Mentoring institutes or the users grid", str(cm.exception))
        g = db.session.get(VaUserAccessGrants, mentor.grant_id)
        self.assertEqual((g.grant_status, g.cadre_id), (VaStatuses.deactive, None))

    def test_add_reactivates_revoked_cadred_grant_with_workers_cadre(self):
        other = {c.cadre_code: c for c in org.list_cadres(self.PROJECT)}["SN"]
        g = self._grant(R.coder, self.b, cadre_id=other.cadre_id)
        g.grant_status = VaStatuses.deactive
        db.session.flush()
        changed = self._sync(coding={"coder": self._ch(add=[self.b])})
        self.assertEqual([(c["role"], a) for c, a in changed], [("coder", "grant_reactivated")])
        g = db.session.get(VaUserAccessGrants, g.grant_id)
        self.assertEqual((g.grant_status, g.cadre_id), (VaStatuses.active, self.mo.cadre_id))

    def test_actor_without_scope_refused_on_add_and_remove(self):
        incharge = self._get_or_make_user("wus.incharge@test.local", "WusIncharge123")
        db.session.add(VaUserAccessGrants(
            user_id=incharge.user_id, role=R.site_pi, scope_type=VaAccessScopeTypes.org_unit,
            org_unit_id=self.a.org_unit_id, grant_status=VaStatuses.active, cadre_id=self.mo.cadre_id,
        ))
        g = self._grant(R.coder, self.b)
        db.session.flush()

        def run(**kw):
            return org.sync_worker_unit_scope_grants(self.PROJECT, self.worker, actor=incharge, **kw)

        # Covered unit: allowed (subject present), so the refusals below are about scope.
        self.assertEqual([a for _, a in run(coding_unit_changes={"coder": self._ch(add=[self.a])})],
                         ["grant_created"])
        with self.assertRaises(org.OrganizationError) as cm:
            run(coding_unit_changes={"reviewer": self._ch(add=[self.c])})
        self.assertIn("not permitted", str(cm.exception))
        with self.assertRaises(org.OrganizationError) as cm:
            run(coding_unit_changes={"coder": self._ch(remove=[self.b])})
        self.assertIn("not permitted", str(cm.exception))
        self.assertEqual(db.session.get(VaUserAccessGrants, g.grant_id).grant_status, VaStatuses.active)
        self.assertNotIn(("reviewer", "C", True), self._active())

    def _url(self):
        return f"/admin/api/organization/{self.PROJECT}/workers/{self.worker.worker_id}"

    def _patch(self, body):
        self._login(str(self.base_admin_id))
        return self.client.patch(self._url(), json=body, headers=self._csrf_headers())

    def test_malformed_changes_are_400_not_500_through_the_route(self):
        db.session.commit()
        for body in ({"coding_unit_changes": ["x"]}, {"supervision_unit_changes": "x"},
                     {"coding_unit_changes": {"coder": {"add": "x"}}}):
            with self.subTest(body=body):
                self.assertEqual(self._patch(body).status_code, 400)

    def test_old_keys_get_reload_message_on_update_and_create(self):
        db.session.commit()
        for key in ("coding_unit_ids", "supervision_unit_ids"):
            resp = self._patch({key: [str(self.a.org_unit_id)]})
            self.assertEqual(resp.status_code, 400)
            self.assertEqual(resp.get_json()["error"], "This page is out of date; reload it.")
        resp = self.client.post(
            f"/admin/api/organization/{self.PROJECT}/workers",
            json={"org_unit_id": str(self.a.org_unit_id), "cadre_id": str(self.mo.cadre_id),
                  "worker_name": "Old Keys", "coding_unit_ids": [str(self.a.org_unit_id)]},
            headers=self._csrf_headers(),
        )
        self.assertEqual(resp.status_code, 400)
        self.assertEqual(resp.get_json()["error"], "This page is out of date; reload it.")

    def test_relink_and_unit_changes_in_one_save_refused(self):
        self._get_or_make_user("wus.other@test.local", "WusOther123")
        db.session.commit()
        resp = self._patch({"user": "wus.other@test.local",
                            "coding_unit_changes": {"coder": self._ch(add=[self.b])}})
        self.assertEqual(resp.status_code, 400)
        self.assertIn("placement or unit ticks in separate saves", resp.get_json()["error"])
        self.assertEqual(self._active(), [])

    def test_project_scope_data_manager_cannot_send_unit_changes(self):
        dm = self._get_or_make_user("wus.dm@test.local", "WusDm123")
        db.session.add(VaUserAccessGrants(
            user_id=dm.user_id, role=R.data_manager, scope_type=VaAccessScopeTypes.project,
            project_id=self.PROJECT, grant_status=VaStatuses.active,
        ))
        db.session.commit()
        self._login(str(dm.user_id))
        resp = self.client.patch(self._url(), json={"coding_unit_changes": {"coder": self._ch(add=[self.b])}},
                                 headers=self._csrf_headers())
        self.assertEqual(resp.status_code, 403, resp.get_json())
        self.assertEqual(self._active(), [])
