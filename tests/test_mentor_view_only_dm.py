"""A mentoring-institute member's own data_manager grant is view-only.

Owner 2026-11-30 (digitva-yg9j; docs/policy/access-control-model.md): a
member's data_manager grant that their worker record does not back
(``Grant.worker_backed``) keeps what a data manager sees and loses every
data-manager action. A worker-backed data_manager grant, and every
non-member's, keeps every power. Tree CSC001: D01 > C01 > P01, P02.
"""
import dataclasses
from types import SimpleNamespace
from unittest import mock

import sqlalchemy as sa

from app import db, limiter
from app.models import (
    MasOrgUnitWorker,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaStatuses,
    VaSubmissions,
    VaSubmissionWorkflow,
    VaUserAccessGrants,
)
from app.services import authz
from app.services import mentor_institute_service as mentors
from app.services import organization_service as org
from app.services.authz import Action, GrantTarget, can, scope_filter
from app.services.authz.grants import Grant
from app.services.authz.supervision import dm_shaped_grant, supervising_grant
from app.services.bundle_ingest_service import may_upload_for
from app.services.data_management_service import dm_grant_scope
from tests.base import BaseTestCase
from tests.test_unit_scoped_dm_tester import UnitScopeFixture

R = VaAccessRoles
_U = VaAccessScopeTypes.org_unit


class MentorViewOnlyDataManagerTests(UnitScopeFixture, BaseTestCase):
    def setUp(self):
        super().setUp()
        _, self.d1, self.chc, self.phc_a, self.phc_b = self._tree()
        self._sub("yg-in", unit=self.phc_a)
        self._sub("yg-unrouted")
        mentors.create_institute("YGI", "View Only Institute")
        mentors.attach_district("YGI", self.PROJECT, "D01")
        self.cadre = org.list_cadres(self.PROJECT)[0]
        self.view_only = self._member("yg.mentor.view@test.local")
        self.backed = self._member("yg.mentor.backed@test.local", backed=True)
        self.plain = self._user_with("yg.plain.dm@test.local", R.data_manager, self.d1)

    def _member(self, email, *, backed=False):
        user = self._get_or_make_user(email, "UnitScope123")
        mentors.add_member("YGI", email)
        if backed:
            db.session.add(MasOrgUnitWorker(
                project_id=self.PROJECT, org_unit_id=self.d1.org_unit_id,
                cadre_id=self.cadre.cadre_id, worker_code="YGW", worker_name="Backed Worker",
                user_id=user.user_id,
            ))
        db.session.add(VaUserAccessGrants(
            user_id=user.user_id, role=R.data_manager, scope_type=_U,
            org_unit_id=self.d1.org_unit_id, grant_status=VaStatuses.active,
            cadre_id=self.cadre.cadre_id if backed else None,
        ))
        db.session.commit()
        return user

    def _lists(self, user, sid):
        return bool(db.session.scalar(sa.select(sa.exists().where(
            VaSubmissions.va_sid == sid, scope_filter(user, Action.LIST_DATA),
        ))))

    # -- the grant itself --------------------------------------------------

    def test_only_the_cadreless_member_grant_is_view_only(self):
        for user, view_only in ((self.view_only, True), (self.backed, False), (self.plain, False)):
            with self.subTest(user=user.email):
                g = authz.resolve_grants(user)
                (dm,) = g.of((R.data_manager,))
                self.assertEqual(g.is_view_only_dm(dm), view_only)
                self.assertEqual(g.dm_view_grants(), (dm,))
                self.assertEqual(g.dm_grants(), () if view_only else (dm,))

    # -- what it keeps -----------------------------------------------------

    def test_view_only_member_sees_what_a_data_manager_sees(self):
        user = self.view_only
        self.assertTrue(can(user, Action.VIEW, "yg-in"))
        self.assertTrue(self._lists(user, "yg-in"))
        # Dashboards, KPIs and the grid read this scope.
        self.assertEqual(dm_grant_scope(user).unit_grant_ids, frozenset({self.d1.org_unit_id}))
        self._login(str(user.user_id))
        response = self.client.get("/api/v1/mentor/districts")
        self.assertEqual(response.status_code, 200, response.get_json())
        districts = {d["district_id"]: d for d in response.get_json()["districts"]}
        self.assertIn(str(self.d1.org_unit_id), districts)

    # -- what it loses -----------------------------------------------------

    def test_view_only_member_takes_no_data_manager_action(self):
        # Present first: the same grant shape acts for a non-member.
        for user in (self.plain, self.backed):
            with self.subTest(user=user.email):
                self.assertTrue(can(user, Action.TRIAGE, "yg-in"))
                self.assertTrue(can(user, Action.SYNC_SUBMISSION, "yg-in"))
                self.assertTrue(can(user, Action.ROUTE_PIN, "yg-in"))
                self.assertTrue(can(user, Action.ROUTE_PIN, ("unit", self.phc_a.org_unit_id)))
                self.assertTrue(can(user, Action.LIST_UNROUTED, self.PROJECT))
                self.assertTrue(can(user, Action.ROUTE_PIN, "yg-unrouted"))
                self.assertTrue(authz.writer_grants(authz.resolve_grants(user)))
                self.assertTrue(can_grant_coder(user, self.phc_a))
                self.assertTrue(may_upload_for(user, self.PROJECT))
        user = self.view_only
        self.assertFalse(can(user, Action.TRIAGE, "yg-in"))
        self.assertFalse(can(user, Action.SYNC_SUBMISSION, "yg-in"))
        self.assertFalse(can(user, Action.ROUTE_PIN, "yg-in"))
        self.assertFalse(can(user, Action.ROUTE_PIN, ("unit", self.phc_a.org_unit_id)))
        self.assertFalse(can(user, Action.LIST_UNROUTED, self.PROJECT))
        self.assertFalse(can(user, Action.ROUTE_PIN, "yg-unrouted"))
        self.assertEqual(authz.writer_grants(authz.resolve_grants(user)), [])
        for role in (R.coder, R.interviewer, R.collaborator, R.data_manager):
            with self.subTest(role=role):
                self.assertFalse(can_grant_coder(user, self.phc_b, role=role))
        self.assertFalse(may_upload_for(user, self.PROJECT))
        self.assertFalse(dm_grant_scope(user, acting=True))

    def test_view_only_member_finds_no_accounts(self):
        # Present first: a non-member district data manager finds the mentor.
        self._login(str(self.plain.user_id))
        found = self.client.get("/data-management/api/users?query=yg.mentor.backed").get_json()
        self.assertEqual([u["email"] for u in found["users"]], ["yg.mentor.backed@test.local"])
        detail = self.client.get(f"/data-management/api/users/{self.backed.user_id}")
        self.assertEqual(detail.status_code, 200)

        self._login(str(self.view_only.user_id))
        found = self.client.get("/data-management/api/users?query=yg.mentor.backed").get_json()
        self.assertEqual(found["users"], [])
        detail = self.client.get(f"/data-management/api/users/{self.backed.user_id}")
        self.assertEqual(detail.status_code, 404)
        lookup = self.client.get("/data-management/api/users/lookup?value=yg.plain.dm@test.local")
        self.assertEqual(lookup.status_code, 403)

    def test_view_only_member_supervises_no_intake(self):
        case = SimpleNamespace(project_id=self.PROJECT, site_id=self.SITE,
                               org_unit_id=self.phc_a.org_unit_id)
        for user in (self.plain, self.backed):
            with self.subTest(user=user.email):
                self.assertIsNotNone(supervising_grant(user.user_id, case))
                self.assertIsNotNone(dm_shaped_grant(user.user_id, case))
        self.assertIsNone(supervising_grant(self.view_only.user_id, case))
        self.assertIsNone(dm_shaped_grant(self.view_only.user_id, case))

    def test_view_only_member_opens_the_grid_and_the_read_only_case_view(self):
        from unittest import mock

        from tests.routes.test_data_manager_dashboard import DataManagerDashboardTests

        DataManagerDashboardTests._create_analytics_mvs(self, "ix_test_yg9j_pages")
        # Present first: a non-member data manager gets the data-manager view.
        self._login(str(self.plain.user_id))
        self.assertEqual(self.client.get("/data-management/view/yg-in").status_code, 200)

        self._login(str(self.view_only.user_id))
        with mock.patch("app.routes.expo_client.export_ready", return_value=False):
            page = self.client.get("/data-management/")
        self.assertEqual(page.status_code, 200)
        self.assertIn(b'viewOnly: true', page.data)
        self.assertEqual(self.client.get("/coding/area/yg-in").status_code, 200)
        self.assertEqual(self.client.get("/data-management/view/yg-in").status_code, 403)

    def test_view_only_member_retracts_no_one_elses_note(self):
        from app.models import VaCoderFeedbackNote

        def note():
            row = VaCoderFeedbackNote(
                va_sid="yg-in", coder_user_id=self.plain.user_id, author_user_id=self.plain.user_id,
                author_basis="data_manager", project_id=self.PROJECT,
                org_unit_id=self.d1.org_unit_id, body="Check the history.",
            )
            db.session.add(row)
            db.session.commit()
            return row.note_id

        def retract(user, note_id):
            self._login(str(user.user_id))
            return self.client.post(f"/api/v1/mentor/notes/{note_id}/retract",
                                    headers=self._csrf_headers()).status_code

        self.assertEqual(retract(self.backed, note()), 200)
        self.assertEqual(retract(self.view_only, note()), 404)

    def test_view_only_member_configures_nothing(self):
        from app.services.identifier_type_service import IdentifierTypeError, configuring_role

        def project_dm(user):
            db.session.add(VaUserAccessGrants(
                user_id=user.user_id, role=R.data_manager,
                scope_type=VaAccessScopeTypes.project, project_id=self.PROJECT,
                grant_status=VaStatuses.active,
            ))
            db.session.commit()

        project_dm(self.plain)
        self.assertEqual(configuring_role(self.plain, self.PROJECT), R.data_manager.value)
        project_dm(self.view_only)
        with self.assertRaises(IdentifierTypeError) as refused:
            configuring_role(self.view_only, self.PROJECT)
        self.assertEqual(refused.exception.status, 403)

    # -- over HTTP: a plain data manager acts, the view-only member is refused

    def _post(self, user, url, body=None):
        limiter.reset()
        self._login(str(user.user_id))
        return self.client.post(url, json=body if body is not None else {}, headers=self._csrf_headers())

    def _state(self, sid, state=None):
        row = db.session.scalar(sa.select(VaSubmissionWorkflow).where(VaSubmissionWorkflow.va_sid == sid))
        if state is not None:
            row.workflow_state = state
            db.session.commit()
        db.session.refresh(row)
        return row.workflow_state

    def test_http_screening_pass_refuses_the_view_only_member(self):
        self._sub("yg-screen", unit=self.phc_a)
        url = "/api/v1/data-management/submissions/{}/screening-pass"
        self._state("yg-in", "screening_pending")
        self.assertEqual(self._post(self.plain, url.format("yg-in")).status_code, 200)
        self._state("yg-screen", "screening_pending")
        self.assertEqual(self._post(self.view_only, url.format("yg-screen")).status_code, 403)
        self.assertEqual(self._state("yg-screen"), "screening_pending")

    def test_http_submission_sync_refuses_the_view_only_member(self):
        url = "/api/v1/data-management/submissions/yg-in/sync"
        with mock.patch("app.tasks.sync_tasks.run_single_submission_sync.delay") as delay:
            delay.return_value.id = "task-yg9j"
            self.assertEqual(self._post(self.plain, url).status_code, 202)
            delay.reset_mock()
            self.assertEqual(self._post(self.view_only, url).status_code, 403)
            delay.assert_not_called()

    def test_http_org_unit_pin_refuses_the_view_only_member(self):
        self._sub("yg-pin", unit=self.phc_a)
        url = "/api/v1/data-management/submissions/{}/org-unit"
        body = {"org_unit_id": str(self.phc_b.org_unit_id)}
        self.assertEqual(self._post(self.plain, url.format("yg-in"), body).status_code, 200)
        self.assertEqual(self._post(self.view_only, url.format("yg-pin"), body).status_code, 403)
        db.session.expire_all()
        self.assertEqual(db.session.get(VaSubmissions, "yg-pin").org_unit_id, self.phc_a.org_unit_id)

    def test_http_grant_create_refuses_the_view_only_member(self):
        mo = next(c for c in org.list_cadres(self.PROJECT) if c.cadre_code == "MO")

        def create(actor, email):
            target = self._get_or_make_user(email, "UnitScope123")
            return self._post(actor, "/data-management/api/access-grants", {
                "user_id": str(target.user_id), "role": "coder", "scope_type": "org_unit",
                "org_unit_id": str(self.phc_b.org_unit_id), "cadre_id": str(mo.cadre_id),
            })

        made = create(self.plain, "yg.target.plain@test.local")
        self.assertEqual(made.status_code, 201, made.get_json())
        self.assertEqual(create(self.view_only, "yg.target.mentor@test.local").status_code, 403)

    def test_http_refreshes_refuse_the_view_only_member(self):
        with (
            mock.patch("app.routes.api.analytics.refresh_submission_analytics_mv") as analytics_mv,
            mock.patch("app.services.submission_analytics_mv.refresh_submission_analytics_mv") as kpi_mv,
        ):
            for url, mv, allowed in (
                ("/api/v1/analytics/mv/refresh", analytics_mv, 200),
                ("/api/v1/analytics/dm-kpi/refresh", kpi_mv, 200),
                ("/api/v1/analytics/dm-kpi/cache/bust", None, 200),
            ):
                with self.subTest(url=url):
                    self.assertEqual(self._post(self.plain, url).status_code, allowed)
                    if mv is not None:
                        mv.assert_called_once()
                        mv.reset_mock()
                    self.assertEqual(self._post(self.view_only, url).status_code, 403)
                    if mv is not None:
                        mv.assert_not_called()

    def test_http_unrouted_queue_is_hidden_from_the_view_only_member(self):
        # Owner 2026-11-30 ("keep it hidden"). Present first: a non-member DM sees it.
        url = "/api/v1/data-management/submissions/unrouted?include=unrouted"
        self._login(str(self.plain.user_id))
        shown = self.client.get(url)
        self.assertEqual(shown.status_code, 200)
        self.assertIn("yg-unrouted", shown.get_data(as_text=True))
        self._login(str(self.view_only.user_id))
        hidden = self.client.get(url)
        self.assertIn(hidden.status_code, (200, 403))
        self.assertNotIn("yg-unrouted", hidden.get_data(as_text=True))

    def test_a_plain_data_manager_does_not_open_the_coding_area_view(self):
        # Present first: the view-only member opens it (and VIEW reaches it).
        self._login(str(self.view_only.user_id))
        self.assertEqual(self.client.get("/coding/area/yg-in").status_code, 200)
        self.assertTrue(can(self.plain, Action.VIEW, "yg-in"))
        self._login(str(self.plain.user_id))
        self.assertEqual(self.client.get("/coding/area/yg-in").status_code, 403)

    def test_a_project_scope_member_grant_syncs_no_form(self):
        """The rule is the grant's, not its scope's: a member's project-scope
        data_manager (held from before membership) syncs no form."""
        g = authz.resolve_grants(self.plain)
        project_dm = Grant(role=R.data_manager, scope_type=VaAccessScopeTypes.project,
                           project_id=self.PROJECT)
        member = dataclasses.replace(g, grants=(project_dm,), is_mentor_member=True)
        non_member = dataclasses.replace(member, is_mentor_member=False)
        self.assertTrue(can(self.plain, Action.SYNC_FORM, self.FORM_ID, _grants=non_member))
        self.assertFalse(can(self.plain, Action.SYNC_FORM, self.FORM_ID, _grants=member))
        self.assertTrue(can(self.plain, Action.VIEW, "yg-unrouted", _grants=member))


def can_grant_coder(actor, unit, *, role=R.coder) -> bool:
    return bool(authz.can_grant(actor, GrantTarget(role=role, scope_type=_U, org_unit_id=unit.org_unit_id)))


class NotCodeableSendBackScopeTests(UnitScopeFixture, BaseTestCase):
    """digitva-wc76f: who may send a Not codeable case back, cancel it, and
    read its reason and remark on the data manager's table (TRIAGE only).
    Tree CSC001: D01 > C01 > P01 (yg-in), P02."""

    def setUp(self):
        super().setUp()
        from app.models import VaDataManagerReview
        from app.services.workflow.state_store import set_submission_workflow_state

        _, self.d1, self.chc, self.phc_a, self.phc_b = self._tree()
        self._sub("yg-nc", unit=self.phc_a)
        db.session.add(VaDataManagerReview(
            va_sid="yg-nc", va_dmreview_by=self._get_or_make_user("yg.nc.marker@test.local", "UnitScope123").user_id,
            va_dmreview_reason="others", va_dmreview_other="Remark naming a person",
            va_dmreview_status=VaStatuses.active,
        ))
        set_submission_workflow_state("yg-nc", "not_codeable_by_data_manager", reason="test", by_role="test")
        db.session.commit()
        mentors.create_institute("YGN", "NC Institute")
        mentors.attach_district("YGN", self.PROJECT, "D01")
        self.view_only = self._get_or_make_user("yg.nc.mentor@test.local", "UnitScope123")
        mentors.add_member("YGN", self.view_only.email)
        db.session.add(VaUserAccessGrants(
            user_id=self.view_only.user_id, role=R.data_manager, scope_type=_U,
            org_unit_id=self.d1.org_unit_id, grant_status=VaStatuses.active,
        ))
        db.session.commit()
        self.plain = self._user_with("yg.nc.dm@test.local", R.data_manager, self.d1)
        self.other_unit_dm = self._user_with("yg.nc.p02dm@test.local", R.data_manager, self.phc_b)
        self.collaborator = self._user_with("yg.nc.collab@test.local", R.collaborator, self.d1)

    def _post(self, user, path, **body):
        self._login(str(user.user_id))
        return self.client.post(
            f"/api/v1/data-management/submissions/yg-nc/{path}", headers=self._csrf_headers(), json=body)

    def test_only_a_triage_grant_sends_back_or_cancels(self):
        # Present first: the district data manager passes the gate (this case
        # is ODK-shaped, so the service answers past it, not 403).
        response = self._post(self.plain, "send-back-not-codeable", reason_code="missing_information")
        self.assertEqual((response.status_code, response.get_json()["code"]), (409, "not_web_submission"))
        for user in (self.view_only, self.other_unit_dm):
            with self.subTest(user=user.email):
                send = self._post(user, "send-back-not-codeable", reason_code="missing_information")
                self.assertEqual(send.status_code, 403, send.get_json())
                cancel = self._post(user, "cancel-revision-request")
                self.assertEqual(cancel.status_code, 403, cancel.get_json())

    def test_reason_and_remark_reach_triage_callers_only(self):
        from unittest.mock import patch

        from app.services.data_management_service import dm_submissions_page
        from app.services.viewer_pii_service import PiiScope

        def row(user):
            rows = {r["va_sid"]: r for r in dm_submissions_page(user, per_page=200)["data"]}
            self.assertIn("yg-nc", rows)  # the row itself is listed
            return rows["yg-nc"]

        plain = row(self.plain)
        self.assertEqual(
            (plain["not_codeable_reason"], plain["not_codeable_remark"]), ("others", "Remark naming a person"))
        self.assertEqual(plain["not_codeable_reason_label"], "Other issue reported by data manager.")
        with patch("app.services.data_management_service.pii_scope", return_value=PiiScope()):
            redacted = row(self.plain)
        self.assertEqual((redacted["not_codeable_reason"], redacted["not_codeable_remark"]), ("others", None))
        for user in (self.view_only, self.collaborator):
            with self.subTest(user=user.email):
                listed = row(user)
                self.assertNotIn("not_codeable_reason", listed)
                self.assertNotIn("not_codeable_remark", listed)
