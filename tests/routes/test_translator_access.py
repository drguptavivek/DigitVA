"""Translator access to the translation panels (docs/policy/translator-access.md).

A user an admin allocates languages to may read, edit, accept, export XLIFF
and JSON for, approve and activate those languages in the instrument translations and
the UI strings, and nothing else. Every refusal is the server's.
"""
import tempfile
from pathlib import Path

import sqlalchemy as sa

from app import db
from app.models import AuthTranslatorLocale
from app.models.mas_instrument_locales import (
    LIFECYCLE_APPROVED,
    LIFECYCLE_IN_REVIEW,
    MasInstrumentLocales,
)
from app.models.mas_ui_locale import MasUiLocale
from app.services import instrument_translation_service as itr_svc
from app.services import ui_string_service as ui_svc
from app.services.authz.translators import set_translator_locales
from tests.base import BaseTestCase
from tests.routes.test_instrument_translations_api import INSTRUMENT, _locale, _string
from tests.ui_string_fixtures import EN, HI, write_export

ITR = "/admin/api/instrument-translations"
TRANSLATORS = "/admin/api/translators"
TA = {"navCoding": "குறியீடு"}


class TranslatorAccessTests(BaseTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.item_key = sorted(key[1] for key in itr_svc.reference_label_keys(INSTRUMENT))[0]
        cls.translator = cls._get_or_make_user("tr.ta@test.local", "Translator123")
        cls.plain_user = cls._get_or_make_user("tr.plain@test.local", "Plain123")
        db.session.commit()

    def setUp(self):
        super().setUp()
        self._old_dist = self.app.config.get("EXPO_CLIENT_DIST")
        self._tempdir = tempfile.TemporaryDirectory()
        self.app.config["EXPO_CLIENT_DIST"] = self._tempdir.name
        write_export(Path(self._tempdir.name), {"en": EN, "hi": HI, "ta": TA})
        ui_svc._pack_cache.clear()
        admin_id = self.base_admin_user.user_id
        ui_svc.set_ui_language("hi", "हिन्दी", "hi-IN", "ltr", True, admin_id)
        ui_svc.set_ui_language("ta", "தமிழ்", "ta-IN", "ltr", False, admin_id)

        _locale("hi", active=True, version=4)
        _string("hi", self.item_key, "पहला प्रश्न")
        _locale("ta", active=False, name="Tamil", lifecycle_state=LIFECYCLE_IN_REVIEW)
        _string("ta", self.item_key, "முதல் கேள்வி")
        set_translator_locales(self.base_admin_user, self.translator.email, ["ta"])
        db.session.commit()

    def tearDown(self):
        if self._old_dist is None:
            self.app.config.pop("EXPO_CLIENT_DIST", None)
        else:
            self.app.config["EXPO_CLIENT_DIST"] = self._old_dist
        self._tempdir.cleanup()
        super().tearDown()

    def _as_translator(self):
        self._login(str(self.translator.user_id))

    def _itr(self, suffix, locale="ta"):
        return f"{ITR}/{INSTRUMENT}/{locale}{suffix}"

    def _put_string(self, locale, headers=None):
        return self.client.put(
            self._itr("/strings", locale),
            json={"item_kind": "question", "item_key": self.item_key,
                  "field": "label", "text": "புதிய உரை"},
            headers=self._csrf_headers() if headers is None else headers,
        )

    # -- grant and revoke ----------------------------------------------------

    def test_admin_grants_lists_and_revokes(self):
        self._login(self.base_admin_id)
        granted = self.client.put(
            TRANSLATORS, json={"email": "TR.PLAIN@test.local", "locales": ["hi", "ta"]},
            headers=self._csrf_headers(),
        )
        self.assertEqual(granted.status_code, 200, granted.get_data(as_text=True))
        self.assertEqual(granted.get_json()["locales"], ["hi", "ta"])
        row = db.session.get(AuthTranslatorLocale, (self.plain_user.user_id, "hi"))
        self.assertIsNotNone(row)
        self.assertEqual(row.granted_by_user_id, self.base_admin_user.user_id)
        self.assertIsNotNone(row.granted_at.tzinfo)

        listing = self.client.get(TRANSLATORS).get_json()
        by_email = {t["email"]: t["locales"] for t in listing["translators"]}
        self.assertEqual(by_email["tr.plain@test.local"], ["hi", "ta"])
        self.assertEqual(by_email["tr.ta@test.local"], ["ta"])
        self.assertIn("ta", listing["known_locales"])
        self.assertNotIn("en", listing["known_locales"])
        self.assertEqual(listing["locale_names"]["ta"], "Tamil")
        self.assertEqual(set(listing["locale_names"]), set(listing["known_locales"]))

        revoked = self.client.put(
            TRANSLATORS, json={"email": "tr.plain@test.local", "locales": []},
            headers=self._csrf_headers(),
        )
        self.assertEqual(revoked.status_code, 200)
        self.assertIsNone(db.session.get(AuthTranslatorLocale, (self.plain_user.user_id, "hi")))

    def test_a_grant_refuses_unknown_codes_the_reference_and_unknown_emails(self):
        self._login(self.base_admin_id)
        for body in (
            {"email": "tr.plain@test.local", "locales": ["zz"]},
            {"email": "tr.plain@test.local", "locales": ["en"]},
            {"email": "nobody@test.local", "locales": ["ta"]},
            {"email": "tr.plain@test.local", "locales": "ta"},
        ):
            with self.subTest(body=body):
                response = self.client.put(TRANSLATORS, json=body, headers=self._csrf_headers())
                self.assertEqual(response.status_code, 400)
        self.assertIsNone(db.session.get(AuthTranslatorLocale, (self.plain_user.user_id, "ta")))

    def test_grants_and_revokes_leave_a_database_trace(self):
        from app.models import AuthSecurityEvent

        def events():
            rows = db.session.scalars(
                sa.select(AuthSecurityEvent).where(
                    AuthSecurityEvent.user_id == self.translator.user_id,
                    AuthSecurityEvent.event_type.in_(("translator_granted", "translator_revoked")),
                ).order_by(AuthSecurityEvent.occurred_at, AuthSecurityEvent.event_type)
            ).all()
            return sorted((r.event_type, r.detail["locale"], r.actor_user_id) for r in rows)

        # setUp granted "ta"; this grants "hi", then revokes "ta".
        set_translator_locales(self.base_admin_user, self.translator.email, ["ta", "hi"])
        set_translator_locales(self.base_admin_user, self.translator.email, ["hi"])
        new = events()
        admin_id = self.base_admin_user.user_id
        self.assertIn(("translator_granted", "hi", admin_id), new)
        self.assertIn(("translator_revoked", "ta", admin_id), new)

    def test_a_translator_cannot_grant_or_list(self):
        self._as_translator()
        self.assertEqual(self.client.get(TRANSLATORS).status_code, 403)
        response = self.client.put(
            TRANSLATORS, json={"email": self.translator.email, "locales": ["ta", "hi"]},
            headers=self._csrf_headers(),
        )
        self.assertEqual(response.status_code, 403)
        self.assertIsNone(db.session.get(AuthTranslatorLocale, (self.translator.user_id, "hi")))

    def test_a_revoke_refuses_the_next_request(self):
        self._as_translator()
        self.assertEqual(self.client.get(self._itr("/strings")).status_code, 200)
        set_translator_locales(self.base_admin_user, self.translator.email, [])
        db.session.commit()
        self.assertEqual(self.client.get(self._itr("/strings")).status_code, 403)

    # -- instrument translations -------------------------------------------

    def test_a_translator_works_on_an_assigned_language(self):
        self._as_translator()
        for url in (
            self._itr("/strings"),
            self._itr("/questions"),
            self._itr("/xliff"),
            self._itr("/export"),
            self._itr("/pdf?section=social_autopsy"),
            self._itr("/pdf?version=review&section=social_autopsy"),
            "/admin/api/ui-strings/ta/export",
            f"/admin/instrument-translations/{INSTRUMENT}/ta",
            "/admin/translator-workbench",
            "/admin/translator-workbench/ta",
            "/admin/panels/instrument-translations",
            "/admin/",
        ):
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)
        response = self._put_string("ta")
        self.assertEqual(response.status_code, 200, response.get_data(as_text=True))

    def test_the_panel_hides_admin_only_cards_from_a_translator(self):
        self._as_translator()
        body = self.client.get("/admin/panels/instrument-translations").get_data(as_text=True)
        self.assertIn("panel-instrument-translations", body)
        self.assertNotIn('id="itr-import-btn"', body)
        self.assertNotIn('id="itr-add-btn"', body)
        self.assertNotIn('id="itr-translators"', body)
        self._login(self.base_admin_id)
        body = self.client.get("/admin/panels/instrument-translations").get_data(as_text=True)
        self.assertIn('id="itr-import-btn"', body)
        self.assertIn('id="itr-translators"', body)

    def test_a_translator_is_refused_another_language(self):
        self._as_translator()
        headers = self._csrf_headers()
        for method, url, body in (
            ("get", self._itr("/strings", "hi"), None),
            ("get", self._itr("/questions", "hi"), None),
            ("get", self._itr("/xliff", "hi"), None),
            ("get", self._itr("/export", "hi"), None),
            ("get", self._itr("/pdf", "hi"), None),
            ("get", f"/admin/instrument-translations/{INSTRUMENT}/hi", None),
            ("get", "/admin/translator-workbench/hi", None),
            ("post", self._itr("/lifecycle", "hi"), {"state": "in_review"}),
            ("post", self._itr("/deactivate", "hi"), {}),
            ("post", self._itr("/strings/accept", "hi"),
             {"item_kind": "question", "item_key": self.item_key, "field": "label"}),
        ):
            with self.subTest(url=url, method=method):
                kwargs = {} if body is None else {"json": body, "headers": headers}
                self.assertEqual(getattr(self.client, method)(url, **kwargs).status_code, 403)
        self.assertEqual(self._put_string("hi").status_code, 403)
        self.assertTrue(db.session.get(MasInstrumentLocales, (INSTRUMENT, "hi")).is_active)

    def test_a_translator_is_refused_every_admin_only_action(self):
        self._as_translator()
        headers = self._csrf_headers()
        for method, url, kwargs in (
            ("post", self._itr("/import"), {"data": {}, "headers": headers}),
            ("post", self._itr("/xliff"), {"data": {}, "headers": headers}),
            ("post", f"{ITR}/locales",
             {"json": {"locale": "kn", "language_name": "Kannada"}, "headers": headers}),
            ("get", f"{ITR}/machine-translate", {}),
            ("post", f"{ITR}/machine-translate", {"json": {"locales": ["ta"]}, "headers": headers}),
        ):
            with self.subTest(url=url, method=method):
                self.assertEqual(getattr(self.client, method)(url, **kwargs).status_code, 403)
        self.assertIsNone(db.session.get(MasInstrumentLocales, (INSTRUMENT, "kn")))

    def test_a_translator_cannot_deactivate_even_an_assigned_language(self):
        set_translator_locales(self.base_admin_user, self.translator.email, ["ta", "hi"])
        db.session.commit()
        self._as_translator()
        response = self.client.post(self._itr("/deactivate", "hi"), json={}, headers=self._csrf_headers())
        self.assertEqual(response.status_code, 403)
        self.assertTrue(db.session.get(MasInstrumentLocales, (INSTRUMENT, "hi")).is_active)
        self._login(self.base_admin_id)
        admin_resp = self.client.post(self._itr("/deactivate", "hi"), json={}, headers=self._csrf_headers())
        self.assertEqual(admin_resp.status_code, 200, admin_resp.get_data(as_text=True))

    def test_the_locale_list_shows_only_assigned_languages(self):
        self._login(self.base_admin_id)
        admin_codes = {r["locale_code"] for r in self.client.get(f"{ITR}/locales").get_json()["locales"]}
        self.assertTrue({"hi", "ta"} <= admin_codes)
        self._as_translator()
        rows = self.client.get(f"{ITR}/locales").get_json()["locales"]
        self.assertEqual([r["locale_code"] for r in rows], ["ta"])

    def test_approval_records_the_translator_and_allows_activation(self):
        self._as_translator()
        headers = self._csrf_headers()
        approved = self.client.post(
            self._itr("/lifecycle"), json={"state": LIFECYCLE_APPROVED}, headers=headers
        )
        self.assertEqual(approved.status_code, 200, approved.get_data(as_text=True))
        activated = self.client.post(self._itr("/activate"), json={}, headers=headers)
        self.assertEqual(activated.status_code, 200, activated.get_data(as_text=True))
        row = db.session.get(MasInstrumentLocales, (INSTRUMENT, "ta"))
        db.session.refresh(row)
        self.assertEqual(row.lifecycle_state, LIFECYCLE_APPROVED)
        self.assertEqual(row.approved_by_user_id, self.translator.user_id)
        self.assertTrue(row.is_active)

    def test_a_user_with_no_assignment_is_refused(self):
        self._login(str(self.plain_user.user_id))
        for url in (
            f"{ITR}/locales",
            self._itr("/strings"),
            "/admin/panels/instrument-translations",
            "/admin/panels/ui-strings",
            "/admin/api/bootstrap",
        ):
            with self.subTest(url=url):
                self.assertIn(self.client.get(url).status_code, (302, 403))
        self.assertEqual(self._put_string("ta").status_code, 403)

    def test_a_translator_edit_without_csrf_is_refused(self):
        self._as_translator()
        self.assertEqual(self._put_string("ta", headers={}).status_code, 400)

    def test_bootstrap_names_the_translator_languages(self):
        self._as_translator()
        user = self.client.get("/admin/api/bootstrap").get_json()["user"]
        self.assertFalse(user["is_admin"])
        self.assertEqual(user["translator_locales"], ["ta"])

    def test_the_access_summary_names_the_translator_languages(self):
        self._as_translator()
        self.assertEqual(self.client.get("/api/v1/me/access").get_json()["translator_locales"], ["ta"])
        self._login(str(self.plain_user.user_id))
        self.assertEqual(self.client.get("/api/v1/me/access").get_json()["translator_locales"], [])

    def test_translator_status_opens_no_other_admin_panel(self):
        self._as_translator()
        for url in ("/admin/panels/users", "/admin/panels/projects", "/admin/api/users"):
            with self.subTest(url=url):
                self.assertIn(self.client.get(url).status_code, (302, 403))

    # -- UI strings ----------------------------------------------------------

    def test_a_translator_edits_accepts_and_reverts_only_their_ui_language(self):
        self._as_translator()
        headers = self._csrf_headers()
        ok = self.client.put("/admin/api/ui-strings/ta/navCoding", json={"text": "குறியீட்டு"},
                             headers=headers)
        self.assertEqual(ok.status_code, 200, ok.get_data(as_text=True))
        self.assertEqual(
            self.client.delete("/admin/api/ui-strings/ta/navCoding", headers=headers).status_code, 200
        )
        for method, url, kwargs in (
            ("put", "/admin/api/ui-strings/hi/navCoding", {"json": {"text": "x"}}),
            ("delete", "/admin/api/ui-strings/hi/navCoding", {}),
            ("post", "/admin/api/ui-strings/hi/accept", {"json": {"key": "navCoding"}}),
            ("get", "/admin/api/ui-strings/hi/export", {}),
            ("post", "/admin/api/ui-strings/machine-translate", {"json": {"locales": ["ta"]}}),
            ("get", "/admin/panels/ui-strings?locale=hi", {}),
        ):
            with self.subTest(url=url, method=method):
                response = getattr(self.client, method)(url, headers=headers, **kwargs)
                self.assertEqual(response.status_code, 403)

    def test_the_ui_panel_lists_only_the_translator_languages(self):
        self._as_translator()
        response = self.client.get("/admin/panels/ui-strings")
        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        self.assertIn('<option value="ta"', body)
        self.assertNotIn('<option value="hi"', body)
        self.assertNotIn('id="uis-mt"', body)
        self.assertNotIn('id="uis-lang-save"', body)

    def test_a_translator_publishes_their_language_but_cannot_change_or_add_one(self):
        self._as_translator()
        headers = self._csrf_headers()
        response = self.client.put(
            "/admin/api/ui-languages/ta",
            json={"native_name": "Changed", "bcp47_tag": "ta-LK", "direction": "rtl", "published": True},
            headers=headers,
        )
        self.assertEqual(response.status_code, 200, response.get_data(as_text=True))
        row = db.session.get(MasUiLocale, "ta")
        db.session.refresh(row)
        self.assertTrue(row.is_published)
        self.assertEqual((row.native_name, row.bcp47_tag, row.direction), ("தமிழ்", "ta-IN", "ltr"))
        self.assertEqual(row.updated_by, self.translator.user_id)

        refused = self.client.put(
            "/admin/api/ui-languages/hi", json={"published": False}, headers=headers
        )
        self.assertEqual(refused.status_code, 403)

        # Unpublishing is a deactivation: refused for their own language too.
        unpublish = self.client.put(
            "/admin/api/ui-languages/ta", json={"published": False}, headers=headers
        )
        self.assertEqual(unpublish.status_code, 403)
        db.session.refresh(row)
        self.assertTrue(row.is_published)
        panel = self.client.get("/admin/panels/ui-strings?locale=ta").get_data(as_text=True)
        self.assertNotIn(">Unpublish<", panel)

        # Allocated a language with no UI row yet: still cannot create it.
        set_translator_locales(self.base_admin_user, self.translator.email, ["ta", "pa"])
        db.session.commit()
        created = self.client.put(
            "/admin/api/ui-languages/pa",
            json={"native_name": "ਪੰਜਾਬੀ", "bcp47_tag": "pa-IN", "direction": "ltr", "published": False},
            headers=headers,
        )
        self.assertEqual(created.status_code, 403)
        self.assertIsNone(db.session.get(MasUiLocale, "pa"))
