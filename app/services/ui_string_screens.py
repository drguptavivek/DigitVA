"""Ordered screen catalog for Expo UI strings (Track 4 of Translator Workbench).

Groups flat camelCase UI keys (`en.json`, `theme-en.json`) and ``form:*`` WHO
form control labels (`form-en.json`) into natural workflow screens ordered:
Home & Navigation -> Interview & Form Controls -> Coding & Cause of Death ->
Sign-in, Sync & Settings -> Other App Screens (collapsible).

Every key in ``en`` is guaranteed to appear in exactly one screen (unmapped
keys fall into ``help_faq_other``) so translators never lose coverage.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from app.services.instrument_translation_service import BASE_LOCALE
from app.services.ui_string_service import (
    FORM_PREFIX,
    STATUS_MACHINE,
    UiStringError,
    _bundle,
    _candidates,
    _corrections,
    _status,
)

_PREFIX_RE = re.compile(r"^([a-z]+)")


@dataclass(frozen=True)
class UiScreenSpec:
    screen_id: str
    title: str
    group_id: str
    group_title: str
    subtitle: str
    collapsible: bool
    prefixes: frozenset[str] = frozenset()
    exact_keys: frozenset[str] = frozenset()


UI_SCREEN_GROUPS: tuple[tuple[str, str, bool], ...] = (
    ("home", "Home & Navigation", False),
    ("interview", "Interview & Form Controls", False),
    ("coding", "Coding & Cause of Death", False),
    ("sync_settings", "Sign-in, Sync & Settings", False),
    ("other", "Other App Screens", True),
)

UI_SCREENS: tuple[UiScreenSpec, ...] = (
    # 1. Home & Navigation
    UiScreenSpec(
        screen_id="home_welcome",
        title="Home & Navigation",
        group_id="home",
        group_title="Home & Navigation",
        subtitle="Home dashboard, workspace shortcuts, navigation tabs, and common buttons.",
        collapsible=False,
        prefixes=frozenset({
            "home", "welcome", "nav", "menu", "open", "close", "more", "tab",
            "active", "mode", "change", "switch", "workspace", "back", "empty",
            "loading", "ok", "cancel", "dismiss", "edit", "save",
        }),
    ),
    UiScreenSpec(
        screen_id="area_kpi",
        title="Area KPIs & Overview Stats",
        group_id="home",
        group_title="Home & Navigation",
        subtitle="Home and area counters for deaths, interviews, and coded cases.",
        collapsible=False,
        prefixes=frozenset({"stats", "kpi"}),
    ),
    # 2. Interview & Form Controls
    UiScreenSpec(
        screen_id="who_form_controls",
        title="WHO Form Controls & Errors",
        group_id="interview",
        group_title="Interview & Form Controls",
        subtitle="Next/Back buttons, section progress, date units, camera/audio, and validation prompts inside the VA form.",
        collapsible=False,
    ),
    UiScreenSpec(
        screen_id="death_registration",
        title="Death Registration & IDs",
        group_id="interview",
        group_title="Interview & Form Controls",
        subtitle="Registering a death, age/DOB checks, facility details, identifiers, and ABHA hints.",
        collapsible=False,
        prefixes=frozenset({
            "register", "registration", "new", "record", "dob", "age", "sex",
            "field", "death", "deaths", "facility", "location", "id",
            "reported", "saved", "registrations", "follow", "country", "abha",
        }),
    ),
    UiScreenSpec(
        screen_id="interview_collection",
        title="Interview Queue & Collection",
        group_id="interview",
        group_title="Interview & Form Controls",
        subtitle="Collection list, starting/resuming interviews, revisions, visit outcomes, and worklist status chips.",
        collapsible=False,
        prefixes=frozenset({
            "collection", "interview", "interviews", "form", "questionnaire",
            "language", "start", "resume", "draft", "drafts", "sections",
            "revision", "revisions", "correct", "correction", "revise",
            "superseded", "submission", "submitted", "direct", "before",
            "finish", "filter", "search", "worklist", "cases", "case",
            "details", "view", "action", "badge", "state", "outcome", "last",
            "next", "visit", "call", "remarks", "needs", "fix", "meta",
            "digitva", "collect",
        }),
    ),
    UiScreenSpec(
        screen_id="consent_visit_attachments",
        title="Consent, Refusal & Attachments",
        group_id="interview",
        group_title="Interview & Form Controls",
        subtitle="Informed consent prompts, refusal confirmation, media attachments, and device permissions.",
        collapsible=False,
        prefixes=frozenset({
            "consent", "refusal", "pre", "attach", "attachment", "web",
            "permissions", "terms", "accept",
        }),
    ),
    # 3. Coding & Cause of Death
    UiScreenSpec(
        screen_id="coding_queue_case",
        title="Coding Queue & Cases",
        group_id="coding",
        group_title="Coding & Cause of Death",
        subtitle="Physician coding queue, case lock/release messages, and ready-to-code views.",
        collapsible=False,
        prefixes=frozenset({"coding", "code", "queue", "ready", "release", "local", "my"}),
    ),
    UiScreenSpec(
        screen_id="icd11_doris_cod",
        title="ICD-11, DORIS & Causes",
        group_id="coding",
        group_title="Coding & Cause of Death",
        subtitle="ICD-11 lookup, DORIS underlying-cause selection, certificates, and COD summaries.",
        collapsible=False,
        prefixes=frozenset({"icd", "doris", "causes", "certificate"}),
    ),
    UiScreenSpec(
        screen_id="reconciliation_review",
        title="Review & Offline Coding",
        group_id="coding",
        group_title="Coding & Cause of Death",
        subtitle="Senior adjudicator review, reopening cases, stale checks, and offline coding.",
        collapsible=False,
        prefixes=frozenset({"review", "reopen", "stale", "offline"}),
    ),
    # 4. Sign-in, Sync & Settings
    UiScreenSpec(
        screen_id="signin_enrol_pin",
        title="Sign-in, Enrolment & PIN",
        group_id="sync_settings",
        group_title="Sign-in, Sync & Settings",
        subtitle="Login, QR/code enrolment, PIN setup, biometric unlock, sessions, and idle lock.",
        collapsible=False,
        prefixes=frozenset({
            "sign", "login", "enrol", "enrolled", "pin", "unlock", "biometric",
            "password", "forgot", "redeem", "re", "not", "account", "accounts",
            "profile", "session", "access", "delete", "idle", "auto", "lock",
            "locked",
        }),
    ),
    UiScreenSpec(
        screen_id="sync_offline_station",
        title="Sync, Errors & Station Transfer",
        group_id="sync_settings",
        group_title="Sign-in, Sync & Settings",
        subtitle="Upload queue, network/server errors, clock drift, device transfer, and standalone mode.",
        collapsible=False,
        prefixes=frozenset({
            "sync", "synced", "unsent", "pending", "send", "refresh",
            "refreshed", "first", "store", "server", "outdated", "background",
            "clock", "device", "devices", "station", "standalone", "online",
            "filtering", "load", "retry", "err", "queued", "mobile",
            "reference",
        }),
    ),
    UiScreenSpec(
        screen_id="settings_display",
        title="Display, Language & Settings",
        group_id="sync_settings",
        group_title="Sign-in, Sync & Settings",
        subtitle="App appearance, text size, contrast, date picker, and project/site pickers.",
        collapsible=False,
        prefixes=frozenset({
            "settings", "appearance", "theme", "text", "high", "screen", "ui",
            "app", "date", "picker", "apply", "clear", "choose", "site",
            "project", "sessions", "problems", "directions", "share", "add",
            "advanced", "stored", "who",
        }),
    ),
    # 5. Other App Screens (collapsible)
    UiScreenSpec(
        screen_id="supervision_mentoring",
        title="Supervision & Consent Withdrawals",
        group_id="other",
        group_title="Other App Screens",
        subtitle="Supervisor monitoring, visit notes, and withdrawn-case views.",
        collapsible=True,
        prefixes=frozenset({"supervision", "withdrawn"}),
    ),
    UiScreenSpec(
        screen_id="training_demo",
        title="Training & Demo Mode",
        group_id="other",
        group_title="Other App Screens",
        subtitle="Practice interviews, training sessions, and public demo notices.",
        collapsible=True,
        prefixes=frozenset({"training", "demo"}),
    ),
    UiScreenSpec(
        screen_id="users_org_data",
        title="Users, Org & Data Management",
        group_id="other",
        group_title="Other App Screens",
        subtitle="User management, org tree, cadres, roles, and data manager tools.",
        collapsible=True,
        prefixes=frozenset({"users", "org", "organization", "data", "role"}),
    ),
    UiScreenSpec(
        screen_id="help_faq_other",
        title="Help, FAQ, Diagnostics & Other",
        group_id="other",
        group_title="Other App Screens",
        subtitle="Help articles, FAQs, telemetry, error export, licenses, and general strings.",
        collapsible=True,
        prefixes=frozenset({"help", "faq", "debug", "telemetry", "export", "license"}),
    ),
)

SCREEN_BY_ID: dict[str, UiScreenSpec] = {spec.screen_id: spec for spec in UI_SCREENS}
_PREFIX_TO_SCREEN: dict[str, str] = {}
for _spec in UI_SCREENS:
    for _p in _spec.prefixes:
        if _p not in _PREFIX_TO_SCREEN:
            _PREFIX_TO_SCREEN[_p] = _spec.screen_id


def classify_ui_key(key: str) -> str:
    """Return the deterministic ``screen_id`` for any UI string key."""
    if key.startswith(FORM_PREFIX):
        return "who_form_controls"
    m = _PREFIX_RE.match(key)
    prefix = m.group(1) if m else key
    return _PREFIX_TO_SCREEN.get(prefix, "help_faq_other")


def list_ui_screens(locale_code: str) -> list[dict]:
    """Return ordered Track 4 screens populated with current strings for *locale_code*.

    Returns ``[]`` cleanly when the Expo UI strings export is not on disk yet.
    """
    try:
        reference = _bundle(BASE_LOCALE)
    except UiStringError:
        return []
    try:
        bundled = _bundle(locale_code)
    except UiStringError:
        return []

    corrected = _corrections(locale_code)
    candidates = _candidates(locale_code)

    grouped: dict[str, list[dict]] = {spec.screen_id: [] for spec in UI_SCREENS}
    for key, english in reference.items():
        if not english or not str(english).strip():
            continue
        screen_id = classify_ui_key(key)
        b_val = bundled.get(key)
        c_val = corrected.get(key)
        m_val = candidates.get(key)
        status = _status(b_val, c_val, m_val)
        if c_val is not None:
            current_text = c_val
            source = "edited"
        elif b_val and str(b_val).strip():
            current_text = b_val
            source = "bundled"
        elif m_val is not None:
            current_text = None
            source = STATUS_MACHINE
        else:
            current_text = None
            source = None
        grouped[screen_id].append({
            "key": key,
            "english": english,
            "bundled": b_val if b_val and str(b_val).strip() else None,
            "corrected": c_val,
            "machine": m_val,
            "live": current_text,
            "source": source,
            "status": status,
        })

    result = []
    for spec in UI_SCREENS:
        rows = grouped.get(spec.screen_id) or []
        if not rows:
            continue
        result.append({
            "screen_id": spec.screen_id,
            "title": spec.title,
            "group_id": spec.group_id,
            "group_title": spec.group_title,
            "subtitle": spec.subtitle,
            "collapsible": spec.collapsible,
            "rows": rows,
        })
    return result
