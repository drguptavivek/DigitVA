"""app/services/web_form_relevance_service.py re-derives relevance and
constraint server-side over the composed instrument (beads digitva-cal.2 and
digitva-aiy.1). No database is needed here -- everything reads the generated
``who-va-2022.server-instrument.json`` artifact and evaluates in-process.
"""
from __future__ import annotations

import json
import unittest
from datetime import datetime, timezone
from pathlib import Path

from app.services.web_form_relevance_service import (
    derive_validation_errors,
    strip_irrelevant_answers,
)

NOW = datetime(2024, 6, 15, 9, 0, 0, tzinfo=timezone.utc)


class StripIrrelevantAnswersTests(unittest.TestCase):
    def test_a_single_pass_is_not_enough_for_the_md_available_cascade(self):
        """md_im1's own ``relevant`` expression (``${md_count} >= 1``) reads
        md_count's raw submitted value, not whether md_count is itself
        relevant. Only stripping md_count (because md_available is "no")
        changes what md_im1 sees on the next pass -- this is the fixed point
        digitva-aiy.1 was filed over."""
        data = {
            "Id10013": "yes",
            "md_available": "no",
            "md_count": "4",
            "md_im1": "who-va-attachment:slot1",
            "md_im4": "who-va-attachment:slot4",
        }
        stripped, removed = strip_irrelevant_answers(data, now=NOW)

        self.assertNotIn("md_count", stripped)
        self.assertNotIn("md_im1", stripped)
        self.assertNotIn("md_im4", stripped)
        self.assertEqual(removed, {"md_count", "md_im1", "md_im4"})
        # md_available itself is never gated -- it survives.
        self.assertEqual(stripped["md_available"], "no")

    def test_typed_narrative_survives_with_either_audio_or_image(self):
        for media_field in ("Id10476_audio", "imagenarr"):
            with self.subTest(media_field=media_field):
                data = {
                    "Id10013": "yes",
                    "Id10476": "Synthetic narrative for retention testing.",
                    media_field: "who-va-attachment:media-test",
                }
                stripped, removed = strip_irrelevant_answers(data, now=NOW)
                self.assertEqual(stripped["Id10476"], data["Id10476"])
                self.assertEqual(stripped[media_field], data[media_field])
                self.assertNotIn("Id10476", removed)
                self.assertEqual(
                    data["Id10476"], "Synthetic narrative for retention testing."
                )

    def test_relevant_answers_are_left_alone(self):
        data = {
            "Id10013": "yes",
            "md_available": "yes",
            "md_count": "2",
            "md_im1": "who-va-attachment:slot1",
            "md_im2": "who-va-attachment:slot2",
        }
        stripped, removed = strip_irrelevant_answers(data, now=NOW)

        self.assertEqual(removed, set())
        self.assertEqual(stripped, data)

    def test_doris_support_answers_survive_when_relevant_and_go_when_not(self):
        """doris_support_whova_2022 (digitva-hln): the server instrument knows
        the added questions, so relevant answers reach the payload and
        irrelevant ones are stripped like any other."""
        injury_adult = {
            "Id10013": "yes",
            "Id10020": "no",
            "Id10022": "yes",
            "Id10023_b": "2024-05-01",
            "dob_precision": "year",
            "dob_year": "1950-01-01",
            "age_group": "adult",
            "age_adult": 74,
            "Id10077": "yes",
            "Id10077_a": "less",
            "doris_injury_date_known": "full",
            "doris_injury_date": "2024-04-30",
            "doris_injury_place": "4",
            "doris_injury_legal_war": "neither",
            "doris_surgery_performed": "yes",
            "doris_surgery_when": 3,
            "doris_surgery_when_unit": "days",
            "doris_surgery_type": "Laparotomy",
            "doris_surgery_reason": "Abdominal injury",
            "doris_autopsy_requested": "yes",
            "doris_autopsy_findings": "no",
        }
        stripped, removed = strip_irrelevant_answers(injury_adult, now=NOW)
        self.assertEqual(removed, set())
        self.assertEqual(stripped, injury_adult)

        changed = {
            **injury_adult,
            "Id10077": "no",
            "dob_precision": "month_year",
            "doris_surgery_performed": "no",
            "Id10077_a": "less",
            "doris_autopsy_requested": "no",
        }
        stripped, removed = strip_irrelevant_answers(changed, now=NOW)
        self.assertIn("dob_precision", stripped)
        self.assertEqual(
            removed,
            {
                "dob_year",
                "Id10077_a",
                "doris_injury_date_known",
                "doris_injury_date",
                "doris_injury_place",
                "doris_injury_legal_war",
                "doris_surgery_when",
                "doris_surgery_when_unit",
                "doris_surgery_type",
                "doris_surgery_reason",
                "doris_autopsy_findings",
            },
        )

    def test_the_newborn_same_day_and_birth_weight_questions_follow_their_gates(self):
        same_day = {
            "Id10013": "yes",
            "Id10020": "yes",
            "Id10021": "2024-05-01",
            "Id10022": "yes",
            "Id10023_a": "2024-05-01",
            "doris_hours_survived": 4,
            "Id10366_check": "yes",
            "Id10366": 450,
            "Id10366_confirm": True,
            "doris_mother_age": 22,
        }
        stripped, removed = strip_irrelevant_answers(same_day, now=NOW)
        self.assertEqual(removed, set())
        self.assertEqual(stripped["doris_hours_survived"], 4)

        three_days = {**same_day, "Id10021": "2024-04-28", "Id10366": 2800}
        stripped, removed = strip_irrelevant_answers(three_days, now=NOW)
        self.assertEqual(removed, {"doris_hours_survived", "Id10366_confirm"})
        self.assertEqual(stripped["doris_mother_age"], 22)

    def test_surgery_follows_its_own_gates(self):
        """A7: asked outside health_service_utilization, so an injury death
        within 7 days keeps it; the unit goes when the time is 88/99; a
        stillbirth never has it."""
        operated = {
            "Id10013": "yes",
            "Id10077": "yes",
            "Id10077_a": "less",
            "doris_surgery_performed": "yes",
            "doris_surgery_when": 99,
            "doris_surgery_when_unit": "days",
        }
        stripped, removed = strip_irrelevant_answers(operated, now=NOW)
        self.assertEqual(stripped["doris_surgery_performed"], "yes")
        self.assertEqual(removed, {"doris_surgery_when_unit"})

        # A real amount of 88 or more (e.g. 120 days) keeps its unit; only
        # the 88/99 codes drop it.
        long_ago = {**operated, "doris_surgery_when": 120}
        stripped, removed = strip_irrelevant_answers(long_ago, now=NOW)
        self.assertEqual(stripped["doris_surgery_when_unit"], "days")
        self.assertNotIn("doris_surgery_when_unit", removed)

        stillbirth = {
            "Id10013": "yes",
            "Id10020": "yes",
            "Id10021": "2024-05-01",
            "Id10022": "yes",
            "Id10023_a": "2024-05-01",
            "Id10114": "yes",
            "doris_surgery_performed": "no",
        }
        stripped, removed = strip_irrelevant_answers(stillbirth, now=NOW)
        self.assertEqual(stripped["Id10114"], "yes")
        self.assertEqual(removed, {"doris_surgery_performed"})

    def test_id10340_keeps_who_relevance_for_every_project(self):
        """The server artifact carries WHO's Id10340 relevance, not the DORIS
        extension's (A10): a non-DORIS form asks it of a post-menopausal
        woman with no pregnancy, and the answer must survive the strip."""
        menopause = {
            "Id10013": "yes",
            "Id10019": "female",
            "Id10020": "yes",
            "Id10021": "1960-03-02",
            "Id10022": "yes",
            "Id10023_a": "2024-05-01",
            "Id10296": "yes",
            "Id10299": "yes",
            "Id10340": "no",
        }
        stripped, removed = strip_irrelevant_answers(menopause, now=NOW)
        self.assertEqual(removed, set())
        self.assertEqual(stripped["Id10340"], "no")

    def test_toggling_the_gate_back_would_restore_answers_because_the_draft_is_never_touched(self):
        # strip_irrelevant_answers only ever returns a new dict; it never
        # mutates its input, which is what lets a caller keep the original
        # (the draft) untouched while submitting a stripped copy.
        data = {"Id10013": "yes", "md_available": "no", "md_count": "1"}
        stripped, _ = strip_irrelevant_answers(data, now=NOW)
        self.assertEqual(data["md_count"], "1")
        self.assertNotIn("md_count", stripped)


    # A phone sends its whole draft: answers to hidden questions and the
    # calculated values it derived from them (digitva hidden-answer leaks).
    _ADULT_NO_DOB = {
        "Id10013": "yes", "Id10019": "male", "Id10020": "no", "Id10022": "yes",
        "Id10023_b": "2024-06-12", "age_group": "adult", "age_adult": 50,
    }

    def _as_sent(self, answers):
        """``answers`` with the calculated values a client derives from them."""
        from app.services.web_form_relevance_service import apply_calculations

        calculated = apply_calculations(answers, now=NOW)
        return {
            **answers,
            **{name: value for name, value in calculated.items()
               if name not in answers and value == value and value not in (None, "")},
        }

    def test_calculations_from_a_hidden_answer_do_not_survive_the_strip(self):
        # Date of birth entered, then "date of birth known" changed to "no":
        # the hidden Id10021 made the client compute a 2-day-old neonate.
        dirty = self._as_sent({**self._ADULT_NO_DOB, "Id10021": "2024-06-10"})
        clean = self._as_sent(self._ADULT_NO_DOB)
        self.assertEqual(dirty["isNeonatal"], "1")  # the stale value is really sent
        self.assertEqual(clean["isNeonatal"], "0")

        stripped, removed = strip_irrelevant_answers(dirty, now=NOW)
        clean_stripped, _ = strip_irrelevant_answers(clean, now=NOW)

        self.assertEqual(removed - set(clean), {"Id10021"})
        self.assertEqual(stripped["isAdult"], "1")
        self.assertEqual(stripped["isNeonatal"], "0")
        # A stale value goes to null, which is what the client sends for NaN.
        self.assertEqual({k: v for k, v in stripped.items() if v is not None}, clean_stripped)
        self.assertIsNone(stripped["ageInDays"])
        self.assertEqual(dirty["isNeonatal"], "1")  # the input is not mutated

    def test_the_hidden_birth_date_counts_again_when_its_question_shows(self):
        known = {**self._ADULT_NO_DOB, "Id10020": "yes", "Id10021": "2024-06-10",
                 "Id10023_a": "2024-06-12"}
        del known["Id10023_b"], known["age_group"], known["age_adult"]
        stripped, removed = strip_irrelevant_answers(self._as_sent(known), now=NOW)
        self.assertEqual(removed & set(known), set())
        self.assertEqual(stripped["Id10021"], "2024-06-10")
        self.assertEqual(stripped["isNeonatal"], "1")

    def test_a_payload_without_stale_calculations_is_left_exactly_as_sent(self):
        sent = self._as_sent(self._ADULT_NO_DOB)
        stripped, removed = strip_irrelevant_answers(sent, now=NOW)
        self.assertEqual(removed & set(self._ADULT_NO_DOB), set())
        self.assertEqual(stripped, {k: v for k, v in sent.items() if k not in removed})


    def test_engine_payloads_without_hidden_inputs_are_left_exactly_as_sent(self):
        """Payloads the TypeScript engine produced, so representation (NaN as
        null, 34 not 34.0) is the client's own, not this evaluator's."""
        import json
        from pathlib import Path

        path = Path(__file__).resolve().parents[1] / "fixtures/ts_engine_submission_payloads.json"
        cases = json.loads(path.read_text(encoding="utf-8"))["cases"]
        now = datetime(2026, 8, 31, 9, 0, 0, tzinfo=timezone.utc)
        for name in ("adult_age_group", "exact_dates", "neonate", "child_months"):
            with self.subTest(name=name):
                stripped, removed = strip_irrelevant_answers(cases[name], now=now)
                self.assertEqual(removed, set())
                self.assertEqual(stripped, cases[name])
        stale = cases["dob_then_hidden"]
        self.assertEqual((stale["isNeonatal"], stale["ageInDays"]), ("1", 3))  # what the engine sends
        stripped, _ = strip_irrelevant_answers(stale, now=now)
        self.assertEqual(
            {key: stripped[key] for key in ("isNeonatal", "isAdult", "ageInDays", "ageInYears2", "ageInMonthsByYear")},
            {"isNeonatal": "0", "isAdult": "1", "ageInDays": None, "ageInYears2": 50, "ageInMonthsByYear": 600},
        )
        self.assertIs(type(stripped["ageInMonthsByYear"]), int)


class FixedPointNeverDropsOnStaleDataTests(unittest.TestCase):
    """digitva-68b7u: JavaRosa reads a hidden node as blank and drops only
    what is hidden at the fixed point. Id10077 "yes" -> "less" -> "no" leaves
    Id10077_a "less" in the answers; judged on that stale value in one pass,
    Id10296 ("not less") and everything reading it would be lost."""

    # A woman of 26 (pregnancy_women reads isAdult and Id10019).
    _WOMAN = {"Id10013": "yes", "Id10019": "female", "Id10020": "yes",
              "Id10021": "1998-06-01", "Id10022": "no", "Id10024": "2024",
              "age_group": "adult", "age_adult": 26}
    _STALE_INJURY = {"Id10077": "no", "Id10077_a": "less", "Id10077_b": "yes"}

    def test_keeps_the_answers_the_stale_hidden_answer_would_hide(self):
        answers = {**self._WOMAN, **self._STALE_INJURY,
                   "Id10296": "yes", "Id10302": "no", "Id10305": "yes"}
        stripped, removed = strip_irrelevant_answers(answers, now=NOW)
        self.assertEqual(removed, {"Id10077_a", "Id10077_b"})
        self.assertEqual(
            {k: stripped[k] for k in ("Id10296", "Id10302", "Id10305")},
            {"Id10296": "yes", "Id10302": "no", "Id10305": "yes"},
        )
        # Only the stale answers themselves are reported as sent while hidden.
        reported = {e["question"] for e in derive_validation_errors(answers, now=NOW) if e["rule"] == "relevant"}
        self.assertEqual(reported, {"Id10077_a", "Id10077_b"})

    def test_keeps_a_two_level_chain_behind_the_stale_answer(self):
        answers = {**self._WOMAN, **self._STALE_INJURY,
                   "Id10296": "yes", "Id10302": "yes", "Id10303": 4, "Id10305": "no"}
        stripped, removed = strip_irrelevant_answers(answers, now=NOW)
        self.assertEqual(removed, {"Id10077_a", "Id10077_b"})
        self.assertEqual((stripped["Id10296"], stripped["Id10302"], stripped["Id10303"]), ("yes", "yes", 4))

    def test_still_drops_a_chain_that_is_really_hidden(self):
        # Id10296 "no" hides Id10302, whose stale "yes" must not keep Id10303.
        answers = {**self._WOMAN, "Id10077": "no", "Id10296": "no", "Id10302": "yes", "Id10303": 4}
        stripped, removed = strip_irrelevant_answers(answers, now=NOW)
        self.assertEqual(removed, {"Id10302", "Id10303"})
        self.assertEqual(stripped["Id10296"], "no")
        self.assertNotIn("Id10302", stripped)
        self.assertNotIn("Id10303", stripped)


class HiddenAnswerStripCorpusTests(unittest.TestCase):
    """The shared corpus the phone (Jest) and the engine (vitest) also check:
    every layer must keep exactly the same answers (digitva-68b7u)."""

    _CORPUS = Path(__file__).resolve().parents[2] / "vendor/who-va-2022/tests/fixtures/hidden-answer-strip-corpus.json"

    def test_the_server_keeps_what_the_corpus_says(self):
        from unittest import mock

        from app.services import web_form_relevance_service as relevance

        corpus = json.loads(self._CORPUS.read_text())
        now = datetime.fromisoformat(corpus["now"].replace("Z", "+00:00"))
        self.assertGreaterEqual(len(corpus["cases"]), 10)
        for case in corpus["cases"]:
            with self.subTest(case=case["name"]):
                if "instrument" in case:
                    rules = relevance._build_rules(case["instrument"])
                    with mock.patch.object(relevance, "_rules_for", lambda _version: rules), \
                            self.assertLogs(relevance.log, level="WARNING"):
                        kept, _ = strip_irrelevant_answers(case["answers"], now=now)
                else:
                    kept, _ = strip_irrelevant_answers(case["answers"], now=now)
                self.assertEqual(sorted(name for name in case["answers"] if name in kept), case["kept"])


class DeriveValidationErrorsTests(unittest.TestCase):
    def test_no_disagreement_on_a_clean_submission(self):
        data = {"Id10013": "yes", "Id10019": "female", "finalAgeInYears": "62", "narr_language": "english"}
        self.assertEqual(derive_validation_errors(data, now=NOW), [])

    def test_a_hidden_answer_does_not_decide_what_else_is_judged_relevant(self):
        # Id10077 changed from "yes" to "dk" hides Id10077_a; its stale "less"
        # must not make the illness history read as answered-while-hidden.
        clean = {"Id10013": "yes", "Id10077": "dk", "Id10123": "no"}
        dirty = {**clean, "Id10077_a": "less"}
        entries = derive_validation_errors(dirty, now=NOW)
        self.assertIn({"question": "Id10077_a", "rule": "relevant"}, entries)
        self.assertNotIn({"question": "Id10123", "rule": "relevant"}, entries)
        self.assertEqual(
            [entry for entry in entries if entry["question"] != "Id10077_a"],
            derive_validation_errors(clean, now=NOW),
        )

    def test_a_shown_gate_answer_still_decides_relevance(self):
        answered = {"Id10013": "yes", "Id10077": "yes", "Id10077_a": "less", "Id10123": "no"}
        entries = derive_validation_errors(answered, now=NOW)
        self.assertNotIn({"question": "Id10077_a", "rule": "relevant"}, entries)
        self.assertIn({"question": "Id10123", "rule": "relevant"}, entries)

    def test_constraint_violation_is_reported_without_the_answer_value(self):
        data = {
            "Id10013": "yes",
            "Id10020": "yes",
            "Id10021": "2099-01-01",  # violates ". <= today()"
        }
        entries = derive_validation_errors(data, now=NOW)
        self.assertIn({"question": "Id10021", "rule": "constraint"}, entries)
        self.assertNotIn("2099-01-01", str(entries))

    def test_registration_date_before_death_or_in_the_future_is_reported(self):
        # Owner rule 2026-10-24 (digitva-y5te). The server records the
        # disagreement (it never refuses), so a stale client shows up here.
        base = {
            "Id10013": "yes", "Id10069_a": "yes", "Id10071_check": "yes",
            "Id10020": "no", "Id10022": "yes", "Id10023_b": "2024-05-10",
        }
        flagged = {"question": "Id10071", "rule": "constraint"}
        self.assertIn(flagged, derive_validation_errors({**base, "Id10071": "2024-05-09"}, now=NOW))
        self.assertIn(flagged, derive_validation_errors({**base, "Id10071": "2024-06-16"}, now=NOW))
        self.assertNotIn(flagged, derive_validation_errors({**base, "Id10071": "2024-05-10"}, now=NOW))
        year_only = {**base, "Id10022": "no", "Id10024": "2024-01-01"}
        self.assertIn(flagged, derive_validation_errors({**year_only, "Id10071": "2023-12-31"}, now=NOW))
        self.assertNotIn(flagged, derive_validation_errors({**year_only, "Id10071": "2024-01-02"}, now=NOW))

    def test_death_before_birth_is_reported(self):
        # Owner rule 2026-10-24 (digitva-08bj): year of death >= year of birth
        # (same year valid); exact death date >= a partial birth date.
        base = {"Id10013": "yes", "Id10020": "yes", "Id10021": "2020-06-15", "Id10022": "no"}
        year = {"question": "Id10024", "rule": "constraint"}
        self.assertIn(year, derive_validation_errors({**base, "Id10024": "2019-01-01"}, now=NOW))
        self.assertNotIn(year, derive_validation_errors({**base, "Id10024": "2020-01-01"}, now=NOW))
        self.assertNotIn(year, derive_validation_errors({**base, "Id10024": "2021-01-01"}, now=NOW))
        leap = {**base, "Id10021": "2024-12-31"}
        self.assertNotIn(year, derive_validation_errors({**leap, "Id10024": "2024-01-01"}, now=NOW))
        self.assertIn(year, derive_validation_errors({**leap, "Id10021": "2025-01-01", "Id10024": "2024-01-01"}, now=NOW))
        month = {"Id10013": "yes", "Id10020": "no", "dob_precision": "month_year",
                 "dob_month_year": "2020-06-01", "Id10022": "no"}
        self.assertIn(year, derive_validation_errors({**month, "Id10024": "2019-01-01"}, now=NOW))
        self.assertNotIn(year, derive_validation_errors({**month, "Id10024": "2020-01-01"}, now=NOW))
        by_year = {**month, "dob_precision": "year", "dob_year": "2020-01-01"}
        self.assertIn(year, derive_validation_errors({**by_year, "Id10024": "2019-01-01"}, now=NOW))
        self.assertNotIn(year, derive_validation_errors({**by_year, "Id10024": "2020-01-01"}, now=NOW))
        self.assertNotIn(year, derive_validation_errors({"Id10013": "yes", "Id10020": "no", "Id10022": "no",
                                                         "Id10024": "1990-01-01"}, now=NOW))
        exact = {"question": "Id10023_b", "rule": "constraint"}
        dead = {**month, "Id10022": "yes"}
        self.assertIn(exact, derive_validation_errors({**dead, "Id10023_b": "2020-05-31"}, now=NOW))
        self.assertNotIn(exact, derive_validation_errors({**dead, "Id10023_b": "2020-06-01"}, now=NOW))

    def test_answering_a_question_the_server_considers_irrelevant_is_reported_as_relevant(self):
        # Id10021 (date of birth) is only relevant once Id10020='yes'; here
        # it is answered without that gate.
        data = {"Id10013": "yes", "Id10021": "2020-01-01"}
        entries = derive_validation_errors(data, now=NOW)
        self.assertIn({"question": "Id10021", "rule": "relevant"}, entries)

    def test_a_duration_over_the_age_is_recorded_not_refused(self):
        # digitva-x2qo: the site report's 71-day-old (born 2026-10-01, died
        # 2026-12-11) with fever 59 months. Recorded only; 2 months passes.
        now = datetime(2026, 12, 12, 9, 0, 0, tzinfo=timezone.utc)
        child = {"Id10013": "yes", "Id10020": "yes", "Id10021": "2026-10-01", "Id10022": "yes",
                 "Id10023_a": "2026-12-11", "Id10147": "yes", "Id10148_units": "months"}
        flagged = {"question": "Id10148_c", "rule": "constraint"}
        self.assertIn(flagged, derive_validation_errors({**child, "Id10148_c": 59}, now=now))
        self.assertNotIn(flagged, derive_validation_errors({**child, "Id10148_c": 2}, now=now))
        # Typed age 2 months is checked; with the age unknown the check is skipped.
        typed = {**child, "Id10020": "no", "Id10022": "no", "Id10024": "2026-01-01", "age_group": "child",
                 "age_child_unit": "months", "age_child_months": 2, "Id10148_c": 59}
        self.assertIn(flagged, derive_validation_errors(typed, now=now))
        unknown = {key: value for key, value in typed.items() if key not in ("age_child_unit", "age_child_months")}
        self.assertNotIn(flagged, derive_validation_errors(unknown, now=now))

    def test_never_raises_and_never_leaks_a_value_for_a_large_realistic_submission(self):
        # A submission with nothing filled in beyond consent should not
        # explode walking the ~500-question instrument, and no entry may
        # carry a value under any key other than "question"/"rule".
        entries = derive_validation_errors({"Id10013": "yes"}, now=NOW)
        for entry in entries:
            self.assertEqual(set(entry.keys()), {"question", "rule"})
            self.assertIn(entry["rule"], ("relevant", "constraint"))


if __name__ == "__main__":
    unittest.main()


class EvaluationFailureIsRecordedTests(unittest.TestCase):
    """A failure to evaluate must not read as agreement.

    digitva-cal.2 collects how often the two engines disagree. An empty
    ``validation_err`` means "checked, agreed"; if a crash produced one, the
    data this release exists to gather would be quietly wrong. Review flagged
    the original broad ``except`` that returned ``[]``.
    """

    def test_a_failure_to_apply_calculations_is_recorded_not_swallowed(self):
        import app.services.web_form_relevance_service as svc

        def boom(*_args, **_kwargs):
            raise RuntimeError("evaluator exploded")

        original = svc.apply_calculations
        svc.apply_calculations = boom
        try:
            entries = svc.derive_validation_errors({"Id10019": "female"}, now=NOW)
        finally:
            svc.apply_calculations = original

        self.assertEqual(entries, [{"question": "*", "rule": "evaluation_error"}])

    def test_a_clean_submission_still_records_nothing(self):
        """Present-before-absent: the sentinel must not fire on a healthy path."""
        import app.services.web_form_relevance_service as svc

        entries = svc.derive_validation_errors({"Id10019": "female"}, now=NOW)
        self.assertNotIn(
            {"question": "*", "rule": "evaluation_error"},
            entries,
            "the sentinel fired on a submission that evaluates cleanly",
        )


class InstrumentAssumptionsThisServiceRestsOnTests(unittest.TestCase):
    """Two properties of the instrument that make this service safe today.

    Neither is guaranteed by anything else, and both fail silently if a future
    instrument change breaks them -- which is why they are pinned here rather
    than left as review notes.
    """

    def _questions(self):
        import json
        from pathlib import Path

        path = (
            Path(__file__).resolve().parents[2]
            / "vendor/who-va-2022/src/generated/who-va-2022.server-instrument.json"
        )
        data = json.loads(path.read_text(encoding="utf-8"))
        questions = data.get("questions", data)
        return list(questions.values()) if isinstance(questions, dict) else list(questions)

    def test_no_regex_call_takes_its_pattern_from_an_answer(self):
        """A dynamic regex pattern would put a submitted answer into an
        exception message, and from there into a log -- these are mortality
        records. Every ``regex()`` in the instrument must pass a literal.
        """
        import re

        offenders = []
        for question in self._questions():
            for field in ("relevant", "constraint", "calculation"):
                source = question.get(field)
                source = source.get("source") if isinstance(source, dict) else source
                if not source:
                    continue
                for call in re.findall(r"regex\s*\(([^)]*)\)", str(source)):
                    parts = call.split(",")
                    if len(parts) >= 2 and "${" in parts[1]:
                        offenders.append((question.get("name"), field, str(source)))

        self.assertEqual(
            offenders,
            [],
            "regex() must take a literal pattern; a ${...} pattern can carry a "
            "submitted answer into an exception message and then into a log",
        )

    def test_no_system_control_question_carries_relevance_or_constraint(self):
        """``_NON_ANSWER_CONTROLS_FOR_VALIDATION`` excludes ``system``, which is
        a no-op only while no system-control question has a rule to check. If
        one ever gains a constraint it would go silently unchecked.
        """
        system = [q for q in self._questions() if q.get("control") == "system"]
        self.assertTrue(system, "expected some system-control questions to exist")

        with_rules = [
            q.get("name")
            for q in system
            if q.get("relevant") or q.get("constraint")
        ]
        self.assertEqual(
            with_rules,
            [],
            "a system-control question gained a relevant/constraint rule; the "
            "validation exclusion would now skip it without anyone noticing",
        )
