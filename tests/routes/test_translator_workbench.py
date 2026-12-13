"""Route, RBAC, CSRF, and rate-limit tests for Translator Workbench (digitva-gqp5t)."""

import tempfile
from pathlib import Path
from unittest import mock

from app import db, limiter
from app.models.mas_instrument_locales import (
    LIFECYCLE_APPROVED,
    LIFECYCLE_DRAFT,
    SOURCE_IMPORTED,
    SOURCE_MACHINE,
)
from app.services import instrument_translation_service as itr_svc
from app.services import translation_proposal_service as prop_svc
from app.services import ui_string_service as ui_svc
from app.services.authz.translators import set_translator_locales
from tests.base import BaseTestCase
from tests.routes.test_instrument_translations_api import _locale, _string
from tests.ui_string_fixtures import EN, HI, write_export


class TranslatorWorkbenchRouteTests(BaseTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.translator = cls._get_or_make_user("wb.route.tr@test.local", "Translator123")
        cls.plain_user = cls._get_or_make_user("wb.route.plain@test.local", "Plain123")
        db.session.commit()

    def setUp(self):
        super().setUp()
        limiter.reset()
        prop_svc._LOCAL_JOB_CACHE.clear()
        self._old_dist = self.app.config.get("EXPO_CLIENT_DIST")
        self._tempdir = tempfile.TemporaryDirectory()
        self.app.config["EXPO_CLIENT_DIST"] = self._tempdir.name
        write_export(Path(self._tempdir.name), {"en": EN, "hi": HI, "ta": {"navCoding": "குறியீடு"}})
        ui_svc._pack_cache.clear()
        ui_svc._bundle_cache.clear()
        ui_svc.set_ui_language("ta", "தமிழ்", "ta-IN", "ltr", False, self.base_admin_user.user_id)
        _locale("ta", active=True, version=1, name="Tamil", lifecycle_state=LIFECYCLE_APPROVED)
        _locale("hi", active=True, version=1, name="Hindi", lifecycle_state=LIFECYCLE_APPROVED)
        _string("ta", "Id10010", "(Id10010) நேர்காணலர் பெயர்", field="label", source=SOURCE_IMPORTED)
        set_translator_locales(self.base_admin_user, self.translator.email, ["ta"])
        db.session.commit()

    def tearDown(self):
        if self._old_dist is None:
            self.app.config.pop("EXPO_CLIENT_DIST", None)
        else:
            self.app.config["EXPO_CLIENT_DIST"] = self._old_dist
        self._tempdir.cleanup()
        ui_svc._bundle_cache.clear()
        super().tearDown()

    def test_translator_can_open_hub_workbench_and_review_assigned_locale(self):
        self._login(str(self.translator.user_id))
        headers = self._csrf_headers()

        self.assertEqual(self.client.get("/admin/translator-workbench").status_code, 200)
        self.assertEqual(self.client.get("/admin/translator-workbench/ta").status_code, 200)

        hub = self.client.get("/admin/api/translator-workbench/hub")
        self.assertEqual(hub.status_code, 200)
        self.assertEqual(hub.headers.get("Cache-Control"), "private, no-store")
        locales = hub.get_json()["locales"]
        self.assertEqual([loc["locale_code"] for loc in locales], ["ta"])

        outline = self.client.get("/admin/api/translator-workbench/ta/outline")
        self.assertEqual(outline.status_code, 200)

        item = self.client.get("/admin/api/translator-workbench/ta/item?track=who&item_key=Id10010")
        self.assertEqual(item.status_code, 200)
        self.assertEqual(item.get_json()["item_key"], "Id10010")

        confirm = self.client.post(
            "/admin/api/translator-workbench/ta/review",
            json={"track": "who", "item_key": "Id10010", "action": "confirm"},
            headers=headers,
        )
        self.assertEqual(confirm.status_code, 200)
        self.assertEqual(confirm.get_json()["review"]["status"], "confirmed")

        save_ui = self.client.post(
            "/admin/api/translator-workbench/ta/review",
            json={
                "track": "app_screens",
                "item_key": "home_welcome",
                "action": "save",
                "edits": {"navCoding": "குறியீட்டுப் பணி"},
            },
            headers=headers,
        )
        self.assertEqual(save_ui.status_code, 200, save_ui.get_data(as_text=True))
        self.assertEqual(save_ui.get_json()["review"]["status"], "corrected")

    def test_authorization_and_csrf_enforced(self):
        # Plain user without translator grant or admin gets 403
        self._login(str(self.plain_user.user_id))
        self.assertEqual(self.client.get("/admin/translator-workbench").status_code, 403)
        self.assertEqual(self.client.get("/admin/api/translator-workbench/ta/outline").status_code, 403)

        # Tamil translator is refused Hindi (unassigned locale)
        self._login(str(self.translator.user_id))
        headers = self._csrf_headers()
        self.assertEqual(self.client.get("/admin/translator-workbench/hi").status_code, 403)
        self.assertEqual(self.client.get("/admin/api/translator-workbench/hi/outline").status_code, 403)
        self.assertEqual(self.client.get("/admin/api/translator-workbench/hi/item").status_code, 403)
        self.assertEqual(
            self.client.post(
                "/admin/api/translator-workbench/hi/review",
                json={"track": "who", "item_key": "Id10010", "action": "confirm"},
                headers=headers,
            ).status_code,
            403,
        )
        self.assertEqual(
            self.client.post(
                "/admin/api/translator-workbench/hi/proposals",
                json={"track": "who", "item_key": "Id10010"},
                headers=headers,
            ).status_code,
            403,
        )

        # Missing CSRF token rejected
        no_csrf = self.client.post(
            "/admin/api/translator-workbench/ta/review",
            json={"track": "who", "item_key": "Id10010", "action": "confirm"},
        )
        self.assertEqual(no_csrf.status_code, 400)

    def test_proposal_regeneration_queues_task_and_validates_poll_scope(self):
        old_v = self.app.config.get("VERTEX_PROJECT", "")
        old_a = self.app.config.get("ANTHROPIC_API_KEY", "")
        old_o = self.app.config.get("OPENAI_API_KEY", "")
        self.addCleanup(self.app.config.__setitem__, "VERTEX_PROJECT", old_v)
        self.addCleanup(self.app.config.__setitem__, "ANTHROPIC_API_KEY", old_a)
        self.addCleanup(self.app.config.__setitem__, "OPENAI_API_KEY", old_o)
        self._login(str(self.translator.user_id))
        headers = self._csrf_headers()

        # When neither provider is configured -> 409 cleanly
        self.app.config["VERTEX_PROJECT"] = ""
        self.app.config["ANTHROPIC_API_KEY"] = ""
        self.app.config["OPENAI_API_KEY"] = ""
        no_prov = self.client.post(
            "/admin/api/translator-workbench/ta/proposals",
            json={"track": "who", "item_key": "Id10010"},
            headers=headers,
        )
        self.assertEqual(no_prov.status_code, 409)

        # With providers configured -> 202 + Celery .delay + scoped poll
        self.app.config["VERTEX_PROJECT"] = "proj-1"
        self.app.config["ANTHROPIC_API_KEY"] = "test-key"
        self.app.config["OPENAI_API_KEY"] = "test-openai-key"
        with mock.patch("app.tasks.instrument_translation_tasks.generate_translation_proposals.delay") as mocked:
            resp = self.client.post(
                "/admin/api/translator-workbench/ta/proposals",
                json={"track": "who", "item_key": "Id10010", "models": ["flash", "sonnet", "gpt"]},
                headers=headers,
            )
        self.assertEqual(resp.status_code, 202, resp.get_data(as_text=True))
        body = resp.get_json()
        job_id = body["job_id"]
        mocked.assert_called_once()
        self.assertEqual(set(body["models"].keys()), {"flash", "sonnet", "gpt"})

        poll = self.client.get(f"/admin/api/translator-workbench/ta/proposals/{job_id}")
        self.assertEqual(poll.status_code, 200)
        self.assertEqual(poll.get_json()["job"]["job_id"], job_id)
        self.assertEqual(poll.get_json()["job"]["track"], "who")

        # Bad job id format rejected, and another locale cannot read a Tamil job id
        self.assertEqual(self.client.get("/admin/api/translator-workbench/ta/proposals/not-hex").status_code, 400)
        self._login(self.base_admin_id)
        self.assertEqual(self.client.get(f"/admin/api/translator-workbench/hi/proposals/{job_id}").status_code, 404)

    def test_translator_full_submission_workflow_and_admin_ui_publish_without_metadata(self):
        _locale("kn", active=False, version=0, name="Kannada", lifecycle_state=LIFECYCLE_DRAFT)
        _string("kn", "Id10010", "(Id10010) ಸಂದರ್ಶಕರ ಹೆಸರು", field="label", source=SOURCE_IMPORTED)
        _string("kn", "Id10010", "ಯಂತ್ರ ಮಾರ್ಗದರ್ಶನ", field="guidance_hint", source=SOURCE_MACHINE)
        for key, txt in itr_svc.reference_items("WHO_2022_VA").items():
            if key != ("question", "Id10010", "label") and key != ("question", "Id10010", "guidance_hint"):
                _string("kn", key[1], f"kn:{key[1]}", kind=key[0], field=key[2], source=SOURCE_IMPORTED)
        ui_svc.set_ui_language("hi", "हिन्दी", "hi-IN", "ltr", False, self.base_admin_user.user_id)
        set_translator_locales(self.base_admin_user, self.translator.email, ["ta", "kn"])
        db.session.commit()

        # 1. Translator can accept machine guidance_hint, receive outline_item + track_summary,
        # move lifecycle draft -> in_review -> approved, activate, and publish UI strings.
        self._login(str(self.translator.user_id))
        tr_headers = self._csrf_headers()

        rev = self.client.post(
            "/admin/api/translator-workbench/kn/review",
            json={
                "track": "who",
                "item_key": "Id10010",
                "action": "save",
                "accept_fields": ["question:Id10010:guidance_hint"],
            },
            headers=tr_headers,
        )
        self.assertEqual(rev.status_code, 200, rev.get_data(as_text=True))
        rev_body = rev.get_json()
        self.assertEqual(rev_body["review"]["status"], "corrected")
        self.assertEqual(rev_body["outline_item"]["item_key"], "Id10010")
        self.assertEqual(rev_body["outline_item"]["review_status"], "corrected")
        self.assertGreater(rev_body["track_summary"]["total"], 0)

        for next_state in ("in_review", "approved"):
            lc_resp = self.client.post(
                "/admin/api/instrument-translations/WHO_2022_VA/kn/lifecycle",
                json={"state": next_state},
                headers=tr_headers,
            )
            self.assertEqual(lc_resp.status_code, 200, lc_resp.get_data(as_text=True))

        act_resp = self.client.post(
            "/admin/api/instrument-translations/WHO_2022_VA/kn/activate",
            json={},
            headers=tr_headers,
        )
        self.assertEqual(act_resp.status_code, 200, act_resp.get_data(as_text=True))

        ui_pub = self.client.put(
            "/admin/api/ui-languages/ta",
            json={"published": True},
            headers=tr_headers,
        )
        self.assertEqual(ui_pub.status_code, 200, ui_pub.get_data(as_text=True))
        self.assertTrue(ui_pub.get_json()["published"])

        # 2. Admin can also publish UI strings from Workbench Hub sending only {"published": true}
        self._login(self.base_admin_id)
        adm_headers = self._csrf_headers()
        adm_pub = self.client.put(
            "/admin/api/ui-languages/hi",
            json={"published": True},
            headers=adm_headers,
        )
        self.assertEqual(adm_pub.status_code, 200, adm_pub.get_data(as_text=True))
        self.assertTrue(adm_pub.get_json()["published"])
        self.assertEqual(adm_pub.get_json()["native_name"], "हिन्दी")

    def test_json_type_guards_and_blank_save_confirm_blocked(self):
        self._login(str(self.translator.user_id))
        headers = self._csrf_headers()

        # Non-dict JSON payloads cleanly return 400 (not 500)
        for body in ([1, 2], "not-an-object", 123):
            with self.subTest(body=body):
                resp = self.client.post(
                    "/admin/api/translator-workbench/ta/review",
                    json=body,
                    headers=headers,
                )
                self.assertEqual(resp.status_code, 400)

        # Non-string list elements in accept_fields / revert_fields return 400
        for field_name in ("accept_fields", "revert_fields"):
            with self.subTest(field=field_name):
                resp = self.client.post(
                    "/admin/api/translator-workbench/ta/review",
                    json={
                        "track": "who",
                        "item_key": "Id10010",
                        "action": "save",
                        field_name: [{"bad": 1}],
                    },
                    headers=headers,
                )
                self.assertEqual(resp.status_code, 400)

        # action="save" with no changes on an untranslated prompt cannot fall back to confirmed (422)
        blank = self.client.post(
            "/admin/api/translator-workbench/ta/review",
            json={"track": "who", "item_key": "Id10010a", "action": "save", "edits": {}},
            headers=headers,
        )
        self.assertEqual(blank.status_code, 422)
