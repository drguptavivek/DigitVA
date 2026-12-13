"""Tests for compact printable questionnaire PDFs (digitva-ji3zh)."""

import json
import tempfile
from pathlib import Path
from unittest import mock

from flask import render_template

from app import db, limiter
from app.models.map_instrument_translation_suggestions import (
    SUGGESTION_PENDING,
)
from app.models.map_instrument_translation_suggestions import (
    MapInstrumentTranslationSuggestions as Suggestion,
)
from app.models.mas_instrument_locales import (
    LIFECYCLE_APPROVED,
    LIFECYCLE_IN_REVIEW,
    SOURCE_EDITED,
    SOURCE_IMPORTED,
    SOURCE_MACHINE,
)
from app.services import instrument_translation_pdf as pdf_svc
from app.services.authz.translators import set_translator_locales
from tests.base import BaseTestCase
from tests.routes.test_instrument_translations_api import INSTRUMENT, _locale, _string


class InstrumentTranslationPdfTests(BaseTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.translator = cls._get_or_make_user("pdf.tr@test.local", "Translator123")
        db.session.commit()

    def setUp(self):
        super().setUp()
        limiter.reset()
        _locale("ta", active=True, version=3, name="Tamil", lifecycle_state=LIFECYCLE_APPROVED)
        _locale("ar", active=False, version=1, name="Arabic", lifecycle_state=LIFECYCLE_IN_REVIEW)
        set_translator_locales(self.base_admin_user, self.translator.email, ["ta"])
        db.session.commit()

    def test_part_ordering_and_layer_subgroups_and_numeric_md_order(self):
        ctx = pdf_svc.build_pdf_context(INSTRUMENT, "ta", version="published")
        part_codes = [p.code for p in ctx["parts"]]
        self.assertEqual(part_codes, ["who", "social_autopsy", "digitva_layers"])

        sa_part = ctx["parts"][1]
        sa_keys = [b.item_key for sg in sa_part.sections for b in sg.blocks]
        self.assertIn("sa01", sa_keys)
        sa01 = next(b for sg in sa_part.sections for b in sg.blocks if b.item_key == "sa01")
        self.assertGreater(sa01.option_count, 0)

        layers_part = ctx["parts"][2]
        sub_codes = [sg.code for sg in layers_part.sections]
        expected_order = [
            "narration_language",
            "doris_support_whova_2022",
            "digitva_core",
            "equity",
            "abha",
            "medical_records",
        ]
        self.assertEqual(sub_codes[: len(expected_order)], expected_order)

        md_sec = next(sg for sg in layers_part.sections if sg.code == "medical_records")
        md_im_keys = [b.item_key for b in md_sec.blocks if b.item_key.startswith("md_im")]
        self.assertEqual(md_im_keys[:3], ["md_im1", "md_im2", "md_im3"])
        self.assertLess(md_im_keys.index("md_im2"), md_im_keys.index("md_im10"))

    def test_compact_html_layout_structure_and_options_grid(self):
        _string("ta", "Id10010a", "(Id10010a) வயது", field="label", source=SOURCE_IMPORTED)
        _string("ta", "Id10010a", "ஆண்டுகளில் வயது", field="hint", source=SOURCE_IMPORTED)
        _string("ta", "Id10010a", "வயது 18 முதல் 89க்குள்", field="constraint_message", source=SOURCE_IMPORTED)
        _string("ta", "Id10010a", "வழிகாட்டுதல் உரை", field="guidance_hint", source=SOURCE_IMPORTED)
        _string("ta", "YES_NO_DK_REF/yes", "ஆம்", kind="choice", source=SOURCE_IMPORTED)
        _string("ta", "YES_NO_DK_REF/no", "இல்லை", kind="choice", source=SOURCE_IMPORTED)
        _string("ta", "YES_NO_DK_REF/dk", "தெரியாது", kind="choice", source=SOURCE_IMPORTED)
        _string("ta", "YES_NO_DK_REF/ref", "மறுத்தார்", kind="choice", source=SOURCE_IMPORTED)
        db.session.commit()

        ctx_no_guide = pdf_svc.build_pdf_context(INSTRUMENT, "ta", version="published", include_guidance=False)
        html_no_guide = render_template("admin/instrument_translations_pdf.html", **ctx_no_guide)
        self.assertIn("counter(page)", html_no_guide)
        self.assertIn("counter(pages)", html_no_guide)
        self.assertIn("q-text", html_no_guide)
        self.assertIn("hint-text", html_no_guide)
        self.assertIn("opt-grid", html_no_guide)
        self.assertIn("valid-text", html_no_guide)
        self.assertIn("corr-cell", html_no_guide)
        self.assertNotIn("வழிகாட்டுதல் உரை", html_no_guide)
        # 4 options in YES_NO_DK_REF (used by Id10009) -> 2 rows in opt-grid
        id10009 = next(
            b for sg in ctx_no_guide["parts"][0].sections for b in sg.blocks if b.item_key == "Id10009"
        )
        self.assertEqual(len(id10009.option_pairs), 2)

        ctx_guide = pdf_svc.build_pdf_context(INSTRUMENT, "ta", version="published", include_guidance=True)
        html_guide = render_template("admin/instrument_translations_pdf.html", **ctx_guide)
        self.assertIn("வழிகாட்டுதல் உரை", html_guide)
        self.assertNotIn('<span style="color:blue">', html_guide)

    def test_published_vs_review_versions_and_audit_and_suggestions_isolation(self):
        # Id10010a: published edited string
        # Id10010c: machine draft only (must NOT appear in published, MUST appear in review)
        # Id10012: published human string with pending suggestion (visible only when include_suggestions=True)
        _string("ta", "Id10010a", "(Id10010a) வயது", field="label", source=SOURCE_EDITED)
        _string("ta", "Id10010c", "(Id10010c) இயந்திர வரைவு", field="label", source=SOURCE_MACHINE)
        _string("ta", "Id10012", "(Id10012) பாலினம்", field="label", source=SOURCE_IMPORTED)
        db.session.add(
            Suggestion(
                instrument_code=INSTRUMENT,
                locale_code="ta",
                item_kind="question",
                item_key="Id10012",
                field="label",
                proposed_text="(Id10012) பரிந்துரைக்கப்பட்ட உரை",
                seen_text="(Id10012) பாலினம்",
                reason="clearer",
                project_id=self.BASE_PROJECT_ID,
                suggested_by=self.base_coder_user.user_id,
                status=SUGGESTION_PENDING,
            )
        )
        db.session.commit()

        pub_ctx = pdf_svc.build_pdf_context(
            INSTRUMENT, "ta", version="published", section="who", include_suggestions=True
        )
        pub_blocks = {b.item_key: b for sg in pub_ctx["parts"][0].sections for b in sg.blocks}
        self.assertEqual(pub_blocks["Id10010a"].label.published, "(Id10010a) வயது")
        self.assertIsNone(pub_blocks["Id10010c"].label.published)
        self.assertIsNone(pub_blocks["Id10010c"].label.awaiting)

        # Review without suggestions (translator mode)
        rev_tr = pdf_svc.build_pdf_context(
            INSTRUMENT, "ta", version="review", section="who", include_suggestions=False
        )
        rev_tr_blocks = {b.item_key: b for sg in rev_tr["parts"][0].sections for b in sg.blocks}
        self.assertEqual(rev_tr_blocks["Id10010c"].label.awaiting, "(Id10010c) இயந்திர வரைவு")
        self.assertEqual(rev_tr_blocks["Id10010c"].label.awaiting_badge, "MACHINE")
        self.assertIsNone(rev_tr_blocks["Id10012"].label.awaiting)

        # Review with suggestions (admin/CLI mode)
        rev_admin = pdf_svc.build_pdf_context(
            INSTRUMENT, "ta", version="review", section="who", include_suggestions=True
        )
        rev_adm_blocks = {b.item_key: b for sg in rev_admin["parts"][0].sections for b in sg.blocks}
        self.assertEqual(rev_adm_blocks["Id10012"].label.awaiting, "(Id10012) பரிந்துரைக்கப்பட்ட உரை")
        self.assertEqual(rev_adm_blocks["Id10012"].label.awaiting_badge, "SUGGESTED")

    def test_audit_matching_ignores_already_applied_and_flags_live_qa_defects(self):
        # Load one real human audit record from ta_human_corrections.json
        ta_human = json.loads(
            (pdf_svc.LINGUISTIC_VALIDATION_DIR / "ta_human_corrections.json").read_text(encoding="utf-8")
        )
        sample = next(r for r in ta_human if r["item_kind"] == "question" and r["field"] == "label")
        _string("ta", sample["item_key"], sample["db_now"], field="label", source=SOURCE_IMPORTED)

        # Live QA defects:
        # 1. English copy
        _string("ta", "Id10010", "(Id10010) [Name of VA interviewer]", field="label", source=SOURCE_IMPORTED)
        # 2. Mixed Indic script (Devanagari inside Tamil)
        _string("ta", "Id10010a", "(Id10010a) साक्षात्कारकर्ता आयु", field="label", source=SOURCE_IMPORTED)
        # 3. Missing placeholder + ID mismatch on (Id...) question
        _string("ta", "displayAgeNeonate", "பிறந்த குழந்தை", field="label", source=SOURCE_IMPORTED)
        _string("ta", "Id10009", "(Id99999) ஒப்புதல்", field="label", source=SOURCE_IMPORTED)
        # 4. Junk wiki artifact
        _string("ta", "Id10010b", "(Id10010b) பாலினம் [edit]", field="label", source=SOURCE_IMPORTED)
        # 5. Repeated drift ("Yes" in YES_NO/yes vs YES_NO_DK_REF/yes)
        _string("ta", "YES_NO/yes", "ஆம்", kind="choice", source=SOURCE_IMPORTED)
        _string("ta", "YES_NO_DK_REF/yes", "சரி", kind="choice", source=SOURCE_IMPORTED)
        db.session.commit()

        ctx = pdf_svc.build_pdf_context(INSTRUMENT, "ta", version="review", section="who", only_issues=True)
        blocks = {b.item_key: b for sg in ctx["parts"][0].sections for b in sg.blocks}

        # Audit item flagged on PUBLISHED side & clean proposed wording on AWAITING side
        self.assertIn(sample["item_key"], blocks)
        lbl = blocks[sample["item_key"]].label
        self.assertEqual(lbl.awaiting_badge, "AUDIT")
        self.assertEqual(lbl.awaiting, pdf_svc._display_text(sample["proposed"]))
        self.assertTrue(lbl.published_issues)
        self.assertEqual(lbl.awaiting_issues, [])
        self.assertEqual(lbl.awaiting_severity, "fix")
        rendered_html = render_template("admin/instrument_translations_pdf.html", **ctx)
        self.assertIn(">PROPOSED</span>", rendered_html)
        self.assertNotIn(">AUDIT</span>", rendered_html)

        # Live QA detections
        self.assertTrue(any(m.startswith("Still in English:") for m in blocks["Id10010"].label.issues))
        self.assertTrue(any(m.startswith("Wrong script:") for m in blocks["Id10010a"].label.issues))
        self.assertTrue(any(m.startswith("Missing placeholder:") for m in blocks["displayAgeNeonate"].label.issues))
        self.assertTrue(any(m.startswith("Wrong question ID:") for m in blocks["Id10009"].label.issues))
        self.assertTrue(any(m.startswith("Stray markup:") for m in blocks["Id10010b"].label.issues))
        id10013_opts = [o for left, right in blocks["Id10013"].option_pairs for o in (left, right) if o]
        yes_opt = next(o for o in id10013_opts if o.value == "yes")
        self.assertTrue(any(m.startswith("Inconsistent wording:") for m in yes_opt.issues))

        # Now update audit item to proposed text -> audit flag clears
        row = db.session.get(
            pdf_svc.MapInstrumentTranslations,
            (INSTRUMENT, "ta", "question", sample["item_key"], "label"),
        )
        row.text = sample["proposed"]
        db.session.commit()
        ctx_after = pdf_svc.build_pdf_context(INSTRUMENT, "ta", version="review", section="who")
        blocks_after = {b.item_key: b for sg in ctx_after["parts"][0].sections for b in sg.blocks}
        self.assertNotEqual(blocks_after[sample["item_key"]].label.awaiting_badge, "AUDIT")

    def test_security_url_fetcher_and_html_escaping_and_filename(self):
        import weasyprint.urls

        fetcher = pdf_svc._make_no_fetch_url_fetcher(weasyprint.urls)
        self.assertTrue(fetcher.fail_on_errors)
        for bad_url in ("http://example.com/a.css", "https://example.com/x.png", "file:///etc/passwd"):
            with self.assertRaises(weasyprint.urls.FatalURLFetchingError):
                fetcher.fetch(bad_url)

        self.assertTrue(pdf_svc.is_rtl_locale("dv"))
        self.assertTrue(pdf_svc.is_rtl_locale("ar-EG"))
        self.assertFalse(pdf_svc.is_rtl_locale("ta"))

        self.assertEqual(pdf_svc.pdf_filename("WHO_2022_VA", "../ta", "review"), "WHO_2022_VA-___ta-review.pdf")
        self.assertEqual(pdf_svc._load_audit_indexes("../etc/passwd"), ({}, {}))

        _locale("xx", active=False, version=1, name='Evil\x0c"\\Name<script>', lifecycle_state="draft")
        _string("xx", "Id10010", "<script>alert(1)</script> கேள்வி", field="label", source=SOURCE_IMPORTED)
        db.session.commit()

        ctx = pdf_svc.build_pdf_context(INSTRUMENT, "xx", version="published", section="digitva_layers")
        self.assertNotIn('"', ctx["header_left"])
        self.assertNotIn("\\", ctx["header_left"])
        self.assertNotIn("\x0c", ctx["header_left"])

        ctx_who = pdf_svc.build_pdf_context(INSTRUMENT, "xx", version="published", section="who", only_issues=True)
        html = render_template("admin/instrument_translations_pdf.html", **ctx_who)
        self.assertNotIn("<script>alert(1)</script>", html)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", html)
        for font_name in (
            "Noto Sans Gurmukhi",
            "Noto Sans Sinhala",
            "Noto Sans Thai",
            "Noto Sans Myanmar",
            "Noto Sans Lao",
            "Noto Sans Thaana",
            "Noto Nastaliq Urdu",
        ):
            self.assertIn(font_name, html)

    def test_real_weasyprint_pdf_generation_indic_and_rtl_and_cli(self):
        _string("ta", "sa01", "1. இறந்தவருக்கு மருத்துவக் காப்பீடு இருந்ததா?", field="label", source=SOURCE_IMPORTED)
        _string("ar", "sa01", "١. هل كان لدى المتوفى تأمين صحي؟", field="label", source=SOURCE_IMPORTED)
        db.session.commit()

        ta_pdf, ta_summary = pdf_svc.render_instrument_pdf(
            INSTRUMENT, "ta", version="review", section="social_autopsy"
        )
        self.assertTrue(ta_pdf.startswith(b"%PDF-"))
        self.assertGreater(ta_summary["pages"], 1)
        self.assertEqual(ta_summary["orientation"], "landscape")

        ar_pdf, ar_summary = pdf_svc.render_instrument_pdf(
            INSTRUMENT, "ar", version="published", section="social_autopsy"
        )
        self.assertTrue(ar_pdf.startswith(b"%PDF-"))
        self.assertEqual(ar_summary["orientation"], "portrait")

        runner = self.app.test_cli_runner()
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "ta-sa.pdf"
            res = runner.invoke(
                args=[
                    "instrument-translations",
                    "export-pdf",
                    INSTRUMENT,
                    "ta",
                    "--version",
                    "published",
                    "--section",
                    "social_autopsy",
                    "--out",
                    str(out_path),
                ]
            )
            self.assertEqual(res.exit_code, 0, res.output)
            self.assertTrue(out_path.read_bytes().startswith(b"%PDF-"))

    def test_http_pdf_endpoint_params_and_suggestion_isolation(self):
        _string("ta", "sa01", "1. இறந்தவருக்கு காப்பீடு இருந்ததா?", field="label", source=SOURCE_IMPORTED)
        db.session.add(
            Suggestion(
                instrument_code=INSTRUMENT,
                locale_code="ta",
                item_kind="question",
                item_key="sa01",
                field="label",
                proposed_text="பரிந்துரை",
                seen_text="1. இறந்தவருக்கு காப்பீடு இருந்ததா?",
                reason="clearer",
                project_id=self.BASE_PROJECT_ID,
                suggested_by=self.base_coder_user.user_id,
                status=SUGGESTION_PENDING,
            )
        )
        db.session.commit()

        self._login(self.base_admin_id)
        ok_resp = self.client.get(
            f"/admin/api/instrument-translations/{INSTRUMENT}/ta/pdf?version=published&section=social_autopsy"
        )
        self.assertEqual(ok_resp.status_code, 200)
        self.assertEqual(ok_resp.mimetype, "application/pdf")
        self.assertEqual(ok_resp.headers.get("X-Content-Type-Options"), "nosniff")
        self.assertEqual(ok_resp.headers.get("Cache-Control"), "private, no-store")
        self.assertIn("WHO_2022_VA-ta-published.pdf", ok_resp.headers.get("Content-Disposition", ""))
        self.assertTrue(ok_resp.data.startswith(b"%PDF-"))

        for bad_url in (
            f"/admin/api/instrument-translations/{INSTRUMENT}/ta/pdf?version=bogus",
            f"/admin/api/instrument-translations/{INSTRUMENT}/ta/pdf?orientation=diagonal",
            f"/admin/api/instrument-translations/{INSTRUMENT}/ta/pdf?section=unknown",
            f"/admin/api/instrument-translations/{INSTRUMENT}/ta/pdf?only_issues=maybe",
            f"/admin/api/instrument-translations/{INSTRUMENT}/en/pdf",
        ):
            with self.subTest(url=bad_url):
                self.assertEqual(self.client.get(bad_url).status_code, 400)

        self.assertEqual(
            self.client.get(f"/admin/api/instrument-translations/{INSTRUMENT}/zz/pdf").status_code,
            404,
        )

        # Cross-part section scoping: a choice list seen in WHO (language) must NOT
        # be treated as repeat-suppressed when rendering only section="digitva_layers".
        _string("ta", "language/bangla", "வங்காளம்", kind="choice", source=SOURCE_MACHINE)
        db.session.commit()
        layers_only = pdf_svc.build_pdf_context(
            INSTRUMENT, "ta", version="review", section="digitva_layers", only_issues=True
        )
        layer_blocks = {b.item_key: b for sg in layers_only["parts"][0].sections for b in sg.blocks}
        self.assertIn("narr_language", layer_blocks)
        self.assertFalse(layer_blocks["narr_language"].is_repeat_list)
        self.assertTrue(layer_blocks["narr_language"].has_awaiting)

        # Admin sees pending suggestion in rendered HTML for review PDF;
        # Translator gets 200 for assigned locale and pending suggestions are omitted even with ?include_suggestions=1.
        captured_html: list[str] = []
        orig_render = render_template

        def _capture_render(tpl, **kwargs):
            html = orig_render(tpl, **kwargs)
            captured_html.append(html)
            return html

        self._login(self.base_admin_id)
        with mock.patch("app.services.instrument_translation_pdf.render_template", side_effect=_capture_render):
            adm_rev = self.client.get(
                f"/admin/api/instrument-translations/{INSTRUMENT}/ta/pdf?version=review&section=social_autopsy"
            )
        self.assertEqual(adm_rev.status_code, 200)
        self.assertIn("பரிந்துரை", captured_html[-1])
        self.assertIn(">SUGG</span>", captured_html[-1])

        captured_html.clear()
        self._login(str(self.translator.user_id))
        tr_resp = None
        with mock.patch("app.services.instrument_translation_pdf.render_template", side_effect=_capture_render):
            tr_resp = self.client.get(
                f"/admin/api/instrument-translations/{INSTRUMENT}/ta/pdf?version=review&section=social_autopsy&include_suggestions=1"
            )
        self.assertEqual(tr_resp.status_code, 200)
        self.assertTrue(tr_resp.data.startswith(b"%PDF-"))
        self.assertNotIn("பரிந்துரை", captured_html[-1])
        self.assertNotIn(">SUGG</span>", captured_html[-1])


def test_reviewer_note_drops_internal_rule_references():
    note = pdf_svc._reviewer_note
    assert note("Corrupted ID prefix (`Rule #88`) + uses `(Id100010)`") == (
        "Corrupted ID prefix + uses (Id100010)"
    )
    assert note("Unify options per Rule #33.") == "Unify options."
    assert note("Expand it (per owner rule #16).") == "Expand it."
    assert note("Seasonal distortion (Section 6.1 rule): uses rain") == "Seasonal distortion: uses rain"
    assert note("Section 9 wording is fine") == "Section 9 wording is fine"
    # Shapes seen in the 2026-12-12 validation audits.
    assert note("Rule #33/#96 canonical template convergence for hint.") == (
        "canonical template convergence for hint."
    )
    assert note("Uses ('X' in Odia script per owner rule #18).") == "Uses ('X' in Odia script)."
    assert note("Rules #18/#21: expand HIV") == "expand HIV"
    assert note("Latin token (#18/#19/#21) left") == "Latin token left"
    assert note("Transliterated (Id 10094) (Policy #88) and more") == "Transliterated (Id 10094) and more"
    assert note("Leaves COVID-19 (Rule #33: must be X)") == "Leaves COVID-19 (must be X)"


def test_plain_issue_labels_replace_codes():
    plain = pdf_svc._plain_issue
    assert plain("[CRITICAL_SEMANTIC] Wrong season") == "Meaning error: Wrong season"
    assert plain("[M:GLOSSARY_REGISTER] Formal term") == "AI draft · Word choice: Formal term"
    assert plain("[NEW_CODE] x") == "New code: x"
    assert plain("No tag here") == "No tag here"
