"""Service tests for the Translator Revalidation Workbench & multi-model proposals (digitva-gqp5t)."""

import tempfile
from pathlib import Path
from unittest import mock

from app import db
from app.models.map_instrument_translation_suggestions import (
    SUGGESTION_PENDING,
)
from app.models.map_instrument_translation_suggestions import (
    MapInstrumentTranslationSuggestions as Suggestion,
)
from app.models.map_translation_reviews import (
    REVIEW_CONFIRMED,
    REVIEW_CORRECTED,
    REVIEW_FLAGGED,
    SCOPE_INSTRUMENT,
    SCOPE_UI_SCREEN,
    MapTranslationProposal,
    MapTranslationReview,
)
from app.models.mas_instrument_locales import (
    LIFECYCLE_APPROVED,
    LIFECYCLE_IN_REVIEW,
    SOURCE_IMPORTED,
    SOURCE_MACHINE,
    MapInstrumentTranslations,
)
from app.services import instrument_translation_service as itr_svc
from app.services import translation_proposal_service as prop_svc
from app.services import translator_workbench_service as wb_svc
from app.services import ui_string_service as ui_svc
from app.services.ui_string_screens import UI_SCREENS, classify_ui_key
from tests.base import BaseTestCase
from tests.routes.test_instrument_translations_api import INSTRUMENT, _locale, _string
from tests.ui_string_fixtures import EN, HI, write_export


class TranslatorWorkbenchServiceTests(BaseTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.translator = cls._get_or_make_user("wb.tr@test.local", "Translator123")
        db.session.commit()

    def setUp(self):
        super().setUp()
        self._old_dist = self.app.config.get("EXPO_CLIENT_DIST")
        self._tempdir = tempfile.TemporaryDirectory()
        self.app.config["EXPO_CLIENT_DIST"] = self._tempdir.name
        en_extra = {
            **EN,
            "homeWelcomeTitle": "Welcome home",
            "codingReviewPending": "Pending coding review",
            "icd11DorisPreferenceTitle": "ICD-11 & DORIS",
            "signInTitle": "Sign in",
            "settings": "Settings",
            "faqTitle": "FAQ",
        }
        ta_ui = {"navCoding": "குறியீடு", "homeWelcomeTitle": "முகப்பு"}
        write_export(Path(self._tempdir.name), {"en": en_extra, "hi": HI, "ta": ta_ui})
        ui_svc._pack_cache.clear()
        ui_svc._bundle_cache.clear()
        ui_svc.set_ui_language("ta", "தமிழ்", "ta-IN", "ltr", False, self.base_admin_user.user_id)
        _locale("ta", active=True, version=2, name="Tamil", lifecycle_state=LIFECYCLE_APPROVED)
        _locale("hi", active=False, version=2, name="Hindi", lifecycle_state=LIFECYCLE_IN_REVIEW)
        db.session.commit()

    def tearDown(self):
        if self._old_dist is None:
            self.app.config.pop("EXPO_CLIENT_DIST", None)
        else:
            self.app.config["EXPO_CLIENT_DIST"] = self._old_dist
        self._tempdir.cleanup()
        ui_svc._bundle_cache.clear()
        super().tearDown()

    def test_four_track_ordering_and_100pct_ui_screen_coverage(self):
        outline = wb_svc.locale_outline(INSTRUMENT, "ta")
        self.assertEqual(
            [t["track"] for t in outline["tracks"]],
            ["who", "social_autopsy", "digitva_layers", "app_screens"],
        )

        # Social Autopsy & DigitVA Layers options remain attached to their questions
        sa_item = wb_svc.get_workbench_item(INSTRUMENT, "ta", track="social_autopsy", item_key="sa01")
        opt_rows = [r for r in sa_item["rows"] if r["row_kind"] == "option"]
        self.assertGreater(len(opt_rows), 0)

        # Every English UI key classifies into one known Track 4 screen
        known_screen_ids = {s.screen_id for s in UI_SCREENS}
        ref = ui_svc._bundle("en")
        for key in ref:
            sid = classify_ui_key(key)
            self.assertIn(sid, known_screen_ids)
        self.assertEqual(classify_ui_key("unmappedBrandNewFeatureKey"), "help_faq_other")

        # Track 4 screen ordering places Home before Coding and Other as collapsible
        app_track = next(t for t in outline["tracks"] if t["track"] == "app_screens")
        sec_codes = [s["code"] for s in app_track["sections"]]
        self.assertEqual(sec_codes[0], "home")
        other_sec = next(s for s in app_track["sections"] if s["code"] == "other")
        self.assertTrue(other_sec["collapsible"])

    def test_revalidation_ledger_confirm_save_flag_staleness_and_machine_block(self):
        _string("ta", "Id10010", "(Id10010) நேர்காணலர் பெயர்", field="label", source=SOURCE_IMPORTED)
        _string("ta", "Id10010a", "(Id10010a) வயது", field="label", source=SOURCE_IMPORTED)
        _string("ta", "Id10010a", "வயது குறிப்பு", field="hint", source=SOURCE_IMPORTED)
        _string("ta", "Id10010b", "(Id10010b) இயந்திர உரை", field="label", source=SOURCE_MACHINE)
        db.session.commit()

        # 1. Confirm OK records ledger entry WITHOUT modifying stored translation
        res = wb_svc.submit_workbench_review(
            INSTRUMENT, "ta", track="who", item_key="Id10010", action="confirm",
            actor_id=self.translator.user_id,
        )
        self.assertEqual(res["status"], REVIEW_CONFIRMED)
        stored = db.session.get(MapInstrumentTranslations, (INSTRUMENT, "ta", "question", "Id10010", "label"))
        self.assertEqual(stored.source, SOURCE_IMPORTED)
        self.assertEqual(stored.text, "(Id10010) நேர்காணலர் பெயர்")

        item_after_confirm = wb_svc.get_workbench_item(INSTRUMENT, "ta", track="who", item_key="Id10010")
        self.assertEqual(item_after_confirm["review_status"], "confirmed")

        # 2. External change automatically flips confirmed item -> stale (Pending re-check)
        itr_svc.update_string(
            INSTRUMENT, "ta", item_kind="question", item_key="Id10010", field="label",
            text="(Id10010) புதிய பெயர்", actor_id=self.base_admin_user.user_id,
        )
        db.session.commit()
        stale_item = wb_svc.get_workbench_item(INSTRUMENT, "ta", track="who", item_key="Id10010")
        self.assertEqual(stale_item["review_status"], "stale")
        self.assertTrue(stale_item["is_stale"])

        # 3. Confirm OK is refused when a field has an unaccepted machine draft
        with self.assertRaises(itr_svc.InstrumentTranslationError):
            wb_svc.submit_workbench_review(
                INSTRUMENT, "ta", track="who", item_key="Id10010b", action="confirm",
                actor_id=self.translator.user_id,
            )

        # 4. Atomic multi-field save marks corrected & updates stored text
        save_res = wb_svc.submit_workbench_review(
            INSTRUMENT, "ta", track="who", item_key="Id10010a", action="save",
            edits={
                "question:Id10010a:label": "(Id10010a) வயது திருத்தப்பட்டது",
                "question:Id10010a:hint": "புதிய குறிப்பு",
            },
            actor_id=self.translator.user_id,
        )
        self.assertEqual(save_res["status"], REVIEW_CORRECTED)
        self.assertEqual(save_res["changed"], 2)
        rev = db.session.get(MapTranslationReview, (SCOPE_INSTRUMENT, INSTRUMENT, "ta", "Id10010a"))
        self.assertEqual(rev.status, REVIEW_CORRECTED)

        # 5. Flag & note works and stays reflected in item payload
        wb_svc.submit_workbench_review(
            INSTRUMENT, "ta", track="app_screens", item_key="home_welcome", action="flag",
            note="Check phrasing of welcome title", actor_id=self.translator.user_id,
        )
        db.session.commit()
        rev_ui = db.session.get(MapTranslationReview, (SCOPE_UI_SCREEN, "expo", "ta", "home_welcome"))
        self.assertEqual(rev_ui.status, REVIEW_FLAGGED)
        self.assertEqual(rev_ui.note, "Check phrasing of welcome title")

    def test_translators_never_see_pending_district_suggestions(self):
        _string("ta", "Id10010", "(Id10010) நேர்காணலர் பெயர்", field="label", source=SOURCE_IMPORTED)
        db.session.add(
            Suggestion(
                instrument_code=INSTRUMENT,
                locale_code="ta",
                item_kind="question",
                item_key="Id10010",
                field="label",
                proposed_text="ரகசிய பரிந்துரை",
                seen_text="(Id10010) நேர்காணலர் பெயர்",
                reason="district check",
                project_id=self.BASE_PROJECT_ID,
                suggested_by=self.base_coder_user.user_id,
                status=SUGGESTION_PENDING,
            )
        )
        db.session.commit()

        item = wb_svc.get_workbench_item(INSTRUMENT, "ta", track="who", item_key="Id10010")
        lbl = next(r for r in item["rows"] if r["field_key"] == "question:Id10010:label")
        proposal_texts = [p["text"] for p in lbl["proposals"]]
        self.assertNotIn("ரகசிய பரிந்துரை", proposal_texts)

    def test_job_that_stops_updating_reads_as_failed(self):
        job_id = "stalejob0001"
        state = {"job_id": job_id, "locale_code": "ta", "state": "queued",
                 "models": {"flash": {"label": "Flash", "status": "pending"},
                            "gpt": {"label": "GPT", "status": "done", "saved": 2}}}
        with mock.patch.object(prop_svc, "_redis_client", return_value=None):
            prop_svc.write_job_state(job_id, state)
            self.assertEqual(prop_svc.read_job_state(job_id)["state"], "queued")
            later = prop_svc._LOCAL_JOB_CACHE[job_id]["updated_at"] + prop_svc._JOB_STALE_SECONDS + 1
            with mock.patch.object(prop_svc.time, "time", return_value=later):
                stale = prop_svc.read_job_state(job_id)
                prop_svc.write_job_state(job_id, {**state, "state": "done"})
                done = prop_svc.read_job_state(job_id)
        self.assertEqual(stale["state"], "failed")
        self.assertTrue(stale["error"])
        self.assertIn("not started", stale["error"])
        self.assertEqual(stale["models"]["flash"]["status"], "error")
        self.assertEqual(stale["models"]["gpt"]["status"], "done")
        self.assertEqual(done["state"], "done")
        prop_svc._LOCAL_JOB_CACHE.pop(job_id, None)

    def test_deduplicate_proposals_merges_consensus_models(self):
        cands = [
            {"model_key": "audit", "label": "PROPOSED", "kind": "audit", "text": "குறைவு"},
            {"model_key": "flash", "label": "Flash", "kind": "ai", "text": "குறைவு  "},
            {"model_key": "argon", "label": "Argon", "kind": "ai", "text": "குறைந்தது"},
            {"model_key": "sonnet", "label": "Sonnet", "kind": "ai", "text": "குறைவு"},
        ]
        dedup = prop_svc.deduplicate_proposals(cands, live_text="குறைந்தது")
        self.assertEqual(len(dedup), 2)
        self.assertEqual([b["label"] for b in dedup[0]["badges"]], ["PROPOSED", "Flash", "Sonnet"])
        self.assertFalse(dedup[0]["matches_live"])
        self.assertEqual([b["label"] for b in dedup[1]["badges"]], ["Argon"])
        self.assertTrue(dedup[1]["matches_live"])

    def test_parallel_multi_model_generation_validates_caches_and_skips_unconfigured(self):
        # Enable Vertex, Anthropic, and OpenAI cleanly in test config and restore afterwards
        old_v = self.app.config.get("VERTEX_PROJECT", "")
        old_a = self.app.config.get("ANTHROPIC_API_KEY", "")
        old_o = self.app.config.get("OPENAI_API_KEY", "")
        self.addCleanup(self.app.config.__setitem__, "VERTEX_PROJECT", old_v)
        self.addCleanup(self.app.config.__setitem__, "ANTHROPIC_API_KEY", old_a)
        self.addCleanup(self.app.config.__setitem__, "OPENAI_API_KEY", old_o)
        self.app.config["VERTEX_PROJECT"] = "proj-1"
        self.app.config["ANTHROPIC_API_KEY"] = "test-key"
        self.app.config["OPENAI_API_KEY"] = "test-openai-key"

        specs = prop_svc.proposal_model_specs()
        self.assertEqual([s["model_key"] for s in specs], ["flash", "argon", "sonnet", "gpt"])
        self.assertEqual(specs[-1]["model_id"], "gpt-6.2-sol")
        self.assertTrue(all(s["configured"] for s in specs))

        _string("ta", "Id10010a", "(Id10010a) வயது", field="label", source=SOURCE_IMPORTED)
        db.session.commit()

        def fake_vertex(texts, target, *, contexts=None, settings=None):
            model = (settings or {}).get("model")
            if model == "gemini-3.7-flash":
                # 1st field valid; 2nd field (hint) returns Devanagari mixed script -> rejected
                return ["(Id10010a) நேர்காணலர் வயது" if i == 0 else "गलत स्क्रिप्ट" for i in range(len(texts))]
            return ["(Id10010a) VA நேர்காணலர் வயது" if i == 0 else "தெரியாவிட்டால் 99 உள்ளிடவும்" for i in range(len(texts))]

        def fake_anthropic(texts, target, *, contexts=None, settings=None):
            return ["(Id10010a) நேர்காணலர் வயது" if i == 0 else "வயதைச் சொல்ல விரும்பாவிட்டால் 99 உள்ளிடவும்" for i in range(len(texts))]

        def fake_openai(texts, target, *, contexts=None, settings=None):
            return ["(Id10010a) நேர்காணல் செய்பவரின் வயது" if i == 0 else "வயதைத் தெரிவிக்க விரும்பாவிட்டால் 99 உள்ளிடவும்" for i in range(len(texts))]

        with mock.patch("app.services.vertex_translation_service.translate_batch", side_effect=fake_vertex):
            with mock.patch("app.services.anthropic_translation_service.translate_batch", side_effect=fake_anthropic):
                with mock.patch("app.services.openai_translation_service.translate_batch", side_effect=fake_openai):
                    job = prop_svc.generate_item_proposals(
                        SCOPE_INSTRUMENT,
                        INSTRUMENT,
                        "ta",
                        "Id10010a",
                        actor_id=self.translator.user_id,
                        job_id="1" * 32,
                    )

        self.assertEqual(job["state"], "done")
        self.assertEqual(job["models"]["flash"]["status"], "done")
        self.assertEqual(job["models"]["argon"]["status"], "done")
        self.assertEqual(job["models"]["sonnet"]["status"], "done")
        self.assertEqual(job["models"]["gpt"]["status"], "done")

        # Flash + Sonnet merged for prompt; Argon and GPT appear cleanly; Devanagari hint rejected
        item = wb_svc.get_workbench_item(INSTRUMENT, "ta", track="who", item_key="Id10010a")
        prompt_row = next(r for r in item["rows"] if r["field_key"] == "question:Id10010a:label")
        badges_list = [[b["label"] for b in p["badges"]] for p in prompt_row["proposals"]]
        self.assertIn(["Flash", "Sonnet"], badges_list)
        self.assertIn(["Argon"], badges_list)
        self.assertIn(["GPT"], badges_list)

        hint_row = next(r for r in item["rows"] if r["field_key"] == "question:Id10010a:hint")
        hint_texts = [p["text"] for p in hint_row["proposals"]]
        self.assertNotIn("गलत स्क्रिप्ट", hint_texts)
        self.assertGreaterEqual(
            db.session.query(MapTranslationProposal).filter_by(item_key="Id10010a").count(),
            4,
        )

        # Unconfigured Anthropic/OpenAI skip cleanly without failing
        self.app.config["ANTHROPIC_API_KEY"] = ""
        self.app.config["OPENAI_API_KEY"] = ""
        specs2 = prop_svc.proposal_model_specs()
        by_key = {s["model_key"]: s for s in specs2}
        self.assertTrue(by_key["flash"]["configured"])
        self.assertFalse(by_key["sonnet"]["configured"])
        self.assertFalse(by_key["gpt"]["configured"])

    def test_openai_translation_service_parses_fences_and_masks_placeholders(self):
        from app.services import openai_translation_service as oai_svc

        old_o = self.app.config.get("OPENAI_API_KEY", "")
        self.addCleanup(self.app.config.__setitem__, "OPENAI_API_KEY", old_o)
        self.app.config["OPENAI_API_KEY"] = "test-openai-key"

        with mock.patch.object(
            oai_svc,
            "_generate",
            return_value='```json\n["<span class=\\"notranslate\\">${age}</span> ஆண்டுகள்"]\n```',
        ) as mocked_gen:
            res = oai_svc.translate_batch(
                ["${age} years"],
                "ta",
                contexts=["Deceased age"],
                settings={"model": "gpt-6.2-sol"},
            )
        mocked_gen.assert_called_once()
        self.assertEqual(res, ["${age} ஆண்டுகள்"])

    def test_proposal_provenance_differentiates_validated_vs_raw_and_shows_models(self):
        import json

        from app.models.mas_instrument_locales import LIFECYCLE_DRAFT
        from app.services import instrument_translation_pdf as pdf_svc

        pdf_svc._load_provenance_cached.cache_clear()
        pdf_svc._load_audit_indexes_cached.cache_clear()
        self.addCleanup(pdf_svc._load_provenance_cached.cache_clear)
        self.addCleanup(pdf_svc._load_audit_indexes_cached.cache_clear)

        # Real provenance registry check: validated 4-stage locales vs unaudited ms
        as_prov = pdf_svc.load_locale_provenance("as")
        self.assertTrue(as_prov.get("validated_4stage"))
        self.assertIn("Claude Opus 5.5 (High)", as_prov.get("validation_models", ""))
        ms_prov = pdf_svc.load_locale_provenance("ms")
        self.assertEqual(ms_prov.get("draft_model"), "claude-sonnet-5-5")
        self.assertFalse(ms_prov.get("validated_4stage"))

        # Isolated audit directory testing all 4 proposal states + priority order
        audit_dir = Path(self._tempdir.name) / "lv_audit"
        audit_dir.mkdir()
        (audit_dir / "provenance.json").write_text(
            json.dumps({
                "gu": {
                    "draft_provider": "vertex",
                    "draft_model": "gemini-4-argon / gemini-3.5-flash",
                    "validated_4stage": True,
                    "validation_date": "2026-12-12",
                    "validation_models": "Gemini 4 Carbon (Low) + Gemini 4 Hydrogen (High)",
                },
                "ms": {
                    "draft_provider": "anthropic",
                    "draft_model": "claude-sonnet-5-5",
                    "validated_4stage": False,
                    "validation_date": None,
                    "validation_models": None,
                },
                "ta": {
                    "draft_provider": "vertex",
                    "draft_model": "gemini-4-argon / gemini-3.5-flash",
                    "validated_4stage": True,
                    "validation_date": "2026-12-12",
                    "validation_models": "Gemini 4 Carbon (Low)",
                },
            }),
            encoding="utf-8",
        )
        (audit_dir / "gu_machine_fixes.json").write_text(
            json.dumps([{
                "item_kind": "question",
                "item_key": "Id10010",
                "field": "label",
                "severity": "GLOSSARY_REGISTER",
                "defect": "Stiff interviewer term",
                "old_text": "(Id10010) જૂનો શબ્દ",
                "new_text": "(Id10010) માન્ય ગુજ લખાણ",
            }]),
            encoding="utf-8",
        )
        (audit_dir / "ta_human_corrections.json").write_text(
            json.dumps([{
                "item_kind": "question",
                "item_key": "Id10010",
                "field": "label",
                "severity": "CLINICAL_VA_CONTEXT",
                "defect": "Terminology polish",
                "db_now": "(Id10010) நேர்காணலர் பெயர்",
                "proposed": "(Id10010) திருத்தப்பட்ட தமிழ் உரை",
            }]),
            encoding="utf-8",
        )

        _locale("gu", active=False, version=0, name="Gujarati", lifecycle_state=LIFECYCLE_DRAFT)
        _locale("ms", active=False, version=0, name="Malay", lifecycle_state=LIFECYCLE_DRAFT)
        # gu: Id10010 label is MACHINE·VERIFIED (fixed), Id10010a label is validated pass
        _string("gu", "Id10010", "(Id10010) માન્ય ગુજ લખાણ", field="label", source=SOURCE_MACHINE)
        _string("gu", "Id10010a", "(Id10010a) પાસ થયેલ લખાણ", field="label", source=SOURCE_MACHINE)
        # ms: unvalidated raw claude-sonnet-5-5 machine draft
        _string("ms", "Id10010", "(Id10010) Nama penemuduga", field="label", source=SOURCE_MACHINE)
        # ta: human row + PROPOSED 4-stage fix + cached gpt-6.2-sol proposal
        _string("ta", "Id10010", "(Id10010) நேர்காணலர் பெயர்", field="label", source=SOURCE_IMPORTED)
        db.session.flush()

        # Seed cached gpt-6.2-sol proposal on gu Id10010 label & ta Id10010 label
        gu_fields = wb_svc.build_item_fields_for_proposals(INSTRUMENT, "gu", "Id10010")
        gu_hash = prop_svc.compute_source_hash([(f["field_key"], f["english"]) for f in gu_fields if f["english"].strip()])
        ta_fields = wb_svc.build_item_fields_for_proposals(INSTRUMENT, "ta", "Id10010")
        ta_hash = prop_svc.compute_source_hash([(f["field_key"], f["english"]) for f in ta_fields if f["english"].strip()])
        db.session.add_all([
            MapTranslationProposal(
                scope_type=SCOPE_INSTRUMENT,
                scope_code=INSTRUMENT,
                locale_code="gu",
                item_key="Id10010",
                field_key="question:Id10010:label",
                model_key="gpt",
                provider="openai",
                model_id="gpt-6.2-sol",
                proposed_text="(Id10010) GPT સૂચવેલ લખાણ",
                source_hash=gu_hash,
            ),
            MapTranslationProposal(
                scope_type=SCOPE_INSTRUMENT,
                scope_code=INSTRUMENT,
                locale_code="ta",
                item_key="Id10010",
                field_key="question:Id10010:label",
                model_key="gpt",
                provider="openai",
                model_id="gpt-6.2-sol",
                proposed_text="(Id10010) GPT தமிழ் பரிந்துரை",
                source_hash=ta_hash,
            ),
        ])
        db.session.commit()

        missing_site = Path(self._tempdir.name) / "no_site_corrections.json"
        with (
            mock.patch.object(pdf_svc, "LINGUISTIC_VALIDATION_DIR", audit_dir),
            mock.patch.object(pdf_svc, "PROVENANCE_PATH", audit_dir / "provenance.json"),
            mock.patch.object(pdf_svc, "SITE_CORRECTIONS_PATH", missing_site),
        ):
            pdf_svc._load_provenance_cached.cache_clear()
            pdf_svc._load_audit_indexes_cached.cache_clear()

            # 1. gu fixed machine row -> machine_verified first, then gpt-6.2-sol
            gu_item = wb_svc.get_workbench_item(INSTRUMENT, "gu", track="who", item_key="Id10010")
            gu_lbl = next(r for r in gu_item["rows"] if r["field_key"] == "question:Id10010:label")
            self.assertTrue(gu_lbl["machine_validated"])
            self.assertIn("gemini-4-argon", gu_lbl["machine_provenance"])
            self.assertIn("Gemini 4 Hydrogen (High)", gu_lbl["machine_provenance"])
            self.assertEqual([p["kind"] for p in gu_lbl["proposals"]], ["machine_verified", "ai"])
            self.assertEqual(gu_lbl["proposals"][0]["badges"][0]["label"], "4-Stage Validated (Fixed)")
            self.assertTrue(gu_lbl["proposals"][0]["validated"])
            gpt_badge = gu_lbl["proposals"][1]["badges"][0]
            self.assertEqual(gpt_badge["provider"], "openai")
            self.assertEqual(gpt_badge["model_id"], "gpt-6.2-sol")
            self.assertFalse(gpt_badge["validated"])
            self.assertIn("OpenAI · gpt-6.2-sol · Unvalidated", gpt_badge["provenance_detail"])

            # 2. gu untouched-but-verified row -> 4-Stage Validated (Passed)
            gu_pass_item = wb_svc.get_workbench_item(INSTRUMENT, "gu", track="who", item_key="Id10010a")
            gu_pass_lbl = next(r for r in gu_pass_item["rows"] if r["field_key"] == "question:Id10010a:label")
            self.assertTrue(gu_pass_lbl["machine_validated"])
            self.assertEqual(gu_pass_lbl["proposals"][0]["kind"], "machine_verified")
            self.assertEqual(gu_pass_lbl["proposals"][0]["badges"][0]["label"], "4-Stage Validated (Passed)")

            # 3. ms unaudited row -> Raw Machine Draft with claude-sonnet-5-5 provenance
            ms_item = wb_svc.get_workbench_item(INSTRUMENT, "ms", track="who", item_key="Id10010")
            ms_lbl = next(r for r in ms_item["rows"] if r["field_key"] == "question:Id10010:label")
            self.assertFalse(ms_lbl["machine_validated"])
            self.assertIn("claude-sonnet-5-5", ms_lbl["machine_provenance"])
            self.assertEqual(ms_lbl["proposals"][0]["kind"], "machine")
            self.assertFalse(ms_lbl["proposals"][0]["validated"])
            self.assertEqual(ms_lbl["proposals"][0]["badges"][0]["label"], "Raw Machine Draft")

            # 4. ta human row -> PROPOSED 4-stage audit fix (validated=True) before gpt-6.2-sol
            ta_item = wb_svc.get_workbench_item(INSTRUMENT, "ta", track="who", item_key="Id10010")
            ta_lbl = next(r for r in ta_item["rows"] if r["field_key"] == "question:Id10010:label")
            self.assertEqual([p["kind"] for p in ta_lbl["proposals"]], ["audit", "ai"])
            self.assertTrue(ta_lbl["proposals"][0]["validated"])
            self.assertIn("Gemini 4 Carbon (Low)", ta_lbl["proposals"][0]["badges"][0]["provenance_detail"])

        # Priority order test on deduplicate_proposals directly
        ordered = prop_svc.deduplicate_proposals(
            [
                {"model_key": "machine", "label": "Raw Machine Draft", "kind": "machine", "text": "d"},
                {"model_key": "gpt", "label": "GPT", "kind": "ai", "model_id": "gpt-6.2-sol", "text": "c"},
                {"model_key": "machine_verified", "label": "4-Stage Validated (Passed)", "kind": "machine_verified", "text": "b"},
                {"model_key": "audit", "label": "PROPOSED", "kind": "audit", "text": "a"},
            ],
            live_text=None,
        )
        self.assertEqual([o["kind"] for o in ordered], ["audit", "machine_verified", "ai", "machine"])

    def test_guidance_hint_machine_draft_can_be_accepted_or_edited_and_rtl_subtags(self):
        from app.models.mas_instrument_locales import SOURCE_EDITED

        _string("ta", "Id10010", "(Id10010) நேர்காணலர் பெயர்", field="label", source=SOURCE_IMPORTED)
        _string("ta", "Id10010", "இயந்திர வழிகாட்டுதல்", field="guidance_hint", source=SOURCE_MACHINE)
        db.session.commit()

        # Unreviewed machine guidance_hint must block Confirm OK until accepted or edited
        item = wb_svc.get_workbench_item(INSTRUMENT, "ta", track="who", item_key="Id10010")
        self.assertFalse(item["can_confirm_ok"])
        with self.assertRaises(itr_svc.InstrumentTranslationError):
            wb_svc.submit_workbench_review(
                INSTRUMENT, "ta", track="who", item_key="Id10010", action="confirm",
                actor_id=self.translator.user_id,
            )

        # Accepting guidance_hint as-is promotes it to edited and marks item corrected
        acc = wb_svc.submit_workbench_review(
            INSTRUMENT,
            "ta",
            track="who",
            item_key="Id10010",
            action="save",
            accept_fields=["question:Id10010:guidance_hint"],
            actor_id=self.translator.user_id,
        )
        self.assertEqual(acc["status"], REVIEW_CORRECTED)
        self.assertEqual(acc["changed"], 1)
        stored_g = db.session.get(
            MapInstrumentTranslations, (INSTRUMENT, "ta", "question", "Id10010", "guidance_hint")
        )
        self.assertEqual(stored_g.source, SOURCE_EDITED)
        self.assertEqual(stored_g.text, "இயந்திர வழிகாட்டுதல்")

        # Editing guidance_hint updates stored text cleanly
        upd = wb_svc.submit_workbench_review(
            INSTRUMENT,
            "ta",
            track="who",
            item_key="Id10010",
            action="save",
            edits={"question:Id10010:guidance_hint": "திருத்தப்பட்ட வழிகாட்டுதல்"},
            actor_id=self.translator.user_id,
        )
        self.assertEqual(upd["status"], REVIEW_CORRECTED)
        self.assertEqual(
            db.session.get(
                MapInstrumentTranslations, (INSTRUMENT, "ta", "question", "Id10010", "guidance_hint")
            ).text,
            "திருத்தப்பட்ட வழிகாட்டுதல்",
        )

        # RTL locales include dv and BCP-47 subtags like ur-PK
        _locale("dv", active=False, version=0, name="Dhivehi", lifecycle_state=LIFECYCLE_IN_REVIEW)
        _locale("ur-PK", active=False, version=0, name="Urdu (PK)", lifecycle_state=LIFECYCLE_IN_REVIEW)
        _string("dv", "Id10010", "(Id10010) ދިވެހި", field="label", source=SOURCE_IMPORTED)
        _string("ur-PK", "Id10010", "(Id10010) اردو", field="label", source=SOURCE_IMPORTED)
        db.session.commit()
        self.assertEqual(
            wb_svc.get_workbench_item(INSTRUMENT, "dv", track="who", item_key="Id10010")["direction"],
            "rtl",
        )
        self.assertEqual(
            wb_svc.get_workbench_item(INSTRUMENT, "ur-PK", track="who", item_key="Id10010")["direction"],
            "rtl",
        )

    def test_non_ui_locale_excludes_app_screens_shared_sa_list_and_valid_proposal_bounds(self):
        from app.models.mas_instrument_locales import LIFECYCLE_DRAFT

        # Non-UI instrument locale (ne) must NOT fabricate Track 4 app_screens
        _locale("ne", active=False, version=0, name="Nepali", lifecycle_state=LIFECYCLE_DRAFT)
        _string("ne", "Id10010", "(Id10010) नाम", field="label", source=SOURCE_IMPORTED)
        db.session.commit()

        hub = wb_svc.workbench_hub_summary(self.base_admin_user, INSTRUMENT)
        ne_card = next(c for c in hub["locales"] if c["locale_code"] == "ne")
        self.assertFalse(ne_card["has_ui_strings"])
        self.assertNotIn("app_screens", ne_card["tracks"])

        # Social Autopsy shared choice list (sa_tu) reports shared_list > 1
        sa15 = wb_svc.get_workbench_item(INSTRUMENT, "ne", track="social_autopsy", item_key="sa_tu15")
        self.assertIsNotNone(sa15["shared_list"])
        self.assertEqual(sa15["shared_list"]["list_name"], "sa_tu")
        self.assertGreater(sa15["shared_list"]["shared_with"], 1)

        # _valid_proposal enforces ${ref} parity and MAX_TRANSLATION_TEXT_CHARS on instrument strings
        self.assertFalse(
            prop_svc._valid_proposal("பிறந்த நாள்", "${ageInDays} days", "ta", is_ui=False)
        )
        self.assertFalse(
            prop_svc._valid_proposal("அ" * (itr_svc.MAX_TRANSLATION_TEXT_CHARS + 1), "Hello", "ta", is_ui=False)
        )
        self.assertTrue(
            prop_svc._valid_proposal("${ageInDays} நாட்கள்", "${ageInDays} days", "ta", is_ui=False)
        )
