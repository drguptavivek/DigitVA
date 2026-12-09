"""Regression tests for WHO 2022 age normalization."""

from decimal import Decimal
import unittest

from app.services.who_age_normalization import (
    derive_final_age_in_years,
    normalize_who_2022_age,
)


class WhoAgeNormalizationTests(unittest.TestCase):
    def test_nan_like_values_are_treated_as_missing(self):
        result = normalize_who_2022_age(
            {
                "ageInDays": "NaN",
                "ageInMonths": "nan",
                "ageInYears": float("nan"),
                "finalAgeInYears": Decimal("NaN"),
            }
        )

        self.assertEqual(result.legacy_age_years, 0)
        self.assertIsNone(result.normalized_age_days)
        self.assertIsNone(result.normalized_age_years)
        self.assertIsNone(result.normalized_age_source)


class DeriveFinalAgeInYearsTests(unittest.TestCase):
    """The ND01 finalAgeInYears calculate."""

    def test_age_in_years_wins(self):
        self.assertEqual(derive_final_age_in_years({"ageInYears": "47", "ageInYears2": "50"}), "47")

    def test_age_in_years2_when_age_in_years_is_empty_or_nan(self):
        for empty in ("", "NaN", None, float("nan")):
            with self.subTest(empty=empty):
                self.assertEqual(derive_final_age_in_years({"ageInYears": empty, "ageInYears2": "12"}), "12")

    def test_000_when_both_are_empty_or_absent(self):
        self.assertEqual(derive_final_age_in_years({"ageInYears": "NaN", "ageInYears2": ""}), "000")
        self.assertEqual(derive_final_age_in_years({}), "000")
        self.assertEqual(derive_final_age_in_years(None), "000")


class ManualChildAgeTests(unittest.TestCase):
    """digitva-rdo6: a child entered by hand in days, months or years (the form's age_child_* fields)."""

    def _manual(self, **fields):
        return normalize_who_2022_age({
            "isChild": "1", "ageInDays": "NaN", "ageInMonths": "NaN", "ageInYears": "NaN",
            "ageInYears2": "0", "finalAgeInYears": "0", **fields,
        })

    def test_days(self):
        result = self._manual(age_child_unit="days", age_child_days="45")
        self.assertEqual(result.normalized_age_source, "age_child_days")
        self.assertEqual(result.normalized_age_days, Decimal("45"))

    def test_months(self):
        result = self._manual(age_child_unit="months", age_child_months="5")
        self.assertEqual(result.normalized_age_source, "age_child_months")
        self.assertEqual(result.normalized_age_days, Decimal("5") * Decimal("30.4375"))
        self.assertEqual(result.normalized_age_years, Decimal("5") / Decimal("12"))

    def test_years(self):
        result = self._manual(age_child_unit="years", age_child_years="7", ageInYears2="7", finalAgeInYears="7")
        self.assertEqual(result.normalized_age_source, "age_child_years")
        self.assertEqual(result.normalized_age_days, Decimal("7") * Decimal("365.25"))

    def test_computed_age_from_date_of_birth_still_wins(self):
        result = self._manual(ageInDays="200", age_child_months="5")
        self.assertEqual(result.normalized_age_source, "ageInDays")

    def test_unit_picks_the_field_and_a_stale_answer_in_another_unit_never_wins(self):
        result = self._manual(age_child_unit="months", age_child_days="45", age_child_months="5")
        self.assertEqual(result.normalized_age_source, "age_child_months")
        self.assertEqual(result.normalized_age_days, Decimal("5") * Decimal("30.4375"))


class NeonateGateTests(unittest.TestCase):
    def test_stale_neonate_answer_on_a_child_or_adult_record_is_ignored(self):
        for flags in ({"isChild": "1", "ageInYears": "6"}, {"isAdult": "1", "ageInYears": "40"}):
            with self.subTest(flags=flags):
                result = normalize_who_2022_age({**flags, "isNeonatal": "0", "age_neonate_days": "3"})
                self.assertEqual(result.normalized_age_source, "ageInYears")

    def test_neonate_fields_count_for_a_neonate(self):
        result = normalize_who_2022_age({"isNeonatal": "1", "age_neonate_days": "3"})
        self.assertEqual(result.normalized_age_source, "age_neonate_days")
        self.assertEqual(result.normalized_age_days, Decimal("3"))
        hours = normalize_who_2022_age({"isNeonatal": "1", "age_neonate_hours": "5", "age_neonate_days": "0"})
        self.assertEqual(hours.normalized_age_source, "age_neonate_hours")

    def test_a_payload_without_the_isNeonatal_key_behaves_as_before(self):
        for missing in ({}, {"isNeonatal": ""}, {"isNeonatal": "NaN"}):
            with self.subTest(missing=missing):
                result = normalize_who_2022_age({**missing, "age_neonate_days": "3"})
                self.assertEqual(result.normalized_age_source, "age_neonate_days")
