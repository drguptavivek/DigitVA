"""digitva-wo5e: SmartVA input for a manually entered neonate or child. The typed days fill ageInDays (SmartVA reads it
first among the day columns); months and years stay blank for SmartVA's own conversion. SmartVA input only."""

import pandas as pd
from unittest import TestCase

from app.utils.va_smartva.va_smartva_02_prepdata import _clean_payload_for_smartva


def _row(**fields):
    base = {"ageInDays": "NaN", "ageInYears": "NaN", "ageInYears2": "NaN", "finalAgeInYears": "000"}
    return _clean_payload_for_smartva({**base, **fields}, va_sid="sid-1")


def _agedays(row):
    from smartva.who_prep import WHOPrep

    frame = pd.DataFrame([row])
    WHOPrep.__new__(WHOPrep).calculate_age(frame)
    return int(frame["agedays"].iloc[0])


class SmartVaManualYoungAgeTests(TestCase):
    def test_neonate_days_keep_age_in_days_blank_and_smartva_reads_the_days(self):
        row = _row(isNeonatal="1", age_group="neonate", age_neonate_days="3")
        self.assertEqual(row["ageInDays"], "")
        self.assertEqual(row["age_neonate_days"], "3")

    def test_child_in_days_keeps_age_in_days_blank(self):
        row = _row(age_group="child", age_child_unit="days", age_child_days="45")
        self.assertEqual(row["ageInDays"], "")
        self.assertEqual(row["age_child_days"], "45")

    def test_child_in_months_or_years_stays_blank_and_smartva_converts(self):
        months = _row(age_group="child", age_child_unit="months", age_child_months="5")
        self.assertEqual(months["ageInDays"], "")
        self.assertEqual(_agedays(months), 150)
        years = _row(age_group="child", age_child_unit="years", age_child_years="7")
        self.assertEqual(years["ageInDays"], "")

    def test_adult_without_age_in_days_still_gets_it_from_final_age(self):
        row = _row(finalAgeInYears="40", ageInYears="40")
        self.assertEqual(row["ageInDays"], "14600")
