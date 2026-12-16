"""Tests for the /intake pages (app/routes/intake.py) and the /api/v1/intake JSON API
(app/routes/api/intake.py).

The route layer is thin, so these cover what only it can decide:
  - unauthenticated and non-interviewer callers are refused (401/403), with
    JSON for /api/v1/intake/* and a redirect/abort for the pages
  - browser-originated state changes require the X-CSRFToken header
  - the happy path: register a death -> start a draft -> save a
    section -> submit, each committing its own step
  - WebIntakeError maps to its status code and rolls the session back
"""
import hashlib
import json
import logging
import re
import uuid
from datetime import UTC, date, datetime, timedelta, timezone

import sqlalchemy as sa

from app import db
from app.models import (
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
    VaSubmissionsAuditlog,
    VaUserAccessGrants,
    VaWebIntakeDraft,
    VaWebIntakeDraftSection,
)
from app.services import organization_service as org
from app.services.runtime_form_sync_service import _ensure_legacy_project_site_rows
from tests.base import BaseTestCase
from tests.query_counter import count_statements


def _page_context(client):
    """The scope list the dashboard renders for its script."""
    html = client.get("/intake/").get_data(as_text=True)
    found = re.search(r'<script id="intake-context" type="application/json">(.*?)</script>', html, re.S)
    assert found is not None
    return json.loads(found.group(1))


class IntakeApiTests(BaseTestCase):
    PROJECT_ID = "WIA01"
    SITE_ID = "WA01"
    ODK_FORM_ID = "WIA01WA0101"

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        now = datetime.now(timezone.utc)

        db.session.add(VaProjectMaster(
            project_id=cls.PROJECT_ID,
            project_code=cls.PROJECT_ID,
            project_name="Intake Api Project",
            project_nickname="IntakeApi",
            project_status=VaStatuses.active,
            project_registered_at=now,
            project_updated_at=now,
            web_intake_mode="both",
        ))
        db.session.add(VaSiteMaster(
            site_id=cls.SITE_ID,
            site_name="Intake Api Site",
            site_abbr=cls.SITE_ID,
            site_status=VaStatuses.active,
            site_registered_at=now,
            site_updated_at=now,
        ))
        db.session.flush()
        db.session.add(VaProjectSites(
            project_id=cls.PROJECT_ID,
            site_id=cls.SITE_ID,
            project_site_status=VaStatuses.active,
            project_site_registered_at=now,
            project_site_updated_at=now,
        ))
        db.session.flush()
        _ensure_legacy_project_site_rows(cls.PROJECT_ID, cls.SITE_ID)
        db.session.add(VaForms(
            form_id=cls.ODK_FORM_ID,
            project_id=cls.PROJECT_ID,
            site_id=cls.SITE_ID,
            odk_form_id="ODK_INTAKE_API",
            odk_project_id="7",
            form_type="WHO VA 2022",
            form_source="odk",
            form_status=VaStatuses.active,
            form_registered_at=now,
            form_updated_at=now,
        ))
        db.session.flush()

        cls.interviewer = cls._get_or_make_user("api.interviewer@test.local", "IntakeApi123")
        db.session.add(VaUserAccessGrants(
            user_id=cls.interviewer.user_id,
            role=VaAccessRoles.interviewer,
            scope_type=VaAccessScopeTypes.project,
            project_id=cls.PROJECT_ID,
            notes="intake api test grant",
            grant_status=VaStatuses.active,
        ))
        db.session.commit()

        cls.interviewer_id = str(cls.interviewer.user_id)

    # ── helpers ────────────────────────────────────────────────────────────

    def _death_payload(self, **overrides):
        payload = {
            "project_id": self.PROJECT_ID,
            "site_id": self.SITE_ID,
            "deceased_name": "Bina Sahu",
            "deceased_sex": "female",
            "date_of_death": (date.today() - timedelta(days=5)).isoformat(),
            "age_years": 71,
        }
        payload.update(overrides)
        return payload

    def _start_draft(self, **body):
        response = self.client.post(
            "/api/v1/intake/drafts",
            json={"project_id": self.PROJECT_ID, "site_id": self.SITE_ID, **body},
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 201, response.get_json())
        return response.get_json()["draft"]

    # ── authentication and role ────────────────────────────────────────────

    def test_api_requires_authentication_with_json_401(self):
        response = self.client.get("/api/v1/intake/cases")
        self.assertEqual(response.status_code, 401)
        self.assertIn("error", response.get_json())

    def test_api_requires_the_interviewer_role(self):
        self._login(self.base_coder_id)
        response = self.client.get("/api/v1/intake/cases")
        self.assertEqual(response.status_code, 403)
        self.assertIn("interviewer", response.get_json()["error"])

        response = self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(), headers=self._csrf_headers()
        )
        self.assertEqual(response.status_code, 403)

    def test_pages_require_the_interviewer_role(self):
        self._login(self.base_coder_id)
        self.assertEqual(self.client.get("/intake/").status_code, 403)
        self.assertEqual(self.client.get("/intake/deaths/new").status_code, 403)

    def test_dashboard_renders_one_worklist_instead_of_the_two_old_lists(self):
        self._login(self.interviewer_id)
        response = self.client.get("/intake/")
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        for marker in ('id="intake-worklist"', 'id="intake-chips"', 'id="intake-mine"',
                       'id="intake-load-more"', 'js/intake/intake_worklist.js',
                       'id="intake-scope"', 'id="intake-new-death"', 'id="intake-new-direct"'):
            self.assertIn(marker, html)
        self.assertIn('data-user-tz="', html)
        for gone in ('id="intake-drafts"', 'id="intake-deaths"', "My drafts", "Registered deaths"):
            self.assertNotIn(gone, html)

    def test_pages_redirect_an_anonymous_visitor_to_login(self):
        response = self.client.get("/intake/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("valogin", response.headers["Location"])

    # ── CSRF ───────────────────────────────────────────────────────────────

    def test_state_changing_calls_require_the_csrf_header(self):
        self._login(self.interviewer_id)
        self.assertEqual(
            self.client.post("/api/v1/intake/deaths", json=self._death_payload()).status_code, 400
        )
        self.assertEqual(
            self.client.post(
                "/api/v1/intake/drafts",
                json={"project_id": self.PROJECT_ID, "site_id": self.SITE_ID},
            ).status_code,
            400,
        )
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaDeathRegister)), 0)

    def test_reads_do_not_require_the_csrf_header(self):
        self._login(self.interviewer_id)
        self.assertEqual(self.client.get("/api/v1/intake/cases").status_code, 200)
        self.assertEqual(self.client.get("/api/v1/intake/drafts").status_code, 200)

    def test_draft_list_carries_each_drafts_saved_section_count_and_deceased_name(self):
        self._login(self.interviewer_id)
        drafts = []
        for name in ("Asha Devi", "Bina Sahu"):
            response = self.client.post(
                "/api/v1/intake/deaths", json=self._death_payload(deceased_name=name), headers=self._csrf_headers()
            )
            self.assertEqual(response.status_code, 201, response.get_json())
            drafts.append(self._start_draft(death_id=response.get_json()["case"]["death_id"]))
        saved = self.client.patch(
            f"/api/v1/intake/drafts/{drafts[0]['draft_id']}",
            json={"sections": {"consent": {"Id10013": "yes"}, "background": {"Id10019": "female"}}},
            headers=self._csrf_headers(),
        )
        self.assertEqual(saved.status_code, 200, saved.get_json())

        listed = {d["draft_id"]: d for d in self.client.get("/api/v1/intake/drafts").get_json()["drafts"]}
        self.assertIn(drafts[0]["draft_id"], listed)
        self.assertIn(drafts[1]["draft_id"], listed)
        self.assertEqual(listed[drafts[0]["draft_id"]]["sections_saved"], 2)
        self.assertEqual(listed[drafts[0]["draft_id"]]["deceased_name"], "Asha Devi")
        self.assertEqual(listed[drafts[1]["draft_id"]]["sections_saved"], 0)
        self.assertEqual(listed[drafts[1]["draft_id"]]["deceased_name"], "Bina Sahu")

    def test_draft_list_carries_the_cases_sex_age_and_date_of_death_for_filtering(self):
        self._login(self.interviewer_id)
        dod = (date.today() - timedelta(days=9)).isoformat()
        response = self.client.post(
            "/api/v1/intake/deaths",
            json=self._death_payload(deceased_sex="male", age_years=4, date_of_death=dod),
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 201, response.get_json())
        linked = self._start_draft(death_id=response.get_json()["case"]["death_id"])
        direct = self._start_draft()

        listed = {d["draft_id"]: d for d in self.client.get("/api/v1/intake/drafts").get_json()["drafts"]}
        self.assertIn(linked["draft_id"], listed)
        row = listed[linked["draft_id"]]
        self.assertEqual((row["deceased_sex"], row["age_years"], row["date_of_death"]), ("male", 4, dod))
        self.assertIs(row["date_of_death_year_only"], False)
        self.assertIn(direct["draft_id"], listed)
        row = listed[direct["draft_id"]]
        self.assertEqual((row["deceased_sex"], row["age_years"], row["date_of_death"]), (None, None, None))
        self.assertNotIn("date_of_death_year_only", row)

    # ── page context (no bootstrap route: the page renders it) ─────────────

    def test_dashboard_renders_csrf_token_and_scope_for_its_script(self):
        self._login(self.interviewer_id)
        html = self.client.get("/intake/").get_data(as_text=True)
        found = re.search(r'id="intake-worklist" data-csrf="([^"]+)"', html)
        self.assertIsNotNone(found)
        context = _page_context(self.client)
        self.assertEqual(
            [(c["project_id"], c["site_id"]) for c in context],
            [(self.PROJECT_ID, self.SITE_ID)],
        )
        self.assertEqual(context[0]["web_intake_mode"], "both")
        self.assertEqual(self.client.get("/intake/api/bootstrap").status_code, 404)

    # ── case detail (digitva-p6fs.24) ──────────────────────────────────────

    def test_case_detail_is_for_interviewers_in_scope_with_full_contacts(self):
        url = f"/api/v1/intake/cases/{uuid.uuid4()}"
        self.assertEqual(self.client.get(url).status_code, 401)
        self._login(self.base_coder_id)
        self.assertEqual(self.client.get(url).status_code, 403)

        self._login(self.interviewer_id)
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.get("/api/v1/intake/cases/not-a-uuid").status_code, 404)
        created = self.client.post(
            "/api/v1/intake/deaths",
            json=self._death_payload(informant_name="Mohan Das", informant_phone="9876543210",
                                     address_village_ward="Ward 4", father_name="Hari Das"),
            headers=self._csrf_headers(),
        )
        self.assertEqual(created.status_code, 201, created.get_json())
        death_id = created.get_json()["case"]["death_id"]

        response = self.client.get(f"/api/v1/intake/cases/{death_id}")
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertEqual(response.headers["Cache-Control"], "no-store")
        case = response.get_json()["case"]
        self.assertEqual(case["informant"]["phone"], "9876543210")
        self.assertEqual(case["informant"]["name"], "Mohan Das")
        self.assertEqual(case["household_address"]["village_ward"], "Ward 4")
        # The detail's own fields carry no parents' names; its prefill, for an
        # interview started offline, keeps what it always carried.
        self.assertNotIn("Hari Das", json.dumps({k: v for k, v in case.items() if k != "prefill"}))
        self.assertEqual(case["prefill"]["answers"]["Id10007"], "Mohan Das")
        self.assertIsNone(case["my_draft_id"])
        self.assertNotIn("form", case["links"])
        self.assertEqual(case["links"]["start_interview"], "/api/v1/intake/drafts")
        self.assertEqual(case["links"]["visit"], f"/api/v1/intake/cases/{death_id}/visit")

        draft = self._start_draft(death_id=death_id)
        case = self.client.get(f"/api/v1/intake/cases/{death_id}").get_json()["case"]
        self.assertEqual(case["my_draft_id"], draft["draft_id"])
        self.assertEqual(case["links"]["form"], f"/intake/form/{draft['draft_id']}")
        self.assertEqual(case["state"], "in_progress")

    def test_a_registration_is_exact_and_a_corrected_date_clears_a_year_only_marker(self):
        self._login(self.interviewer_id)
        death_id = self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(), headers=self._csrf_headers(),
        ).get_json()["case"]["death_id"]
        death = db.session.get(VaDeathRegister, uuid.UUID(death_id))
        self.assertIsNotNone(death.date_of_death)
        self.assertIs(death.date_of_death_year_only, False)

        def listed():
            rows = self.client.get("/api/v1/intake/cases", query_string={"project_id": self.PROJECT_ID}).get_json()
            return next(r for r in rows["cases"] if r["death_id"] == death_id)

        self.assertIs(listed()["date_of_death_year_only"], False)
        death.date_of_death_year_only = None  # a case from before the marker
        db.session.commit()
        row = listed()
        self.assertIsNotNone(row["date_of_death"])
        self.assertNotIn("date_of_death_year_only", row)
        death.date_of_death_year_only = True  # as an interview's year-only answer leaves it
        db.session.commit()
        self.assertIs(listed()["date_of_death_year_only"], True)
        register = self.client.get("/api/v1/intake/deaths", query_string={
            "project_id": self.PROJECT_ID, "site_id": self.SITE_ID}).get_json()["deaths"]
        self.assertIs(next(r for r in register if r["death_id"] == death_id)["date_of_death_year_only"], True)
        url = f"/api/v1/intake/deaths/{death_id}"
        # An edit that leaves the date alone leaves the marker.
        self.assertEqual(self.client.patch(url, json={"remarks": "ok"}, headers=self._csrf_headers()).status_code, 200)
        db.session.refresh(death)
        self.assertIs(death.date_of_death_year_only, True)
        corrected = (date.today() - timedelta(days=3)).isoformat()
        fixed = self.client.patch(url, json={"date_of_death": corrected}, headers=self._csrf_headers())
        self.assertEqual(fixed.status_code, 200, fixed.get_json())
        db.session.refresh(death)
        self.assertEqual(death.date_of_death.isoformat(), corrected)
        self.assertIs(death.date_of_death_year_only, False)

    def test_a_death_correction_refuses_an_unknown_field_and_changes_nothing(self):
        self._login(self.interviewer_id)
        death_id = self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(), headers=self._csrf_headers(),
        ).get_json()["case"]["death_id"]
        url = f"/api/v1/intake/deaths/{death_id}"
        # Present: a known field is corrected.
        fixed = self.client.patch(url, json={"remarks": "ok"}, headers=self._csrf_headers())
        self.assertEqual(fixed.status_code, 200, fixed.get_json())
        for body in ({"remarks": "typo", "deceased_nmae": "x"}, {"if_updated_at": None, "nope": 1}):
            response = self.client.patch(url, json=body, headers=self._csrf_headers())
            self.assertEqual(
                (response.status_code, response.get_json()["code"]), (422, "invalid_death"), body)
            self.assertIn("Unknown field", response.get_json()["error"])
        death = db.session.get(VaDeathRegister, uuid.UUID(death_id))
        db.session.refresh(death)
        self.assertEqual(death.remarks, "ok")

    def test_browser_submit_after_a_teammate_won_replies_superseded_and_leaves_the_case(self):
        self._login(self.interviewer_id)
        death_id = self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(), headers=self._csrf_headers(),
        ).get_json()["case"]["death_id"]
        other = self._get_or_make_user("api.parallel.other@test.local", "IntakeApi123")
        db.session.add(VaUserAccessGrants(
            user_id=other.user_id, role=VaAccessRoles.interviewer, scope_type=VaAccessScopeTypes.project,
            project_id=self.PROJECT_ID, notes="parallel interviewer", grant_status=VaStatuses.active,
        ))
        db.session.flush()
        mine = self._start_draft(death_id=death_id)
        self._login(str(other.user_id))
        theirs = self._start_draft(death_id=death_id)
        self.assertNotEqual(mine["draft_id"], theirs["draft_id"])

        def completion(**data):
            return {"completion": {"valid": True, "issues": [], "data": {
                "Id10013": "yes", "Id10017": "Bina", "Id10018": "Sahu", "Id10019": "female",
                "Id10023": (date.today() - timedelta(days=5)).isoformat(), "finalAgeInYears": "71",
                "narr_language": "english", **data}}}

        won = self.client.post(f"/api/v1/intake/drafts/{theirs['draft_id']}/submit",
                               json=completion(), headers=self._csrf_headers())
        self.assertEqual(won.status_code, 201, won.get_json())
        self._login(self.interviewer_id)
        late = self.client.post(f"/api/v1/intake/drafts/{mine['draft_id']}/submit",
                                json=completion(Id10017="Other"), headers=self._csrf_headers())
        self.assertEqual(late.status_code, 200, late.get_json())
        body = late.get_json()
        self.assertIsNone(body["va_sid"])
        self.assertIs(body["superseded"], True)
        self.assertIsNone(body["validation_err"])
        self.assertEqual(body["draft"]["status"], "superseded")
        case = db.session.get(VaDeathRegister, death_id)
        self.assertEqual((case.status, case.deceased_name, case.va_sid), ("submitted", "Bina Sahu", won.get_json()["va_sid"]))
        # The case detail still hides the winner's submission id from this interviewer.
        self.assertIsNone(self.client.get(f"/api/v1/intake/cases/{death_id}").get_json()["case"]["va_sid"])

    def test_parallel_interviewers_are_nudged_when_a_draft_starts_and_when_a_teammate_wins(self):
        self._login(self.interviewer_id)
        death_id = self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(), headers=self._csrf_headers(),
        ).get_json()["case"]["death_id"]
        users = {}
        for name in ("a", "b", "c"):
            user = self._get_or_make_user(f"api.nudge.{name}@test.local", "IntakeApi123")
            db.session.add(VaUserAccessGrants(
                user_id=user.user_id, role=VaAccessRoles.interviewer, scope_type=VaAccessScopeTypes.project,
                project_id=self.PROJECT_ID, notes="nudge interviewer", grant_status=VaStatuses.active,
            ))
            users[name] = user
        db.session.flush()

        def rows(name):
            db.session.expire_all()
            return [
                (r.kind, r.project_id, str(r.death_id), str(r.draft_id), r.va_sid)
                for r in db.session.scalars(
                    sa.select(MapUserNotification).where(MapUserNotification.user_id == users[name].user_id)
                    .order_by(MapUserNotification.id))
            ]

        drafts = {}
        for name in ("a", "b", "c"):
            self._login(str(users[name].user_id))
            drafts[name] = self._start_draft(death_id=death_id)["draft_id"]
            self._start_draft(death_id=death_id)  # resuming one's own draft nudges nobody
        def started(name):
            return ("other_draft_started", self.PROJECT_ID, death_id, drafts[name], None)

        self.assertEqual(rows("a"), [started("a"), started("a")])  # b and c started after a
        self.assertEqual(rows("b"), [started("b")])  # c started after b
        self.assertEqual(rows("c"), [])

        self._login(str(users["c"].user_id))
        won = self.client.post(f"/api/v1/intake/drafts/{drafts['c']}/submit", headers=self._csrf_headers(), json={
            "completion": {"valid": True, "issues": [], "data": {
                "Id10013": "yes", "Id10017": "Bina", "Id10018": "Sahu", "Id10019": "female",
                "Id10023": (date.today() - timedelta(days=5)).isoformat(), "finalAgeInYears": "71",
                "narr_language": "english"}}})
        self.assertEqual(won.status_code, 201, won.get_json())
        def closed(name):
            return ("case_submitted_by_other", self.PROJECT_ID, death_id, drafts[name], None)

        self.assertEqual(rows("a")[-1], closed("a"))
        self.assertEqual(rows("b")[-1], closed("b"))
        self.assertEqual((len(rows("a")), len(rows("b")), len(rows("c"))), (3, 2, 0))

        # Their late submit becomes a superseded copy: the case is already closed, nobody is told again.
        self._login(str(users["a"].user_id))
        late = self.client.post(f"/api/v1/intake/drafts/{drafts['a']}/submit", headers=self._csrf_headers(), json={
            "completion": {"valid": True, "issues": [], "data": {"Id10013": "yes", "narr_language": "english"}}})
        self.assertEqual(late.status_code, 200, late.get_json())
        self.assertEqual((len(rows("a")), len(rows("b")), len(rows("c"))), (3, 2, 0))

    def test_case_detail_carries_prefill_only_for_a_caller_who_may_start_or_resume(self):
        self._login(self.interviewer_id)
        created = self.client.post(
            "/api/v1/intake/deaths",
            json=self._death_payload(informant_name="Mohan Das", father_name="Hari Das"),
            headers=self._csrf_headers(),
        )
        death_id = created.get_json()["case"]["death_id"]
        # Startable: the registrant's own reply and detail carry the prefill.
        self.assertIn("prefill", created.get_json()["case"])
        self.assertEqual(self.client.get(f"/api/v1/intake/cases/{death_id}").get_json()["case"]["prefill"]["answers"]["Id10061"], "Hari Das")

        other = self._get_or_make_user("api.prefill.other@test.local", "IntakeApi123")
        db.session.add(VaUserAccessGrants(
            user_id=other.user_id, role=VaAccessRoles.interviewer, scope_type=VaAccessScopeTypes.project,
            project_id=self.PROJECT_ID, notes="prefill rule interviewer", grant_status=VaStatuses.active,
        ))
        db.session.flush()
        self._login(str(other.user_id))
        detail = self.client.get(f"/api/v1/intake/cases/{death_id}").get_json()["case"]
        self.assertIn("prefill", detail)  # open case, no draft: any interviewer in scope may start it

        # Another interviewer's draft does not withhold it: both are prefilled, and the
        # other gets the warning: a flag, a time and the interviewer's name (owner,
        # 2026-11-05), never their id.
        self._login(self.interviewer_id)
        draft = self._start_draft(death_id=death_id)
        mine = self.client.get(f"/api/v1/intake/cases/{death_id}").get_json()["case"]
        self.assertEqual(mine["my_draft_id"], draft["draft_id"])
        self.assertIn("prefill", mine)
        self._login(str(other.user_id))
        response = self.client.get(f"/api/v1/intake/cases/{death_id}")
        self.assertEqual(response.status_code, 200)
        held = response.get_json()["case"]
        self.assertEqual(held["unique_id"], mine["unique_id"])
        self.assertEqual(held["prefill"]["answers"]["Id10061"], "Hari Das")
        self.assertIs(held["other_draft_active"], True)
        self.assertIsNotNone(held["other_draft_started_at"])
        self.assertTrue(self.interviewer.name)
        self.assertEqual(held["other_draft_started_by"], self.interviewer.name)
        self.assertIsNone(held["my_draft_id"])
        self.assertNotIn(self.interviewer_id, json.dumps(held))
        self._login(self.interviewer_id)
        self.assertIs(self.client.get(f"/api/v1/intake/cases/{death_id}").get_json()["case"]["other_draft_active"], False)

        # A closed case: absent even for its registrant.
        self._login(self.interviewer_id)
        closed_id = self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(father_name="Ram Das"), headers=self._csrf_headers(),
        ).get_json()["case"]["death_id"]
        db.session.get(VaDeathRegister, closed_id).status = "submitted"
        db.session.flush()
        closed = self.client.get(f"/api/v1/intake/cases/{closed_id}").get_json()["case"]
        self.assertEqual(closed["state"], "submitted")
        self.assertNotIn("prefill", closed)

    # ── happy path ─────────────────────────────────────────────────────────

    def test_register_list_start_save_and_submit(self):
        self._login(self.interviewer_id)

        response = self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(), headers=self._csrf_headers()
        )
        self.assertEqual(response.status_code, 201, response.get_json())
        death = response.get_json()["case"]
        self.assertRegex(death["unique_id"], rf"^{self.PROJECT_ID}-[0-9]{{6,}}$")
        self.assertEqual(death["state"], "registered")

        listed = self.client.get(
            f"/api/v1/intake/deaths?project_id={self.PROJECT_ID}&site_id={self.SITE_ID}"
        ).get_json()["deaths"]
        self.assertIn(death["death_id"], [d["death_id"] for d in listed])

        draft = self._start_draft(death_id=death["death_id"])
        self.assertEqual(draft["death_id"], death["death_id"])
        self.assertEqual(draft["unique_id"], death["unique_id"])

        saved = self.client.patch(
            f"/api/v1/intake/drafts/{draft['draft_id']}",
            json={
                "sections": {"consent": {"Id10013": "yes"}, "background": {"Id10019": "female"}},
                "current_section": "background",
                "meta": {"schemaVersion": 1, "formVersion": "2022"},
            },
            headers=self._csrf_headers(),
        )
        self.assertEqual(saved.status_code, 200, saved.get_json())
        self.assertEqual(saved.get_json()["saved_sections"], 2)
        self.assertEqual(
            db.session.scalar(
                sa.select(sa.func.count())
                .select_from(VaWebIntakeDraftSection)
                .where(VaWebIntakeDraftSection.draft_id == draft["draft_id"])
            ),
            2,
        )

        fetched = self.client.get(f"/api/v1/intake/drafts/{draft['draft_id']}").get_json()
        self.assertEqual(fetched["envelope"]["currentSection"], "background")
        self.assertEqual(fetched["envelope"]["data"]["Id10013"], "yes")

        db.session.get(VaProjectMaster, self.PROJECT_ID).project_country_iso3 = "BGD"
        db.session.commit()
        with count_statements() as statements:
            submitted = self.client.post(
                f"/api/v1/intake/drafts/{draft['draft_id']}/submit",
                json={
                    "completion": {
                        "valid": True,
                        "issues": [],
                        "data": {
                            "Id10013": "yes",
                            "Id10017": "Bina",
                            "Id10018": "Sahu",
                            "Id10019": "female",
                            # The calculated date of death (Id10023_a / _b).
                            "Id10023": (date.today() - timedelta(days=5)).isoformat(),
                            "finalAgeInYears": "71",
                            "narr_language": "english",
                        },
                    }
                },
                headers=self._csrf_headers(),
            )
        # Ceiling on the measured 72 (every read a PK or indexed lookup).
        self.assertLessEqual(len(statements), 80)
        self.assertEqual(submitted.status_code, 201, submitted.get_json())
        va_sid = submitted.get_json()["va_sid"]
        self.assertIsNotNone(db.session.get(VaSubmissions, va_sid))
        # rou1: stamped with the project's country at ingest.
        self.assertEqual(db.session.get(VaSubmissions, va_sid).va_country_iso3, "BGD")
        self.assertEqual(submitted.get_json()["draft"]["status"], "submitted")
        self.assertIs(submitted.get_json()["superseded"], False)
        self.assertEqual(
            db.session.get(VaDeathRegister, death["death_id"]).status, "submitted"
        )
        # A submission whose answers don't disagree with the server's own
        # relevant/constraint re-derivation carries no validation_err entries.
        self.assertEqual(submitted.get_json()["validation_err"], [])

    def test_submit_returns_a_constraint_disagreement_without_refusing_the_submission(self):
        """beads digitva-cal.2: the server re-derives constraint itself and
        records a disagreement, but a client "valid: true" is still accepted
        -- see docs/policy/xform-expression-evaluator.md and the owner's
        accept-and-record decision on that bead."""
        self._login(self.interviewer_id)
        draft = self._start_draft()

        submitted = self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/submit",
            json={
                "completion": {
                    "valid": True,
                    "issues": [],
                    "data": {
                        "Id10013": "yes",
                        "Id10017": "Bina",
                        "Id10018": "Sahu",
                        "Id10019": "female",
                        # The calculated date of death (Id10023_a / _b).
                        "Id10023": (date.today() - timedelta(days=5)).isoformat(),
                        "finalAgeInYears": "71",
                        "narr_language": "english",
                        # Id10021 (date of birth) is relevant once Id10020 is
                        # "yes", and its constraint is ". <= today()" -- a
                        # future date fails it even though the client claims
                        # the whole questionnaire is valid.
                        "Id10020": "yes",
                        "Id10021": "2099-01-01",
                    },
                }
            },
            headers=self._csrf_headers(),
        )
        self.assertEqual(submitted.status_code, 201, submitted.get_json())
        body = submitted.get_json()
        self.assertIn(
            {"question": "Id10021", "rule": "constraint"}, body["validation_err"]
        )
        # No answer value anywhere in the response -- these entries are
        # PII-free by design.
        self.assertNotIn("2099-01-01", submitted.get_data(as_text=True))

    def test_form_page_takes_its_locale_and_instrument_from_form_options(self):
        """The rendered page must not decide anything the project owns.

        Contract: docs/policy/va-web-form-options.md. The locale used to be
        hardcoded ``"en"`` in the template; it now comes from
        ``/api/v1/organization/<project_id>/form-options``, which the page can
        only call because the draft JSON carries ``project_id``, narrowed by
        the interviewer's own remembered choice.
        """
        self._login(self.interviewer_id)
        draft = self._start_draft()
        body = self.client.get(f"/intake/form/{draft['draft_id']}").get_data(as_text=True)

        self.assertNotIn('setAttribute("locale", "en")', body)
        self.assertIn("const locale = workingLocale(options);", body)
        # The attribute is set by applyLocale, alongside the instrument copy
        # that carries that locale's translations.
        self.assertIn('el.setAttribute("locale", locale);', body)
        # The working language is chosen from what the project serves and
        # remembered per browser, never stored server-side.
        self.assertIn("options.available_locales", body)

    def test_form_page_csp_allows_blob_audio_without_widening_other_pages(self):
        self._login(self.interviewer_id)
        draft = self._start_draft()
        previous_store = self.app.config["ATTACHMENT_STORE"]
        try:
            # Exercise the same S3-origin policy that production uses without
            # constructing an S3 client or changing the attachment endpoint.
            self.app.config["ATTACHMENT_STORE"] = "s3"
            dashboard_csp = self.client.get("/intake/").headers["Content-Security-Policy"]
            form_csp = self.client.get(
                f"/intake/form/{draft['draft_id']}"
            ).headers["Content-Security-Policy"]
            dashboard_after_csp = self.client.get("/intake/").headers[
                "Content-Security-Policy"
            ]
        finally:
            self.app.config["ATTACHMENT_STORE"] = previous_store

        def directives(header):
            return dict(part.strip().split(" ", 1) for part in header.split(";"))

        dashboard = directives(dashboard_csp)
        form = directives(form_csp)
        self.assertEqual(dashboard_after_csp, dashboard_csp)
        self.assertNotIn("blob:", dashboard["media-src"])
        self.assertIn("blob:", form["media-src"])
        self.assertIn("https://s3.ap-south-1.amazonaws.com", form["media-src"])
        self.assertIn(
            "https://digitva-test-attachments.s3.ap-south-1.amazonaws.com",
            form["media-src"],
        )
        self.assertIn("https://s3.ap-south-1.amazonaws.com", form["img-src"])
        for directive in dashboard:
            if directive in {"img-src", "media-src"}:
                self.assertTrue(form[directive].startswith("'self'"))
            else:
                self.assertEqual(form[directive], dashboard[directive])

    def test_form_page_header_shows_names_with_codes_in_a_tooltip(self):
        """digitva-wdj: "Case id X · {project_id} / {site_id}" was meaningless
        to an interviewer; the header now shows the project/site names, and
        the codes move to a title tooltip instead of disappearing."""
        self._login(self.interviewer_id)
        draft = self._start_draft()
        body = self.client.get(f"/intake/form/{draft['draft_id']}").get_data(as_text=True)

        self.assertIn(f'title="{self.PROJECT_ID} / {self.SITE_ID}"', body)
        self.assertIn("Intake Api Project / Intake Api Site", body)

    def test_form_page_header_shows_org_unit_name_and_level_for_tree_projects(self):
        org.seed_default_organization(self.PROJECT_ID)
        levels = {lv.level_code: lv for lv in org.list_levels(self.PROJECT_ID)}
        district = org.create_unit(
            self.PROJECT_ID,
            org_level_id=levels["district"].org_level_id,
            unit_code="HDR01",
            unit_name="Header District",
        )
        self._login(self.interviewer_id)
        draft = self._start_draft(org_unit_id=str(district.org_unit_id))
        body = self.client.get(f"/intake/form/{draft['draft_id']}").get_data(as_text=True)

        self.assertIn(f"{levels['district'].level_name} Header District", body)

    def test_form_page_pinned_summary_markup_and_prefill_seed_are_present(self):
        """The pinned deceased summary (name, date of death, age, sex) is
        seeded from the death-register prefill on load and kept live from
        draftStore.save() -- see docs/policy/web-intake.md."""
        self._login(self.interviewer_id)
        death = self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(deceased_name="Bina Sahu"),
            headers=self._csrf_headers(),
        ).get_json()["case"]
        draft = self._start_draft(death_id=death["death_id"])
        body = self.client.get(f"/intake/form/{draft['draft_id']}").get_data(as_text=True)

        self.assertIn('id="wv-summary-bar"', body)
        self.assertIn('id="wv-sum-name"', body)
        self.assertIn('id="wv-sum-dod"', body)
        self.assertIn('id="wv-sum-age"', body)
        self.assertIn('id="wv-sum-sex"', body)
        # The seed reads PREFILL.deceased, embedded by the route from the
        # draft's own prefill (death-register derived).
        self.assertIn("Bina", body)
        self.assertIn("givenNames", body)
        # Updated live on every host draftStore.save() call, not on a timer
        # or a re-render.
        self.assertIn("updateSummary(summaryFromAnswers(draft.data));", body)
        self.assertIn('"digitva.intake.locale"', body)
        # Translations are fetched per locale from the serving endpoint and
        # applied client-side to a copy of the pre-built instrument (WP6).
        self.assertIn("/api/v1/instruments/", body)
        self.assertIn("applyTranslations(baseInstrument, translations, locale)", body)
        self.assertIn("js/intake/translations.js", body)
        # English beside the translation (digitva-mxn): a remembered toggle
        # in the locale bar, forced on for a locale under review.
        self.assertIn('"digitva.intake.showEnglish"', body)
        self.assertIn('label.textContent = "Show English";', body)
        self.assertIn('el.toggleAttribute("show-english"', body)
        self.assertIn("entry.under_review", body)
        # The per-section autosave map must follow the selected instrument too,
        # or a second INSTRUMENTS entry would be split by WHO 2022's sections.
        self.assertNotIn("const instrument = WhoVa.whoVa2022Instrument", body)
        self.assertIn("sectionOf = sectionMapFor(chosenInstrument)", body)
        # A form type is a layer on a standard instrument, so the instrument is
        # resolved from the served instrument_code, never from form_type_code.
        self.assertNotIn(
            "INSTRUMENT_FACTORIES[defaultFormType.form_type_code]", body
        )
        self.assertIn(
            "INSTRUMENT_FACTORIES[defaultFormType.instrument_code]", body
        )
        # The layers a project enabled decide what the instrument carries, so
        # the factory is called with the served list rather than the all-on
        # constant (digitva-thr).
        self.assertIn("buildInstrument(options.enabled_extensions || [])", body)
        self.assertIn("/form-options", body)
        self.assertIn(f'"project_id": "{self.PROJECT_ID}"', body)

    def test_form_page_renders_for_the_owner_and_404s_for_anyone_else(self):
        self._login(self.interviewer_id)
        draft = self._start_draft()
        self.assertEqual(self.client.get(f"/intake/form/{draft['draft_id']}").status_code, 200)

        other = self._get_or_make_user("api.interviewer2@test.local", "IntakeApi123")
        db.session.add(VaUserAccessGrants(
            user_id=other.user_id,
            role=VaAccessRoles.interviewer,
            scope_type=VaAccessScopeTypes.project,
            project_id=self.PROJECT_ID,
            notes="second intake api interviewer",
            grant_status=VaStatuses.active,
        ))
        db.session.flush()
        self._login(str(other.user_id))
        self.assertEqual(self.client.get(f"/intake/form/{draft['draft_id']}").status_code, 404)

    # ── error mapping ──────────────────────────────────────────────────────

    def test_service_errors_map_to_their_status_codes(self):
        self._login(self.interviewer_id)

        response = self.client.post(
            "/api/v1/intake/deaths",
            json=self._death_payload(deceased_sex="other"),
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 422)

        response = self.client.post(
            "/api/v1/intake/deaths",
            json=self._death_payload(project_id=self.BASE_PROJECT_ID, site_id=self.BASE_SITE_ID),
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 403)

        self.assertEqual(
            self.client.get("/api/v1/intake/drafts/not-a-uuid").status_code, 404
        )
        self.assertEqual(
            self.client.get("/api/v1/intake/deaths").status_code, 400
        )

        draft = self._start_draft()
        response = self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/submit",
            json={"completion": {"valid": False, "data": {"Id10013": "yes"}}},
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 422)

    def test_a_refused_outcome_with_consent_yes_names_both_questions(self):
        self._login(self.interviewer_id)
        draft = self._start_draft()
        response = self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/submit",
            json={"completion": {"valid": True, "data": {"Id10013": "yes", "interview_outcome": "refused"}}},
            headers=self._csrf_headers(),
        )
        body = response.get_json()
        self.assertEqual(response.status_code, 422, body)
        self.assertEqual(body["code"], "outcome_conflicts_consent")
        self.assertEqual(body["fields"], ["Id10013", "interview_outcome"])
        # Every other intake error body keeps its two keys.
        other = self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/submit",
            json={"completion": {"valid": False, "data": {"Id10013": "yes"}}},
            headers=self._csrf_headers(),
        )
        other_body = other.get_json()
        self.assertEqual(other.status_code, 422, other_body)
        self.assertEqual(other_body["code"], "invalid_interview")
        self.assertIn("error", other_body)
        self.assertNotIn("fields", other_body)

    def test_an_incomplete_interview_is_stored_and_the_case_waits(self):
        """Decision 8: an invalid form with an incomplete interview_outcome and
        the minimum identity is accepted; the case goes to not_reachable."""
        self._login(self.interviewer_id)
        draft = self._start_draft()
        response = self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/submit",
            json={"completion": {"valid": False, "data": {
                "Id10013": "yes",
                "Id10017": "Bina",
                "Id10018": "Sahu",
                "Id10019": "female",
                "Id10023": (date.today() - timedelta(days=5)).isoformat(),
                "interview_outcome": "respondent_unavailable",
            }}},
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 201, response.get_json())
        self.assertIsNotNone(db.session.get(VaSubmissions, response.get_json()["va_sid"]))
        case = db.session.get(VaDeathRegister, draft["death_id"])
        self.assertEqual(case.status, "not_reachable")
        self.assertIsNone(case.va_sid)

    def test_a_rejected_registration_leaves_nothing_behind(self):
        self._login(self.interviewer_id)
        before = db.session.scalar(sa.select(sa.func.count()).select_from(VaDeathRegister))
        response = self.client.post(
            "/api/v1/intake/deaths",
            json=self._death_payload(date_of_death=(date.today() + timedelta(days=2)).isoformat()),  # future in IST too, even just after IST midnight
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 422)
        self.assertEqual(
            db.session.scalar(sa.select(sa.func.count()).select_from(VaDeathRegister)), before
        )

    # ── partial birth date and locked prefill (digitva-tld2, p6fs.9) ───────

    def test_register_api_accepts_and_returns_a_partial_birth_date(self):
        self._login(self.interviewer_id)
        response = self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(date_of_birth_partial="1953"),
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 201, response.get_json())
        self.assertEqual(response.get_json()["case"]["deceased"]["date_of_birth_partial"], "1953")
        both = self.client.post(
            "/api/v1/intake/deaths",
            json=self._death_payload(date_of_birth_partial="1953-02", date_of_birth="1953-02-11"),
            headers=self._csrf_headers(),
        )
        self.assertEqual(both.status_code, 422)

        draft = self._start_draft(death_id=response.get_json()["case"]["death_id"])
        prefill = self.client.get(f"/api/v1/intake/drafts/{draft['draft_id']}").get_json()["prefill"]
        self.assertEqual(
            (prefill["answers"]["Id10020"], prefill["answers"]["dob_precision"], prefill["answers"]["dob_year"]),
            ("no", "year", "1953-01-01"),
        )

    _TAMPERED = {
        "Id10010": "Someone Else", "Id10010b": "male",
        "Id10010c": "00000000-0000-0000-0000-000000000000", "Id10002": "veryl",
        "abha_number": "99999999999999",
    }

    def _locked_draft(self):
        """A draft locking the interviewer, an HIV area preset and ABHA;
        returns (draft json, authoritative locked values)."""
        self.interviewer.name = "Field Worker"
        self.interviewer.sex = "female"
        self.interviewer.year_of_birth = date.today().year - 45
        org.seed_default_organization(self.PROJECT_ID)
        levels = {lv.level_code: lv for lv in org.list_levels(self.PROJECT_ID)}
        district = org.create_unit(
            self.PROJECT_ID, org_level_id=levels["district"].org_level_id,
            unit_code="LCK01", unit_name="Locked District",
        )
        org.set_unit_va_presets(self.PROJECT_ID, district.org_unit_id, hiv_mortality="high", malaria_mortality=None)
        self._login(self.interviewer_id)
        death = self.client.post(
            "/api/v1/intake/deaths",
            json=self._death_payload(org_unit_id=str(district.org_unit_id), abha_number="12345678901234"),
            headers=self._csrf_headers(),
        ).get_json()["case"]
        draft = self._start_draft(death_id=death["death_id"])
        return draft, {
            "Id10010": "Field Worker", "Id10010b": "female",
            "Id10010c": self.interviewer_id, "Id10002": "high", "abha_number": "12345678901234",
        }

    def _save(self, draft, sections):
        response = self.client.patch(
            f"/api/v1/intake/drafts/{draft['draft_id']}", json={"sections": sections}, headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 200, response.get_json())
        return self.client.get(f"/api/v1/intake/drafts/{draft['draft_id']}").get_json()["envelope"]["data"]

    def _submit(self, draft, data):
        answers = {
            "Id10013": "yes", "Id10017": "Bina", "Id10018": "Sahu", "Id10019": "female",
            "Id10023": (date.today() - timedelta(days=5)).isoformat(), "finalAgeInYears": "71",
            "narr_language": "english", **data,
        }
        response = self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/submit",
            json={"completion": {"valid": True, "issues": [], "data": answers}}, headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 201, response.get_json())
        return db.session.scalar(sa.select(VaSubmissionPayloadVersion.payload_data).where(
            VaSubmissionPayloadVersion.va_sid == response.get_json()["va_sid"]))

    def test_draft_save_and_submit_overwrite_tampered_locked_answers(self):
        draft, authoritative = self._locked_draft()
        saved = self._save(draft, {"interviewer": dict(self._TAMPERED), "background": {"Id10007": "Ramesh"}})
        for name, value in authoritative.items():
            with self.subTest(step="save", name=name):
                self.assertEqual(saved[name], value)
        self.assertEqual(saved["Id10007"], "Ramesh")

        # Dropping a locked answer keeps it; clearing an unlocked one works.
        saved = self._save(draft, {"interviewer": {}, "background": {}})
        self.assertEqual({k: saved.get(k) for k in authoritative}, authoritative)
        self.assertNotIn("Id10007", saved)

        payload = self._submit(draft, dict(self._TAMPERED))
        for name, value in authoritative.items():
            with self.subTest(step="submit", name=name):
                self.assertEqual(payload[name], value)

    def test_browser_save_cannot_set_device_interview_times(self):
        draft, _authoritative = self._locked_draft()
        forged = "2099-01-01T00:00:00+00:00"
        response = self.client.patch(
            f"/api/v1/intake/drafts/{draft['draft_id']}",
            json={"sections": {}, "meta": {"startedAt": forged, "completedAt": forged, "updatedAt": forged}},
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 200, response.get_json())
        meta = db.session.get(VaWebIntakeDraft, draft["draft_id"]).meta
        self.assertEqual(meta.get("updatedAt"), forged)  # the keep-list still applies
        self.assertNotIn("startedAt", meta)
        self.assertNotIn("completedAt", meta)

    def test_untampered_save_and_submit_are_unaffected(self):
        draft, authoritative = self._locked_draft()
        saved = self._save(draft, {"interviewer": {**authoritative, "Id10007": "Ramesh"}})
        self.assertEqual(saved, {**authoritative, "Id10007": "Ramesh"})
        payload = self._submit(draft, {**authoritative, "Id10007": "Ramesh"})
        self.assertEqual({k: payload[k] for k in authoritative}, authoritative)
        self.assertEqual(payload["Id10007"], "Ramesh")

    def test_discard_frees_the_death_for_a_new_draft(self):
        self._login(self.interviewer_id)
        death = self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(), headers=self._csrf_headers()
        ).get_json()["case"]
        draft = self._start_draft(death_id=death["death_id"])

        response = self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/discard", headers=self._csrf_headers()
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["draft"]["status"], "discarded")
        self.assertEqual(db.session.get(VaDeathRegister, death["death_id"]).status, "registered")

        again = self._start_draft(death_id=death["death_id"])
        self.assertNotEqual(again["draft_id"], draft["draft_id"])

    # ── phone in-progress sync (digitva-xz83 part B) ───────────────────────

    def _case(self):
        self._login(self.interviewer_id)
        return self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(), headers=self._csrf_headers(),
        ).get_json()["case"]["death_id"]

    def _sync(self, case_id, answers, *, cid, saved_ago=0, clock_behind=0, base=None, **over):
        """A phone sync: the save is *saved_ago* seconds old on a device clock
        *clock_behind* seconds behind the server."""
        now = datetime.now(UTC)
        clock = now - timedelta(seconds=clock_behind)
        body = {
            "project_id": self.PROJECT_ID, "site_id": self.SITE_ID, "death_id": case_id,
            "client_draft_id": str(cid), "draft": {"startedAt": clock.isoformat(), "currentSection": "consented"},
            "answers_json": json.dumps(answers, separators=(",", ":")),
            "savedAt": (clock - timedelta(seconds=saved_ago)).isoformat(), "deviceClockAt": clock.isoformat(),
            "base_updated_at": base,
        }
        body.update(over)
        if "answers_sha256" not in body:
            body["answers_sha256"] = hashlib.sha256(body["answers_json"].encode()).hexdigest()
        return self.client.post("/api/v1/intake/drafts/sync", json=body, headers=self._csrf_headers())

    def _browser_save(self, draft_id, sections, **extra):
        return self.client.patch(
            f"/api/v1/intake/drafts/{draft_id}", json={"sections": sections, **extra}, headers=self._csrf_headers())

    def _rows(self, death_id, status=None):
        stmt = sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.death_id == uuid.UUID(str(death_id)), VaWebIntakeDraft.user_id == self.interviewer.user_id)
        if status:
            stmt = stmt.where(VaWebIntakeDraft.status == status)
        return db.session.scalars(stmt).all()

    def _answers(self, draft):
        db.session.refresh(draft)
        return {k: v for sec in draft.sections for k, v in sec.data.items()}

    def test_sync_creates_the_draft_from_a_phone_and_a_resend_is_a_no_op(self):
        death_id, cid = self._case(), uuid.uuid4()
        first = self._sync(death_id, {"Id10013": "yes", "Id10019": "female"}, cid=cid)
        self.assertEqual(first.status_code, 200, first.get_json())
        body = first.get_json()
        self.assertEqual((body["kept"], body["conflict"], body["message"]), ("incoming", False, None))
        self.assertNotIn("envelope", body)
        (draft,) = self._rows(death_id)
        self.assertEqual((draft.status, draft.client_draft_id), ("draft", None))  # never matches find_device_upload
        self.assertEqual(body["answers_sha256"], draft.answers_sha256)
        self.assertEqual(self._answers(draft), {"Id10013": "yes", "Id10019": "female"})
        self.assertEqual(db.session.get(VaDeathRegister, death_id).status, "in_progress")
        self.assertEqual(body["draft"]["updated_at"], draft.updated_at.isoformat())

        again = self._sync(death_id, {"Id10013": "yes", "Id10019": "female"}, cid=cid)
        self.assertEqual(again.status_code, 200)
        self.assertEqual(again.get_json()["draft"], body["draft"])
        self.assertEqual(len(self._rows(death_id)), 1)

    def test_sync_stores_the_national_id_reduced_and_keeps_the_client_hash_as_sent(self):
        """PII stage 1c: a client that reduces hashes the reduced text (nothing
        changes on the server); a draft saved before the update uploads the
        full number once, which the server reduces while keeping the hash the
        client sent (an upload identity, never recomputed from stored content)."""
        reduced = {"Id10013": "yes", "Id10073": "XXXXXXXXX012"}
        death_id, cid = self._case(), uuid.uuid4()
        response = self._sync(death_id, reduced, cid=cid)
        self.assertEqual(response.status_code, 200, response.get_json())
        (draft,) = self._rows(death_id)
        self.assertEqual(self._answers(draft), reduced)
        sent = hashlib.sha256(json.dumps(reduced, separators=(",", ":")).encode()).hexdigest()
        self.assertEqual(draft.answers_sha256, sent)

        legacy = {"Id10013": "yes", "Id10073": "1234 5678 9012"}
        other_death, other_cid = self._case(), uuid.uuid4()
        response = self._sync(other_death, legacy, cid=other_cid)
        self.assertEqual(response.status_code, 200, response.get_json())
        (draft,) = self._rows(other_death)
        stored = self._answers(draft)
        self.assertEqual(stored["Id10073"], "XXXXXXXXX012")
        self.assertNotIn("1234", json.dumps(stored))
        sent = hashlib.sha256(json.dumps(legacy, separators=(",", ":")).encode()).hexdigest()
        self.assertEqual(draft.answers_sha256, sent)
        self.assertEqual(response.get_json()["answers_sha256"], sent)
        # A resend of the same upload is still recognised by that hash.
        again = self._sync(other_death, legacy, cid=other_cid)
        self.assertEqual(again.status_code, 200)
        self.assertEqual(len(self._rows(other_death)), 1)

    def test_the_definition_slice_identity_persists_through_sync_and_is_echoed(self):
        death_id = self._case()
        sha = "ab" * 32
        identity = {"instrumentVersion": "2026100501-aaaaaaaaaa", "definitionSha256": sha,
                    "definitionExtensions": ["abha", "medical_records"]}
        envelope = {"startedAt": datetime.now(UTC).isoformat(), "currentSection": "consented", **identity}
        response = self._sync(death_id, {"Id10013": "yes"}, cid=uuid.uuid4(), draft=envelope)
        self.assertEqual(response.status_code, 200, response.get_json())
        (draft,) = self._rows(death_id)
        self.assertEqual({k: draft.meta[k] for k in identity}, identity)
        got = self.client.get(f"/api/v1/intake/drafts/{draft.draft_id}").get_json()["envelope"]
        self.assertEqual({k: got[k] for k in identity}, identity)
        # A browser save may carry it too, and a draft without it echoes none.
        later = {"definitionSha256": "cd" * 32, "definitionExtensions": []}
        self.assertEqual(self._browser_save(draft.draft_id, {}, meta=later).status_code, 200)
        got = self.client.get(f"/api/v1/intake/drafts/{draft.draft_id}").get_json()["envelope"]
        self.assertEqual((got["definitionSha256"], got["definitionExtensions"]), ("cd" * 32, []))
        plain = self._start_draft(death_id=self._case())
        self.assertNotIn(
            "definitionSha256", self.client.get(f"/api/v1/intake/drafts/{plain['draft_id']}").get_json()["envelope"])

    def test_a_malformed_definition_slice_identity_is_refused_and_stores_nothing(self):
        death_id = self._case()
        for bad in (
            {"definitionSha256": "XYZ"}, {"definitionSha256": 5}, {"definitionExtensions": "abha"},
            {"definitionExtensions": ["Bad Name"]}, {"definitionExtensions": ["a"] * 17},
        ):
            response = self._sync(death_id, {"Id10013": "yes"}, cid=uuid.uuid4(),
                                  draft={"startedAt": datetime.now(UTC).isoformat(), **bad})
            self.assertEqual(response.status_code, 422, bad)
        self.assertEqual(self._rows(death_id), [])
        draft = self._start_draft(death_id=death_id)
        self.assertEqual(
            self._browser_save(draft["draft_id"], {}, meta={"definitionSha256": "nope"}).status_code, 422)

    def test_phone_newer_than_the_browser_wins_and_keeps_the_browser_version(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        self._browser_save(draft["draft_id"], {"background": {"Id10019": "male", "Id10017": "Web"}})
        response = self._sync(death_id, {"Id10019": "female"}, cid=uuid.uuid4())
        self.assertEqual(response.status_code, 200, response.get_json())
        body = response.get_json()
        self.assertEqual((body["kept"], body["conflict"]), ("incoming", True))
        self.assertIn("also edited on another device", body["message"])
        live = db.session.get(VaWebIntakeDraft, uuid.UUID(draft["draft_id"]))
        self.assertEqual(self._answers(live), {"Id10019": "female"})
        (old,) = self._rows(death_id, "replaced")
        self.assertEqual((old.meta["source"], old.meta["replacedDraftId"], old.client_draft_id),
                         ("web", draft["draft_id"], None))
        self.assertEqual(self._answers(old), {"Id10019": "male", "Id10017": "Web"})
        self.assertEqual(len(self._rows(death_id, "draft")), 1)

    def test_a_phone_that_saw_the_current_version_continues_it_without_conflict(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        saved = self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}}).get_json()["draft"]
        response = self._sync(death_id, {"Id10019": "female"}, cid=uuid.uuid4(), base=saved["updated_at"])
        body = response.get_json()
        self.assertEqual((body["kept"], body["conflict"]), ("incoming", False))
        self.assertEqual(self._rows(death_id, "replaced"), [])

    def test_browser_newer_than_the_phone_is_kept_and_the_phone_version_goes_to_history(self):
        death_id, cid = self._case(), uuid.uuid4()
        first = self._sync(death_id, {"Id10019": "female"}, cid=cid).get_json()
        self._browser_save(first["draft"]["draft_id"], {"background": {"Id10019": "male"}},
                           if_updated_at=first["draft"]["updated_at"])
        later = uuid.uuid4()
        response = self._sync(death_id, {"Id10019": "undetermined"}, cid=later, saved_ago=3600,
                              base=first["draft"]["updated_at"])
        body = response.get_json()
        self.assertEqual((body["kept"], body["conflict"]), ("server", True))
        self.assertEqual(body["envelope"]["data"]["Id10019"], "male")
        self.assertIsNone(body["answers_sha256"])  # content is the browser's now
        (old,) = self._rows(death_id, "replaced")
        self.assertEqual((old.meta["source"], old.meta["clientDraftId"]), ("device", str(later)))
        self.assertEqual(self._answers(old), {"Id10019": "undetermined"})
        # A resend of the losing sync does not pile up history.
        self._sync(death_id, {"Id10019": "undetermined"}, cid=later, saved_ago=3600, base=first["draft"]["updated_at"])
        self.assertEqual(len(self._rows(death_id, "replaced")), 1)

    def _aged_browser_draft(self, seconds):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}})
        row = db.session.get(VaWebIntakeDraft, uuid.UUID(draft["draft_id"]))
        row.updated_at = datetime.now(UTC) - timedelta(seconds=seconds)
        db.session.commit()
        return death_id

    def test_clock_skew_is_corrected_before_the_two_versions_are_compared(self):
        # Raw, the phone's save (10 min behind, 5 s old) predates the browser's
        # save a minute ago; corrected it is 5 s old on the server's clock.
        death_id = self._aged_browser_draft(60)
        skewed = self._sync(death_id, {"Id10019": "female"}, cid=uuid.uuid4(), saved_ago=5, clock_behind=600)
        self.assertEqual(skewed.get_json()["kept"], "incoming")
        # The same save on a correct clock is genuinely older: the browser wins.
        death_id = self._aged_browser_draft(60)
        honest = self._sync(death_id, {"Id10019": "female"}, cid=uuid.uuid4(), saved_ago=605)
        self.assertEqual(honest.get_json()["kept"], "server")

    def test_a_bad_hash_or_time_is_422_and_stores_nothing(self):
        death_id = self._case()
        cid = uuid.uuid4()
        cases = [
            ({"answers_sha256": "0" * 64}, "answers_hash_invalid"),
            ({"answers_sha256": None}, "answers_hash_required"),
            ({"savedAt": "2026-10-04 10:00:00"}, "invalid_interview"),
            ({"savedAt": None}, "invalid_interview"),
            ({"deviceClockAt": None}, "invalid_interview"),
            ({"base_updated_at": "yesterday"}, "invalid_interview"),
            ({"draft": {"startedAt": "10:00"}}, "invalid_interview"),
        ]
        for over, code in cases:
            response = self._sync(death_id, {"Id10019": "female"}, cid=cid, **over)
            self.assertEqual((response.status_code, response.get_json()["code"]), (422, code), over)
        self.assertEqual(self._rows(death_id), [])
        self.assertEqual(db.session.get(VaDeathRegister, death_id).status, "registered")
        missing = self._sync(death_id, {}, cid=cid, death_id=None)
        self.assertEqual(missing.status_code, 400)

    def _submit_answers(self, draft, **answers):
        return self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/submit", headers=self._csrf_headers(),
            json={"completion": {"valid": True, "issues": [], "data": {
                "Id10013": "yes", "Id10017": "Bina", "Id10018": "Sahu", "Id10019": "female",
                "finalAgeInYears": "71", "narr_language": "english", **answers}}})

    def test_a_direct_start_with_only_the_year_of_death_completes_on_1_july(self):
        self._login(self.interviewer_id)
        draft = self._start_draft()
        self.assertEqual(db.session.get(VaDeathRegister, uuid.UUID(draft["death_id"])).status, "draft_identity")
        submitted = self._submit_answers(draft, Id10022="no", Id10024="2025-01-01")
        self.assertEqual(submitted.status_code, 201, submitted.get_json())
        case = db.session.get(VaDeathRegister, uuid.UUID(draft["death_id"]))
        self.assertEqual(case.date_of_death, date(2025, 7, 1))
        self.assertIs(case.date_of_death_year_only, True)
        self.assertEqual(case.status, "submitted")

    def test_an_exact_date_replacing_a_year_only_one_clears_the_marker(self):
        self._login(self.interviewer_id)
        draft = self._start_draft()
        saved = self._browser_save(draft["draft_id"], {"background": {
            "Id10017": "Bina", "Id10018": "Sahu", "Id10019": "female", "Id10022": "no", "Id10024": "2025"}})
        self.assertEqual(saved.status_code, 200, saved.get_json())
        case = db.session.get(VaDeathRegister, uuid.UUID(draft["death_id"]))
        self.assertEqual(case.date_of_death, date(2025, 7, 1))
        self.assertIs(case.date_of_death_year_only, True)
        # The exact day is 1 July too: the date stays, the marker still clears.
        submitted = self._submit_answers(draft, Id10022="yes", Id10023="2025-07-01")
        self.assertEqual(submitted.status_code, 201, submitted.get_json())
        db.session.refresh(case)
        self.assertEqual(case.date_of_death, date(2025, 7, 1))
        self.assertIs(case.date_of_death_year_only, False)

    def test_an_incomplete_identity_names_the_questions_to_answer(self):
        self._login(self.interviewer_id)
        base = {"Id10022": "yes", "Id10023": (date.today() - timedelta(days=5)).isoformat()}
        cases = [
            ({**base, "Id10017": "", "Id10018": ""}, ["Id10017", "Id10018"]),
            ({**base, "Id10019": ""}, ["Id10019"]),
            ({"Id10022": "no", "Id10024": ""}, ["Id10022", "Id10024"]),
        ]
        for answers, fields in cases:
            draft = self._start_draft()
            response = self._submit_answers(draft, **answers)
            body = response.get_json()
            self.assertEqual((response.status_code, body["code"]), (422, "invalid_interview"), body)
            self.assertEqual(body["fields"], fields)

    def test_the_year_of_death_never_replaces_a_registered_exact_date(self):
        death_id = self._case()
        registered = db.session.get(VaDeathRegister, uuid.UUID(death_id)).date_of_death
        draft = self._start_draft(death_id=death_id)
        submitted = self._submit_answers(draft, Id10022="no", Id10024="2025-01-01")
        self.assertEqual(submitted.status_code, 201, submitted.get_json())
        case = db.session.get(VaDeathRegister, uuid.UUID(death_id))
        self.assertEqual(case.date_of_death, registered)
        self.assertIs(case.date_of_death_year_only, False)

    def test_a_closed_case_refuses_the_sync(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        submitted = self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/submit", headers=self._csrf_headers(),
            json={"completion": {"valid": True, "issues": [], "data": {
                "Id10013": "yes", "Id10017": "Bina", "Id10018": "Sahu", "Id10019": "female",
                "Id10023": (date.today() - timedelta(days=5)).isoformat(), "finalAgeInYears": "71",
                "narr_language": "english"}}})
        self.assertEqual(submitted.status_code, 201, submitted.get_json())
        response = self._sync(death_id, {"Id10019": "male"}, cid=uuid.uuid4())
        self.assertEqual((response.status_code, response.get_json()["code"]), (409, "conflict"))
        self.assertEqual(len(self._rows(death_id)), 1)

    def test_a_stale_browser_save_is_409_draft_stale_and_writes_nothing(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        before = draft["updated_at"]
        self._sync(death_id, {"Id10019": "female"}, cid=uuid.uuid4())
        stale = self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}}, if_updated_at=before)
        self.assertEqual((stale.status_code, stale.get_json()["code"]), (409, "draft_stale"))
        self.assertIn("also edited on another device", stale.get_json()["error"])
        live = db.session.get(VaWebIntakeDraft, uuid.UUID(draft["draft_id"]))
        self.assertEqual(self._answers(live), {"Id10019": "female"})
        current = self.client.get(f"/api/v1/intake/drafts/{draft['draft_id']}").get_json()["draft"]["updated_at"]
        fresh = self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}}, if_updated_at=current)
        self.assertEqual(fresh.status_code, 200, fresh.get_json())
        # Without if_updated_at a save works as before.
        self.assertEqual(self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}}).status_code, 200)
        self.assertEqual(self._browser_save(draft["draft_id"], {}, if_updated_at="garbage").status_code, 400)

    def test_a_stale_tab_cannot_submit_and_opening_the_form_does_not_date_the_draft(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        before = draft["updated_at"]
        # A locale-only save (what opening the form sends) writes no answer.
        opened = self.client.patch(
            f"/api/v1/intake/drafts/{draft['draft_id']}",
            json={"sections": {}, "meta": {"locale": "en"}, "if_updated_at": before},
            headers=self._csrf_headers(),
        )
        self.assertEqual(opened.status_code, 200, opened.get_json())
        self.assertEqual(opened.get_json()["draft"]["updated_at"], before)
        self._sync(death_id, {"Id10019": "female"}, cid=uuid.uuid4())
        stale = self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/submit",
            json={"if_updated_at": before, "completion": {"valid": True, "issues": [], "data": {"Id10019": "male"}}},
            headers=self._csrf_headers(),
        )
        self.assertEqual((stale.status_code, stale.get_json()["code"]), (409, "draft_stale"))
        live = db.session.get(VaWebIntakeDraft, uuid.UUID(draft["draft_id"]))
        self.assertEqual((live.status, live.va_sid), ("draft", None))

    # ── refusal log: why a draft write was refused, never what it carried ──

    _REFUSAL_LOGGER = "app.routes.api.intake"

    def _refusal_lines(self, captured):
        return [line for line in captured.output if "intake draft write refused" in line]

    def test_a_refused_save_logs_its_code_and_check_but_no_answer(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        with self.assertLogs(self._REFUSAL_LOGGER, level="WARNING") as captured:
            refused = self._browser_save(
                draft["draft_id"], {"background": {"Id10007": "Ramesh Secretname"}}, meta={"locale": "en_IN"},
            )
        self.assertEqual(refused.status_code, 400)
        # The reply keeps the contract shape old clients parse.
        self.assertEqual(refused.get_json(), {"error": "Invalid locale.", "code": "invalid_request"})
        lines = self._refusal_lines(captured)
        self.assertEqual(len(lines), 1, captured.output)
        self.assertIn("endpoint=save_draft", lines[0])
        self.assertIn("status=400", lines[0])
        self.assertIn("reason=invalid_request", lines[0])
        self.assertIn("at=_clean_locale_meta:", lines[0])
        self.assertIn(f"draft={draft['draft_id']}", lines[0])
        self.assertIn(f"user={self.interviewer_id}", lines[0])
        for leaked in ("Ramesh", "Secretname", "en_IN", "Invalid locale"):
            self.assertNotIn(leaked, "\n".join(captured.output))
        live = db.session.get(VaWebIntakeDraft, uuid.UUID(draft["draft_id"]))
        self.assertNotIn("Id10007", self._answers(live))

    def test_the_two_stale_save_refusals_log_different_checks(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        before = draft["updated_at"]
        self._sync(death_id, {"Id10019": "female"}, cid=uuid.uuid4())
        with self.assertLogs(self._REFUSAL_LOGGER, level="WARNING") as captured:
            stale = self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}}, if_updated_at=before)
            unbased = self._browser_save(draft["draft_id"], {}, resume_refused=True)
        self.assertEqual((stale.status_code, stale.get_json()["code"]), (409, "draft_stale"))
        self.assertEqual((unbased.status_code, unbased.get_json()["code"]), (409, "draft_stale"))
        first, second = self._refusal_lines(captured)
        self.assertIn("reason=draft_stale", first)
        self.assertIn("at=save_draft:", first)
        self.assertIn("at=save_draft:", second)
        self.assertNotEqual(first.split("at=")[1].split(" ")[0], second.split("at=")[1].split(" ")[0])

    def test_a_save_to_a_closed_draft_and_a_refused_submit_are_logged(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        with self.assertLogs(self._REFUSAL_LOGGER, level="WARNING") as captured:
            refused_submit = self.client.post(
                f"/api/v1/intake/drafts/{draft['draft_id']}/submit",
                json={"completion": {"valid": True, "issues": [], "data": {"Id10019": "male"}}},
                headers=self._csrf_headers(),
            )
            self.client.post(f"/api/v1/intake/drafts/{draft['draft_id']}/discard", headers=self._csrf_headers())
            closed = self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}})
        self.assertEqual(refused_submit.status_code, 422, refused_submit.get_json())
        self.assertEqual(closed.status_code, 409)
        submit_line, save_line = self._refusal_lines(captured)
        self.assertIn("endpoint=submit_draft", submit_line)
        self.assertIn("status=422", submit_line)
        self.assertIn("endpoint=save_draft", save_line)
        self.assertIn("reason=conflict", save_line)
        self.assertIn("at=get_draft:", save_line)

    def test_a_csrf_refusal_before_the_handler_is_logged_too(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        with self.assertLogs(self._REFUSAL_LOGGER, level="WARNING") as captured:
            refused = self.client.patch(
                f"/api/v1/intake/drafts/{draft['draft_id']}", json={"sections": {}}, headers={"X-CSRFToken": "bogus"},
            )
        self.assertEqual((refused.status_code, refused.get_json()["code"]), (400, "csrf_failed"))
        (line,) = self._refusal_lines(captured)
        self.assertIn("reason=csrf_failed", line)
        self.assertIn("at=-", line)

    # ── stale saves: who changed it, and "Use my answers" ─────────────────

    def _named_interviewer(self):
        # The fixture's display name is its email: give it a real one so a leak shows.
        self.interviewer.name = "Asha Worker"
        db.session.commit()

    def test_a_stale_save_names_the_change_by_display_name_only(self):
        self._named_interviewer()
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        before = draft["updated_at"]
        self._sync(death_id, {"Id10019": "female"}, cid=uuid.uuid4())
        stale = self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}}, if_updated_at=before)
        body = stale.get_json()
        self.assertEqual((stale.status_code, body["code"]), (409, "draft_stale"))
        current = self.client.get(f"/api/v1/intake/drafts/{draft['draft_id']}").get_json()
        self.assertEqual(body["updated_at"], current["draft"]["updated_at"])
        self.assertEqual(body["last_change"], {
            "at": current["draft"]["updated_at"], "via": "phone", "by_you": True, "name": "Asha Worker", "refusal": False,
        })
        self.assertEqual(current["last_change"], body["last_change"])
        self.assertNotIn("api.interviewer@test.local", json.dumps(body))
        self.assertNotIn("api.interviewer@test.local", json.dumps(current))
        # A browser save is the browser's change.
        saved = self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}},
                                   if_updated_at=current["draft"]["updated_at"])
        self.assertEqual(saved.status_code, 200, saved.get_json())
        after = self.client.get(f"/api/v1/intake/drafts/{draft['draft_id']}").get_json()["last_change"]
        self.assertEqual((after["via"], after["by_you"], after["refusal"]), ("browser", True, False))

    def test_a_draft_saved_before_this_was_kept_has_no_editor(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        row = db.session.get(VaWebIntakeDraft, uuid.UUID(draft["draft_id"]))
        row.meta = {**(row.meta or {}), "lastChange": {"at": "2020-01-01T00:00:00+00:00", "channel": "device"}}
        db.session.commit()
        change = self.client.get(f"/api/v1/intake/drafts/{draft['draft_id']}").get_json()["last_change"]
        self.assertEqual({k: change[k] for k in ("via", "by_you", "name", "refusal")},
                         {"via": None, "by_you": None, "name": None, "refusal": False})

    def test_another_interviewer_sees_neither_the_draft_nor_its_editor(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        other = self._get_or_make_user("api.other.interviewer@test.local", "IntakeApi123")
        db.session.add(VaUserAccessGrants(
            user_id=other.user_id, role=VaAccessRoles.interviewer, scope_type=VaAccessScopeTypes.project,
            project_id=self.PROJECT_ID, notes="second interviewer", grant_status=VaStatuses.active,
        ))
        db.session.commit()
        self._login(str(other.user_id))
        for response in (
            self.client.get(f"/api/v1/intake/drafts/{draft['draft_id']}"),
            self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}},
                               if_updated_at="2020-01-01T00:00:00+00:00", overwrite=True),
        ):
            self.assertEqual(response.status_code, 404)
            self.assertNotIn("last_change", response.get_json())

    def test_use_my_answers_replaces_the_phone_version_whole_and_keeps_it_as_history(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        before = draft["updated_at"]
        self._sync(death_id, {"Id10019": "female", "Id10017": "Bina"}, cid=uuid.uuid4())
        current = self.client.get(f"/api/v1/intake/drafts/{draft['draft_id']}").get_json()["draft"]["updated_at"]
        # A stale "use my answers" and one with no base are refused like any stale save.
        for extra in ({"if_updated_at": before}, {}):
            refused = self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}}, overwrite=True, **extra)
            self.assertEqual((refused.status_code, refused.get_json()["code"]), (409, "draft_stale"))
            self.assertIn("last_change", refused.get_json())
        with self.assertLogs(self._REFUSAL_LOGGER, level="INFO") as captured:
            forced = self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}},
                                        overwrite=True, if_updated_at=current)
        self.assertEqual(forced.status_code, 200, forced.get_json())
        self.assertEqual(set(forced.get_json()), {"saved_sections", "draft"})  # the reply shape is unchanged
        live = db.session.get(VaWebIntakeDraft, uuid.UUID(draft["draft_id"]))
        self.assertEqual(self._answers(live), {"Id10019": "male"})  # the phone's Id10017 is gone too
        history = self._rows(death_id, "replaced")
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0].meta["overwrittenBy"], "web")
        self.assertEqual(self._answers(history[0]), {"Id10019": "female", "Id10017": "Bina"})
        logged = "\n".join(captured.output)
        self.assertIn(f"intake draft overwritten by the browser | draft={draft['draft_id']}", logged)
        self.assertNotIn("Bina", logged)
        self.assertNotIn("male", logged)

    def test_keep_the_newer_version_needs_no_server_call_and_changes_nothing(self):
        # "Keep the newer version" only reloads the page: the phone's version stays and no history row appears.
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        before = draft["updated_at"]
        self._sync(death_id, {"Id10019": "female"}, cid=uuid.uuid4())
        self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}}, if_updated_at=before)
        live = db.session.get(VaWebIntakeDraft, uuid.UUID(draft["draft_id"]))
        self.assertEqual(self._answers(live), {"Id10019": "female"})
        self.assertEqual(self._rows(death_id, "replaced"), [])

    def test_a_refused_interview_is_reported_as_a_refusal(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        saved = self._browser_save(draft["draft_id"], {"consented": {"Id10013": "no"}})
        self.assertEqual(saved.status_code, 200, saved.get_json())
        change = self.client.get(f"/api/v1/intake/drafts/{draft['draft_id']}").get_json()["last_change"]
        self.assertTrue(change["refusal"])

    def test_an_accepted_save_logs_no_refusal(self):
        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        with self.assertLogs(self._REFUSAL_LOGGER, level="DEBUG") as captured:
            logging.getLogger(self._REFUSAL_LOGGER).debug("marker")  # assertLogs needs one record
            saved = self._browser_save(draft["draft_id"], {"background": {"Id10019": "male"}})
        self.assertEqual(saved.status_code, 200, saved.get_json())
        self.assertIn("marker", "\n".join(captured.output))
        self.assertEqual(self._refusal_lines(captured), [])

    def test_a_browser_key_overrides_the_phones_value_with_no_section_merge(self):
        death_id = self._case()
        synced = self._sync(death_id, {"Id10019": "female", "Id10017": "Bina"}, cid=uuid.uuid4()).get_json()
        draft_id = synced["draft"]["draft_id"]
        self.assertEqual(
            self._browser_save(draft_id, {"background": {"Id10019": "male"}},
                               if_updated_at=synced["draft"]["updated_at"]).status_code, 200)
        fetched = self.client.get(f"/api/v1/intake/drafts/{draft_id}").get_json()
        self.assertEqual(fetched["envelope"]["data"], {"Id10019": "male", "Id10017": "Bina"})
        live = db.session.get(VaWebIntakeDraft, uuid.UUID(draft_id))
        self.assertIsNone(live.answers_sha256)
        device = next(sec for sec in live.sections if sec.section_name == "device")
        self.assertEqual(device.data, {"Id10017": "Bina"})

    def test_the_final_upload_after_syncs_completes_the_same_draft(self):
        death_id, cid = self._case(), uuid.uuid4()
        answers = {"Id10013": "yes", "Id10017": "Bina", "Id10018": "Sahu", "Id10019": "female",
                   "Id10023": (date.today() - timedelta(days=5)).isoformat(), "finalAgeInYears": "71",
                   "narr_language": "english"}
        self._sync(death_id, {"Id10013": "yes"}, cid=cid)
        self._sync(death_id, answers, cid=cid, saved_ago=1)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaWebIntakeDraft).where(
            VaWebIntakeDraft.client_draft_id == cid)), 0)
        (draft,) = self._rows(death_id)
        text = json.dumps(answers, separators=(",", ":"))
        response = self.client.post("/api/v1/intake/submissions", headers=self._csrf_headers(), json={
            "client_draft_id": str(cid), "project_id": self.PROJECT_ID, "site_id": self.SITE_ID,
            "death_id": death_id, "draft": {"startedAt": datetime.now(UTC).isoformat()},
            "completion": {"valid": True, "issues": []}, "answers_json": text,
            "answers_sha256": hashlib.sha256(text.encode()).hexdigest()})
        self.assertEqual(response.status_code, 201, response.get_json())
        rows = self._rows(death_id)
        self.assertEqual([(r.draft_id, r.status, r.client_draft_id) for r in rows], [(draft.draft_id, "submitted", cid)])


    def test_a_browser_submit_of_an_already_submitted_draft_is_a_correction(self):
        """A stale tab or a second completion (digitva-xpqm): the later completion
        becomes the coder's version, before any draft write lock or stale check."""
        from app.services.workflow.definition import WORKFLOW_CODER_FINALIZED
        from app.services.workflow.state_store import set_submission_workflow_state

        death_id = self._case()
        draft = self._start_draft(death_id=death_id)
        url = f"/api/v1/intake/drafts/{draft['draft_id']}/submit"

        def submit(**data):
            answers = {
                "Id10013": "yes", "Id10017": "Bina", "Id10018": "Sahu", "Id10019": "female",
                "Id10023": (date.today() - timedelta(days=5)).isoformat(), "finalAgeInYears": "71",
                "narr_language": "english", **data,
            }
            # A tab that never saw the first submit still sends the old updated_at.
            return self.client.post(url, headers=self._csrf_headers(), json={
                "if_updated_at": draft["updated_at"], "completion": {"valid": True, "issues": [], "data": answers}})

        first = submit()
        self.assertEqual(first.status_code, 201, first.get_json())
        va_sid = first.get_json()["va_sid"]
        again = submit(Id10017="Binita")
        body = again.get_json()
        self.assertEqual(again.status_code, 200, body)
        self.assertEqual((body["va_sid"], body["superseded"], body["kept"], body["locked"]), (va_sid, False, "incoming", False))
        self.assertEqual(body["draft"]["status"], "submitted")
        db.session.expire_all()
        versions = db.session.scalars(sa.select(VaSubmissionPayloadVersion).where(
            VaSubmissionPayloadVersion.va_sid == va_sid)).all()
        self.assertEqual(sorted(v.revision_reason_code or "" for v in versions), ["", "resubmitted"])
        self.assertEqual(db.session.get(VaDeathRegister, death_id).va_sid, va_sid)
        history = db.session.scalars(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.death_id == uuid.UUID(death_id), VaWebIntakeDraft.status == "replaced")).all()
        self.assertEqual(len(history), 1)
        # Coding finished: the later completion is kept as history, the coder's version stands.
        set_submission_workflow_state(va_sid, WORKFLOW_CODER_FINALIZED, reason="test", by_role="test")
        db.session.commit()
        late = submit(Id10017="Too late")
        self.assertEqual((late.status_code, late.get_json()["kept"], late.get_json()["locked"]), (200, "server", True))
        db.session.expire_all()
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaWebIntakeDraft).where(
            VaWebIntakeDraft.death_id == uuid.UUID(death_id), VaWebIntakeDraft.status == "replaced")), 2)
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaSubmissionPayloadVersion).where(
            VaSubmissionPayloadVersion.va_sid == va_sid)), 2)
        # A draft that is not the caller's, or not submitted, is refused as before.
        self._login(self.interviewer_id)
        gone = self.client.post(f"/api/v1/intake/drafts/{uuid.uuid4()}/submit", headers=self._csrf_headers(), json={})
        self.assertEqual(gone.status_code, 404)

    def test_a_second_own_browser_draft_on_the_callers_won_case_is_a_correction(self):
        """digitva-9kqk: after a regression and a new draft, the first interview
        wins the case again; the second draft's submit corrects it instead of
        being stored as a superseded copy."""
        from app.services import web_intake_service as svc

        death_id = self._case()
        first = self._start_draft(death_id=death_id)

        def answers(**data):
            return {"Id10013": "yes", "Id10017": "Bina", "Id10018": "Sahu", "Id10019": "female",
                    "Id10023": (date.today() - timedelta(days=5)).isoformat(), "finalAgeInYears": "71",
                    "narr_language": "english", **data}

        won = self.client.post(f"/api/v1/intake/drafts/{first['draft_id']}/submit", headers=self._csrf_headers(),
                               json={"completion": {"valid": True, "issues": [], "data": answers()}})
        self.assertEqual(won.status_code, 201, won.get_json())
        va_sid = won.get_json()["va_sid"]

        def resubmit(valid, **data):
            svc.revise_submission(
                self.interviewer, va_sid, reason_code=svc.RESUBMITTED_REASON, data=answers(**data),
                answers_sha256=None, completion={"valid": valid, "issues": []}, envelope={}, resubmit=True)
            db.session.commit()

        resubmit(False, interview_outcome="partially_completed")
        second = self._start_draft(death_id=death_id)
        self.assertNotEqual(second["draft_id"], first["draft_id"])
        resubmit(True)
        self.assertEqual(db.session.get(VaDeathRegister, uuid.UUID(death_id)).va_sid, va_sid)  # subject present
        versions = db.session.scalar(sa.select(sa.func.count()).select_from(VaSubmissionPayloadVersion).where(
            VaSubmissionPayloadVersion.va_sid == va_sid))

        response = self.client.post(f"/api/v1/intake/drafts/{second['draft_id']}/submit", headers=self._csrf_headers(),
                                    json={"completion": {"valid": True, "issues": [], "data": answers(Id10017="Binita")}})
        body = response.get_json()
        self.assertEqual(response.status_code, 200, body)
        self.assertEqual((body["va_sid"], body["superseded"], body["kept"], body["locked"]), (va_sid, False, "incoming", False))
        self.assertEqual(set(body), {"va_sid", "draft", "superseded", "validation_err", "kept", "locked", "can_code_now"})
        db.session.expire_all()
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaSubmissionPayloadVersion).where(
            VaSubmissionPayloadVersion.va_sid == va_sid)), versions + 1)
        closed = db.session.get(VaWebIntakeDraft, uuid.UUID(second["draft_id"]))
        self.assertEqual(closed.status, "replaced")
        # Submitting the closed draft again is refused, never a second correction.
        again = self.client.post(f"/api/v1/intake/drafts/{second['draft_id']}/submit", headers=self._csrf_headers(),
                                 json={"completion": {"valid": True, "issues": [], "data": answers()}})
        self.assertEqual(again.status_code, 409)

    # ── self-coding (digitva-xuxk) ─────────────────────────────────────────

    def _self_coding_on(self):
        project = db.session.get(VaProjectMaster, self.PROJECT_ID)
        project.self_coding_enabled = True
        db.session.add(VaUserAccessGrants(
            user_id=self.interviewer.user_id, role=VaAccessRoles.coder,
            scope_type=VaAccessScopeTypes.project, project_id=self.PROJECT_ID,
            grant_status=VaStatuses.active,
        ))
        db.session.commit()

    def _complete_answers(self, **over):
        return {
            "Id10013": "yes", "Id10017": "Bina", "Id10018": "Sahu", "Id10019": "female",
            "Id10023": (date.today() - timedelta(days=5)).isoformat(), "finalAgeInYears": "71",
            "narr_language": "english", **over,
        }

    def _browser_submit(self, **over):
        draft = self._start_draft(death_id=self._case())
        return self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/submit", headers=self._csrf_headers(),
            json={"completion": {"valid": True, "issues": [], "data": self._complete_answers(**over)}},
        )

    def test_the_browser_submit_reply_offers_code_now_only_in_a_self_coding_project(self):
        plain = self._browser_submit()
        self.assertEqual(plain.status_code, 201, plain.get_json())
        self.assertIsNotNone(plain.get_json()["va_sid"])  # subject present
        self.assertIs(plain.get_json()["can_code_now"], False)

        self._self_coding_on()
        offered = self._browser_submit()
        self.assertEqual(offered.status_code, 201, offered.get_json())
        self.assertIs(offered.get_json()["can_code_now"], True)

        # No valid consent: the case never enters coding, nothing to offer.
        draft = self._start_draft(death_id=self._case())
        refused = self.client.post(
            f"/api/v1/intake/drafts/{draft['draft_id']}/submit", headers=self._csrf_headers(),
            json={"completion": {"valid": True, "issues": [], "data": {"Id10013": "no"}}},
        )
        self.assertEqual(refused.status_code, 201, refused.get_json())
        self.assertIsNotNone(refused.get_json()["va_sid"])
        self.assertIs(refused.get_json()["can_code_now"], False)

    def test_the_device_submit_reply_offers_code_now(self):
        self._self_coding_on()
        death_id = self._case()
        text = json.dumps(self._complete_answers(), separators=(",", ":"))
        body = {
            "client_draft_id": str(uuid.uuid4()), "project_id": self.PROJECT_ID, "site_id": self.SITE_ID,
            "death_id": death_id, "draft": {"startedAt": datetime.now(UTC).isoformat()},
            "completion": {"valid": True, "issues": []}, "answers_json": text,
            "answers_sha256": hashlib.sha256(text.encode()).hexdigest(),
        }
        response = self.client.post("/api/v1/intake/submissions", headers=self._csrf_headers(), json=body)
        self.assertEqual(response.status_code, 201, response.get_json())
        self.assertIs(response.get_json()["can_code_now"], True)
        # A resend is the same answer.
        resend = self.client.post("/api/v1/intake/submissions", headers=self._csrf_headers(), json=body)
        self.assertEqual(resend.status_code, 200, resend.get_json())
        self.assertIs(resend.get_json()["can_code_now"], True)

    def test_same_hash_resend_merges_later_timelines_idempotently_and_keeps_receipts(self):
        self._self_coding_on()
        body = self._device_body(
            self._case(),
            draft={
                "startedAt": "2026-10-01T10:00:00+00:00",
                "workflowTimelineV1": [
                    {"event": "interview_started", "at": "2026-10-01T10:00:00+00:00"},
                ],
                "codingTimelineV1": [
                    {"event": "coding_opened", "at": "2026-10-01T11:00:00+00:00"},
                ],
            },
        )
        first = self.client.post("/api/v1/intake/submissions", headers=self._csrf_headers(), json=body)
        self.assertEqual(first.status_code, 201, first.get_json())
        draft = db.session.scalar(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.client_draft_id == uuid.UUID(body["client_draft_id"])
        ))
        self.assertIsNotNone(draft)
        submitted = next(
            event for event in draft.meta["workflowTimelineV1"] if event["event"] == "submitted"
        )
        draft.meta = {
            **draft.meta,
            "codingTimelineV1": [
                {"event": "coding_opened", "at": "2026-10-01T11:00:00+00:00"},
                {"event": "final_saved", "at": "2026-10-01T12:00:00+00:00"},
            ],
        }
        db.session.commit()
        audit_count = db.session.scalar(sa.select(sa.func.count()).select_from(VaSubmissionsAuditlog))

        later = {
            **body,
            "draft": {
                **body["draft"],
                "workflowTimelineV1": [
                    {"event": "interview_started", "at": "2026-10-01T10:00:00+00:00"},
                    {"event": "review_opened", "at": "2026-10-01T11:30:00+00:00"},
                    {"event": "submitted", "at": "2099-01-01T00:00:00+00:00"},
                ],
                "codingTimelineV1": [
                    {"event": "coding_opened", "at": "2026-10-01T11:00:00+00:00"},
                    {"event": "doris_processed", "at": "2026-10-01T11:45:00+00:00"},
                    {"event": "final_saved", "at": "2099-01-01T00:00:00+00:00"},
                ],
            },
        }
        resend = self.client.post("/api/v1/intake/submissions", headers=self._csrf_headers(), json=later)
        self.assertEqual(resend.status_code, 200, resend.get_json())
        repeat = self.client.post("/api/v1/intake/submissions", headers=self._csrf_headers(), json=later)
        self.assertEqual(repeat.status_code, 200, repeat.get_json())

        db.session.expire_all()
        draft = db.session.scalar(sa.select(VaWebIntakeDraft).where(
            VaWebIntakeDraft.client_draft_id == uuid.UUID(body["client_draft_id"])
        ))
        workflow = {event["event"]: event for event in draft.meta["workflowTimelineV1"]}
        coding = {event["event"]: event for event in draft.meta["codingTimelineV1"]}
        self.assertEqual(workflow["submitted"], submitted)
        self.assertEqual(workflow["review_opened"]["at"], "2026-10-01T11:30:00+00:00")
        self.assertEqual(coding["final_saved"]["at"], "2026-10-01T12:00:00+00:00")
        self.assertEqual(coding["doris_processed"]["at"], "2026-10-01T11:45:00+00:00")
        self.assertEqual(len(workflow), len(draft.meta["workflowTimelineV1"]))
        self.assertEqual(len(coding), len(draft.meta["codingTimelineV1"]))
        self.assertEqual(
            db.session.scalar(sa.select(sa.func.count()).select_from(VaSubmissionsAuditlog)), audit_count
        )

    def _device_body(self, death_id, **over):
        text = json.dumps(self._complete_answers(), separators=(",", ":"))
        return {
            "client_draft_id": str(uuid.uuid4()), "project_id": self.PROJECT_ID, "site_id": self.SITE_ID,
            "death_id": death_id, "draft": {"startedAt": datetime.now(UTC).isoformat()},
            "completion": {"valid": True, "issues": []}, "answers_json": text,
            "answers_sha256": hashlib.sha256(text.encode()).hexdigest(), **over,
        }

    # Statements one device upload of a registered case issues (digitva-anzv):
    # 77 before the interviewer context and the locked case were passed down;
    # 72 with the project-country stamp on the web form and the submission.
    # 80 with the collection-hold check at first upload (gate rows and project clock, digitva-nuy9).
    # 84 with the interview number (next place of the case, under a savepoint: digitva-awv5d).
    DEVICE_SUBMIT_MAX_STATEMENTS = 84  # Includes the locked consent lookup and checking existing draft answers.

    def test_a_device_submit_issues_no_more_statements_than_the_recorded_ceiling(self):
        death_id = self._case()
        body = self._device_body(death_id)
        statements = []

        def count(conn, cursor, statement, parameters, context, executemany):
            statements.append(statement)

        sa.event.listen(db.engine, "before_cursor_execute", count)
        try:
            response = self.client.post("/api/v1/intake/submissions", headers=self._csrf_headers(), json=body)
        finally:
            sa.event.remove(db.engine, "before_cursor_execute", count)
        self.assertEqual(response.status_code, 201, response.get_json())
        self.assertLessEqual(len(statements), self.DEVICE_SUBMIT_MAX_STATEMENTS)

    def test_a_device_submit_outside_the_interviewers_site_is_still_refused(self):
        self._login(self.interviewer_id)
        response = self.client.post(
            "/api/v1/intake/submissions", headers=self._csrf_headers(),
            json=self._device_body(None, site_id="ZZ99"))
        self.assertEqual(response.status_code, 403, response.get_json())
        self.assertEqual(db.session.scalar(sa.select(sa.func.count()).select_from(VaWebIntakeDraft).where(
            VaWebIntakeDraft.project_id == self.PROJECT_ID, VaWebIntakeDraft.site_id == "ZZ99")), 0)

    def test_the_worklist_shows_code_now_on_the_own_ready_case(self):
        from app.services.workflow.definition import WORKFLOW_READY_FOR_CODING
        from app.services.workflow.state_store import (
            get_submission_workflow_state,
            set_submission_workflow_state,
        )

        self._self_coding_on()
        submitted = self._browser_submit()
        va_sid = submitted.get_json()["va_sid"]
        death_id = submitted.get_json()["draft"]["death_id"]

        def row():
            rows = self.client.get("/api/v1/intake/cases").get_json()["cases"]
            return next(r for r in rows if r["death_id"] == death_id)

        # Still waiting for SmartVA: shown, but not ready.
        self.assertNotEqual(get_submission_workflow_state(va_sid), WORKFLOW_READY_FOR_CODING)
        self.assertEqual(row()["va_sid"], va_sid)
        self.assertIs(row()["code_now"], False)
        set_submission_workflow_state(va_sid, WORKFLOW_READY_FOR_CODING, reason="test", by_role="test")
        db.session.commit()
        self.assertIs(row()["code_now"], True)
        detail = self.client.get(f"/api/v1/intake/cases/{death_id}").get_json()["case"]
        self.assertIs(detail["code_now"], True)
        # A confirmed duplicate is never offered.
        case = db.session.get(VaDeathRegister, death_id)
        status, case.status = case.status, "duplicate"
        db.session.commit()
        self.assertIs(self.client.get(f"/api/v1/intake/cases/{death_id}").get_json()["case"]["code_now"], False)
        case.status = status
        db.session.commit()
        # Not a self-coding project any more: no button.
        db.session.get(VaProjectMaster, self.PROJECT_ID).self_coding_enabled = False
        db.session.commit()
        self.assertIs(row()["code_now"], False)

    # -- death-site GPS fix (docs/policy/web-intake.md, "Death-site GPS location") --

    FIX = {"latitude": 28.613939, "longitude": 77.209021, "accuracy_m": 12.4}

    def _register_with(self, **fields):
        self._login(self.interviewer_id)
        return self.client.post(
            "/api/v1/intake/deaths", json=self._death_payload(**fields), headers=self._csrf_headers())

    def _patch_death(self, death_id, body):
        return self.client.patch(
            f"/api/v1/intake/deaths/{death_id}", json=body, headers=self._csrf_headers())

    def test_a_death_registers_with_and_without_a_gps_fix(self):
        before = datetime.now(UTC)
        response = self._register_with(**self.FIX, captured_at="1999-01-01T00:00:00Z")
        self.assertEqual(response.status_code, 201, response.get_json())
        address = response.get_json()["case"]["household_address"]
        self.assertEqual({k: address[k] for k in self.FIX}, self.FIX)
        # Server time, not the client's claim.
        stored = datetime.fromisoformat(address["captured_at"])
        self.assertGreaterEqual(stored, before)
        plain = self._register_with()
        self.assertEqual(plain.status_code, 201, plain.get_json())
        address = plain.get_json()["case"]["household_address"]
        self.assertEqual(
            [address[k] for k in (*self.FIX, "captured_at")], [None] * 4)

    def test_a_bad_gps_fix_is_refused_with_nothing_saved(self):
        for bad in (
            {"latitude": 91, "longitude": 10}, {"latitude": -90.5, "longitude": 10},
            {"latitude": 10, "longitude": 181}, {"latitude": 10},
            {"longitude": 10}, {"latitude": 10, "longitude": 10, "accuracy_m": -1},
            {"accuracy_m": 5}, {"latitude": "abc", "longitude": 10},
            {"latitude": float("inf"), "longitude": 10}, {"latitude": True, "longitude": 10},
        ):
            response = self._register_with(**bad)
            self.assertEqual(response.status_code, 422, (bad, response.get_json()))
        # Edge values and a blank pair are fine.
        self.assertEqual(self._register_with(latitude=90, longitude=-180).status_code, 201)
        self.assertEqual(self._register_with(latitude="", longitude="").status_code, 201)

    def test_a_correction_keeps_replaces_or_clears_the_gps_fix(self):
        case = self._register_with(**self.FIX).get_json()["case"]
        url_id = case["death_id"]
        # Omitted: kept, with the same capture time.
        kept = self._patch_death(url_id, {"remarks": "x"}).get_json()["case"]["household_address"]
        self.assertEqual(kept, case["household_address"])
        # Replaced.
        new = {"latitude": 19.076, "longitude": 72.8777, "accuracy_m": 5}
        replaced = self._patch_death(url_id, new).get_json()["case"]["household_address"]
        self.assertEqual((replaced["latitude"], replaced["longitude"], replaced["accuracy_m"]), (19.076, 72.8777, 5))
        # One half alone is refused and changes nothing.
        self.assertEqual(self._patch_death(url_id, {"latitude": 95}).status_code, 422)
        self.assertEqual(self._patch_death(url_id, {"longitude": None}).status_code, 422)
        # Cleared by explicit nulls.
        cleared = self._patch_death(
            url_id, {"latitude": None, "longitude": None, "accuracy_m": None}).get_json()["case"]["household_address"]
        self.assertEqual([cleared[k] for k in (*self.FIX, "captured_at")], [None] * 4)

    def test_the_gps_fix_follows_the_address_audience_and_stays_out_of_lists_and_logs(self):
        case = self._register_with(**self.FIX).get_json()["case"]
        death_id = case["death_id"]
        # Present: the interviewer's case detail and register list carry it.
        detail = self.client.get(f"/api/v1/intake/cases/{death_id}").get_json()["case"]
        self.assertEqual(detail["household_address"]["latitude"], self.FIX["latitude"])
        listed = self.client.get(
            f"/api/v1/intake/deaths?project_id={self.PROJECT_ID}&site_id={self.SITE_ID}").get_json()["deaths"]
        self.assertEqual(
            [d["latitude"] for d in listed if d["death_id"] == death_id], [self.FIX["latitude"]])
        # The worklist rows carry no address, and this is a sites-mode project
        # (no organization tree), so even the interviewer gets no fix in the
        # rows (web-intake.md, "Case-list rows", owner 2026-10-20; the
        # organization-project case is tested in test_death_reporter.py).
        rows = self.client.get(f"/api/v1/intake/cases?project_id={self.PROJECT_ID}").get_json()
        row = next(r for r in rows["cases"] if r["death_id"] == death_id)
        self.assertNotIn("latitude", row)
        self.assertNotIn("longitude", row)
        self.assertNotIn("address", row)
        self.assertNotIn("accuracy_m", row)
        # The registrant above keeps its own fix (the edit form shows what it
        # captured); a colleague in this sites-mode project gets none in the
        # detail or the register list, keys absent (owner, 2026-10-20).
        colleague = self._get_or_make_user("api.colleague@test.local", "IntakeApi123")
        db.session.add(VaUserAccessGrants(
            user_id=colleague.user_id, role=VaAccessRoles.interviewer,
            scope_type=VaAccessScopeTypes.project, project_id=self.PROJECT_ID,
            grant_status=VaStatuses.active,
        ))
        db.session.commit()
        self._login(str(colleague.user_id))
        detail = self.client.get(f"/api/v1/intake/cases/{death_id}").get_json()["case"]
        self.assertIn("village_ward", detail["household_address"])  # the address itself still shows
        listed = self.client.get(
            f"/api/v1/intake/deaths?project_id={self.PROJECT_ID}&site_id={self.SITE_ID}").get_json()["deaths"]
        [entry] = [d for d in listed if d["death_id"] == death_id]
        for key in ("latitude", "longitude", "accuracy_m", "captured_at"):
            self.assertNotIn(key, detail["household_address"])
            self.assertNotIn(key, entry)
        self._login(self.interviewer_id)
        # A user without the interviewer right reads and changes nothing.
        self._login(self.base_coder_id)
        self.assertEqual(self.client.get(f"/api/v1/intake/cases/{death_id}").status_code, 403)
        self.assertEqual(self._patch_death(death_id, {"latitude": 1, "longitude": 1}).status_code, 403)
        # Never in the log of a registration or an edit.
        self._login(self.interviewer_id)
        with self.assertLogs(level="DEBUG") as captured:
            self._register_with(latitude=11.111111, longitude=22.222222)
            self._patch_death(death_id, {"latitude": 33.333333, "longitude": 44.444444})
        text = "\n".join(captured.output)
        for number in ("11.111111", "22.222222", "33.333333", "44.444444", "28.613939"):
            self.assertNotIn(number, text)


class WebOnlyProjectIntakeTests(BaseTestCase):
    """A project that collects only on the web, plus a unit-scoped interviewer.

    Both cases turn on the interviewer role gate: ``is_interviewer()`` resolves
    through ``va_forms``, which a web-only project has no ODK mapping to
    populate, and which unit-scoped grants never reach.
    """

    PROJECT_ID = "WIB01"
    SITE_ID = "WB01"

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        now = datetime.now(timezone.utc)

        db.session.add(VaProjectMaster(
            project_id=cls.PROJECT_ID,
            project_code=cls.PROJECT_ID,
            project_name="Web Only Project",
            project_nickname="WebOnly",
            project_status=VaStatuses.active,
            project_registered_at=now,
            project_updated_at=now,
            web_intake_mode="off",
        ))
        db.session.add(VaSiteMaster(
            site_id=cls.SITE_ID,
            site_name="Web Only Site",
            site_abbr=cls.SITE_ID,
            site_status=VaStatuses.active,
            site_registered_at=now,
            site_updated_at=now,
        ))
        db.session.flush()
        db.session.add(VaProjectSites(
            project_id=cls.PROJECT_ID,
            site_id=cls.SITE_ID,
            project_site_status=VaStatuses.active,
            project_site_registered_at=now,
            project_site_updated_at=now,
        ))
        db.session.flush()
        _ensure_legacy_project_site_rows(cls.PROJECT_ID, cls.SITE_ID)

        # Deliberately no va_forms row: there is no ODK mapping for this project.
        cls.interviewer = cls._get_or_make_user("weponly.interviewer@test.local", "WebOnly123")
        db.session.add(VaUserAccessGrants(
            user_id=cls.interviewer.user_id,
            role=VaAccessRoles.interviewer,
            scope_type=VaAccessScopeTypes.project,
            project_id=cls.PROJECT_ID,
            notes="web-only interviewer grant",
            grant_status=VaStatuses.active,
        ))
        db.session.commit()
        cls.interviewer_id = str(cls.interviewer.user_id)

    def _web_forms(self):
        return db.session.scalars(
            sa.select(VaForms).where(
                VaForms.project_id == self.PROJECT_ID, VaForms.form_source == "web"
            )
        ).all()

    def test_enabling_web_intake_materializes_the_web_form_for_active_sites(self):
        # Before: no form at all, so the interviewer cannot even reach /intake/.
        self.assertEqual(self._web_forms(), [])
        self._login(self.interviewer_id)
        self.assertEqual(self.client.get("/api/v1/intake/cases").status_code, 403)

        self._login(self.base_admin_id)
        response = self.client.put(
            f"/admin/api/projects/{self.PROJECT_ID}",
            json={"web_intake_mode": "both"},
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 200, response.get_json())
        self.assertEqual(response.get_json()["project"]["web_intake_mode"], "both")

        forms = self._web_forms()
        self.assertEqual([f.site_id for f in forms], [self.SITE_ID])
        self.assertEqual(forms[0].form_status, VaStatuses.active)

        # After: the same interviewer is now in scope and can start a draft.
        self._login(self.interviewer_id)
        context = _page_context(self.client)
        self.assertEqual(
            [(c["project_id"], c["site_id"]) for c in context],
            [(self.PROJECT_ID, self.SITE_ID)],
        )
        started = self.client.post(
            "/api/v1/intake/drafts",
            json={"project_id": self.PROJECT_ID, "site_id": self.SITE_ID},
            headers=self._csrf_headers(),
        )
        self.assertEqual(started.status_code, 201, started.get_json())
        self.assertEqual(started.get_json()["draft"]["form_id"], forms[0].form_id)

    def test_enabling_web_intake_is_idempotent(self):
        self._login(self.base_admin_id)
        for _ in range(2):
            self.client.put(
                f"/admin/api/projects/{self.PROJECT_ID}",
                json={"web_intake_mode": "direct"},
                headers=self._csrf_headers(),
            )
        self.assertEqual(len(self._web_forms()), 1)

    def test_switching_web_intake_off_creates_no_form(self):
        self._login(self.base_admin_id)
        response = self.client.put(
            f"/admin/api/projects/{self.PROJECT_ID}",
            json={"web_intake_mode": "off"},
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self._web_forms(), [])

    def test_a_unit_scoped_grant_alone_opens_the_interviewer_role_gate(self):
        org.seed_default_organization(self.PROJECT_ID)
        levels = {lv.level_code: lv for lv in org.list_levels(self.PROJECT_ID)}
        district = org.create_unit(
            self.PROJECT_ID,
            org_level_id=levels["district"].org_level_id,
            unit_code="WBD01",
            unit_name="Web Only District",
        )
        chc = org.create_unit(
            self.PROJECT_ID,
            org_level_id=levels["chc"].org_level_id,
            parent_org_unit_id=district.org_unit_id,
            unit_code="WBC01",
            unit_name="Web Only CHC",
        )
        unit = org.create_unit(
            self.PROJECT_ID,
            org_level_id=levels["phc"].org_level_id,
            parent_org_unit_id=chc.org_unit_id,
            unit_code="WBP01",
            unit_name="Web Only PHC",
        )
        unit_user = self._get_or_make_user("webonly.unit@test.local", "WebOnly123")
        db.session.add(VaUserAccessGrants(
            user_id=unit_user.user_id,
            role=VaAccessRoles.interviewer,
            scope_type=VaAccessScopeTypes.org_unit,
            org_unit_id=unit.org_unit_id,
            grant_status=VaStatuses.active,
        ))
        project = db.session.get(VaProjectMaster, self.PROJECT_ID)
        project.web_intake_mode = "both"
        db.session.commit()

        # The user holds no project or project_site grant, so no va_forms row
        # resolves for them; the role gate must still let them through.
        self.assertTrue(unit_user.is_interviewer())

        self._login(str(unit_user.user_id))
        context = _page_context(self.client)
        self.assertEqual(
            [(c["project_id"], c["site_id"]) for c in context],
            [(self.PROJECT_ID, self.SITE_ID)],
        )
        self.assertEqual(
            [u["unit_code"] for u in context[0]["org_units"]], ["WBP01"]
        )

    def test_the_role_gate_stays_shut_without_any_interviewer_grant(self):
        self._login(self.base_coder_id)
        self.assertEqual(self.client.get("/api/v1/intake/cases").status_code, 403)

