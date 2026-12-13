"""Web-only rules the ODK parity tests must not expect on the ODK form.

digitva-x2qo (docs/policy/digitva-who-form-overrides.md, "Duration cannot
exceed the age at death"): vendor/who-va-2022/src/instrument.ts adds the
duration-not-over-age check to DigitVA capture only. It is composed as
``(<field's own constraint>) and (<check>)``, or the bare check when the field
had none, and every check reads ``digitva_age_days_max``.
"""

AGE_DAYS_MAX = "digitva_age_days_max"


def without_web_only_age_check(source: str | None) -> str | None:
    """The constraint the ODK form carries for a web constraint ``source``.

    Splits at the first ``") and ("``. A field's own constraint containing
    that text would be cut short, and the parity test comparing it with the
    ODK row would then fail loudly rather than pass wrongly.
    """
    if not source or AGE_DAYS_MAX not in source:
        return source
    if source.startswith("(") and ") and (" in source:
        base = source[1:source.index(") and (")]
        if AGE_DAYS_MAX not in base:
            return base
    return None
