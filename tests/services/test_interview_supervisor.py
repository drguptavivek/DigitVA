"""The ``interview_supervisor`` grant role (digitva-vzk.5).

Decisions 12 and 14-17 in .tasks/2026-09-28-interviewer-worklist.md; policy:
docs/policy/web-intake.md, "Supervisors". Covers:
  - the write-time cadre check (flag on the level x cadre row) and unit-only
    scope, in the grant service, the admin API, the DB CHECK and the user import
  - ``is_interview_supervisor_for``: subtree yes, sibling no, other project no,
    data_manager grants supervise, other roles do not
  - each supervisor power allowed for a supervisor and refused (403) for a
    plain interviewer; confirming a coded submission as a duplicate needs a
    data_manager grant
  - the supervisor API: listing, 404 outside scope, CSRF
  - audit rows naming the grant and cadre relied on, the narrowest-grant
    choice, the supervision page and the direct duplicate mark (digitva-vzk.8)
"""
import uuid
from datetime import UTC, date, datetime, timedelta

import sqlalchemy as sa

from app import db
from app.models import (
    MapCaseTransition,
    MapUserNotification,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaDeathRegister,
    VaForms,
    VaProjectMaster,
    VaProjectSites,
    VaSiteMaster,
    VaStatuses,
    VaSubmissionPayloadVersion,
    VaSubmissions,
    VaSubmissionWorkflow,
    VaUserAccessGrants,
    VaWebIntakeDraft,
)
from app.services import case_transition_service as cases
from app.services import org_grant_service as og
from app.services import organization_service as org
from app.services import project_user_import_service as user_import
from app.services import web_intake_service as intake_svc
from app.services.runtime_form_sync_service import _ensure_legacy_project_site_rows
from tests.base import BaseTestCase


def _dod(days=10):
    return (date.today() - timedelta(days=days)).isoformat()


class InterviewSupervisorTests(BaseTestCase):
    PROJECT_ID = "SUP01"
    SITE_ID = "SP01"
    OTHER_PROJECT_ID = "SUP02"
    OTHER_SITE_ID = "SP02"

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        now = datetime.now(UTC)
        pairs = ((cls.PROJECT_ID, cls.SITE_ID), (cls.OTHER_PROJECT_ID, cls.OTHER_SITE_ID))
        for project_id, site_id in pairs:
            db.session.add(VaProjectMaster(
                project_id=project_id, project_code=project_id, project_name=project_id,
                project_nickname=project_id, project_status=VaStatuses.active,
                project_registered_at=now, project_updated_at=now, web_intake_mode="both",
                project_structure_mode="organization",
            ))
            db.session.add(VaSiteMaster(
                site_id=site_id, site_name=site_id, site_abbr=site_id,
                site_status=VaStatuses.active, site_registered_at=now, site_updated_at=now,
            ))
        db.session.flush()
        for project_id, site_id in pairs:
            db.session.add(VaProjectSites(
                project_id=project_id, site_id=site_id, project_site_status=VaStatuses.active,
                project_site_registered_at=now, project_site_updated_at=now,
            ))
        db.session.flush()
        for project_id, site_id in pairs:
            _ensure_legacy_project_site_rows(project_id, site_id)
            db.session.add(VaForms(
                form_id=f"{project_id}{site_id}01", project_id=project_id, site_id=site_id,
                odk_form_id=f"ODK_{project_id}", odk_project_id="7", form_type="WHO VA 2022",
                form_source="odk", form_status=VaStatuses.active,
                form_registered_at=now, form_updated_at=now,
            ))
        db.session.flush()

        # District > CHC C1 > PHC P1 > Sub-centre S1, and a sibling CHC C2.
        org.seed_default_organization(cls.PROJECT_ID)
        levels = {lv.level_code: lv for lv in org.list_levels(cls.PROJECT_ID)}
        cls.cadres = {c.cadre_code: c for c in org.list_cadres(cls.PROJECT_ID)}

        def unit(level, code, parent=None):
            return org.create_unit(
                cls.PROJECT_ID, org_level_id=levels[level].org_level_id, unit_code=code,
                unit_name=f"Unit {code}", parent_org_unit_id=parent.org_unit_id if parent else None,
            )

        district = unit("district", "SD1")
        cls.c1 = unit("chc", "SC1", district)
        cls.p1 = unit("phc", "SP1", cls.c1)
        cls.s1 = unit("subcentre", "SS1", cls.p1)
        cls.c2 = unit("chc", "SC2", district)
        # A PHC beside P1 under C1: a neighbour of P1 that Sam does not supervise.
        cls.p2 = unit("phc", "SP2", cls.c1)
        cls.phc_level_id = levels["phc"].org_level_id
        # MO may supervise at a PHC (decision 12); the template leaves it off.
        org.upsert_level_cadre(
            cls.PROJECT_ID, org_level_id=cls.phc_level_id, cadre_id=cls.cadres["MO"].cadre_id,
            allowed_roles=["site_pi", "collaborator", "collaborator_pii", "coder", "coding_tester", "reviewer", "data_manager", "interviewer", "interview_supervisor"],
        )

        def grant(user, role, **scope):
            db.session.add(VaUserAccessGrants(
                user_id=user.user_id, role=role, notes="supervisor test",
                grant_status=VaStatuses.active, **scope,
            ))

        cls.ian = cls._get_or_make_user("sup.ian@test.local", "Supervise123")
        cls.sam = cls._get_or_make_user("sup.sam@test.local", "Supervise123")
        cls.dana = cls._get_or_make_user("sup.dana@test.local", "Supervise123")
        cls.cody = cls._get_or_make_user("sup.cody@test.local", "Supervise123")
        for project_id in (cls.PROJECT_ID, cls.OTHER_PROJECT_ID):
            grant(cls.ian, VaAccessRoles.interviewer,
                  scope_type=VaAccessScopeTypes.project, project_id=project_id)
        # Sam supervises P1's subtree and holds no interviewer grant (decision 17).
        grant(cls.sam, VaAccessRoles.interview_supervisor, scope_type=VaAccessScopeTypes.org_unit,
              org_unit_id=cls.p1.org_unit_id, cadre_id=cls.cadres["MO"].cadre_id)
        grant(cls.dana, VaAccessRoles.data_manager,
              scope_type=VaAccessScopeTypes.project, project_id=cls.PROJECT_ID)
        # A coder at P1 supervises nothing (decision 15).
        grant(cls.cody, VaAccessRoles.coder, scope_type=VaAccessScopeTypes.org_unit,
              org_unit_id=cls.p1.org_unit_id, cadre_id=cls.cadres["MO"].cadre_id)
        # Vera holds three covering grants of different width (narrowest-grant
        # choice, digitva-vzk.8); Olga manages only the other project.
        cls.vera = cls._get_or_make_user("sup.vera@test.local", "Supervise123")
        cls.olga = cls._get_or_make_user("sup.olga@test.local", "Supervise123")
        grant(cls.vera, VaAccessRoles.data_manager,
              scope_type=VaAccessScopeTypes.project, project_id=cls.PROJECT_ID)
        grant(cls.vera, VaAccessRoles.data_manager,
              scope_type=VaAccessScopeTypes.org_unit, org_unit_id=cls.c1.org_unit_id)
        grant(cls.vera, VaAccessRoles.interview_supervisor, scope_type=VaAccessScopeTypes.org_unit,
              org_unit_id=cls.p1.org_unit_id, cadre_id=cls.cadres["MO"].cadre_id)
        grant(cls.olga, VaAccessRoles.data_manager,
              scope_type=VaAccessScopeTypes.project, project_id=cls.OTHER_PROJECT_ID)
        db.session.commit()

    # ── helpers ────────────────────────────────────────────────────────────

    def _register(self, unit=None, **overrides):
        fields = {"deceased_name": "Asha Devi", "deceased_sex": "female", "date_of_death": _dod(), "age_years": 62}
        fields.update(overrides)
        return intake_svc.register_death(
            self.ian, project_id=self.PROJECT_ID, site_id=self.SITE_ID,
            org_unit_id=str((unit or self.s1).org_unit_id), **fields,
        )

    def _submitted_with_workflow(self, workflow_state, consent="yes", unit=None):
        case = self._register(unit=unit)
        sid = f"uuid:sup-{uuid.uuid4()}"
        now = datetime.now(UTC)
        db.session.add(VaSubmissions(
            va_sid=sid, va_form_id=f"{self.PROJECT_ID}{self.SITE_ID}01", va_submission_date=now,
            va_odk_updatedat=now, va_data_collector="sup", va_odk_reviewstate="reviewed",
            va_instance_name=sid, va_uniqueid_real=sid, va_uniqueid_masked=sid, va_consent=consent,
            va_narration_language="English", va_deceased_age=50, va_deceased_gender="male",
            va_summary=[], va_catcount={}, va_category_list=[],
        ))
        db.session.flush()
        db.session.add(VaSubmissionWorkflow(va_sid=sid, workflow_state=workflow_state))
        case.va_sid = sid
        cases.transition(case, "in_progress", actor=self.ian, action="test")
        cases.transition(case, "submitted", actor=self.ian, action="test")
        return case

    def _add_visit_note(self, case, address="12 Lane 4", date="2026-10-01", remarks="Met the widow"):
        db.session.add(VaSubmissionPayloadVersion(
            va_sid=case.va_sid, payload_fingerprint=uuid.uuid4().hex, version_status="active",
            has_required_metadata=True,
            payload_data={"visit_address": address, "visit_date": date, "visit_remarks": remarks},
        ))
        db.session.flush()

    def _grant_row(self, **kwargs):
        return VaUserAccessGrants(user_id=self.ian.user_id, grant_status=VaStatuses.active, **kwargs)

    # ── write-time check ───────────────────────────────────────────────────

    def test_a_supervisor_grant_needs_a_cadre_flagged_to_supervise_at_the_level(self):
        unit, cadre = og.validate_org_unit_grant(
            role=VaAccessRoles.interview_supervisor, org_unit_id=self.p1.org_unit_id,
            cadre_id=self.cadres["MO"].cadre_id,
        )
        self.assertEqual((unit.org_unit_id, cadre.cadre_code), (self.p1.org_unit_id, "MO"))

        # MO is placed at CHC too, but not flagged to supervise there.
        with self.assertRaisesRegex(org.OrganizationError, "may not hold interview_supervisor"):
            og.validate_org_unit_grant(
                role=VaAccessRoles.interview_supervisor, org_unit_id=self.c1.org_unit_id,
                cadre_id=self.cadres["MO"].cadre_id,
            )
        # A health-system grantee must name a cadre (digitva-4650).
        with self.assertRaisesRegex(org.OrganizationError, "needs the person's cadre"):
            og.validate_org_unit_grant(
                role=VaAccessRoles.interview_supervisor, org_unit_id=self.p1.org_unit_id,
                user_id=self.base_coder_user.user_id,
            )
        # CHO is placed at PHC without interview_supervisor allowed.
        with self.assertRaisesRegex(org.OrganizationError, "may not hold interview_supervisor"):
            og.validate_org_unit_grant(
                role=VaAccessRoles.interview_supervisor, org_unit_id=self.p1.org_unit_id,
                cadre_id=self.cadres["CHO"].cadre_id,
            )

    def test_the_allowed_list_is_kept_when_a_caller_omits_it(self):
        args = dict(org_level_id=self.phc_level_id, cadre_id=self.cadres["MO"].cadre_id)
        row = org.upsert_level_cadre(self.PROJECT_ID, **args)
        self.assertIn("interview_supervisor", row.allowed_roles)
        row = org.upsert_level_cadre(self.PROJECT_ID, **args, allowed_roles=["coder"])
        self.assertNotIn("interview_supervisor", row.allowed_roles)
        exported = {(r["level_code"], r["cadre_code"]): r
                    for r in org.export_organization_rows(self.PROJECT_ID)["level_cadres"]}
        self.assertEqual(exported[("phc", "MO")]["allowed_roles"], "coder")

    def test_a_supervisor_grant_is_unit_scoped_only(self):
        self._login(str(self.base_admin_id))
        response = self.client.post(
            "/admin/api/access-grants",
            json={"user_id": str(self.ian.user_id), "role": "interview_supervisor",
                  "scope_type": "project", "project_id": self.PROJECT_ID},
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 400, response.get_json())
        self.assertIn("cannot use project scope", response.get_json()["error"])

        response = self.client.post(
            "/admin/api/access-grants",
            json={"user_id": str(self.ian.user_id), "role": "interview_supervisor",
                  "scope_type": "org_unit", "org_unit_id": str(self.p1.org_unit_id),
                  "cadre_id": str(self.cadres["MO"].cadre_id)},
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 201, response.get_json())

        # The database refuses it too.
        with self.assertRaises(sa.exc.IntegrityError):
            with db.session.begin_nested():
                db.session.add(self._grant_row(
                    role=VaAccessRoles.interview_supervisor,
                    scope_type=VaAccessScopeTypes.project, project_id=self.OTHER_PROJECT_ID,
                ))
                db.session.flush()

    def test_the_user_import_holds_supervisors_to_a_flagged_unit_cadre(self):
        def row(**kw):
            base = {"email": "sup.ian@test.local", "name": "", "role": "interview_supervisor",
                    "org_unit_code": "SP1", "cadre_code": "MO", "language_codes": "", "phone": "",
                    "_line_number": 2}
            base.update(kw)
            return base

        plan = user_import.prepare(self.PROJECT_ID, [row()], actor=self.base_admin_user)
        self.assertEqual(plan[0]["role"], VaAccessRoles.interview_supervisor)
        for bad, message in (
            (row(org_unit_code="", cadre_code=""), "requires an organization unit"),
            (row(cadre_code="CHO"), "may not hold interview_supervisor"),
            (row(org_unit_code="SC1"), "may not hold interview_supervisor"),
            (row(cadre_code=""), "needs a cadre"),
        ):
            with self.assertRaisesRegex(user_import.ProjectUserImportError, message):
                user_import.prepare(self.PROJECT_ID, [bad], actor=self.base_admin_user)

    # ── the predicate ──────────────────────────────────────────────────────

    def test_supervision_reaches_the_grant_subtree_only(self):
        in_subtree = self._register(unit=self.s1)
        at_unit = self._register(unit=self.p1)
        sibling = self._register(unit=self.c2)
        above = self._register(unit=self.c1)
        self.assertTrue(cases.is_interview_supervisor_for(self.sam, in_subtree))
        self.assertTrue(cases.is_interview_supervisor_for(self.sam, at_unit))
        self.assertFalse(cases.is_interview_supervisor_for(self.sam, sibling))
        self.assertFalse(cases.is_interview_supervisor_for(self.sam, above))

        # Another project's case, even pointing at a unit in the subtree.
        other = intake_svc.register_death(
            self.ian, project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID,
            deceased_name="Ravi", deceased_sex="male", date_of_death=_dod(), age_years=62,
        )
        other.org_unit_id = self.s1.org_unit_id
        db.session.flush()
        self.assertFalse(cases.is_interview_supervisor_for(self.sam, other))

    def test_data_managers_supervise_and_other_roles_do_not(self):
        case = self._register(unit=self.c2)
        self.assertTrue(cases.is_interview_supervisor_for(self.dana, case))
        for user in (self.ian, self.cody):
            self.assertFalse(cases.is_interview_supervisor_for(user, case))
        in_subtree = self._register(unit=self.s1)
        self.assertTrue(cases.is_interview_supervisor_for(self.sam, in_subtree))
        self.assertFalse(cases.is_interview_supervisor_for(self.cody, in_subtree))

    def test_a_revoked_grant_or_closed_project_supervises_nothing(self):
        case = self._register()
        self.assertTrue(cases.is_interview_supervisor_for(self.sam, case))
        grant = db.session.scalar(sa.select(VaUserAccessGrants).where(
            VaUserAccessGrants.user_id == self.sam.user_id,
            VaUserAccessGrants.role == VaAccessRoles.interview_supervisor,
        ))
        grant.grant_status = VaStatuses.deactive
        db.session.flush()
        self.assertFalse(cases.is_interview_supervisor_for(self.sam, case))
        grant.grant_status = VaStatuses.active
        db.session.get(VaProjectMaster, self.PROJECT_ID).project_status = VaStatuses.deactive
        db.session.flush()
        self.assertFalse(cases.is_interview_supervisor_for(self.sam, case))
        self.assertFalse(cases.is_interview_supervisor_for(self.dana, case))

    def test_the_role_gate_opens_on_the_grant_alone(self):
        self.assertTrue(self.sam.is_interview_supervisor())
        self.assertFalse(self.sam.is_interviewer())
        self.assertFalse(self.ian.is_interview_supervisor())

    # ── powers ─────────────────────────────────────────────────────────────

    def test_a_supervisor_resolves_flags_an_interviewer_cannot(self):
        kept = self._register()
        dup = self._register(deceased_name="Asha D")
        cases.flag_case(dup, actor=self.ian, kind="duplicate", duplicate_of=kept, reason="same")
        self.assertEqual(dup.pending_flag, "duplicate")
        for confirm in (True, False):
            with self.assertRaises(cases.WebIntakeError) as ctx:
                cases.resolve_flag(dup, actor=self.ian, confirm=confirm)
            self.assertEqual(ctx.exception.status_code, 403)
        cases.resolve_flag(dup, actor=self.sam, confirm=True, reason="same death")
        self.assertEqual((dup.status, dup.duplicate_of_death_id), ("duplicate", kept.death_id))

        other = self._register(deceased_name="Asha Dei")
        cases.flag_case(other, actor=self.ian, kind="cancel", reason="registered in error")
        cases.resolve_flag(other, actor=self.sam, confirm=False, reason="real death")
        self.assertEqual((other.status, other.pending_flag), ("registered", None))

    def test_a_supervisor_cancels_an_interview_an_interviewer_cannot(self):
        case = self._register()
        cases.transition(case, "in_progress", actor=self.ian, action="test")
        with self.assertRaises(cases.WebIntakeError) as ctx:
            cases.transition(case, "cancelled", actor=self.ian, action="supervisor_cancel")
        self.assertEqual(ctx.exception.status_code, 403)
        cases.transition(case, "cancelled", actor=self.sam, action="supervisor_cancel", reason="wrong")
        self.assertEqual(case.status, "cancelled")

    def test_a_supervisor_reopens_a_terminal_case_an_interviewer_cannot(self):
        case = self._register()
        cases.transition(case, "cancelled", actor=self.ian, action="cancel_registration")
        with self.assertRaises(cases.WebIntakeError) as ctx:
            cases.reopen(case, actor=self.ian, reason="real")
        self.assertEqual(ctx.exception.status_code, 403)
        cases.reopen(case, actor=self.sam, reason="real")
        self.assertEqual(case.status, "registered")

    def test_a_reopen_nudges_the_starter_but_not_the_supervisor(self):
        case = self._register()
        cases.transition(case, "cancelled", actor=self.ian, action="cancel_registration")
        case.started_by_user_id = self.ian.user_id
        db.session.flush()

        cases.reopen(case, actor=self.sam, reason="real")

        def rows(user):
            return [
                (r.kind, r.project_id, r.death_id, r.draft_id, r.va_sid)
                for r in db.session.scalars(sa.select(MapUserNotification).where(MapUserNotification.user_id == user.user_id))
            ]

        self.assertEqual(rows(self.ian), [("case_reopened", case.project_id, case.death_id, None, None)])
        self.assertEqual(rows(self.sam), [])

    def test_confirming_a_coded_submission_as_duplicate_needs_a_data_manager(self):
        kept = self._register()
        coded = self._submitted_with_workflow("coder_finalized")
        cases.flag_case(coded, actor=self.ian, kind="duplicate", duplicate_of=kept)
        with self.assertRaises(cases.WebIntakeError) as ctx:
            cases.resolve_flag(coded, actor=self.sam, confirm=True)
        self.assertEqual(ctx.exception.status_code, 403)
        self.assertEqual(coded.status, "submitted")
        cases.resolve_flag(coded, actor=self.dana, confirm=True)
        self.assertEqual(coded.status, "duplicate")

        # Not yet coded: any supervisor may confirm.
        uncoded = self._submitted_with_workflow("ready_for_coding")
        cases.flag_case(uncoded, actor=self.ian, kind="duplicate", duplicate_of=kept)
        cases.resolve_flag(uncoded, actor=self.sam, confirm=True)
        self.assertEqual(uncoded.status, "duplicate")

    def test_a_submitted_case_without_a_workflow_row_fails_closed(self):
        kept = self._register()
        case = self._register(deceased_name="Asha D")
        cases.transition(case, "in_progress", actor=self.ian, action="test")
        cases.transition(case, "submitted", actor=self.ian, action="test")
        self.assertIsNone(case.va_sid)
        cases.flag_case(case, actor=self.ian, kind="duplicate", duplicate_of=kept)
        with self.assertRaises(cases.WebIntakeError) as ctx:
            cases.resolve_flag(case, actor=self.sam, confirm=True)
        self.assertEqual(ctx.exception.status_code, 403)

    def test_a_supervisors_own_flag_waits_when_the_data_manager_rule_stops_them(self):
        kept = self._register()
        coded = self._submitted_with_workflow("reviewer_finalized")
        cases.flag_case(coded, actor=self.sam, kind="duplicate", duplicate_of=kept)
        self.assertEqual((coded.status, coded.pending_flag), ("submitted", "duplicate"))

        other = self._register(deceased_name="Asha D")
        cases.flag_case(other, actor=self.sam, kind="duplicate", duplicate_of=kept)
        self.assertEqual((other.status, other.pending_flag), ("duplicate", None))

    # ── API ────────────────────────────────────────────────────────────────

    def test_the_supervisor_list_shows_scope_with_staff_names(self):
        pending = intake_svc.start_draft(
            self.ian, project_id=self.PROJECT_ID, site_id=self.SITE_ID, org_unit_id=str(self.s1.org_unit_id),
        )
        inside = self._register()
        sibling = self._register(unit=self.c2)
        db.session.commit()
        self._login(str(self.sam.user_id))
        response = self.client.get("/api/v1/intake/supervision/cases")
        self.assertEqual(response.status_code, 200, response.get_json())
        rows = {r["death_id"]: r for r in response.get_json()["cases"]}
        self.assertIn(str(inside.death_id), rows)
        # "Details pending" is visible to supervisors (decision 11).
        self.assertIn(str(pending.death_id), rows)
        self.assertTrue(rows[str(pending.death_id)]["details_pending"])
        self.assertNotIn(str(sibling.death_id), rows)
        row = rows[str(inside.death_id)]
        self.assertEqual(row["registered_by_name"], self.ian.name)
        self.assertIn("deceased_name", row)
        self.assertNotIn("informant_phone", row)
        self.assertNotIn("address", row)

        for query in ("flagged=maybe", "state=va_submitted", "limit=ten", "cursor=zzz"):
            self.assertEqual(self.client.get(f"/api/v1/intake/supervision/cases?{query}").status_code, 400)

    def test_the_supervisor_api_refuses_plain_interviewers(self):
        case = self._register()
        db.session.commit()
        self._login(str(self.ian.user_id))
        self.assertEqual(self.client.get("/api/v1/intake/supervision/cases").status_code, 403)
        response = self.client.post(
            f"/api/v1/intake/supervision/cases/{case.death_id}/cancel",
            json={"reason": "x"}, headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 403)
        self.assertEqual(db.session.get(VaDeathRegister, case.death_id).status, "registered")

    def test_supervisor_posts_need_csrf_and_read_out_of_scope_as_not_found(self):
        inside = self._register()
        sibling = self._register(unit=self.c2)
        db.session.commit()
        self._login(str(self.sam.user_id))
        url = f"/api/v1/intake/supervision/cases/{inside.death_id}/cancel"

        self.assertEqual(self.client.post(url, json={"reason": "wrong"}).status_code, 400)
        self.assertEqual(db.session.get(VaDeathRegister, inside.death_id).status, "registered")

        response = self.client.post(
            f"/api/v1/intake/supervision/cases/{sibling.death_id}/cancel",
            json={"reason": "wrong"}, headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 404)
        response = self.client.post(
            f"/api/v1/intake/supervision/cases/{uuid.uuid4()}/reopen",
            json={"reason": "x"}, headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 404)

        response = self.client.post(url, json={"reason": "wrong"}, headers=self._csrf_headers())
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertEqual(response.get_json()["case"]["state"], "cancelled")

        response = self.client.post(
            f"/api/v1/intake/supervision/cases/{inside.death_id}/reopen",
            json={"reason": "real death"}, headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertEqual(response.get_json()["case"]["state"], "registered")

    def test_resolving_a_flag_through_the_api(self):
        case = self._register()
        cases.flag_case(case, actor=self.ian, kind="cancel", reason="registered in error")
        db.session.commit()
        self._login(str(self.sam.user_id))
        url = f"/api/v1/intake/supervision/cases/{case.death_id}/resolve-flag"
        self.assertEqual(
            self.client.post(url, json={"confirm": "yes"}, headers=self._csrf_headers()).status_code, 400
        )
        response = self.client.post(url, json={"confirm": True, "reason": "error"}, headers=self._csrf_headers())
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertEqual(response.get_json()["case"]["state"], "cancelled")

    def test_reactivating_a_grant_rechecks_the_cadre_flag(self):
        row = self._grant_row(
            role=VaAccessRoles.interview_supervisor, scope_type=VaAccessScopeTypes.org_unit,
            org_unit_id=self.p1.org_unit_id, cadre_id=self.cadres["MO"].cadre_id,
        )
        row.grant_status = VaStatuses.deactive
        db.session.add(row)
        db.session.commit()
        self._login(str(self.base_admin_id))
        url = f"/admin/api/access-grants/{row.grant_id}/toggle"

        # While MO may supervise at PHC, re-activation works (and toggles back off).
        self.assertEqual(self.client.post(url, headers=self._csrf_headers()).status_code, 200)
        self.assertEqual(self.client.post(url, headers=self._csrf_headers()).status_code, 200)

        org.upsert_level_cadre(
            self.PROJECT_ID, org_level_id=self.phc_level_id, cadre_id=self.cadres["MO"].cadre_id,
            allowed_roles=["site_pi", "collaborator", "collaborator_pii", "coder", "coding_tester", "reviewer", "data_manager", "interviewer"],
        )
        db.session.commit()
        try:
            response = self.client.post(url, headers=self._csrf_headers())
            self.assertEqual(response.status_code, 400, response.get_json())
            self.assertIn("may not hold interview_supervisor", response.get_json()["error"])
            db.session.refresh(row)
            self.assertEqual(row.grant_status, VaStatuses.deactive)
        finally:
            org.upsert_level_cadre(
                self.PROJECT_ID, org_level_id=self.phc_level_id, cadre_id=self.cadres["MO"].cadre_id,
                allowed_roles=["site_pi", "collaborator", "collaborator_pii", "coder", "coding_tester", "reviewer", "data_manager", "interviewer", "interview_supervisor"],
            )
            db.session.commit()

    def test_supervisor_actions_return_no_identifiers(self):
        case = self._register()
        cases.flag_case(case, actor=self.ian, kind="cancel", reason="registered in error")
        db.session.commit()
        self._login(str(self.sam.user_id))
        response = self.client.post(
            f"/api/v1/intake/supervision/cases/{case.death_id}/resolve-flag",
            json={"confirm": False, "reason": "not an error"}, headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 200, response.get_json())
        body = response.get_json()["case"]
        self.assertEqual(body["unique_id"], case.unique_id)
        self.assertIn("registered_by_name", body)  # the supervisor list's row, not the interviewer's detail
        for key in ("informant", "informant_phone", "has_informant_phone", "address", "abha_number", "prefill", "links"):
            self.assertNotIn(key, body)

    # ── audit grant and cadre, supervision page (digitva-vzk.8) ────────────

    def _grant_id(self, user, role, **scope):
        return db.session.scalar(sa.select(VaUserAccessGrants.grant_id).filter_by(
            user_id=user.user_id, role=role, **scope))

    def _audit_rows(self, case):
        return {
            row.action: row
            for row in db.session.scalars(
                sa.select(MapCaseTransition).where(MapCaseTransition.death_id == case.death_id)
            )
        }

    def test_supervisor_audit_rows_name_the_grant_and_cadre_and_team_moves_do_not(self):
        sam_grant = self._grant_id(self.sam, VaAccessRoles.interview_supervisor, org_unit_id=self.p1.org_unit_id)
        mo = self.cadres["MO"].cadre_id
        started = self._register()
        cases.transition(started, "in_progress", actor=self.ian, action="interview_started")
        cases.transition(started, "cancelled", actor=self.sam, action="supervisor_cancel", reason="error")
        cases.reopen(started, actor=self.sam, reason="real death")
        rows = self._audit_rows(started)
        for action in ("supervisor_cancel", "reopen"):
            self.assertIn(action, rows)
            self.assertEqual((rows[action].authorizing_grant_id, rows[action].authorizing_cadre_id), (sam_grant, mo))
        self.assertIn("interview_started", rows)
        self.assertIsNone(rows["interview_started"].authorizing_grant_id)
        self.assertIsNone(rows["created"].authorizing_cadre_id)

        rejected = self._register()
        cases.flag_case(rejected, actor=self.ian, kind="cancel", reason="registered in error")
        cases.resolve_flag(rejected, actor=self.sam, confirm=False, reason="not an error")
        rows = self._audit_rows(rejected)
        self.assertEqual(rows["reject_cancel"].authorizing_grant_id, sam_grant)
        self.assertIn("flag_cancel", rows)
        self.assertIsNone(rows["flag_cancel"].authorizing_grant_id)

        kept, duplicate = self._register(), self._register()
        cases.flag_case(duplicate, actor=self.sam, kind="duplicate", duplicate_of=kept)
        rows = self._audit_rows(duplicate)
        self.assertEqual(db.session.get(VaDeathRegister, duplicate.death_id).status, "duplicate")
        self.assertEqual(rows["flag_duplicate"].authorizing_grant_id, sam_grant)
        self.assertEqual(rows["confirm_duplicate"].authorizing_grant_id, sam_grant)

        # The registrant cancelling their own case needs no supervision.
        own = self._register()
        cases.transition(own, "cancelled", actor=self.ian, action="registrant_cancel", reason="error")
        rows = self._audit_rows(own)
        self.assertIn("registrant_cancel", rows)
        self.assertIsNone(rows["registrant_cancel"].authorizing_grant_id)
        self.assertIsNone(rows["registrant_cancel"].authorizing_cadre_id)

    def test_the_narrowest_covering_grant_is_the_one_relied_on(self):
        supervisor = self._grant_id(self.vera, VaAccessRoles.interview_supervisor, org_unit_id=self.p1.org_unit_id)
        unit_dm = self._grant_id(self.vera, VaAccessRoles.data_manager, org_unit_id=self.c1.org_unit_id)
        project_dm = self._grant_id(self.vera, VaAccessRoles.data_manager, project_id=self.PROJECT_ID)
        in_s1, in_c1, in_c2 = self._register(), self._register(unit=self.c1), self._register(unit=self.c2)
        self.assertEqual(tuple(cases.supervising_grant(self.vera, in_s1)), (supervisor, self.cadres["MO"].cadre_id))
        self.assertEqual(tuple(cases.supervising_grant(self.vera, in_c1)), (unit_dm, None))
        self.assertEqual(tuple(cases.supervising_grant(self.vera, in_c2)), (project_dm, None))
        self.assertIsNone(cases.supervising_grant(self.sam, in_c2))

    def test_confirming_a_coded_duplicate_names_the_data_manager_grant(self):
        unit_dm = self._grant_id(self.vera, VaAccessRoles.data_manager, org_unit_id=self.c1.org_unit_id)
        kept = self._register()
        coded = self._submitted_with_workflow("coder_finalized")
        cases.flag_case(coded, actor=self.ian, kind="duplicate", duplicate_of=kept)
        cases.resolve_flag(coded, actor=self.vera, confirm=True)
        row = self._audit_rows(coded)["confirm_duplicate"]
        # Vera's P1 supervisor grant is narrower, but the rule needs a data_manager grant.
        self.assertEqual((row.authorizing_grant_id, row.authorizing_cadre_id), (unit_dm, None))

    def test_the_supervision_page_opens_for_supervisors_and_data_managers_only(self):
        from unittest import mock

        # The legacy page is the server-only fallback; with the Expo export it redirects.
        with mock.patch("app.routes.expo_client.export_ready", return_value=False):
            for user in (self.sam, self.dana):
                self._login(str(user.user_id))
                response = self.client.get("/intake/supervision")
                self.assertEqual(response.status_code, 200)
                self.assertIn(b"intake_supervision.js", response.data)
                self.assertIn(b'href="/intake/supervision"', response.data)
            self._login(str(self.ian.user_id))
            self.assertEqual(self.client.get("/intake/supervision").status_code, 403)
        self.assertNotIn(b'href="/intake/supervision"', self.client.get("/intake/").data)

    def test_the_supervision_page_sends_supervisors_to_the_expo_deaths_tab_when_it_is_deployed(self):
        from unittest import mock

        self._login(str(self.sam.user_id))
        with mock.patch("app.routes.expo_client.export_ready", return_value=True):
            response = self.client.get("/intake/supervision")
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.headers["Location"], "/app/death-registration?view=mine&preset=supervision")
        self._login(str(self.ian.user_id))
        with mock.patch("app.routes.expo_client.export_ready", return_value=True):
            self.assertEqual(self.client.get("/intake/supervision").status_code, 403)

    def test_a_data_manager_with_nothing_to_supervise_gets_an_empty_list(self):
        self._register()
        db.session.commit()
        self._login(str(self.dana.user_id))
        self.assertTrue(self.client.get("/api/v1/intake/supervision/cases").get_json()["cases"])
        self._login(str(self.olga.user_id))
        response = self.client.get("/api/v1/intake/supervision/cases")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {
            "cases": [], "counts": {}, "next_cursor": None,
            "tiles": {"needs_decision": 0, "overdue": 0, "stuck": 0, "total": 0},
        })

    def test_supervised_rows_carry_no_informant_phone(self):
        self._register(informant_phone="9876543210")
        db.session.commit()
        self._login(str(self.sam.user_id))
        row = self.client.get("/api/v1/intake/supervision/cases").get_json()["cases"][0]
        self.assertIn("registered_by_name", row)
        for key in ("has_informant_phone", "has_informant_phone_2", "informant_phone", "address"):
            self.assertNotIn(key, row)

    def test_supervisor_duplicates_hold_the_in_reach_match_and_never_the_outside_one(self):
        subject = self._register(unit=self.p1)
        inside = self._register(unit=self.s1, informant_name="Ravi Kumar", address_village_ward="Rampur")
        outside = self._register(unit=self.p2, informant_name="Meena Rao", address_village_ward="Tikri")
        db.session.commit()
        self._login(str(self.sam.user_id))
        response = self.client.get(f"/api/v1/intake/supervision/cases/{subject.death_id}/possible-duplicates")
        self.assertEqual(response.status_code, 200, response.get_json())
        rows = response.get_json()["possible_duplicates"]
        ids = {row["death_id"] for row in rows}
        self.assertIn(str(inside.death_id), ids)  # the match in reach is there first
        self.assertNotIn(str(outside.death_id), ids)
        self.assertNotIn(str(subject.death_id), ids)
        for row in rows:
            # case_number / interview_seq / phone_alias: the additive case-number
            # fields (docs/policy/case-numbers.md), never contact details.
            self.assertEqual(set(row), {
                "death_id", "unique_id", "unit_name", "state", "score",
                "deceased_name", "date_of_death", "age_years", "sex",
                "case_number", "interview_seq", "phone_alias",
            })
            for key in ("informant_name", "village", "previous_interviewer_name", "reported_by_name"):
                self.assertNotIn(key, row)

    def test_supervisor_duplicates_404_outside_reach_and_refuse_interviewers(self):
        inside_subject = self._register(unit=self.p1)
        outside_subject = self._register(unit=self.p2)
        db.session.commit()
        self._login(str(self.sam.user_id))
        base = "/api/v1/intake/supervision/cases"
        self.assertEqual(
            self.client.get(f"{base}/{outside_subject.death_id}/possible-duplicates").status_code, 404
        )
        self.assertEqual(
            self.client.get(f"{base}/{inside_subject.death_id}/possible-duplicates").status_code, 200
        )
        self._login(str(self.ian.user_id))
        self.assertEqual(
            self.client.get(f"{base}/{inside_subject.death_id}/possible-duplicates").status_code, 403
        )

    def test_supervised_detail_shows_the_visit_note_full_or_redacted_and_null_when_none(self):
        noted = self._submitted_with_workflow("ready_for_coding", consent="no")
        self._add_visit_note(noted)
        plain = self._submitted_with_workflow("coder_finalized")
        db.session.commit()
        url = f"/api/v1/intake/supervision/cases/{noted.death_id}"

        self._login(str(self.vera.user_id))  # Tier 3 unit data_manager: PII allowed
        full = self.client.get(url).get_json()["visit_note"]
        self.assertEqual(full, {"date": "2026-10-01", "address": "12 Lane 4", "remarks": "Met the widow", "redacted": False})

        self._login(str(self.sam.user_id))  # Tier 3 interview_supervisor: PII allowed
        self.assertEqual(
            self.client.get(url).get_json()["visit_note"],
            {"date": "2026-10-01", "address": "12 Lane 4", "remarks": "Met the widow", "redacted": False},
        )

        self._login(str(self.dana.user_id))  # Tier 1 project data_manager: redacted
        self.assertEqual(
            self.client.get(url).get_json()["visit_note"],
            {"date": "2026-10-01", "address": None, "remarks": None, "redacted": True},
        )
        self.assertIsNone(self.client.get(f"/api/v1/intake/supervision/cases/{plain.death_id}").get_json()["visit_note"])

    def test_visit_note_filter_returns_only_noted_cases_in_one_query(self):
        noted = self._submitted_with_workflow("ready_for_coding", consent="no")
        self._add_visit_note(noted)
        plain = self._submitted_with_workflow("ready_for_coding", consent="no")
        db.session.commit()
        self._login(str(self.sam.user_id))
        base = "/api/v1/intake/supervision/cases"
        ids = {row["death_id"] for row in self.client.get(f"{base}?visit_note=1").get_json()["cases"]}
        self.assertIn(str(noted.death_id), ids)
        self.assertNotIn(str(plain.death_id), ids)
        # The state filter reads the case status (both cases are "submitted").
        combined = self.client.get(f"{base}?visit_note=1&state=submitted").get_json()["cases"]
        self.assertIn(str(noted.death_id), {row["death_id"] for row in combined})
        self.assertNotIn(str(plain.death_id), {row["death_id"] for row in combined})
        excluded = self.client.get(f"{base}?visit_note=1&state=registered").get_json()["cases"]
        self.assertNotIn(str(noted.death_id), {row["death_id"] for row in excluded})
        self.assertEqual(self.client.get(f"{base}?visit_note=maybe").status_code, 400)

        def count_statements(**filters):
            statements = []

            def record(conn, cursor, statement, parameters, context, executemany):
                statements.append(statement)

            sa.event.listen(db.engine, "before_cursor_execute", record)
            try:
                intake_svc.list_supervised_cases(self.sam, **filters)
            finally:
                sa.event.remove(db.engine, "before_cursor_execute", record)
            return statements

        plain_list = count_statements()
        filtered = count_statements(visit_note=True)
        self.assertEqual(len(filtered), len(plain_list))
        self.assertEqual(sum("va_submission_payload_versions" in s for s in filtered), 1)

    def _touch(self, case, **values):
        db.session.execute(sa.update(VaDeathRegister).where(VaDeathRegister.death_id == case.death_id).values(**values))

    def test_attention_tiles_and_filters_share_one_predicate_and_stay_in_scope(self):
        now = datetime.now(UTC)
        flagged = self._register()
        self._touch(flagged, pending_flag="duplicate")
        overdue = self._register()
        self._touch(overdue, next_visit_at=now - timedelta(days=1))
        stuck = self._register()
        self._touch(stuck, updated_at=now - timedelta(days=31))
        future = self._register()
        self._touch(future, next_visit_at=now + timedelta(days=2))
        done = self._submitted_with_workflow("ready_for_coding")
        self._touch(done, next_visit_at=now - timedelta(days=5), updated_at=now - timedelta(days=60))
        outside = self._register(unit=self.c2)
        self._touch(outside, pending_flag="cancel", next_visit_at=now - timedelta(days=1))
        db.session.commit()
        self._login(str(self.sam.user_id))
        base = "/api/v1/intake/supervision/cases"

        body = self.client.get(base).get_json()
        tiles = body["tiles"]
        self.assertEqual(set(tiles), {"needs_decision", "overdue", "stuck", "total"})
        self.assertGreaterEqual(tiles["needs_decision"], 1)
        self.assertGreaterEqual(tiles["overdue"], 1)
        self.assertGreaterEqual(tiles["stuck"], 1)
        self.assertEqual(tiles["total"], sum(body["counts"].values()))

        def ids(query):
            reply = self.client.get(f"{base}?{query}")
            self.assertEqual(reply.status_code, 200, reply.get_json())
            return {row["death_id"] for row in reply.get_json()["cases"]}

        decision, late, old = ids("needs_decision=true"), ids("overdue=true"), ids("stuck=true")
        self.assertIn(str(flagged.death_id), decision)
        self.assertNotIn(str(overdue.death_id), decision)
        self.assertIn(str(overdue.death_id), late)
        self.assertNotIn(str(future.death_id), late)
        self.assertNotIn(str(done.death_id), late)  # submitted is not open
        self.assertIn(str(stuck.death_id), old)
        self.assertNotIn(str(done.death_id), old)
        self.assertNotIn(str(flagged.death_id), old)
        # The tile counts are the filters' sizes, filters on the request ignored.
        filtered = self.client.get(f"{base}?overdue=true&limit=1").get_json()
        self.assertEqual(filtered["tiles"], tiles)
        self.assertEqual(len(late), tiles["overdue"])
        self.assertEqual(len(decision), tiles["needs_decision"])
        self.assertEqual(len(old), tiles["stuck"])
        # Out of scope: present in the database, never counted or listed.
        self.assertNotIn(str(outside.death_id), decision | late | ids(""))
        for name in ("needs_decision", "overdue", "stuck"):
            self.assertEqual(self.client.get(f"{base}?{name}=maybe").status_code, 400)
        self.assertEqual(self.client.get(f"{base}?sort=sideways").status_code, 400)

    def test_a_second_complete_interview_without_a_flag_needs_a_decision(self):
        case = self._submitted_with_workflow("ready_for_coding")
        self.assertIsNone(case.pending_flag)
        db.session.add(VaWebIntakeDraft(
            project_id=self.PROJECT_ID, site_id=self.SITE_ID, death_id=case.death_id,
            form_id=f"{self.PROJECT_ID}{self.SITE_ID}01", user_id=self.ian.user_id,
            unique_id=case.unique_id, status="superseded", meta={"interviewOutcome": "completed"},
        ))
        db.session.commit()
        self._login(str(self.sam.user_id))
        base = "/api/v1/intake/supervision/cases"

        listed = self.client.get(f"{base}?needs_decision=true").get_json()
        decision = {row["death_id"] for row in listed["cases"]}
        self.assertIn(str(case.death_id), decision)
        self.assertGreaterEqual(listed["tiles"]["needs_decision"], 1)
        self.assertEqual(len(decision), listed["tiles"]["needs_decision"])
        # No flag waits, so the flag-only filter does not list it.
        flagged = {row["death_id"] for row in self.client.get(f"{base}?flagged=true").get_json()["cases"]}
        self.assertNotIn(str(case.death_id), flagged)

    def test_oldest_first_pages_by_keyset_both_ways(self):
        made = [self._register() for _ in range(3)]
        base_time = datetime.now(UTC) - timedelta(days=3)
        for i, case in enumerate(made):
            self._touch(case, updated_at=base_time + timedelta(hours=i))
        db.session.commit()
        self._login(str(self.sam.user_id))
        url = "/api/v1/intake/supervision/cases"

        def walk(sort):
            seen, cursor = [], None
            while True:
                query = f"{url}?sort={sort}&limit=2" + (f"&cursor={cursor}" if cursor else "")
                page = self.client.get(query).get_json()
                seen += [row["death_id"] for row in page["cases"]]
                cursor = page["next_cursor"]
                if not cursor:
                    return seen

        oldest, newest = walk("oldest"), walk("newest")
        self.assertEqual(len(oldest), len(set(oldest)))
        self.assertEqual(oldest, newest[::-1])
        wanted = [str(c.death_id) for c in made]
        self.assertEqual([i for i in oldest if i in wanted], wanted)

    def test_a_supervisor_marks_a_duplicate_directly(self):
        kept, duplicate = self._register(), self._register()
        sibling = self._register(unit=self.c2)
        db.session.commit()
        self._login(str(self.sam.user_id))
        url = f"/api/v1/intake/supervision/cases/{duplicate.death_id}/duplicate"
        body = {"duplicate_of": str(kept.death_id), "reason": "same death"}

        self.assertEqual(self.client.post(url, json=body).status_code, 400)  # no CSRF token
        response = self.client.post(url, json={"duplicate_of": str(sibling.death_id)}, headers=self._csrf_headers())
        self.assertEqual(response.status_code, 404)
        response = self.client.post(
            f"/api/v1/intake/supervision/cases/{sibling.death_id}/duplicate",
            json={"duplicate_of": str(kept.death_id)}, headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 404)
        self.assertEqual(self.client.post(url, json={}, headers=self._csrf_headers()).status_code, 400)
        self.assertEqual(db.session.get(VaDeathRegister, duplicate.death_id).status, "registered")

        response = self.client.post(url, json=body, headers=self._csrf_headers())
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertEqual(response.get_json()["case"]["state"], "duplicate")
        stored = db.session.get(VaDeathRegister, duplicate.death_id)
        db.session.refresh(stored)
        self.assertEqual(stored.duplicate_of_death_id, kept.death_id)
        rows = self._audit_rows(stored)
        self.assertEqual(
            rows["confirm_duplicate"].authorizing_grant_id,
            self._grant_id(self.sam, VaAccessRoles.interview_supervisor, org_unit_id=self.p1.org_unit_id),
        )

    def test_cancel_reopen_and_duplicate_log_their_reason_and_refuse_a_blank_one(self):
        case, kept, dup = self._register(), self._register(), self._register()
        db.session.commit()
        self._login(str(self.sam.user_id))
        base = "/api/v1/intake/supervision/cases"

        def post(death, action, **body):
            return self.client.post(f"{base}/{death.death_id}/{action}", json=body, headers=self._csrf_headers())

        self.assertEqual(post(case, "cancel", reason="  ").status_code, 400)
        self.assertEqual(db.session.get(VaDeathRegister, case.death_id).status, "registered")
        self.assertEqual(post(case, "cancel", reason="entered twice").status_code, 200)
        self.assertEqual(post(case, "reopen", reason="  ").status_code, 400)
        self.assertEqual(db.session.get(VaDeathRegister, case.death_id).status, "cancelled")
        self.assertEqual(post(case, "reopen", reason="was a real death").status_code, 200)
        self.assertEqual(
            post(dup, "duplicate", duplicate_of=str(kept.death_id), reason="same death as the kept one").status_code, 200
        )
        reasons = {
            (row.death_id, row.action): row.reason
            for row in db.session.scalars(
                sa.select(MapCaseTransition).where(MapCaseTransition.death_id.in_([case.death_id, dup.death_id]))
            )
        }
        self.assertEqual(reasons[(case.death_id, "supervisor_cancel")], "entered twice")
        self.assertEqual(reasons[(case.death_id, "reopen")], "was a real death")
        self.assertEqual(reasons[(dup.death_id, "confirm_duplicate")], "same death as the kept one")

    def test_a_direct_duplicate_mark_on_a_coded_case_waits_for_a_data_manager(self):
        kept = self._register()
        coded = self._submitted_with_workflow("coder_finalized")
        db.session.commit()
        self._login(str(self.sam.user_id))
        response = self.client.post(
            f"/api/v1/intake/supervision/cases/{coded.death_id}/duplicate",
            json={"duplicate_of": str(kept.death_id)}, headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertEqual(response.get_json()["case"]["pending_flag"], "duplicate")
        self.assertEqual(response.get_json()["case"]["state"], "submitted")

    # ── the In-charge and project_pi (digitva-0wc stage 5) ─────────────────

    def _user_with(self, key, role, **scope):
        user = self._get_or_make_user(f"sup.{key}@test.local", "Supervise123")
        db.session.add(VaUserAccessGrants(
            user_id=user.user_id, role=role, grant_status=VaStatuses.active, **scope,
        ))
        db.session.flush()
        return user

    def test_an_in_charge_supervises_its_subtree_and_not_the_siblings(self):
        incharge = self._user_with("incharge", VaAccessRoles.site_pi,
                                   scope_type=VaAccessScopeTypes.org_unit, org_unit_id=self.c1.org_unit_id)
        in_subtree, sibling = self._register(unit=self.s1), self._register(unit=self.c2)
        self.assertTrue(incharge.is_interview_supervisor())
        self.assertTrue(cases.is_interview_supervisor_for(incharge, in_subtree))
        self.assertFalse(cases.is_interview_supervisor_for(incharge, sibling))
        listed = set(db.session.scalars(
            sa.select(VaDeathRegister.death_id).where(cases.supervised_case_condition(incharge))
        ))
        self.assertIn(in_subtree.death_id, listed)
        self.assertNotIn(sibling.death_id, listed)

        self._login(str(incharge.user_id))
        from unittest import mock

        with mock.patch("app.routes.expo_client.export_ready", return_value=False):
            self.assertEqual(self.client.get("/intake/supervision").status_code, 200)

    def test_an_in_charge_ranks_with_a_supervisor_at_equal_depth(self):
        # Two grants on P1: an In-charge and a unit data manager. The In-charge
        # ranks with interview_supervisor, before the data manager.
        user = self._user_with("rank", VaAccessRoles.site_pi,
                               scope_type=VaAccessScopeTypes.org_unit, org_unit_id=self.p1.org_unit_id)
        db.session.add(VaUserAccessGrants(
            user_id=user.user_id, role=VaAccessRoles.data_manager, grant_status=VaStatuses.active,
            scope_type=VaAccessScopeTypes.org_unit, org_unit_id=self.p1.org_unit_id,
        ))
        db.session.flush()
        incharge = self._grant_id(user, VaAccessRoles.site_pi, org_unit_id=self.p1.org_unit_id)
        self.assertEqual(cases.supervising_grant(user, self._register()).grant_id, incharge)

    def test_an_in_charge_confirms_a_coded_duplicate_as_a_data_manager_would(self):
        incharge = self._user_with("incharge.dup", VaAccessRoles.site_pi,
                                   scope_type=VaAccessScopeTypes.org_unit, org_unit_id=self.c1.org_unit_id)
        kept = self._register()
        coded = self._submitted_with_workflow("coder_finalized")
        cases.flag_case(coded, actor=self.ian, kind="duplicate", duplicate_of=kept)
        cases.resolve_flag(coded, actor=incharge, confirm=True)
        row = self._audit_rows(coded)["confirm_duplicate"]
        self.assertEqual(
            row.authorizing_grant_id,
            self._grant_id(incharge, VaAccessRoles.site_pi, org_unit_id=self.c1.org_unit_id),
        )

    def test_project_pi_on_a_tree_project_supervises_the_whole_project(self):
        pi = self._user_with("pi.tree", VaAccessRoles.project_pi,
                             scope_type=VaAccessScopeTypes.project, project_id=self.PROJECT_ID)
        case = self._register(unit=self.c2)
        self.assertTrue(pi.is_interview_supervisor())
        self.assertTrue(cases.is_interview_supervisor_for(pi, case))
        self.assertEqual(
            cases.supervising_grant(pi, case).grant_id,
            self._grant_id(pi, VaAccessRoles.project_pi, project_id=self.PROJECT_ID),
        )
        # SUP02 has no tree: its project_pi supervises nothing there.
        other_pi = self._user_with("pi.site", VaAccessRoles.project_pi,
                                   scope_type=VaAccessScopeTypes.project, project_id=self.OTHER_PROJECT_ID)
        other = intake_svc.register_death(
            self.ian, project_id=self.OTHER_PROJECT_ID, site_id=self.OTHER_SITE_ID,
            deceased_name="Ravi", deceased_sex="male", date_of_death=_dod(), age_years=62,
        )
        self.assertFalse(other_pi.is_interview_supervisor())
        self.assertFalse(cases.is_interview_supervisor_for(other_pi, other))
        # The listing predicate agrees: the tree PI lists its project only.
        listed = set(db.session.scalars(
            sa.select(VaDeathRegister.death_id).where(cases.supervised_case_condition(pi))))
        self.assertIn(case.death_id, listed)
        self.assertNotIn(other.death_id, listed)
        self.assertFalse(set(db.session.scalars(
            sa.select(VaDeathRegister.death_id).where(cases.supervised_case_condition(other_pi)))))

    def test_non_pii_overseers_get_supervision_rows_without_names(self):
        # Web-intake item 14 (owner 2026-11-12, digitva-9xn9.22): a project PI
        # and a project-scope data manager hold no PII grant on a tree project,
        # so the supervision list and detail carry no names; Sam's unit
        # supervisor grant does.
        pi = self._user_with("pi.names", VaAccessRoles.project_pi,
                             scope_type=VaAccessScopeTypes.project, project_id=self.PROJECT_ID)
        case = self._register()
        db.session.commit()
        url = "/api/v1/intake/supervision/cases"

        self._login(str(self.sam.user_id))
        rows = {r["death_id"]: r for r in self.client.get(url).get_json()["cases"]}
        self.assertEqual(rows[str(case.death_id)]["deceased_name"], "Asha Devi")
        self.assertEqual(rows[str(case.death_id)]["registered_by_name"], self.ian.name)

        for user in (pi, self.dana):
            self._login(str(user.user_id))
            listed = self.client.get(url)
            self.assertEqual(listed.status_code, 200, listed.get_json())
            rows = {r["death_id"]: r for r in listed.get_json()["cases"]}
            self.assertIn(str(case.death_id), rows)
            row = rows[str(case.death_id)]
            self.assertIn("deceased_name", row)
            self.assertIsNone(row["deceased_name"])
            self.assertIsNone(row["registered_by_name"])
            self.assertIsNone(row["started_by_name"])
            detail = self.client.get(f"{url}/{case.death_id}")
            self.assertEqual(detail.status_code, 200, detail.get_json())
            self.assertIsNone(detail.get_json()["case"]["deceased_name"])
            self.assertIsNone(detail.get_json()["case"]["registered_by_name"])

    def test_supervisor_duplicates_carry_names_only_with_pii(self):
        pi = self._user_with("pi.dups", VaAccessRoles.project_pi,
                             scope_type=VaAccessScopeTypes.project, project_id=self.PROJECT_ID)
        case = self._register()
        dup = self._register(deceased_name="Asha D")
        db.session.commit()
        url = f"/api/v1/intake/supervision/cases/{case.death_id}/possible-duplicates"
        for user, expected in ((self.sam, "Asha D"), (pi, None)):
            self._login(str(user.user_id))
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200, response.get_json())
            rows = {r["death_id"]: r for r in response.get_json()["possible_duplicates"]}
            self.assertIn(str(dup.death_id), rows)
            self.assertIn("deceased_name", rows[str(dup.death_id)])
            self.assertEqual(rows[str(dup.death_id)]["deceased_name"], expected)

    def test_a_classical_site_pi_supervises_nothing(self):
        # A pair site_pi is outside the supervising roles.
        project_site_id = db.session.scalar(sa.select(VaProjectSites.project_site_id).filter_by(
            project_id=self.PROJECT_ID, site_id=self.SITE_ID))
        site_pi = self._user_with("sitepi.pair", VaAccessRoles.site_pi,
                                  scope_type=VaAccessScopeTypes.project_site, project_site_id=project_site_id)
        case = self._register()
        self.assertTrue(site_pi.is_site_pi())
        self.assertFalse(site_pi.is_interview_supervisor())
        self.assertFalse(cases.is_interview_supervisor_for(site_pi, case))

    def test_the_user_import_accepts_an_in_charge_with_a_unit_and_cadre(self):
        def row(**kw):
            base = {"email": "sup.ian@test.local", "name": "", "role": "site_pi",
                    "org_unit_code": "SC1", "cadre_code": "SMO", "language_codes": "", "phone": "",
                    "_line_number": 2}
            base.update(kw)
            return base

        plan = user_import.prepare(self.PROJECT_ID, [row()], actor=self.base_admin_user)
        self.assertEqual(plan[0]["role"], VaAccessRoles.site_pi)
        self.assertEqual(plan[0]["unit"].org_unit_id, self.c1.org_unit_id)
        with self.assertRaisesRegex(user_import.ProjectUserImportError, "requires an organization unit"):
            user_import.prepare(self.PROJECT_ID, [row(org_unit_code="", cadre_code="")], actor=self.base_admin_user)
        # digitva-4650: a health-system unit grant names the person's cadre.
        with self.assertRaisesRegex(user_import.ProjectUserImportError, "needs a cadre"):
            user_import.prepare(self.PROJECT_ID, [row(cadre_code="")], actor=self.base_admin_user)
