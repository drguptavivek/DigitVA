"""Find and show cases by case number (docs/policy/case-numbers.md, bead digitva-awv5d).

Search: ``parse`` reads what a person typed; ``submission_condition`` and
``register_condition`` turn it into a SQL predicate that a search box ORs
into its own text search. The predicate is always ANDed onto the caller's
already-scoped query (the grants, through ``app.services.authz`` in each
list), so a number outside the caller's reach and a number that does not
exist give the same empty answer; nothing is looked up beforehand.

Accepted (case, spaces, extra zeros and spaces around the dash ignored):
``XMP001-000123``, ``xmp001 123``, ``000123`` / ``123`` (every project in
scope), ``XMP001-000123/2`` and ``/1``, a phone alias ``K4821-003`` /
``K4821-3``, an old id ``XM01-000045`` (``map_case_number_aliases``).

Display: ``case_label`` gives ``XMP001-000123``, ``XMP001-000123/2`` from the
second interview, and `` [K4821-003]`` after it for a phone alias.
``submission_case_fields`` / ``death_case_fields`` load the three additive
API fields (``case_number``, ``interview_seq``, ``phone_alias``) for a page
in one query.
"""
import re
from typing import NamedTuple

import sqlalchemy as sa

from app import db
from app.models import VaDeathRegister, VaProjectMaster, VaSubmissions
from app.models.map_case_number_aliases import MapCaseNumberAlias

_PREFIX = r"([A-Z][A-Z0-9_]{0,31})"
_DIGITS = r"0*([0-9]{1,9})"
_SEQ = r"(?:\s*/\s*([0-9]{1,4}))?"
_WITH_PREFIX_RE = re.compile(rf"^{_PREFIX}(?:\s*-\s*|\s+){_DIGITS}{_SEQ}$")
_BARE_RE = re.compile(rf"^{_DIGITS}{_SEQ}$")


class CaseQuery(NamedTuple):
    prefix: str | None
    number: int
    seq: int | None


def parse(text: str | None) -> CaseQuery | None:
    """What *text* names, or None when it is not a case number (a name search)."""
    text = (text or "").strip().upper()
    match = _WITH_PREFIX_RE.match(text)
    if match:
        prefix, number, seq = match.groups()
    else:
        match = _BARE_RE.match(text)
        if not match:
            return None
        prefix, (number, seq) = None, match.groups()
    return CaseQuery(prefix, int(number), int(seq) if seq else None)


def _case_numbers(q: CaseQuery) -> list[str]:
    return [f"{q.prefix}-{q.number:06d}"]


def _alias_candidates(q: CaseQuery) -> list[str]:
    """Old ids and case numbers carry 6 digits, phone aliases at least 3."""
    return sorted({f"{q.prefix}-{q.number:06d}", f"{q.prefix}-{q.number:03d}"})


def _aliased_numbers(candidates: list[str]):
    """The register numbers (``unique_id``) of the cases these labels name."""
    by_alias = sa.select(MapCaseNumberAlias.death_id).where(
        MapCaseNumberAlias.alias.in_(candidates), MapCaseNumberAlias.death_id.is_not(None)
    )
    # correlate(None): the outer query may join the register (exports) itself.
    return sa.select(VaDeathRegister.unique_id).where(
        sa.or_(VaDeathRegister.phone_alias.in_(candidates), VaDeathRegister.death_id.in_(by_alias))
    ).correlate(None)


def submission_condition(text: str | None):
    """A predicate on ``VaSubmissions`` for the interviews *text* names, or
    None when *text* is not a case number. ``/n`` keeps the n-th interview."""
    q = parse(text)
    if q is None:
        return None
    if q.prefix is None:
        # Every project's number with these digits; the caller's scope narrows it.
        condition = VaSubmissions.case_number.in_(
            sa.select(VaProjectMaster.project_id + f"-{q.number:06d}").correlate(None)
        )
    else:
        candidates = _alias_candidates(q)
        condition = sa.or_(
            VaSubmissions.case_number.in_(_case_numbers(q)),
            VaSubmissions.case_number.in_(_aliased_numbers(candidates)),
            VaSubmissions.va_sid.in_(
                sa.select(MapCaseNumberAlias.va_sid).where(
                    MapCaseNumberAlias.alias.in_(candidates), MapCaseNumberAlias.va_sid.is_not(None)
                )
            ),
        )
    if q.seq is not None:
        condition = sa.and_(condition, VaSubmissions.interview_seq == q.seq)
    return condition


def register_condition(text: str | None):
    """A predicate on ``VaDeathRegister`` for the cases *text* names, or None.
    A register row is a case, so ``/n`` finds the case."""
    q = parse(text)
    if q is None:
        return None
    if q.prefix is None:
        return VaDeathRegister.death_number == q.number
    candidates = _alias_candidates(q)
    return sa.or_(
        VaDeathRegister.unique_id.in_(_case_numbers(q)),
        VaDeathRegister.phone_alias.in_(candidates),
        VaDeathRegister.death_id.in_(
            sa.select(MapCaseNumberAlias.death_id).where(MapCaseNumberAlias.alias.in_(candidates))
        ),
    )


def case_label(case_number: str | None, interview_seq: int | None = None,
               phone_alias: str | None = None) -> str | None:
    """``XMP001-000123``, ``XMP001-000123/2`` from the second interview, then
    `` [K4821-003]`` for a phone alias. None without a case number."""
    if not case_number:
        return None
    label = f"{case_number}/{interview_seq}" if interview_seq and interview_seq > 1 else case_number
    return f"{label} [{phone_alias}]" if phone_alias else label


def _fields(case_number, interview_seq, phone_alias) -> dict:
    return {"case_number": case_number, "interview_seq": interview_seq, "phone_alias": phone_alias}


def submission_case_fields(va_sids) -> dict[str, dict]:
    """``{va_sid: {case_number, interview_seq, phone_alias}}`` for a page of
    interviews, one query (the case's register row by its unique number)."""
    va_sids = list({sid for sid in va_sids if sid})
    if not va_sids:
        return {}
    rows = db.session.execute(
        sa.select(VaSubmissions.va_sid, VaSubmissions.case_number, VaSubmissions.interview_seq,
                  VaDeathRegister.phone_alias)
        .outerjoin(VaDeathRegister, VaDeathRegister.unique_id == VaSubmissions.case_number)
        .where(VaSubmissions.va_sid.in_(va_sids))
    ).all()
    return {sid: _fields(number, seq, alias) for sid, number, seq, alias in rows}


def case_fields(va_sid) -> dict:
    """``submission_case_fields`` of one interview; nulls when unnumbered."""
    return submission_case_fields([va_sid]).get(va_sid) or _fields(None, None, None)


def death_case_fields(death_ids) -> dict:
    """``{death_id: {case_number, interview_seq, phone_alias}}`` for a page of
    cases, one query: the register's number and its interview's place."""
    death_ids = list({d for d in death_ids if d})
    if not death_ids:
        return {}
    rows = db.session.execute(
        sa.select(VaDeathRegister.death_id, VaDeathRegister.unique_id, VaSubmissions.interview_seq,
                  VaDeathRegister.phone_alias)
        .outerjoin(VaSubmissions, VaSubmissions.va_sid == VaDeathRegister.va_sid)
        .where(VaDeathRegister.death_id.in_(death_ids))
    ).all()
    return {death_id: _fields(number, seq, alias) for death_id, number, seq, alias in rows}


def search_text(fields: dict, old_ids=()) -> str:
    """Words a client-side table search matches a row on (site PI report, web
    dashboards): the label, the number without padding, ``/1`` for a first
    interview, the alias without padding and old ids. A table that filters
    on every word (DataTables) then finds ``xmp001 123`` and ``K4821-3``."""
    number, seq, alias = fields.get("case_number"), fields.get("interview_seq"), fields.get("phone_alias")
    words = []
    if number:
        words += [number, f"{number}/{seq or 1}"]
        prefix, _, digits = number.rpartition("-")
        if digits.isdigit():
            words.append(f"{prefix}-{int(digits)}")
    if alias:
        prefix, _, digits = alias.rpartition("-")
        words += [alias, f"{prefix}-{int(digits)}" if digits.isdigit() else alias]
    return " ".join(dict.fromkeys([*words, *old_ids]))

