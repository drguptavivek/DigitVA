"""Project Setup home panel (epic digitva-r1p).

One page per project: admin only (the Projects panel's gate), 404 for an
unknown project, and each section hosts an existing panel locked to that
project (its template included, not copied). The panels' scripts find their
elements by id, so every panel appears once and no id repeats on the page.
"""

import re
from collections import Counter
from datetime import UTC, datetime

import sqlalchemy as sa

from app import db
from app.models import (
    VaAccessRoles,
    VaAccessScopeTypes,
    VaForms,
    VaProjectMaster,
    VaResearchProjects,
    VaSites,
    VaStatuses,
    VaUserAccessGrants,
)
from tests.base import BaseTestCase

# Plain ids only; ids built in JS string concatenation are not page ids.
_ID_RE = re.compile(r'\sid="([A-Za-z][\w-]*)"')


class ProjectSetupPanelTests(BaseTestCase):
    ORG_PROJECT = "SETOR1"
    OTHER_PROJECT = "SETOT1"

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        now = datetime.now(UTC)
        for project_id, mode in ((cls.ORG_PROJECT, "organization"), (cls.OTHER_PROJECT, "sites")):
            db.session.add(
                VaProjectMaster(
                    project_id=project_id,
                    project_code=project_id,
                    project_name=f"Setup {project_id}",
                    project_nickname=project_id,
                    project_status=VaStatuses.active,
                    project_registered_at=now,
                    project_updated_at=now,
                    project_structure_mode=mode,
                )
            )
        db.session.commit()

    def _setup_body(self, project_id=None):
        self._login(self.base_admin_id)
        response = self.client.get(self._url(project_id))
        self.assertEqual(response.status_code, 200)
        return response.get_data(as_text=True)

    def _url(self, project_id=None):
        return f"/admin/panels/project-setup/{project_id or self.BASE_PROJECT_ID}"

    def test_it_redirects_unauthenticated(self):
        self.assertIn(self.client.get(self._url()).status_code, [301, 302])

    def test_a_project_pi_is_refused_even_for_their_own_project(self):
        self._login(self.base_project_pi_id)
        self.assertEqual(self.client.get(self._url()).status_code, 403)

    def test_a_coder_is_refused(self):
        self._login(self.base_coder_id)
        self.assertEqual(self.client.get(self._url()).status_code, 403)

    def test_an_unknown_project_is_404(self):
        self._login(self.base_admin_id)
        self.assertEqual(self.client.get(self._url("NOPE99")).status_code, 404)

    def test_it_renders_for_an_admin(self):
        self._login(self.base_admin_id)
        response = self.client.get(self._url())
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/html", response.content_type)
        body = response.get_data(as_text=True)
        for marker in (
            'id="panel-project-setup"',
            f'data-project-id="{self.BASE_PROJECT_ID}"',
            "/web-intake-readiness",
            "Active sites",
            'data-section="overview"',
            'data-section="basics"',
            'data-section="sync"',
            'id="panel-project-forms"',
            'id="panel-access-grants"',
        ):
            with self.subTest(marker=marker):
                self.assertIn(marker, body)

    def test_basics_embeds_the_projects_form_locked_to_the_project(self):
        self._login(self.base_admin_id)
        body = self.client.get(self._url()).get_data(as_text=True)
        self.assertIn(f'data-locked-project="{self.BASE_PROJECT_ID}"', body)
        self.assertIn('id="project-submit-btn"', body)
        # One form, not a copy: the Projects panel's form ids appear once.
        self.assertEqual(body.count('id="project-name-input"'), 1)

    def test_the_web_form_switches_sit_together_and_equity_starts_off(self):
        body = self._setup_body()
        death = body.index('id="project-web-intake-death-summary-input"')
        records = body.index('id="project-web-intake-medical-records-input"')
        equity = body.index('id="project-web-intake-equity-input"')
        self.assertLess(death, records)
        self.assertLess(records, equity)
        tag = body[equity:body.index(">", equity)]
        self.assertNotIn("checked", tag)
        self.assertIn("web_intake_equity_enabled: equityInput.checked", body)

    def test_the_projects_panel_itself_is_not_locked(self):
        self._login(self.base_admin_id)
        body = self.client.get("/admin/panels/projects").get_data(as_text=True)
        self.assertIn('data-locked-project=""', body)
        self.assertIn("project-setup-btn", body)

    def test_the_shell_restores_a_setup_panel_from_the_url(self):
        self._login(self.base_admin_id)
        body = self.client.get("/admin/").get_data(as_text=True)
        self.assertIn(r"^\/admin\/panels\/project-setup\/[A-Za-z0-9_-]+$", body)

    # -- phase 2: Structure and Coding -----------------------------------------

    def test_no_id_repeats_on_the_setup_page(self):
        for project_id in (self.BASE_PROJECT_ID, self.ORG_PROJECT):
            with self.subTest(project=project_id):
                ids = _ID_RE.findall(self._setup_body(project_id))
                self.assertIn("panel-project-setup", ids)
                repeated = [i for i, n in Counter(ids).items() if n > 1]
                self.assertEqual(repeated, [])

    def test_sites_project_structure_hosts_project_sites_locked(self):
        body = self._setup_body()
        self.assertEqual(body.count('id="panel-project-sites"'), 1)
        self.assertIn(
            f'id="panel-project-sites" data-locked-project="{self.BASE_PROJECT_ID}"', body
        )
        # A sites project has no organization tree.
        self.assertNotIn('id="panel-organization"', body)
        # Coding points at the site coding gate hosted under Structure.
        self.assertIn('data-jump-to="panel-project-sites"', body)

    def test_org_project_structure_hosts_organization_and_sites_locked(self):
        body = self._setup_body(self.ORG_PROJECT)
        self.assertIn(
            f'id="panel-organization" class="org-no-project" data-locked-project="{self.ORG_PROJECT}"',
            body,
        )
        self.assertIn(
            f'id="panel-project-sites" data-locked-project="{self.ORG_PROJECT}"', body
        )
        # The org script opens on the locked project, not ?project_id=.
        self.assertIn(f'var PROJECT_ID = "{self.ORG_PROJECT}";', body)
        # Coding scope stays under Levels; Coding links to it and to unit gates.
        self.assertIn('id="org-coding-scope"', body)
        self.assertIn('data-jump-org-tab="levels" data-jump-to="org-coding-scope"', body)
        self.assertIn('data-jump-org-tab="units"', body)
        self.assertNotIn(f'data-locked-project="{self.BASE_PROJECT_ID}"', body)

    def test_readiness_coding_scope_links_to_coding(self):
        self.assertIn("coding_scope: 'coding'", self._setup_body())

    def test_standalone_structure_panels_are_not_locked(self):
        self._login(self.base_admin_id)
        for url, root in (
            ("/admin/panels/project-sites", "panel-project-sites"),
            (f"/admin/panels/organization?project_id={self.ORG_PROJECT}", "panel-organization"),
        ):
            with self.subTest(url=url):
                body = self.client.get(url).get_data(as_text=True)
                self.assertIn(f'id="{root}"', body)
                self.assertIn('data-locked-project=""', body)
        org_body = self.client.get(
            f"/admin/panels/organization?project_id={self.ORG_PROJECT}"
        ).get_data(as_text=True)
        self.assertIn(f'var PROJECT_ID = "{self.ORG_PROJECT}";', org_body)
        self.assertIn("Pick an organization-mode project above", org_body)

    # -- phase 3: Data collection and People -----------------------------------

    def test_data_collection_and_people_host_their_panels_locked(self):
        body = self._setup_body()
        for root in (
            "panel-project-forms",
            "panel-odk-connections",
            "panel-access-grants",
            "panel-people-roles",
            "panel-project-pi",
        ):
            with self.subTest(panel=root):
                self.assertEqual(body.count(f'id="{root}"'), 1)
                self.assertIn(
                    f'id="{root}" data-locked-project="{self.BASE_PROJECT_ID}"', body
                )
        self.assertNotIn(f'data-locked-project="{self.OTHER_PROJECT}"', body)
        # The PI assign form's project is fixed to this one.
        self.assertIn(
            f'<option value="{self.BASE_PROJECT_ID}" selected>{self.BASE_PROJECT_ID}</option>',
            body,
        )

    # -- registration identifier types (digitva-kzyp stage 3) -------------------

    def test_data_collection_hosts_the_identifier_types_panel_locked(self):
        body = self._setup_body()
        self.assertEqual(body.count('id="panel-identifier-types"'), 1)
        self.assertIn(
            f'id="panel-identifier-types" data-locked-project="{self.BASE_PROJECT_ID}"', body
        )
        # The sample is capped so a heavy pattern cannot hold the page.
        self.assertIn('id="idt-sample" maxlength="64"', body)
        # The form states its rules in plain language and warns about real numbers.
        for text in (
            "Digits only", "Letters and digits", "Letters, digits, hyphen and slash", "No restriction",
            "never a real number", "Test a sample value", "CAPITALISED",
        ):
            with self.subTest(text=text):
                self.assertIn(text, body)

    def test_data_collection_hosts_the_respondent_consent_panel_locked(self):
        body = self._setup_body()
        self.assertEqual(body.count('id="panel-consent-settings"'), 1)
        self.assertIn(
            f'id="panel-consent-settings" data-locked-project="{self.BASE_PROJECT_ID}"', body
        )
        for text in ("Require respondent consent", "Seed from draft", "Pending legal review",
                     "Save as new version"):
            with self.subTest(text=text):
                self.assertIn(text, body)

    def test_the_standalone_identifier_types_panel_follows_the_type_api_gate(self):
        url = "/admin/panels/identifier-types?project_id="
        self._login(self.base_admin_id)
        response = self.client.get(url + self.BASE_PROJECT_ID.lower())
        self.assertEqual(response.status_code, 200)
        self.assertIn(
            f'data-locked-project="{self.BASE_PROJECT_ID}"', response.get_data(as_text=True)
        )
        self.assertEqual(self.client.get(url + "NOPE99").status_code, 404)
        self.assertEqual(self.client.get("/admin/panels/identifier-types").status_code, 404)
        self._login(self.base_project_pi_id)
        self.assertEqual(self.client.get(url + self.BASE_PROJECT_ID).status_code, 200)
        # A project PI of another project sees nothing of this one.
        self.assertEqual(self.client.get(url + self.OTHER_PROJECT).status_code, 404)
        self._login(self.base_coder_id)
        self.assertEqual(self.client.get(url + self.BASE_PROJECT_ID).status_code, 403)

    def _user_with_grant(self, email, role, scope_type=VaAccessScopeTypes.project):
        user = self._make_user(email, "Pw-123456!")
        db.session.add(VaUserAccessGrants(
            user_id=user.user_id, role=role, scope_type=scope_type, project_id=self.OTHER_PROJECT,
            notes="registration numbers page", grant_status=VaStatuses.active,
        ))
        db.session.commit()
        return str(user.user_id)

    def test_registration_numbers_page_is_open_to_admin_project_pi_and_project_wide_data_manager(self):
        page = "/admin/registration-numbers"
        dm_id = self._user_with_grant("rn.dm@example.org", VaAccessRoles.data_manager)
        for who, user_id, project in (
            ("admin", self.base_admin_id, self.OTHER_PROJECT),
            ("project_pi", self.base_project_pi_id, self.BASE_PROJECT_ID),
            ("data_manager", dm_id, self.OTHER_PROJECT),
        ):
            with self.subTest(who=who):
                self._login(user_id)
                response = self.client.get(f"{page}?project_id={project}")
                self.assertEqual(response.status_code, 200)
                body = response.get_data(as_text=True)
                self.assertIn(f'data-locked-project="{project}"', body)
                self.assertIn('href="/admin/registration-numbers"', body)  # the menu entry
        # A data manager with a single project lands on it without choosing.
        self._login(dm_id)
        self.assertIn(
            f'data-locked-project="{self.OTHER_PROJECT}"', self.client.get(page).get_data(as_text=True)
        )

    def test_registration_numbers_page_stays_inside_the_callers_projects(self):
        page = "/admin/registration-numbers"
        self._login(self.base_project_pi_id)
        self.assertEqual(self.client.get(f"{page}?project_id={self.OTHER_PROJECT}").status_code, 404)

    def test_registration_numbers_page_and_menu_entry_are_hidden_from_other_roles(self):
        self._login(self.base_coder_id)
        self.assertEqual(self.client.get("/admin/registration-numbers").status_code, 403)
        home = self.client.get("/", follow_redirects=True).get_data(as_text=True)
        self.assertNotIn("/admin/registration-numbers", home)

    def test_standalone_data_and_people_panels_are_not_locked(self):
        self._login(self.base_admin_id)
        for url, root in (
            ("/admin/panels/project-forms", "panel-project-forms"),
            ("/admin/panels/odk-connections", "panel-odk-connections"),
            ("/admin/panels/access-grants", "panel-access-grants"),
            ("/admin/panels/project-pi", "panel-project-pi"),
        ):
            with self.subTest(url=url):
                body = self.client.get(url).get_data(as_text=True)
                self.assertIn(f'id="{root}" data-locked-project=""', body)
        pi_body = self.client.get("/admin/panels/project-pi").get_data(as_text=True)
        self.assertIn("Loading projects…", pi_body)

    def test_the_grants_list_the_people_section_loads_is_the_projects_own(self):
        other = VaUserAccessGrants(
            user_id=self.base_coder_user.user_id,
            role=VaAccessRoles.project_pi,
            scope_type=VaAccessScopeTypes.project,
            project_id=self.OTHER_PROJECT,
            notes="other project pi",
            grant_status=VaStatuses.active,
        )
        db.session.add(other)
        db.session.commit()
        self._login(self.base_admin_id)

        def grant_ids(project_id):
            response = self.client.get(f"/admin/api/access-grants?project_id={project_id}")
            self.assertEqual(response.status_code, 200)
            return {g["grant_id"] for g in response.get_json()["grants"]}

        self.assertIn(str(other.grant_id), grant_ids(self.OTHER_PROJECT))
        base_ids = grant_ids(self.BASE_PROJECT_ID)
        self.assertTrue(base_ids)
        self.assertNotIn(str(other.grant_id), base_ids)

    # -- phase 4: Sync & activity ------------------------------------------------

    def test_sync_section_hosts_attachments_locked_and_lazy_activity(self):
        body = self._setup_body()
        self.assertIn(
            f'id="panel-attachments" data-locked-project="{self.BASE_PROJECT_ID}"', body
        )
        # The overview is fetched for this project: its filter holds only it.
        self.assertIn(
            f'<option value="{self.BASE_PROJECT_ID}" selected>{self.BASE_PROJECT_ID}</option>',
            body,
        )
        self.assertIn('id="att-s3-upload-card"', body)
        self.assertIn(
            f'hx-get="/admin/panels/activity?project_id={self.BASE_PROJECT_ID}&locked=1"',
            body,
        )
        # Data Sync is app-wide: linked, not hosted.
        self.assertIn('data-panel-link="/admin/panels/sync"', body)
        self.assertNotIn('id="panel-sync"', body)

    def test_standalone_attachments_panel_is_not_locked(self):
        self._login(self.base_admin_id)
        body = self.client.get("/admin/panels/attachments").get_data(as_text=True)
        self.assertIn('id="panel-attachments" data-locked-project=""', body)
        self.assertIn('<option value="">All projects</option>', body)
        self.assertNotIn(' d-none" id="att-s3-upload-card"', body)

    def test_locked_activity_is_pinned_and_swaps_in_place(self):
        self._login(self.base_admin_id)
        body = self.client.get(
            f"/admin/panels/activity?project_id={self.BASE_PROJECT_ID}&locked=1"
        ).get_data(as_text=True)
        self.assertIn(f'data-locked-project="{self.BASE_PROJECT_ID}"', body)
        self.assertIn(
            f'<input type="hidden" name="project_id" value="{self.BASE_PROJECT_ID}">', body
        )
        self.assertIn('hx-target="#setup-activity"', body)
        self.assertNotIn('hx-target="#admin-panel"', body)

    def test_standalone_activity_is_not_locked(self):
        self._login(self.base_admin_id)
        body = self.client.get(
            f"/admin/panels/activity?project_id={self.BASE_PROJECT_ID}"
        ).get_data(as_text=True)
        self.assertIn('data-locked-project=""', body)
        self.assertIn('hx-target="#admin-panel"', body)
        self.assertNotIn('hx-target="#setup-activity"', body)
        self.assertNotIn('name="locked"', body)

    def test_the_attachments_overview_the_sync_section_loads_is_the_projects_own(self):
        self._login(self.base_admin_id)

        def project_ids(project_id):
            response = self.client.get(f"/admin/api/attachments/overview?project_id={project_id}")
            self.assertEqual(response.status_code, 200)
            return {p["project_id"] for p in response.get_json()["projects"]}

        everything = self.client.get("/admin/api/attachments/overview").get_json()
        all_ids = {p["project_id"] for p in everything["projects"]}
        self.assertIn(self.OTHER_PROJECT, all_ids)
        self.assertIn(self.BASE_PROJECT_ID, all_ids)
        self.assertEqual(project_ids(self.BASE_PROJECT_ID), {self.BASE_PROJECT_ID})

    def test_locked_activity_offers_only_the_projects_sites(self):
        now = datetime.now(UTC)
        self._ensure_base_research_project_and_site()
        db.session.add(
            VaResearchProjects(
                project_id=self.OTHER_PROJECT,
                project_code=self.OTHER_PROJECT,
                project_name="Other research",
                project_nickname="Other",
                project_status=VaStatuses.active,
                project_registered_at=now,
                project_updated_at=now,
            )
        )
        db.session.flush()
        db.session.add(
            VaSites(
                site_id="SO01",
                project_id=self.OTHER_PROJECT,
                site_name="Other site",
                site_abbr="SO01",
                site_status=VaStatuses.active,
                site_registered_at=now,
                site_updated_at=now,
            )
        )
        db.session.flush()
        for form_id, project_id, site_id in (
            ("BASE01BS0101", self.BASE_PROJECT_ID, self.BASE_SITE_ID),
            ("SETOT1SO0101", self.OTHER_PROJECT, "SO01"),
        ):
            db.session.add(
                VaForms(
                    form_id=form_id,
                    project_id=project_id,
                    site_id=site_id,
                    odk_form_id=form_id,
                    odk_project_id="1",
                    form_type="WHO VA 2022",
                    form_status=VaStatuses.active,
                    form_registered_at=now,
                    form_updated_at=now,
                )
            )
        db.session.commit()
        self._login(self.base_admin_id)
        url = f"/admin/panels/activity?project_id={self.BASE_PROJECT_ID}"

        unlocked = self.client.get(url).get_data(as_text=True)
        self.assertIn(f'<option value="{self.BASE_SITE_ID}"', unlocked)
        self.assertIn('<option value="SO01"', unlocked)

        locked = self.client.get(url + "&locked=1").get_data(as_text=True)
        self.assertIn(f'<option value="{self.BASE_SITE_ID}"', locked)
        self.assertNotIn('<option value="SO01"', locked)

    # ── Project Users Grid & 2-Dropdown Bulk Apply (digitva-dus.4) ───────────

    def test_setup_page_renders_live_operations_and_users_grid_controls(self):
        self._login(self.base_admin_id)
        body = self.client.get(
            f"/admin/panels/project-setup/{self.ORG_PROJECT}"
        ).get_data(as_text=True)
        self.assertIn("Live Operations", body)
        self.assertIn("One-Time Setup Wizard", body)
        self.assertIn('id="setup-users-bulk-bar"', body)
        self.assertIn('id="setup-ug-bulk-op"', body)
        self.assertIn('id="setup-ug-bulk-scope"', body)
        self.assertIn('id="setup-ug-created-from"', body)
        self.assertIn('value="no_unit"', body)
        self.assertIn('id="setup-ug-role"', body)
        self.assertIn('id="setup-ug-granttype"', body)
        self.assertIn("1. All Users", body)
        self.assertIn("2. Project and Mentor Grants", body)
        self.assertIn("Station (advanced): enrolment code", body)
        self.assertIn('id="setup-collection-gates-wrap"', body)
        self.assertNotIn("window.confirm('Revoke this device", body)
        self.assertIn('id="setup-ug-fullscreen-btn"', body)
        self.assertIn("Unit / Cadre", body)
        self.assertNotIn("<th>Effective PII Visibility</th>", body)
        self.assertIn('id="setup-ug-created-to"', body)
        self.assertIn('value="coder_non_pii"', body)
        self.assertIn('value="reviewer_non_pii"', body)
        self.assertIn('id="org-unit-deactivate-modal"', body)
        self.assertIn("admin-sidebar-collapsed", body)
        self.assertIn("Three-Tier PII Boundary", body)
        self.assertIn("Who can view cases WITHOUT PII (de-identified)?", body)

    def test_users_grid_requires_project_access(self):
        self._login(self.base_coder_id)
        res = self.client.get(f"/admin/api/projects/{self.ORG_PROJECT}/users-grid")
        self.assertIn(res.status_code, (302, 403))

        self._login(self.base_project_pi_id)  # PI of BASE_PROJECT_ID, not ORG_PROJECT
        res_other = self.client.get(f"/admin/api/projects/{self.ORG_PROJECT}/users-grid")
        self.assertEqual(res_other.status_code, 403)

    def test_users_grid_and_two_dropdown_bulk_apply_workflow(self):
        from app.services import organization_service as org

        org.seed_default_organization(self.ORG_PROJECT)
        levels = {lv.level_code: lv for lv in org.list_levels(self.ORG_PROJECT)}
        cadres = {c.cadre_code: c for c in org.list_cadres(self.ORG_PROJECT)}

        dist = org.create_unit(
            self.ORG_PROJECT,
            org_level_id=levels["district"].org_level_id,
            unit_code="DIST1",
            unit_name="District 1",
        )
        chc = org.create_unit(
            self.ORG_PROJECT,
            org_level_id=levels["chc"].org_level_id,
            parent_org_unit_id=dist.org_unit_id,
            unit_code="CHC1",
            unit_name="CHC 1",
        )
        phc1 = org.create_unit(
            self.ORG_PROJECT,
            org_level_id=levels["phc"].org_level_id,
            parent_org_unit_id=chc.org_unit_id,
            unit_code="PHC1",
            unit_name="PHC One",
        )
        phc2 = org.create_unit(
            self.ORG_PROJECT,
            org_level_id=levels["phc"].org_level_id,
            parent_org_unit_id=chc.org_unit_id,
            unit_code="PHC2",
            unit_name="PHC Two",
        )
        phc3 = org.create_unit(
            self.ORG_PROJECT,
            org_level_id=levels["phc"].org_level_id,
            parent_org_unit_id=chc.org_unit_id,
            unit_code="PHC3",
            unit_name="PHC Three",
        )
        org.create_worker(
            self.ORG_PROJECT,
            org_unit_id=phc1.org_unit_id,
            cadre_id=cadres["MO"].cadre_id,
            worker_name="Dr Coder One",
            phone="9876543210",
            user=self.base_coder_user,
        )
        db.session.commit()

        self._login(self.base_admin_id)
        coder_uid = str(self.base_coder_id)

        # 1. Initial users-grid shows the worker in ORG_PROJECT
        grid_res = self.client.get(f"/admin/api/projects/{self.ORG_PROJECT}/users-grid")
        self.assertEqual(grid_res.status_code, 200, grid_res.get_json())
        grid = grid_res.get_json()
        user_row = next(u for u in grid["users"] if u["user_id"] == coder_uid)
        self.assertEqual(user_row["primary_worker"]["unit_code"], "PHC1")
        self.assertEqual(user_row["primary_worker"]["cadre_code"], "MO")
        # The created-date filter reads this; an ISO timestamp with its offset.
        self.assertIsNotNone(datetime.fromisoformat(user_row["user_created_at"]).tzinfo)
        # The unit-grant drawer labels coder/reviewer Non-PII only for mentoring-institute staff.
        self.assertIs(user_row["is_mentor"], False)
        # Each active unit grant is listed with its id, for the drawer's Remove.
        self.assertEqual(user_row["unit_grants"], [])

        # 2. Bulk apply: In-System Coder on own home unit (Tier 3 In-System Doctor => coding_pii)
        apply_own = self.client.post(
            f"/admin/api/projects/{self.ORG_PROJECT}/users-grid/bulk-apply",
            json={
                "user_ids": [coder_uid],
                "operation": "coder_non_pii",
                "scope_mode": "own",
            },
            headers=self._csrf_headers(),
        )
        self.assertEqual(apply_own.status_code, 200, apply_own.get_json())
        row_own = next(u for u in apply_own.get_json()["users"] if u["user_id"] == coder_uid)
        self.assertEqual(row_own["pii_status"]["tier"], "coding_pii")
        coder_grp = next(g for g in row_own["grouped_unit_roles"] if g["role_key"] == "coder_pii")
        self.assertEqual(coder_grp["scope_kind"], "own")
        self.assertEqual([x["unit_code"] for x in coder_grp["units"]], ["PHC1"])

        # 3. Bulk apply: In-System Coder on Cross-Tree (all OTHER PHCs: PHC2, PHC3; PHC1 keeps the role, assigning never removes it from other units; still Tier 3 PII)
        apply_cross = self.client.post(
            f"/admin/api/projects/{self.ORG_PROJECT}/users-grid/bulk-apply",
            json={
                "user_ids": [coder_uid],
                "operation": "coder_non_pii",
                "scope_mode": "cross_level",
            },
            headers=self._csrf_headers(),
        )
        self.assertEqual(apply_cross.status_code, 200, apply_cross.get_json())
        row_cross = next(u for u in apply_cross.get_json()["users"] if u["user_id"] == coder_uid)
        self.assertEqual(row_cross["pii_status"]["tier"], "coding_pii")
        coder_pii_grp = next(g for g in row_cross["grouped_unit_roles"] if g["role_key"] == "coder_pii")
        self.assertEqual(coder_pii_grp["scope_kind"], "all_level")
        self.assertEqual(sorted(x["unit_code"] for x in coder_pii_grp["units"]), ["PHC1", "PHC2", "PHC3"])

        # 4. Revoke unit coding roles and grant Tier 1 Project-wide Coder => Non-PII (blinded)
        self.client.post(
            f"/admin/api/projects/{self.ORG_PROJECT}/users-grid/bulk-apply",
            json={
                "user_ids": [coder_uid],
                "operation": "revoke_coder",
                "scope_mode": "all_user_level",
            },
            headers=self._csrf_headers(),
        )
        proj_coder = self.client.post(
            f"/admin/api/projects/{self.ORG_PROJECT}/users-grid/bulk-apply",
            json={
                "user_ids": [coder_uid],
                "operation": "coder_non_pii",
                "scope_mode": "project",
            },
            headers=self._csrf_headers(),
        )
        self.assertEqual(proj_coder.status_code, 200, proj_coder.get_json())
        row_proj = next(u for u in proj_coder.get_json()["users"] if u["user_id"] == coder_uid)
        self.assertEqual(row_proj["pii_status"]["tier"], "non_pii")
        self.assertEqual(row_proj["project_grants"][0]["role"], "coder")
        self.assertFalse(row_proj["project_grants"][0]["with_pii"])


    def _access_changed_count(self, user_id):
        from app.models import MapUserNotification

        return db.session.scalar(sa.select(sa.func.count()).select_from(MapUserNotification).where(
            MapUserNotification.user_id == user_id, MapUserNotification.kind == "access_changed"))

    def _two_phc_worker(self):
        from app.services import organization_service as org

        org.seed_default_organization(self.ORG_PROJECT)
        levels = {lv.level_code: lv for lv in org.list_levels(self.ORG_PROJECT)}
        cadres = {c.cadre_code: c for c in org.list_cadres(self.ORG_PROJECT)}
        dist = org.create_unit(self.ORG_PROJECT, org_level_id=levels["district"].org_level_id,
                               unit_code="DIST1", unit_name="District 1")
        chc = org.create_unit(self.ORG_PROJECT, org_level_id=levels["chc"].org_level_id,
                              parent_org_unit_id=dist.org_unit_id, unit_code="CHC1", unit_name="CHC 1")
        phcs = [
            org.create_unit(self.ORG_PROJECT, org_level_id=levels["phc"].org_level_id,
                            parent_org_unit_id=chc.org_unit_id, unit_code=code, unit_name=code)
            for code in ("PHC1", "PHC2")
        ]
        worker = org.create_worker(self.ORG_PROJECT, org_unit_id=phcs[0].org_unit_id,
                                   cadre_id=cadres["MO"].cadre_id, worker_name="Dr Coder One",
                                   phone="9876543210", user=self.base_coder_user)
        db.session.commit()
        return worker, phcs

    def test_bulk_apply_notifies_access_changed_once_and_not_for_a_repeat(self):
        """digitva-0rpi: a bulk-apply that writes a grant leaves one access_changed row."""
        self._two_phc_worker()
        self._login(self.base_admin_id)
        before = self._access_changed_count(self.base_coder_id)

        def apply_own():
            res = self.client.post(
                f"/admin/api/projects/{self.ORG_PROJECT}/users-grid/bulk-apply",
                json={"user_ids": [str(self.base_coder_id)], "operation": "coder_non_pii", "scope_mode": "own"},
                headers=self._csrf_headers(),
            )
            self.assertEqual(res.status_code, 200, res.get_json())

        apply_own()
        self.assertEqual(self._access_changed_count(self.base_coder_id), before + 1)
        apply_own()  # already held: nothing changes
        self.assertEqual(self._access_changed_count(self.base_coder_id), before + 1)

    def test_worker_unit_grants_sync_notifies_access_changed(self):
        """digitva-0rpi: a worker's (Place) unit-scope grants sync leaves one row."""
        from app.services import organization_service as org

        worker, phcs = self._two_phc_worker()
        before = self._access_changed_count(self.base_coder_id)
        unit_ids = [phc.org_unit_id for phc in phcs]
        org.sync_worker_unit_scope_grants(self.ORG_PROJECT, worker, coding_unit_changes={"coder": {"add": [str(u) for u in unit_ids], "remove": []}},
                                          actor=self.base_admin_user)
        db.session.commit()
        self.assertEqual(self._access_changed_count(self.base_coder_id), before + 1)
        org.sync_worker_unit_scope_grants(self.ORG_PROJECT, worker, coding_unit_changes={"coder": {"add": [str(u) for u in unit_ids], "remove": []}},
                                          actor=self.base_admin_user)
        db.session.commit()
        self.assertEqual(self._access_changed_count(self.base_coder_id), before + 1)
