"""WHO 2022 age normalization helpers shared by sync and analytics."""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
import math


_DAYS_PER_MONTH = Decimal("30.4375")
_DAYS_PER_YEAR = Decimal("365.25")
_TRUE_VALUES = {"1", "1.0", "true", "True"}


@dataclass(frozen=True)
class NormalizedWhoAge:
    """Normalized age selected from WHO 2022 age fields."""

    legacy_age_years: int
    normalized_age_days: Decimal | None
    normalized_age_years: Decimal | None
    normalized_age_source: str | None


def _parse_decimal(value) -> Decimal | None:
    if value is None:
        return None
    if isinstance(value, Decimal):
        if value.is_nan():
            return None
        return value
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        if isinstance(value, float) and math.isnan(value):
            return None
        return Decimal(str(value))

    raw = str(value).strip()
    if not raw:
        return None
    try:
        parsed = Decimal(raw)
    except InvalidOperation:
        return None
    if parsed.is_nan():
        return None
    return parsed


def derive_final_age_in_years(payload: dict | None) -> str:
    """The ND01 ``finalAgeInYears`` calculate: ``ageInYears``, else
    ``ageInYears2``, else ``"000"`` when both are empty or NaN.

    The WHO workbook behind the web and app forms lacks this calculate (only
    the ND01 site workbook has it), so the server applies the same rule to
    those payloads. Returns the string an ODK calculate would store.
    """
    payload = payload or {}
    for key in ("ageInYears", "ageInYears2"):
        value = payload.get(key)
        if value is None or isinstance(value, bool):
            continue
        if str(value).strip() in ("", "NaN", "nan"):
            continue
        return str(value)
    return "000"


def _flag_is_true(value) -> bool:
    return str(value).strip() in _TRUE_VALUES


def normalize_who_2022_age(va_submission: dict | None) -> NormalizedWhoAge:
    """Choose one WHO 2022 age source using policy precedence."""
    payload = va_submission or {}

    age_neonate_hours = _parse_decimal(payload.get("age_neonate_hours"))
    age_neonate_days = _parse_decimal(payload.get("age_neonate_days"))
    age_in_days = _parse_decimal(payload.get("ageInDays"))
    age_in_months = _parse_decimal(payload.get("ageInMonths"))
    age_in_years = _parse_decimal(payload.get("ageInYears"))
    age_in_years2 = _parse_decimal(payload.get("ageInYears2"))
    age_child_days = _parse_decimal(payload.get("age_child_days"))
    age_child_months = _parse_decimal(payload.get("age_child_months"))
    age_child_years = _parse_decimal(payload.get("age_child_years"))
    final_age_years = _parse_decimal(payload.get("finalAgeInYears"))

    normalized_age_source = None
    # The neonate fields count only for a neonate record (the form's isNeonatal); a stale answer left after the
    # interviewer changed the age group must not make a child or adult a neonate.
    # A payload without the key (older forms, site variants, web intake) is not excluded.
    neonatal_flag = payload.get("isNeonatal")
    flag_missing = neonatal_flag is None or str(neonatal_flag).strip().lower() in ("", "nan", "none")
    is_neonatal = flag_missing or _flag_is_true(neonatal_flag)
    # The child field is the one the interviewer's unit chose; a stale answer in another unit never wins. With no
    # unit recorded, the first one present is used.
    child_unit = str(payload.get("age_child_unit") or "").strip().lower()
    child_fields = {"days": age_child_days, "months": age_child_months, "years": age_child_years}
    if child_unit in child_fields:
        child_unit_candidates = [child_unit]
    else:
        child_unit_candidates = list(child_fields)
    child_unit_used = next((unit for unit in child_unit_candidates if child_fields[unit] is not None), None)
    if is_neonatal and age_neonate_hours is not None:
        normalized_age_source = "age_neonate_hours"
    elif is_neonatal and age_neonate_days is not None:
        normalized_age_source = "age_neonate_days"
    elif _flag_is_true(payload.get("isNeonatal")) and age_in_days is not None:
        normalized_age_source = "ageInDays"
    elif _flag_is_true(payload.get("isChild")) and age_in_days is not None:
        normalized_age_source = "ageInDays"
    elif _flag_is_true(payload.get("isChild")) and age_in_months is not None:
        normalized_age_source = "ageInMonths"
    elif _flag_is_true(payload.get("isChild")) and age_in_years is not None:
        normalized_age_source = "ageInYears"
    # A child entered by hand leaves the computed ageIn* fields empty and ageInYears2 holds 0 (digitva-rdo6).
    elif _flag_is_true(payload.get("isChild")) and child_unit_used is not None:
        normalized_age_source = f"age_child_{child_unit_used}"
    elif _flag_is_true(payload.get("isChild")) and age_in_years2 is not None:
        normalized_age_source = "ageInYears2"
    elif _flag_is_true(payload.get("isChild")) and final_age_years is not None:
        normalized_age_source = "finalAgeInYears"
    elif _flag_is_true(payload.get("isAdult")) and age_in_years is not None:
        normalized_age_source = "ageInYears"
    elif _flag_is_true(payload.get("isAdult")) and age_in_years2 is not None:
        normalized_age_source = "ageInYears2"
    elif _flag_is_true(payload.get("isAdult")) and final_age_years is not None:
        normalized_age_source = "finalAgeInYears"
    elif age_in_years is not None:
        normalized_age_source = "ageInYears"
    elif age_in_days is not None:
        normalized_age_source = "ageInDays"
    elif age_in_months is not None:
        normalized_age_source = "ageInMonths"
    elif age_in_years2 is not None:
        normalized_age_source = "ageInYears2"
    elif final_age_years is not None:
        normalized_age_source = "finalAgeInYears"

    normalized_age_days = None
    normalized_age_years = None
    if normalized_age_source == "age_neonate_hours":
        normalized_age_days = Decimal("0")
        normalized_age_years = Decimal("0")
    elif normalized_age_source == "age_neonate_days":
        normalized_age_days = age_neonate_days
        normalized_age_years = age_neonate_days / _DAYS_PER_YEAR
    elif normalized_age_source == "age_child_days":
        normalized_age_days = age_child_days
        normalized_age_years = age_child_days / _DAYS_PER_YEAR
    elif normalized_age_source == "age_child_months":
        normalized_age_days = age_child_months * _DAYS_PER_MONTH
        normalized_age_years = age_child_months / Decimal("12")
    elif normalized_age_source == "age_child_years":
        normalized_age_days = age_child_years * _DAYS_PER_YEAR
        normalized_age_years = age_child_years
    elif normalized_age_source == "ageInDays":
        normalized_age_days = age_in_days
        normalized_age_years = age_in_days / _DAYS_PER_YEAR
    elif normalized_age_source == "ageInMonths":
        normalized_age_days = age_in_months * _DAYS_PER_MONTH
        normalized_age_years = age_in_months / Decimal("12")
    elif normalized_age_source == "ageInYears":
        normalized_age_days = age_in_years * _DAYS_PER_YEAR
        normalized_age_years = age_in_years
    elif normalized_age_source == "ageInYears2":
        normalized_age_days = age_in_years2 * _DAYS_PER_YEAR
        normalized_age_years = age_in_years2
    elif normalized_age_source == "finalAgeInYears":
        normalized_age_days = final_age_years * _DAYS_PER_YEAR
        normalized_age_years = final_age_years

    legacy_age_years = int(final_age_years) if final_age_years is not None else 0
    return NormalizedWhoAge(
        legacy_age_years=legacy_age_years,
        normalized_age_days=normalized_age_days,
        normalized_age_years=normalized_age_years,
        normalized_age_source=normalized_age_source,
    )
