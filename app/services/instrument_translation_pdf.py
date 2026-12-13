"""Printable compact questionnaire PDFs for instrument translation review.

Generates two PDF versions per locale using WeasyPrint:

* ``published`` — only human-curated strings (``imported`` / ``edited``)
  currently served to forms, alongside English and a blank Corrections column.
* ``review`` — English, Published, Awaiting Approval (machine drafts,
  linguistic-validation proposed fixes, and for admins/CLI only, pending
  district-staff suggestions), and Corrections.

Questions follow clinical review order:
Part I (WHO 2022 VA Base) -> Part II (Social Autopsy) -> Part III (DigitVA
Layers: Narration/NQA, DORIS/COD, DigitVA Core, Equity, ABHA, Medical Records &
Death Summary). Each question renders compactly with its ID, bold question
text, non-bold hint, a 4-column option grid (2 English/Translation pairs per
row), validation constraint messages, optional guidance notes, and color-coded
audit/QA issue highlights.
"""

from __future__ import annotations

import gc
import json
import logging
import re
import threading
from collections import OrderedDict
from dataclasses import dataclass
from dataclasses import field as dataclass_field
from datetime import UTC, datetime
from functools import lru_cache
from pathlib import Path

import sqlalchemy as sa
from flask import render_template

from app import db
from app.models.map_instrument_translation_suggestions import (
    SUGGESTION_PENDING,
    MapInstrumentTranslationSuggestions,
)
from app.models.mas_instrument_locales import (
    FIELD_CONSTRAINT_MESSAGE,
    FIELD_GUIDANCE,
    FIELD_HINT,
    FIELD_LABEL,
    ITEM_KIND_CHOICE,
    ITEM_KIND_QUESTION,
    SOURCE_EDITED,
    SOURCE_IMPORTED,
    SOURCE_MACHINE,
    MapInstrumentTranslations,
    MasInstrumentLocales,
)
from app.services.instrument_translation_service import (
    BASE_LOCALE,
    InstrumentTranslationError,
    InvalidTranslationText,
    _generated_questions,
    _layer_group_data,
    get_locale,
    reference_items,
    validate_translation_text,
)
from app.services.machine_translation_service import script_ok

log = logging.getLogger(__name__)

REPO_ROOT = Path(__file__).resolve().parents[2]
COMPOSED_INSTRUMENT_PATH = REPO_ROOT / "app/data/who-va-2022.composed.json"
LINGUISTIC_VALIDATION_DIR = REPO_ROOT / "resource/linguistic_validation_2026_12_12"
PROVENANCE_PATH = LINGUISTIC_VALIDATION_DIR / "provenance.json"
SITE_CORRECTIONS_PATH = (
    REPO_ROOT / "resource/translation_review_2026_12_08/site_translation_corrections_2026-12-08.json"
)

PDF_VERSIONS = ("published", "review")
PDF_ORIENTATIONS = ("auto", "portrait", "landscape")
PDF_SECTIONS = ("all", "who", "social_autopsy", "digitva_layers")
RTL_LOCALES = frozenset({"ar", "dv", "he", "ur", "fa"})
HUMAN_SOURCES = frozenset({SOURCE_IMPORTED, SOURCE_EDITED})


def is_rtl_locale(locale_code: str | None) -> bool:
    """Return True when *locale_code* (ignoring subtags) is right-to-left."""
    return (locale_code or "").strip().split("-")[0].lower() in RTL_LOCALES

ENGLISH_COPY_MIN_CHARS = 12
_LOCALE_CODE_RE = re.compile(r"^[A-Za-z0-9_-]{1,16}$")
_SPAN_OPEN_RE = re.compile(r"<span\b[^>]*>", re.IGNORECASE)
_SPAN_CLOSE_RE = re.compile(r"</span>", re.IGNORECASE)
_REFERENCE_RE = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_.\-]*)\}")
_LABEL_CODE_PREFIX_RE = re.compile(r"^\((?P<code>\w+)\)")
_SHOWN_CODE_LIKE_RE = re.compile(r"^[Ii][Dd]\d")
_WIKI_EDIT_RE = re.compile(r"\[(?:ସମ୍ପାଦନା|edit|संपादित करें|தொகு|సవరించు|തിരുത്തുക|সম্পাদনা|સંપાદિત કરો|ಸಂಪಾದಿಸಿ)\]", re.IGNORECASE)
_NATURAL_NUM_RE = re.compile(r"(\d+)")

# Explicit Part III ordering requested for DigitVA layers.
_LAYER_SUBGROUPS: tuple[tuple[str, str, frozenset[str]], ...] = (
    ("narration_language", "Narrative QA & Narration Language", frozenset({"narration_language"})),
    ("doris_support_whova_2022", "DORIS / Cause of Death (COD) Support", frozenset({"doris_support_whova_2022"})),
    ("digitva_core", "DigitVA Core (Consent & Visit Outcome)", frozenset({"digitva_core"})),
    ("equity", "Equity & Vulnerability", frozenset({"equity"})),
    ("abha", "ABHA (National Health ID)", frozenset({"abha"})),
    ("medical_records", "Medical Records & Death Summary", frozenset({"medical_records", "death_summary"})),
)

_HIGH_SEVERITIES = frozenset({"CRITICAL_SEMANTIC", "MECHANICAL_DEFECT"})
_MEDIUM_SEVERITIES = frozenset({"CLINICAL_VA_CONTEXT", "GLOSSARY_REGISTER"})
_ISSUE_SEVERITIES = frozenset({"high", "medium", "draft", "missing"})
_SEVERITY_RANK = {"high": 4, "medium": 3, "draft": 2, "missing": 1, None: 0}
_PDF_CACHE_MAX = 8
_PDF_CACHE: OrderedDict[tuple, tuple[bytes, dict]] = OrderedDict()
_PDF_CACHE_LOCK = threading.Lock()
_PDF_RENDER_LOCK = threading.Lock()


def _css_safe(text: str | None) -> str:
    """Strip control chars, quotes, escapes, and markup unsafe inside CSS strings."""
    return re.sub(r'[\x00-\x1f\x7f"\\<>&\']', " ", text or "").strip()


def _ws_norm(text: str | None) -> str:
    return " ".join((text or "").split())


def _natural_key(name: str) -> tuple:
    return tuple(int(part) if part.isdigit() else part.lower() for part in _NATURAL_NUM_RE.split(name))


def _display_text(text: str | None) -> str:
    """Strip harmless <span ...></span> wrappers so raw markup never prints."""
    if not text:
        return ""
    cleaned = _SPAN_OPEN_RE.sub("", text)
    cleaned = _SPAN_CLOSE_RE.sub("", cleaned)
    return cleaned.strip()


def pdf_filename(instrument_code: str, locale_code: str, version: str = "published") -> str:
    """Sanitized download filename, e.g. ``WHO_2022_VA-ta-published.pdf``."""
    safe = re.sub(r"[^A-Za-z0-9_-]", "_", f"{instrument_code}-{locale_code}-{version}")
    return f"{safe}.pdf"


@lru_cache(maxsize=2)
def _load_composed_cached(path: str) -> dict:
    p = Path(path)
    if not p.exists():
        raise InstrumentTranslationError(
            f"{p} does not exist; composed instrument JSON is required for PDF layout."
        )
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise InstrumentTranslationError(f"{p.name} could not be read: {exc}") from exc


def _load_json_if_present(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (OSError, ValueError) as exc:
        log.warning("Could not read audit file %s: %s", path.name, exc)
        return []


@dataclass(frozen=True)
class AuditRecord:
    source: str
    severity: str
    defect: str
    expected_now: str
    proposed: str


def _audit_file_mtimes(locale_code: str) -> tuple[int, int, int]:
    if not _LOCALE_CODE_RE.fullmatch(locale_code):
        return (0, 0, 0)
    paths = (
        LINGUISTIC_VALIDATION_DIR / f"{locale_code}_human_corrections.json",
        SITE_CORRECTIONS_PATH,
        LINGUISTIC_VALIDATION_DIR / f"{locale_code}_machine_fixes.json",
    )
    return tuple(p.stat().st_mtime_ns if p.is_file() else 0 for p in paths)


@lru_cache(maxsize=16)
def _load_audit_indexes_cached(
    locale_code: str, _mtimes: tuple[int, int, int]
) -> tuple[dict[tuple[str, str, str], list[AuditRecord]], dict[tuple[str, str, str], list[AuditRecord]]]:
    """Cached loader for ``(human_audits, machine_audits)`` keyed by locale and mtimes."""
    human_audits: dict[tuple[str, str, str], list[AuditRecord]] = {}
    machine_audits: dict[tuple[str, str, str], list[AuditRecord]] = {}
    if not _LOCALE_CODE_RE.fullmatch(locale_code):
        return human_audits, machine_audits

    for row in _load_json_if_present(LINGUISTIC_VALIDATION_DIR / f"{locale_code}_human_corrections.json"):
        key = (row.get("item_kind", ""), row.get("item_key", ""), row.get("field", ""))
        if all(key):
            human_audits.setdefault(key, []).append(
                AuditRecord(
                    source="linguistic_validation_human",
                    severity=row.get("severity") or "GLOSSARY_REGISTER",
                    defect=row.get("defect") or "",
                    expected_now=row.get("db_now") or "",
                    proposed=row.get("proposed") or "",
                )
            )

    for row in _load_json_if_present(SITE_CORRECTIONS_PATH):
        if row.get("locale") != locale_code:
            continue
        key = (row.get("item_kind", ""), row.get("item_key", ""), row.get("field", ""))
        if all(key):
            human_audits.setdefault(key, []).append(
                AuditRecord(
                    source="site_correction",
                    severity="CLINICAL_VA_CONTEXT",
                    defect=row.get("defect") or "",
                    expected_now=row.get("db_now") or "",
                    proposed=row.get("proposed") or "",
                )
            )

    for row in _load_json_if_present(LINGUISTIC_VALIDATION_DIR / f"{locale_code}_machine_fixes.json"):
        key = (row.get("item_kind", ""), row.get("item_key", ""), row.get("field", ""))
        if all(key):
            machine_audits.setdefault(key, []).append(
                AuditRecord(
                    source="linguistic_validation_machine",
                    severity=row.get("severity") or "GLOSSARY_REGISTER",
                    defect=row.get("defect") or "",
                    expected_now=row.get("old_text") or "",
                    proposed=row.get("new_text") or "",
                )
            )

    return human_audits, machine_audits


def _load_audit_indexes(locale_code: str) -> tuple[dict[tuple[str, str, str], list[AuditRecord]], dict[tuple[str, str, str], list[AuditRecord]]]:
    """Return ``(human_audits, machine_audits)`` keyed by ``(item_kind, item_key, field)``."""
    return _load_audit_indexes_cached(locale_code, _audit_file_mtimes(locale_code))


@lru_cache(maxsize=4)
def _load_provenance_cached(_mtime: int) -> dict[str, dict]:
    if not PROVENANCE_PATH.is_file():
        return {}
    try:
        data = json.loads(PROVENANCE_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError) as exc:
        log.warning("Could not read %s: %s", PROVENANCE_PATH.name, exc)
        return {}


def load_locale_provenance(locale_code: str) -> dict:
    """Return machine-draft & 4-stage validation provenance metadata for *locale_code*."""
    clean = (locale_code or "").strip()
    if not clean or not _LOCALE_CODE_RE.fullmatch(clean):
        return {}
    mtime = PROVENANCE_PATH.stat().st_mtime_ns if PROVENANCE_PATH.is_file() else 0
    entry = _load_provenance_cached(mtime).get(clean)
    return dict(entry) if isinstance(entry, dict) else {}


@dataclass
class FieldRender:
    english: str = ""
    published: str | None = None
    machine: str | None = None
    awaiting: str | None = None
    awaiting_badge: str | None = None
    awaiting_source: str | None = None
    has_machine: bool = False
    published_severity: str | None = None  # "high" | "medium" | "draft" | "missing" | None
    published_issues: list[str] = dataclass_field(default_factory=list)
    awaiting_severity: str | None = None  # "high" | "medium" | "fix" | "draft" | "missing" | None
    awaiting_issues: list[str] = dataclass_field(default_factory=list)
    severity: str | None = None  # worst overall issue severity (excluding "fix")
    issues: list[str] = dataclass_field(default_factory=list)


@dataclass
class OptionRender:
    value: str
    english: str
    show_code: bool = True
    published: str | None = None
    has_machine: bool = False
    awaiting: str | None = None
    awaiting_badge: str | None = None
    awaiting_source: str | None = None
    published_severity: str | None = None
    published_issues: list[str] = dataclass_field(default_factory=list)
    awaiting_severity: str | None = None
    awaiting_issues: list[str] = dataclass_field(default_factory=list)
    severity: str | None = None
    issues: list[str] = dataclass_field(default_factory=list)


@dataclass
class QuestionBlock:
    item_key: str
    is_section: bool = False
    is_choice_list: bool = False
    section_path: tuple[str, ...] = ()
    extensions: tuple[str, ...] = ()
    list_name: str | None = None
    is_repeat_list: bool = False
    label: FieldRender | None = None
    hint: FieldRender | None = None
    constraint_message: FieldRender | None = None
    guidance: FieldRender | None = None
    option_pairs: list[tuple[OptionRender, OptionRender | None]] = dataclass_field(default_factory=list)
    option_count: int = 0
    has_issue: bool = False
    has_awaiting: bool = False
    max_severity: str | None = None


@dataclass
class SectionGroup:
    code: str
    title: str
    subtitle: str = ""
    blocks: list[QuestionBlock] = dataclass_field(default_factory=list)


@dataclass
class PartGroup:
    code: str
    title: str
    subtitle: str
    sections: list[SectionGroup] = dataclass_field(default_factory=list)


def _worst_severity(current: str | None, candidate: str | None) -> str | None:
    return candidate if _SEVERITY_RANK.get(candidate, 0) > _SEVERITY_RANK.get(current, 0) else current


# Validation audits cite the reviewer prompt's internal rule numbers
# ("(`Rule #88`)", "per owner rule #18.", "Rules #18/#21:", "(#18/#19/#21)",
# "(Section 6.1 rule)"); reviewers never see those rules, so the references are
# dropped from what they read. A closing bracket goes only with its own opening one.
_RULE_NUMS = r"#\s*\d+(?:\.\d+)?(?:\s*/\s*#?\d+(?:\.\d+)?)*"
_RULE_REF_RE = re.compile(
    r"\s*(\()?(?:\b(?:per\s+owner|per|see|under|by)\s+)?`?"
    r"(?:\b(?:rules?|polic(?:y|ies))\s*" + _RULE_NUMS + r"|section\s+\d+(?:\.\d+)*\s+rule|(?<=\()" + _RULE_NUMS + r")"
    r"`?(?(1)\))",
    re.IGNORECASE,
)


def _reviewer_note(text: str | None) -> str:
    text = _RULE_REF_RE.sub("", text or "").replace("`", "")
    text = re.sub(r"\s+([.,;:)])", r"\1", text)
    text = re.sub(r"\(\s*[:;,]\s*", "(", text)
    return text.lstrip(" :;,/.")


# Issue codes from the validation audit and the automated checks, in the
# words a translator or clinician reviewer reads them.
_ISSUE_LABELS = {
    "CRITICAL_SEMANTIC": "Meaning error",
    "MECHANICAL_DEFECT": "Formatting error",
    "CLINICAL_VA_CONTEXT": "Clinical wording",
    "GLOSSARY_REGISTER": "Word choice",
    "PASS_POLISH": "Polish",
    "ENGLISH_COPY": "Still in English",
    "MIXED_SCRIPT": "Wrong script",
    "INVALID_MARKUP_OR_REF": "Broken formatting",
    "MISSING_PLACEHOLDER": "Missing placeholder",
    "ID_MISMATCH": "Wrong question ID",
    "JUNK_ARTIFACT": "Stray markup",
    "REPEATED_DRIFT": "Inconsistent wording",
}
_ISSUE_TAG_RE = re.compile(r"^\[(M:)?([A-Z_]+)\]\s*")


def _plain_issue(msg: str) -> str:
    """``[M:CRITICAL_SEMANTIC] x`` -> ``AI draft · Meaning error: x``."""
    m = _ISSUE_TAG_RE.match(msg)
    if not m:
        return msg
    label = _ISSUE_LABELS.get(m.group(2), m.group(2).replace("_", " ").capitalize())
    if m.group(1):
        label = "AI draft · " + label
    rest = msg[m.end():]
    return f"{label}: {rest}" if rest else label


def _clip_note(text: str, limit: int = 95) -> str:
    norm = _ws_norm(text)
    return norm if len(norm) <= limit else norm[: limit - 1].rstrip() + "…"


def _run_live_qa(
    locale_code: str,
    item_kind: str,
    item_key: str,
    field: str,
    english_raw: str,
    candidate_raw: str,
    drift_variants: int,
    drift_occurrences: int,
) -> list[tuple[str, str]]:
    """Return ``[(severity_tier, message)]`` from automated checks on *candidate_raw*."""
    findings: list[tuple[str, str]] = []
    en_plain = _display_text(english_raw)
    cand_plain = _display_text(candidate_raw)

    if len(en_plain) > ENGLISH_COPY_MIN_CHARS and _ws_norm(cand_plain) == _ws_norm(en_plain):
        findings.append(("medium", "[ENGLISH_COPY] Identical to English text"))

    if not script_ok(locale_code, candidate_raw):
        findings.append(("high", "[MIXED_SCRIPT] Contains characters from another Indic script"))

    try:
        validate_translation_text(candidate_raw, english_raw)
    except InvalidTranslationText as exc:
        findings.append(("high", f"[INVALID_MARKUP_OR_REF] {_clip_note(str(exc), 110)}"))

    en_refs = set(_REFERENCE_RE.findall(english_raw))
    cand_refs = set(_REFERENCE_RE.findall(candidate_raw))
    missing_refs = sorted(en_refs - cand_refs)
    if missing_refs:
        findings.append(("high", f"[MISSING_PLACEHOLDER] Missing ${{{', '.join(missing_refs)}}}"))

    if item_kind == ITEM_KIND_QUESTION and field == FIELD_LABEL:
        en_m = _LABEL_CODE_PREFIX_RE.match(en_plain)
        cand_m = _LABEL_CODE_PREFIX_RE.match(cand_plain)
        if en_m and cand_m:
            en_code, shown_code = en_m.group("code"), cand_m.group("code")
            if shown_code != en_code and _SHOWN_CODE_LIKE_RE.match(shown_code):
                findings.append(("high", f"[ID_MISMATCH] Shows ({shown_code}), should be ({en_code})"))

    if _WIKI_EDIT_RE.search(cand_plain) or ("&nbsp;" in cand_plain and "&nbsp;" not in en_plain):
        findings.append(("high", "[JUNK_ARTIFACT] Wiki/HTML artifact present"))

    if drift_variants > 1:
        findings.append(
            ("medium", f"[REPEATED_DRIFT] {drift_variants} different translations across {drift_occurrences} uses")
        )

    return findings


def _build_field_render(
    *,
    locale_code: str,
    version: str,
    item_kind: str,
    item_key: str,
    field: str,
    english_raw: str,
    stored: MapInstrumentTranslations | None,
    human_audits: dict[tuple[str, str, str], list[AuditRecord]],
    machine_audits: dict[tuple[str, str, str], list[AuditRecord]],
    pending_suggestions: dict[tuple[str, str, str], MapInstrumentTranslationSuggestions],
    drift_info: tuple[int, int],
    highlight_issues: bool,
) -> FieldRender:
    key = (item_kind, item_key, field)
    published_raw = stored.text if (stored and stored.source in HUMAN_SOURCES) else None
    machine_raw = stored.text if (stored and stored.source == SOURCE_MACHINE) else None

    awaiting_raw: str | None = None
    awaiting_badge: str | None = None
    awaiting_source: str | None = None
    active_human_audit: AuditRecord | None = None
    active_machine_audit: AuditRecord | None = None
    machine_verified = False

    if stored and stored.source in HUMAN_SOURCES:
        for rec in human_audits.get(key, ()):
            if _ws_norm(stored.text) == _ws_norm(rec.expected_now) and _ws_norm(stored.text) != _ws_norm(rec.proposed):
                active_human_audit = rec
                break
    elif stored and stored.source == SOURCE_MACHINE:
        for rec in machine_audits.get(key, ()):
            if _ws_norm(stored.text) == _ws_norm(rec.expected_now) and _ws_norm(stored.text) != _ws_norm(rec.proposed):
                active_machine_audit = rec
                break
            if rec.proposed and _ws_norm(stored.text) == _ws_norm(rec.proposed):
                machine_verified = True

    suggestion = pending_suggestions.get(key)

    if version == "review":
        if active_human_audit and active_human_audit.proposed:
            awaiting_raw = active_human_audit.proposed
            awaiting_badge = "AUDIT"
            awaiting_source = active_human_audit.source
        elif machine_raw is not None:
            if active_machine_audit and active_machine_audit.proposed:
                awaiting_raw = active_machine_audit.proposed
                awaiting_badge = "MACHINE·FIX"
                awaiting_source = active_machine_audit.source
            elif machine_verified:
                awaiting_raw = machine_raw
                awaiting_badge = "MACHINE·VERIFIED"
                awaiting_source = "linguistic_validation_machine"
            else:
                awaiting_raw = machine_raw
                awaiting_badge = "MACHINE"
        elif suggestion is not None:
            awaiting_raw = suggestion.proposed_text
            awaiting_badge = "SUGGESTED"

    published_severity: str | None = None
    published_issues: list[str] = []
    awaiting_severity: str | None = None
    awaiting_issues: list[str] = []

    def _add_pub_issue(tier: str, msg: str) -> None:
        nonlocal published_severity
        published_severity = _worst_severity(published_severity, tier)
        msg = _plain_issue(msg)
        if msg and msg not in published_issues:
            published_issues.append(msg)

    def _add_await_issue(tier: str, msg: str) -> None:
        nonlocal awaiting_severity
        awaiting_severity = _worst_severity(awaiting_severity, tier)
        msg = _plain_issue(msg)
        if msg and msg not in awaiting_issues:
            awaiting_issues.append(msg)

    drift_variants, drift_occurrences = drift_info

    if highlight_issues:
        # 1. Published side: audit human defects + live QA on stored human text
        if published_raw is None:
            if version == "published":
                _add_pub_issue("draft" if machine_raw is not None else "missing", "")
            elif awaiting_raw is None:
                _add_pub_issue("missing", "")
        else:
            if active_human_audit:
                tier = "high" if active_human_audit.severity in _HIGH_SEVERITIES else "medium"
                _add_pub_issue(tier, f"[{active_human_audit.severity}] {_ws_norm(_reviewer_note(active_human_audit.defect))}")
            for tier, msg in _run_live_qa(
                locale_code, item_kind, item_key, field, english_raw, published_raw, drift_variants, drift_occurrences
            ):
                _add_pub_issue(tier, msg)

        # 2. Awaiting side (review mode): defects on machine/proposed text, or clean fix/draft tint
        if version == "review":
            if published_raw is None and awaiting_raw is None:
                _add_await_issue("missing", "")
            elif awaiting_raw is not None:
                if active_machine_audit:
                    tier = "high" if active_machine_audit.severity in _HIGH_SEVERITIES else "medium"
                    _add_await_issue(tier, f"[M:{active_machine_audit.severity}] {_ws_norm(_reviewer_note(active_machine_audit.defect))}")
                # Skip REPEATED_DRIFT on AUDIT proposals (audit already unifies repeated options).
                eff_variants = 1 if awaiting_badge == "AUDIT" else drift_variants
                for tier, msg in _run_live_qa(
                    locale_code, item_kind, item_key, field, english_raw, awaiting_raw, eff_variants, drift_occurrences
                ):
                    _add_await_issue(tier, msg)

                if awaiting_severity is None:
                    if awaiting_badge in ("AUDIT", "MACHINE·VERIFIED"):
                        awaiting_severity = "fix"
                    else:
                        awaiting_severity = "draft"

    overall_severity = _worst_severity(
        published_severity if published_severity in _ISSUE_SEVERITIES else None,
        awaiting_severity if awaiting_severity in _ISSUE_SEVERITIES else None,
    )
    all_issues = list(dict.fromkeys(published_issues + awaiting_issues))

    return FieldRender(
        english=_display_text(english_raw),
        published=_display_text(published_raw) if published_raw is not None else None,
        machine=_display_text(machine_raw) if machine_raw is not None else None,
        awaiting=_display_text(awaiting_raw) if awaiting_raw is not None else None,
        awaiting_badge=awaiting_badge,
        awaiting_source=awaiting_source,
        has_machine=machine_raw is not None,
        published_severity=published_severity,
        published_issues=published_issues,
        awaiting_severity=awaiting_severity,
        awaiting_issues=awaiting_issues,
        severity=overall_severity,
        issues=all_issues,
    )


def _compute_drift_index(
    reference: dict[tuple[str, str, str], str],
    stored_map: dict[tuple[str, str, str], MapInstrumentTranslations],
) -> dict[tuple[str, str, str], tuple[int, int]]:
    """Map each reference key to ``(distinct_stored_variants, total_english_occurrences)``."""
    by_english: dict[str, list[tuple[str, str, str]]] = {}
    for key, en_raw in reference.items():
        norm = _ws_norm(_display_text(en_raw)).lower()
        if norm:
            by_english.setdefault(norm, []).append(key)

    out: dict[tuple[str, str, str], tuple[int, int]] = {}
    for keys in by_english.values():
        occ = len(keys)
        if occ < 2:
            for k in keys:
                out[k] = (1, occ)
            continue
        variants = {
            _ws_norm(_display_text(row.text))
            for k in keys
            if (row := stored_map.get(k)) is not None and _ws_norm(_display_text(row.text))
        }
        vcount = len(variants)
        for k in keys:
            out[k] = (vcount, occ)
    return out


def _build_question_block(
    *,
    item_key: str,
    is_section: bool,
    is_choice_list: bool,
    section_path: tuple[str, ...],
    extensions: tuple[str, ...],
    list_name: str | None,
    is_repeat_list: bool,
    ordered_choice_vals: tuple[str, ...],
    reference: dict[tuple[str, str, str], str],
    stored_map: dict[tuple[str, str, str], MapInstrumentTranslations],
    human_audits: dict[tuple[str, str, str], list[AuditRecord]],
    machine_audits: dict[tuple[str, str, str], list[AuditRecord]],
    pending_suggestions: dict[tuple[str, str, str], MapInstrumentTranslationSuggestions],
    drift_index: dict[tuple[str, str, str], tuple[int, int]],
    locale_code: str,
    version: str,
    include_guidance: bool,
    highlight_issues: bool,
) -> QuestionBlock:
    block = QuestionBlock(
        item_key=item_key,
        is_section=is_section,
        is_choice_list=is_choice_list,
        section_path=section_path,
        extensions=extensions,
        list_name=list_name,
        is_repeat_list=is_repeat_list,
    )

    def _mk_field(fld: str) -> FieldRender | None:
        key = (ITEM_KIND_QUESTION, item_key, fld)
        en = reference.get(key)
        if not en:
            return None
        fr = _build_field_render(
            locale_code=locale_code,
            version=version,
            item_kind=ITEM_KIND_QUESTION,
            item_key=item_key,
            field=fld,
            english_raw=en,
            stored=stored_map.get(key),
            human_audits=human_audits,
            machine_audits=machine_audits,
            pending_suggestions=pending_suggestions,
            drift_info=drift_index.get(key, (1, 1)),
            highlight_issues=highlight_issues,
        )
        if fr.severity:
            block.has_issue = True
            block.max_severity = _worst_severity(block.max_severity, fr.severity)
        if fr.awaiting is not None:
            block.has_awaiting = True
        return fr

    if not is_choice_list:
        block.label = _mk_field(FIELD_LABEL)
        block.hint = _mk_field(FIELD_HINT)
        block.constraint_message = _mk_field(FIELD_CONSTRAINT_MESSAGE)
        if include_guidance:
            block.guidance = _mk_field(FIELD_GUIDANCE)

    if list_name:
        options: list[OptionRender] = []
        for val in ordered_choice_vals:
            ckey = (ITEM_KIND_CHOICE, f"{list_name}/{val}", FIELD_LABEL)
            en = reference.get(ckey)
            if not en:
                continue
            fr = _build_field_render(
                locale_code=locale_code,
                version=version,
                item_kind=ITEM_KIND_CHOICE,
                item_key=ckey[1],
                field=FIELD_LABEL,
                english_raw=en,
                stored=stored_map.get(ckey),
                human_audits=human_audits,
                machine_audits=machine_audits,
                pending_suggestions=pending_suggestions,
                drift_info=drift_index.get(ckey, (1, 1)),
                highlight_issues=highlight_issues,
            )
            if not is_repeat_list:
                if fr.severity:
                    block.has_issue = True
                    block.max_severity = _worst_severity(block.max_severity, fr.severity)
                if fr.awaiting is not None:
                    block.has_awaiting = True
            show_code = len(val) <= 6 and val.lower() != fr.english.strip().lower()
            options.append(
                OptionRender(
                    value=val,
                    english=fr.english,
                    show_code=show_code,
                    published=fr.published,
                    has_machine=fr.has_machine,
                    awaiting=fr.awaiting,
                    awaiting_badge=fr.awaiting_badge,
                    awaiting_source=fr.awaiting_source,
                    published_severity=fr.published_severity,
                    published_issues=[] if is_repeat_list else fr.published_issues,
                    awaiting_severity=fr.awaiting_severity,
                    awaiting_issues=[] if is_repeat_list else fr.awaiting_issues,
                    severity=fr.severity,
                    # Suppress repeated multi-line defect paragraphs after first list appearance;
                    # tint + awaiting text remain visible.
                    issues=[] if is_repeat_list else fr.issues,
                )
            )
        block.option_count = len(options)
        block.option_pairs = [
            (options[i], options[i + 1] if i + 1 < len(options) else None)
            for i in range(0, len(options), 2)
        ]

    return block


@dataclass(frozen=True)
class _BlockSpec:
    item_key: str
    part_code: str
    is_section: bool = False
    is_choice_list: bool = False
    section_path: tuple[str, ...] = ()
    extensions: tuple[str, ...] = ()
    list_name: str | None = None
    ordered_choice_vals: tuple[str, ...] = ()


@dataclass(frozen=True)
class _SectionSpec:
    code: str
    title: str
    subtitle: str
    blocks: list[_BlockSpec]


@dataclass(frozen=True)
class _PartSpec:
    code: str
    title: str
    subtitle: str
    sections: list[_SectionSpec]


@lru_cache(maxsize=4)
def _instrument_skeleton_cached(
    instrument_code: str, composed_path: str, _ref_len: int
) -> tuple[_PartSpec, ...]:
    """Build the locale-independent Part I/II/III layout skeleton once per process."""
    reference = reference_items(instrument_code)
    reference_choice_values: dict[str, set[str]] = {}
    for kind, item_key, field in reference:
        if kind == ITEM_KIND_CHOICE and field == FIELD_LABEL:
            list_name, _sep, val = item_key.partition("/")
            reference_choice_values.setdefault(list_name, set()).add(val)

    composed = _load_composed_cached(composed_path)
    composed_qs = sorted(composed.get("questions", ()), key=lambda q: (q.get("order", 0), q["name"]))
    composed_by_name = {q["name"]: q for q in composed_qs}
    composed_sections = sorted(composed.get("sections", ()), key=lambda s: (s.get("order", 0), s["name"]))

    base_names = {
        q["name"]
        for q in _generated_questions(instrument_code)
        if (ITEM_KIND_QUESTION, q["name"], FIELD_LABEL) in reference
    }
    question_extensions, list_extensions, _ = _layer_group_data()

    used_choice_lists: set[str] = set()
    placed_questions: set[str] = set()
    placed_sections: set[str] = set()

    def _ordered_choices(list_name: str | None, composed_choices: list[dict] | None) -> tuple[str, ...]:
        if not list_name:
            return ()
        valid_vals = reference_choice_values.get(list_name, set())
        seen_vals: set[str] = set()
        ordered: list[str] = []
        for c in composed_choices or []:
            val = c.get("value")
            if val and val in valid_vals and val not in seen_vals:
                seen_vals.add(val)
                ordered.append(val)
        for val in sorted(valid_vals - seen_vals):
            ordered.append(val)
        return tuple(ordered)

    def _emit_question(q: dict, part_code: str) -> _BlockSpec:
        name = q["name"]
        placed_questions.add(name)
        ln = q.get("listName")
        if ln:
            used_choice_lists.add(ln)
        exts = tuple(sorted(question_extensions.get(name, ())))
        return _BlockSpec(
            item_key=name,
            part_code=part_code,
            section_path=tuple(q.get("sectionPath") or ()),
            extensions=exts,
            list_name=ln,
            ordered_choice_vals=_ordered_choices(ln, q.get("choices")),
        )

    def _emit_section_row(sec_name: str, part_code: str) -> _BlockSpec | None:
        if sec_name in placed_sections:
            return None
        if (ITEM_KIND_QUESTION, sec_name, FIELD_LABEL) not in reference:
            return None
        placed_sections.add(sec_name)
        exts = tuple(sorted(question_extensions.get(sec_name, ())))
        return _BlockSpec(item_key=sec_name, part_code=part_code, is_section=True, extensions=exts)

    # ── Part I: WHO 2022 VA Base ────────────────────────────────────────────
    who_part = _PartSpec(
        code="who",
        title="Part I — WHO 2022 Verbal Autopsy Questionnaire (Base)",
        subtitle="Standard WHO 2022 instrument questions, options, hints, and validation messages in form order.",
        sections=[],
    )
    who_sections_by_code: dict[str, _SectionSpec] = {}
    for q in composed_qs:
        if q["name"] not in base_names:
            continue
        spath = tuple(q.get("sectionPath") or ())
        leaf_sec = spath[-1] if spath else "general"
        if leaf_sec not in who_sections_by_code:
            sec_title = _display_text(reference.get((ITEM_KIND_QUESTION, leaf_sec, FIELD_LABEL))) or leaf_sec
            sg = _SectionSpec(code=leaf_sec, title=sec_title, subtitle="", blocks=[])
            who_sections_by_code[leaf_sec] = sg
            who_part.sections.append(sg)
            for anc in spath:
                if anc not in placed_sections and anc not in question_extensions:
                    sec_blk = _emit_section_row(anc, "who")
                    if sec_blk is not None:
                        sg.blocks.append(sec_blk)
        who_sections_by_code[leaf_sec].blocks.append(_emit_question(q, "who"))

    for s in composed_sections:
        sname = s["name"]
        if sname not in question_extensions and sname not in placed_sections:
            sec_blk = _emit_section_row(sname, "who")
            if sec_blk is not None:
                who_part.sections.append(
                    _SectionSpec(
                        code=sname,
                        title=_display_text(reference.get((ITEM_KIND_QUESTION, sname, FIELD_LABEL))) or sname,
                        subtitle="",
                        blocks=[sec_blk],
                    )
                )

    unreferenced_who_lists = sorted(
        ln for ln in reference_choice_values
        if ln not in used_choice_lists and ln not in list_extensions
    )
    if unreferenced_who_lists:
        legacy_sg = _SectionSpec(
            code="_who_unreferenced_lists",
            title="Shared / Unreferenced WHO Choice Lists",
            subtitle="Choice lists present in the WHO workbook reference not linked to a single base question.",
            blocks=[],
        )
        for ln in unreferenced_who_lists:
            used_choice_lists.add(ln)
            legacy_sg.blocks.append(
                _BlockSpec(
                    item_key=ln,
                    part_code="who",
                    is_choice_list=True,
                    list_name=ln,
                    ordered_choice_vals=_ordered_choices(ln, None),
                )
            )
        who_part.sections.append(legacy_sg)

    # ── Part II: Social Autopsy ─────────────────────────────────────────────
    sa_part = _PartSpec(
        code="social_autopsy",
        title="Part II — Social Autopsy",
        subtitle="Socio-economic details, care-seeking pathway, referral transport, and event chronology.",
        sections=[],
    )
    sa_sections_by_code: dict[str, _SectionSpec] = {}
    sa_root_blk = _emit_section_row("socialautopsy", "social_autopsy")
    for q in composed_qs:
        if "social_autopsy" not in question_extensions.get(q["name"], ()):
            continue
        spath = tuple(q.get("sectionPath") or ())
        leaf_sec = spath[-1] if spath else "socialautopsy"
        if leaf_sec not in sa_sections_by_code:
            sec_title = _display_text(reference.get((ITEM_KIND_QUESTION, leaf_sec, FIELD_LABEL))) or leaf_sec
            sg = _SectionSpec(code=leaf_sec, title=sec_title, subtitle="", blocks=[])
            sa_sections_by_code[leaf_sec] = sg
            sa_part.sections.append(sg)
            if sa_root_blk is not None:
                sg.blocks.append(sa_root_blk)
                sa_root_blk = None
            for anc in spath:
                if "social_autopsy" in question_extensions.get(anc, ()):
                    sec_blk = _emit_section_row(anc, "social_autopsy")
                    if sec_blk is not None:
                        sg.blocks.append(sec_blk)
        sa_sections_by_code[leaf_sec].blocks.append(_emit_question(q, "social_autopsy"))
    if sa_root_blk is not None:
        sa_part.sections.append(
            _SectionSpec(code="socialautopsy", title="Social Autopsy", subtitle="", blocks=[sa_root_blk])
        )

    # ── Part III: DigitVA Layers ────────────────────────────────────────────
    layers_part = _PartSpec(
        code="digitva_layers",
        title="Part III — DigitVA Layers (NQA, DORIS/COD, Core, Equity, ABHA & Documents)",
        subtitle="DigitVA platform extensions ordered by module.",
        sections=[],
    )
    for sub_code, sub_title, ext_set in _LAYER_SUBGROUPS:
        sg = _SectionSpec(code=sub_code, title=sub_title, subtitle="", blocks=[])
        entries: list[tuple[tuple, str, dict | str]] = []
        for s in composed_sections:
            if s["name"] not in placed_sections and (question_extensions.get(s["name"], frozenset()) & ext_set):
                entries.append(((s.get("order", 0), 0, _natural_key(s["name"])), "section", s["name"]))
        for q in composed_qs:
            if q["name"] not in placed_questions and (question_extensions.get(q["name"], frozenset()) & ext_set):
                entries.append(((q.get("order", 0), 1, _natural_key(q["name"])), "question", q))
        entries.sort(key=lambda item: item[0])
        for _sort_key, kind, payload in entries:
            if kind == "section":
                sec_blk = _emit_section_row(payload, "digitva_layers")
                if sec_blk is not None:
                    sg.blocks.append(sec_blk)
            else:
                sg.blocks.append(_emit_question(payload, "digitva_layers"))
        if sg.blocks:
            layers_part.sections.append(sg)

    leftover_blocks: list[_BlockSpec] = []
    for name in sorted(question_extensions, key=_natural_key):
        if name not in placed_questions and name not in placed_sections:
            if name in composed_by_name:
                leftover_blocks.append(_emit_question(composed_by_name[name], "digitva_layers"))
            else:
                sec_blk = _emit_section_row(name, "digitva_layers")
                if sec_blk is not None:
                    leftover_blocks.append(sec_blk)
    for ln in sorted(reference_choice_values):
        if ln not in used_choice_lists:
            used_choice_lists.add(ln)
            leftover_blocks.append(
                _BlockSpec(
                    item_key=ln,
                    part_code="digitva_layers",
                    is_choice_list=True,
                    list_name=ln,
                    ordered_choice_vals=_ordered_choices(ln, None),
                )
            )
    if leftover_blocks:
        layers_part.sections.append(
            _SectionSpec(code="_other_extensions", title="Other Extension Items", subtitle="", blocks=leftover_blocks)
        )

    return (who_part, sa_part, layers_part)


def build_pdf_context(
    instrument_code: str,
    locale_code: str,
    *,
    version: str = "published",
    include_guidance: bool = False,
    highlight_issues: bool = True,
    only_issues: bool = False,
    orientation: str = "auto",
    section: str = "all",
    include_suggestions: bool = False,
    stored_map: dict[tuple[str, str, str], MapInstrumentTranslations] | None = None,
) -> dict:
    """Assemble the complete view model for rendering the questionnaire PDF."""
    instrument_code = (instrument_code or "").strip().upper()
    locale_code = (locale_code or "").strip()

    if version not in PDF_VERSIONS:
        raise InstrumentTranslationError(f"version must be one of {', '.join(PDF_VERSIONS)}.")
    if orientation not in PDF_ORIENTATIONS:
        raise InstrumentTranslationError(f"orientation must be one of {', '.join(PDF_ORIENTATIONS)}.")
    if section not in PDF_SECTIONS:
        raise InstrumentTranslationError(f"section must be one of {', '.join(PDF_SECTIONS)}.")
    if locale_code == BASE_LOCALE:
        raise InstrumentTranslationError(
            f"{BASE_LOCALE!r} is the base English reference; choose a target translation locale."
        )

    locale_row: MasInstrumentLocales | None = get_locale(instrument_code, locale_code)
    if locale_row is None:
        raise InstrumentTranslationError(
            f"No {locale_code!r} translation exists for {instrument_code}."
        )

    effective_orientation = (
        ("landscape" if version == "review" else "portrait")
        if orientation == "auto"
        else orientation
    )

    reference = reference_items(instrument_code)
    skeleton_parts = _instrument_skeleton_cached(
        instrument_code, str(COMPOSED_INSTRUMENT_PATH), len(reference)
    )

    # Single DB read for all translations of this locale (PK prefix index) unless caller preloaded it.
    if stored_map is None:
        stored_map = {
            (r.item_kind, r.item_key, r.field): r
            for r in db.session.scalars(
                sa.select(MapInstrumentTranslations).where(
                    MapInstrumentTranslations.instrument_code == instrument_code,
                    MapInstrumentTranslations.locale_code == locale_code,
                )
            )
        }

    pending_suggestions: dict[tuple[str, str, str], MapInstrumentTranslationSuggestions] = {}
    if include_suggestions and version == "review":
        for s in db.session.scalars(
            sa.select(MapInstrumentTranslationSuggestions)
            .where(
                MapInstrumentTranslationSuggestions.instrument_code == instrument_code,
                MapInstrumentTranslationSuggestions.locale_code == locale_code,
                MapInstrumentTranslationSuggestions.status == SUGGESTION_PENDING,
            )
            .order_by(MapInstrumentTranslationSuggestions.id.asc())
        ):
            pending_suggestions[(s.item_kind, s.item_key, s.field)] = s

    human_audits, machine_audits = _load_audit_indexes(locale_code)
    drift_index = _compute_drift_index(reference, stored_map)

    seen_choice_lists: set[str] = set()
    selected_specs = (
        [p for p in skeleton_parts if p.code == section]
        if section != "all"
        else [p for p in skeleton_parts if p.sections]
    )

    parts: list[PartGroup] = []
    for pspec in selected_specs:
        sec_groups: list[SectionGroup] = []
        for sspec in pspec.sections:
            blocks: list[QuestionBlock] = []
            for bspec in sspec.blocks:
                ln = bspec.list_name
                is_repeat = bool(ln and ln in seen_choice_lists)
                if ln:
                    seen_choice_lists.add(ln)
                blocks.append(
                    _build_question_block(
                        item_key=bspec.item_key,
                        is_section=bspec.is_section,
                        is_choice_list=bspec.is_choice_list,
                        section_path=bspec.section_path,
                        extensions=bspec.extensions,
                        list_name=ln,
                        is_repeat_list=is_repeat,
                        ordered_choice_vals=bspec.ordered_choice_vals,
                        reference=reference,
                        stored_map=stored_map,
                        human_audits=human_audits,
                        machine_audits=machine_audits,
                        pending_suggestions=pending_suggestions,
                        drift_index=drift_index,
                        locale_code=locale_code,
                        version=version,
                        include_guidance=include_guidance,
                        highlight_issues=highlight_issues,
                    )
                )
            if blocks:
                sec_groups.append(
                    SectionGroup(code=sspec.code, title=sspec.title, subtitle=sspec.subtitle, blocks=blocks)
                )
        if sec_groups:
            parts.append(
                PartGroup(code=pspec.code, title=pspec.title, subtitle=pspec.subtitle, sections=sec_groups)
            )

    # Compute summary stats across the included parts BEFORE only_issues pruning
    total_blocks = 0
    shown_blocks = 0
    flagged_blocks = 0
    severity_counts = {"high": 0, "medium": 0, "draft": 0, "missing": 0}
    awaiting_blocks = 0

    for p in parts:
        filtered_sections: list[SectionGroup] = []
        for sg in p.sections:
            for blk in sg.blocks:
                total_blocks += 1
                if blk.has_awaiting:
                    awaiting_blocks += 1
                if blk.has_issue:
                    flagged_blocks += 1
                    if blk.max_severity in severity_counts:
                        severity_counts[blk.max_severity] += 1
            if only_issues:
                kept = [b for b in sg.blocks if b.has_issue or (version == "review" and b.has_awaiting)]
                if kept:
                    sg.blocks = kept
                    shown_blocks += len(kept)
                    filtered_sections.append(sg)
            else:
                shown_blocks += len(sg.blocks)
                filtered_sections.append(sg)
        p.sections = filtered_sections
    parts = [p for p in parts if p.sections]

    generated_at = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
    version_label = "Awaiting Approval Review" if version == "review" else "Published"
    active_tag = " · active" if locale_row.is_active else ""
    header_left = _css_safe(
        f"{instrument_code} · {locale_row.language_name} ({locale_code}) · {version_label}"
    )
    header_right = _css_safe(
        f"v{locale_row.version} · {locale_row.lifecycle_state}{active_tag} · {generated_at}"
    )

    return {
        "instrument_code": instrument_code,
        "locale_code": locale_code,
        "language_name": locale_row.language_name,
        "locale_version": locale_row.version,
        "lifecycle_state": locale_row.lifecycle_state,
        "is_active": locale_row.is_active,
        "version": version,
        "orientation": effective_orientation,
        "section_filter": section,
        "include_guidance": include_guidance,
        "highlight_issues": highlight_issues,
        "only_issues": only_issues,
        "is_rtl": is_rtl_locale(locale_code),
        "generated_at": generated_at,
        "header_left": header_left,
        "header_right": header_right,
        "parts": parts,
        "stats": {
            "total_blocks": total_blocks,
            "shown_blocks": shown_blocks,
            "flagged_blocks": flagged_blocks,
            "awaiting_blocks": awaiting_blocks,
            "severity_counts": severity_counts,
        },
    }


def _make_no_fetch_url_fetcher(weasyprint_urls):
    """Build a WeasyPrint 70 URLFetcher subclass that blocks every URL fetch."""

    class _NoFetchURLFetcher(weasyprint_urls.URLFetcher):
        fail_on_errors = True

        def fetch(self, url, headers=None):
            raise weasyprint_urls.FatalURLFetchingError(
                f"External URL fetches are disabled for PDF rendering: {url!r}"
            )

    return _NoFetchURLFetcher()


def _pdf_cache_key(
    instrument_code: str,
    locale_code: str,
    *,
    version: str,
    include_guidance: bool,
    highlight_issues: bool,
    only_issues: bool,
    orientation: str,
    section: str,
    include_suggestions: bool,
) -> tuple | None:
    """Cheap indexed DB fingerprint so cached PDFs stay fresh on any edit."""
    norm_inst = (instrument_code or "").strip().upper()
    norm_loc = (locale_code or "").strip()
    if version not in PDF_VERSIONS or orientation not in PDF_ORIENTATIONS or section not in PDF_SECTIONS:
        return None
    if norm_loc == BASE_LOCALE:
        return None
    locale_row = get_locale(norm_inst, norm_loc)
    if locale_row is None:
        return None
    str_count, max_updated = db.session.execute(
        sa.select(
            sa.func.count(),
            sa.func.max(MapInstrumentTranslations.updated_at),
        ).where(
            MapInstrumentTranslations.instrument_code == norm_inst,
            MapInstrumentTranslations.locale_code == norm_loc,
        )
    ).one()
    sugg_key = (0, 0)
    if include_suggestions and version == "review":
        s_cnt, s_max = db.session.execute(
            sa.select(
                sa.func.count(),
                sa.func.max(MapInstrumentTranslationSuggestions.id),
            ).where(
                MapInstrumentTranslationSuggestions.instrument_code == norm_inst,
                MapInstrumentTranslationSuggestions.locale_code == norm_loc,
                MapInstrumentTranslationSuggestions.status == SUGGESTION_PENDING,
            )
        ).one()
        sugg_key = (int(s_cnt or 0), int(s_max or 0))
    return (
        norm_inst,
        norm_loc,
        locale_row.version,
        locale_row.lifecycle_state,
        locale_row.is_active,
        _css_safe(locale_row.language_name),
        int(str_count or 0),
        max_updated.isoformat() if max_updated else "",
        sugg_key,
        _audit_file_mtimes(norm_loc),
        version,
        include_guidance,
        highlight_issues,
        only_issues,
        orientation,
        section,
        include_suggestions,
    )


def render_instrument_pdf(
    instrument_code: str,
    locale_code: str,
    *,
    version: str = "published",
    include_guidance: bool = False,
    highlight_issues: bool = True,
    only_issues: bool = False,
    orientation: str = "auto",
    section: str = "all",
    include_suggestions: bool = False,
) -> tuple[bytes, dict]:
    """Build and render the questionnaire review PDF via WeasyPrint.

    Returns ``(pdf_bytes, summary_dict)``.
    """
    import weasyprint
    import weasyprint.urls

    cache_key = _pdf_cache_key(
        instrument_code,
        locale_code,
        version=version,
        include_guidance=include_guidance,
        highlight_issues=highlight_issues,
        only_issues=only_issues,
        orientation=orientation,
        section=section,
        include_suggestions=include_suggestions,
    )
    if cache_key is not None:
        with _PDF_CACHE_LOCK:
            cached = _PDF_CACHE.get(cache_key)
            if cached is not None:
                _PDF_CACHE.move_to_end(cache_key)
                return cached[0], dict(cached[1])

    context = build_pdf_context(
        instrument_code,
        locale_code,
        version=version,
        include_guidance=include_guidance,
        highlight_issues=highlight_issues,
        only_issues=only_issues,
        orientation=orientation,
        section=section,
        include_suggestions=include_suggestions,
    )
    html = render_template("admin/instrument_translations_pdf.html", **context)
    with _PDF_RENDER_LOCK:
        doc = weasyprint.HTML(
            string=html,
            base_url=None,
            url_fetcher=_make_no_fetch_url_fetcher(weasyprint.urls),
        ).render()
        del html
        page_count = len(doc.pages)
        pdf_bytes = doc.write_pdf()
        del doc
        gc.collect()

    summary = {
        "instrument_code": context["instrument_code"],
        "locale_code": context["locale_code"],
        "language_name": context["language_name"],
        "version": context["version"],
        "orientation": context["orientation"],
        "pages": page_count,
        "bytes": len(pdf_bytes),
        **context["stats"],
    }
    if cache_key is not None:
        with _PDF_CACHE_LOCK:
            _PDF_CACHE[cache_key] = (pdf_bytes, dict(summary))
            _PDF_CACHE.move_to_end(cache_key)
            while len(_PDF_CACHE) > _PDF_CACHE_MAX:
                _PDF_CACHE.popitem(last=False)
    return pdf_bytes, summary
