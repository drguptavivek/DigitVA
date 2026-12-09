import json
from pathlib import Path
from unittest import TestCase


class TestSmartVaInputGoldenFixtures(TestCase):
    def test_fixtures_match_server_cleaner(self):
        from app.utils.va_smartva.va_smartva_02_prepdata import _clean_payload_for_smartva

        fixture_path = Path(__file__).parents[1] / "fixtures/local_smartva/input-parity.json"
        cases = json.loads(fixture_path.read_text(encoding="utf-8"))
        self.assertGreaterEqual(len(cases), 4)
        for case in cases:
            with self.subTest(case=case["name"]):
                actual = _clean_payload_for_smartva(case["payload"], va_sid=case["sid"])
                self.assertEqual(actual, case["expected"])


class TestSmartVaInputDropsHiddenAnswers(TestCase):
    """A DigitVA-engine payload goes to SmartVA as ODK Collect would submit it:
    without answers to questions that were hidden (JavaRosa drops them)."""

    NEONATE = {
        "intake_source": "device", "Id10013": "yes", "Id10019": "female",
        "Id10020": "no", "Id10022": "yes", "Id10023_b": "2026-08-30", "Id10023": "2026-08-30",
        "age_group": "neonate", "age_neonate_days": 5,
    }

    def _clean(self, payload):
        from app.utils.va_smartva.va_smartva_02_prepdata import _clean_payload_for_smartva

        return _clean_payload_for_smartva(payload, va_sid="sid-1")

    def test_a_stale_child_age_does_not_reach_smartva_for_a_neonate(self):
        # age_group changed from child to neonate: the child age stays in the payload.
        stale = {**self.NEONATE, "age_child_unit": "months", "age_child_months": 5}
        row = self._clean(stale)
        self.assertEqual(row["age_neonate_days"], "5")
        self.assertNotIn("age_child_unit", row)
        self.assertNotIn("age_child_months", row)
        self.assertEqual(stale["age_child_months"], 5)  # the stored payload is not touched
        self.assertEqual(row, self._clean(self.NEONATE))

    def test_the_child_age_counts_when_its_question_is_shown(self):
        child = {**self.NEONATE, "age_group": "child", "age_child_unit": "months", "age_child_months": 5}
        del child["age_neonate_days"]
        row = self._clean(child)
        self.assertEqual((row["age_child_unit"], row["age_child_months"]), ("months", "5"))

    def test_an_odk_payload_is_left_as_odk_sent_it(self):
        odk = {k: v for k, v in self.NEONATE.items() if k != "intake_source"}
        odk.update(age_child_unit="months", age_child_months=5)
        row = self._clean(odk)
        self.assertEqual(row["age_child_months"], "5")

    def test_hidden_answers_are_judged_before_personal_data_is_dropped(self):
        # A project can flag any field as personal data, sex included; the pregnancy
        # questions show only for an adult woman. Judged without the dropped Id10019,
        # her answers would count as hidden while the SmartVA run keeps them.
        from app.utils.va_smartva.va_smartva_02_prepdata import hidden_answer_names

        payload = {
            "intake_source": "web", "Id10013": "yes", "Id10019": "female", "Id10020": "no", "Id10022": "yes",
            "Id10023_b": "2026-08-30", "Id10023": "2026-08-30", "age_group": "adult", "age_adult": 30,
            "Id10296": "no",
        }
        self.assertNotIn("Id10296", hidden_answer_names(payload))
        without_sex = {key: value for key, value in payload.items() if key != "Id10019"}
        self.assertIn("Id10296", hidden_answer_names(without_sex))
        self.assertEqual(hidden_answer_names({**payload, "intake_source": None}), frozenset())

    def test_a_payload_the_strip_cannot_judge_is_scored_as_stored(self):
        # Any failure (not only an expression error) keeps the row, and the batch goes on.
        from unittest.mock import patch

        from app.utils.va_smartva.va_smartva_02_prepdata import _clean_payload_for_smartva

        stale = {**self.NEONATE, "age_child_unit": "months", "age_child_months": 5}
        with patch(
            "app.services.web_form_relevance_service.strip_irrelevant_answers",
            side_effect=TypeError("odd legacy value"),
        ), self.assertLogs("app.utils.va_smartva.va_smartva_02_prepdata", level="WARNING") as logs:
            row = _clean_payload_for_smartva(stale, va_sid="sid-odd")
        self.assertEqual(row["age_child_months"], "5")
        self.assertEqual(len(logs.output), 1)
        self.assertIn("sid-odd", logs.output[0])
        self.assertNotIn("2026-08-30", logs.output[0])  # no answer values in the log
