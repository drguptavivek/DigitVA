"""digitva-2k8rz: quick-pick buttons on every final COD field (docs/policy/final-cod-quick-picks.md)."""

from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from tests.base import BaseTestCase

ROOT = Path(__file__).resolve().parents[2]
_MACRO = (
    '{% from "va_form_partials/_icd_quick_picks.html" import icd_quick_picks with context %}'
    "{{ icd_quick_picks(target, picks, smartva) }}"
)


def _smartva(**overrides):
    values = {"va_smartva_cause1": "Stroke", "va_smartva_cause1icd": "I64", "va_smartva_likelihood1": "0.5"}
    values.update(overrides)
    return SimpleNamespace(**values)


class IcdQuickPicksMacroTests(BaseTestCase):
    CATALOGUE = {"I64", "A16"}

    def _render(self, picks=(), smartva=None, target="conclusive-cod-select"):
        # The catalogue check is a DB lookup; tests pin the catalogue here.
        with self.app.test_request_context("/"), patch.dict(
            self.app.jinja_env.globals,
            {"icd10_catalogue_code": lambda code: isinstance(code, str) and code in self.CATALOGUE},
        ):
            return self.app.jinja_env.from_string(_MACRO).render(target=target, picks=list(picks), smartva=smartva)

    def test_step1_values_then_smartva_code(self):
        html = self._render(
            [
                {"label": "Use Step 1 underlying cause", "value": "I21.9 Acute myocardial infarction"},
                {"label": "Use Step 1 immediate cause", "value": "I46.9 Cardiac arrest"},
            ],
            _smartva(),
        )
        self.assertIn('data-icd-quick-picks="conclusive-cod-select"', html)
        needles = [
            'data-icd-quick-value="I21.9 Acute myocardial infarction">Use Step 1 underlying cause: I21.9',
            'data-icd-quick-value="I46.9 Cardiac arrest">Use Step 1 immediate cause: I46.9',
            'data-icd-quick-code="I64">Use SmartVA result: I64 (Stroke, 0.5)',
        ]
        positions = [html.index(needle) for needle in needles]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("js/icd_quick_picks.js", html)

    def test_skips_empty_sources_and_renders_nothing_without_any(self):
        html = self._render([{"label": "Use Step 1 immediate cause", "value": None}], _smartva(va_smartva_likelihood1="NaN"))
        self.assertIn("Use SmartVA result: I64 (Stroke)", html)
        self.assertNotIn("Use Step 1 immediate cause", html)
        # N2: no SmartVA button for a code outside the ICD-10 catalogue (e.g. "UU1").
        for smartva in (None, _smartva(va_smartva_cause1icd="NaN"), _smartva(va_smartva_cause1icd=None), _smartva(va_smartva_cause1icd="UU1")):
            with self.subTest(smartva=smartva):
                html = self._render([{"label": "Use Step 1 underlying cause", "value": ""}], smartva)
                self.assertNotIn("data-icd-quick-picks", html)
                self.assertNotIn("icd_quick_picks.js", html)


class QuickPickWiringTests(BaseTestCase):
    def _read(self, path):
        return (ROOT / path).read_text(encoding="utf-8")

    def test_every_icd10_final_field_has_quick_picks(self):
        coder = self._read("app/templates/va_form_partials/vafinalasses.html")
        reviewer = self._read("app/templates/va_formcategory_partials/_va_cod_assessment_panel.html")
        for template, target in (
            (coder, "conclusive-cod-select"),
            (coder, "unmasked-immediate-cod-select"),
            (coder, "unmasked-underlying-cod-select"),
            (reviewer, "reviewer-conclusive-cod-select"),
            (reviewer, "reviewer-unmasked-immediate-select"),
            (reviewer, "reviewer-unmasked-final-select"),
        ):
            with self.subTest(target=target):
                call = template.index(f"icd_quick_picks('{target}'")
                self.assertLess(call, template.index(f'<select id="{target}"'))
        # Masked Step 2 reads the caller's own Step 1; Step 1 selects get no picks.
        self.assertIn("va_reviewer_initial_assess.va_antecedent_cod if va_reviewer_initial_assess", reviewer)
        for step1 in ("reviewer-immediate-cod-select", "reviewer-antecedent-cod-select"):
            self.assertIn(f'<select id="{step1}"', reviewer)
            self.assertNotIn(f"icd_quick_picks('{step1}'", reviewer)

    def test_masked_icd11_step2_offers_the_step1_doris_result_first(self):
        partial = self._read("app/templates/va_form_partials/_masked_doris_final_cod.html")
        doris = partial.index("data-final-use-doris")
        self.assertLess(doris, partial.index("data-final-use-value"))
        self.assertLess(doris, partial.index("data-final-use-code"))
        script = self._read("app/static/js/doris_final_cod.js")
        self.assertIn("usableDorisCode(processing", script)
        self.assertIn("[data-final-use-doris]", script)

    def test_quick_pick_script_uses_the_case_search_for_codes(self):
        script = self._read("app/static/js/icd_quick_picks.js")
        self.assertIn("root.dataset.icdUrl", script)
        self.assertIn("is not selectable for this case", script)
        self.assertIn('[name="cod_chosen_code"]', script)


class Icd10CatalogueCodeTests(BaseTestCase):
    def test_active_catalogue_codes_only(self):
        from datetime import UTC, datetime

        from app import db
        from app.models import MasIcd1020192
        from app.services.icd10_2019_2_service import is_icd10_catalogue_code

        now = datetime.now(UTC)
        for code, active in (("ZQ1", True), ("ZQ2", False)):
            db.session.merge(MasIcd1020192(
                code=code, title="Test code", node_type="category", semantic_level="three_character", sort_order=1,
                chapter_code="XXII", chapter_title="Test", block_code="ZQ0-ZQ9", block_title="Test",
                three_character_code=code, three_character_title="Test code",
                has_children=False, is_leaf=True, is_three_character_code=True, is_detailed_code=False,
                is_coding_selectable=True, sex_selectable="both", age_group_selectable="all",
                policy_status="unreviewed", source_version="ICD-10-2019", source_path="test",
                is_active=active, created_at=now, updated_at=now,
            ))
        db.session.commit()
        self.assertTrue(is_icd10_catalogue_code("zq1 "))
        for code in ("ZQ2", "UU1", "", None, "NaN", 64):
            with self.subTest(code=code):
                self.assertFalse(is_icd10_catalogue_code(code))
