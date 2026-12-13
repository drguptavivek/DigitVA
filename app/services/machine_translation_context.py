"""English context notes for context-aware machine drafting (Vertex only).

A note says where a string sits so a provider can pick the right sense (a
household "head"). Only English questionnaire/UI text goes in: never user data.
Indexes are built once per run; each note is capped so a request stays small.
"""

import re
from pathlib import Path

from app.models.mas_instrument_locales import (
    FIELD_LABEL,
    ITEM_KIND_CHOICE,
    ITEM_KIND_QUESTION,
)
from app.services.instrument_translation_service import (
    GENERATED_INSTRUMENT_PATH,
    _generated_instrument_cached,
)

_TEXT_CAP = 160  # characters of any one quoted English string
_MAX_QUESTIONS = 2  # questions named for a choice list
_MAX_SIBLINGS = 12  # other options of a choice list
_MAX_NEIGHBOURS = 6  # UI keys with the same prefix
_CAMEL_RE = re.compile(r"^[a-z0-9]+|[A-Z][a-z0-9]*")


def _clip(text: str) -> str:
    text = " ".join((text or "").split())
    return text if len(text) <= _TEXT_CAP else text[:_TEXT_CAP] + "..."


def load_questions():
    """Load the bundled generated instrument's questions once per run (empty tuple if absent)."""
    path = Path(GENERATED_INSTRUMENT_PATH)
    return _generated_instrument_cached(str(path)) if path.exists() else ()


def instrument_contexts(reference: dict, questions=None, translated: dict | None = None):
    """A function ``key -> note`` for the keys of ``reference``.

    ``reference`` is ``reference_items()``; ``questions`` the built instrument's
    questions (default: the bundled file, ignored when absent); ``translated`` is
    an optional ``{(kind, item_key, field): text}`` map of existing human
    target-language wording (never ``source='machine'``). A layer question
    the instrument does not know gets its own label but no group; a choice list
    no known question uses gets only its sibling options.
    """
    if questions is None:
        questions = load_questions()
    section, list_users, question_list = {}, {}, {}
    for q in questions:
        if q.get("sectionPath"):
            section[q["name"]] = " > ".join(q["sectionPath"])
        if q.get("listName"):
            question_list[q["name"]] = q["listName"]
            if (ITEM_KIND_QUESTION, q["name"], FIELD_LABEL) in reference:
                list_users.setdefault(q["listName"], []).append(q["name"])
    siblings = {}
    for (kind, key, field), text in reference.items():
        if kind == ITEM_KIND_CHOICE and field == FIELD_LABEL and "/" in key:
            siblings.setdefault(key.split("/", 1)[0], []).append((key, text))

    def note(key) -> str:
        kind, item_key, field = key
        if kind == ITEM_KIND_CHOICE:
            list_name = item_key.split("/", 1)[0]
            asked_names = list_users.get(list_name, ())
            asked = [
                _clip(reference[(ITEM_KIND_QUESTION, n, FIELD_LABEL)])
                for n in asked_names[:_MAX_QUESTIONS]
            ]
            others = [_clip(t) for k, t in siblings.get(list_name, ()) if k != item_key][:_MAX_SIBLINGS]
            parts = ["An answer option a respondent can give."]
            if asked:
                parts.append("Used for the question: " + " | ".join(f'"{a}"' for a in asked) + ".")
            if translated and asked_names:
                human_q = translated.get((ITEM_KIND_QUESTION, asked_names[0], FIELD_LABEL))
                if (human_q or "").strip():
                    parts.append(f'Existing target-language wording of that question: "{_clip(human_q)}".')
            if others:
                parts.append("Other options in the same list: " + "; ".join(others) + ".")
            return " ".join(parts)
        parts = [f"Questionnaire {field.replace('_', ' ')}."]
        if item_key in section:
            parts.append(f"Section: {section[item_key]}.")
        if field != FIELD_LABEL:
            label = reference.get((ITEM_KIND_QUESTION, item_key, FIELD_LABEL))
            if label:
                parts.append(f'It belongs to the question: "{_clip(label)}".')
            if translated:
                human_label = translated.get((ITEM_KIND_QUESTION, item_key, FIELD_LABEL))
                if (human_label or "").strip():
                    parts.append(f'Existing target-language wording of that question: "{_clip(human_label)}".')
        else:
            hint = reference.get((ITEM_KIND_QUESTION, item_key, "hint"))
            if (hint or "").strip():
                parts.append(f'Question hint: "{_clip(hint)}".')
        list_name = question_list.get(item_key)
        if list_name and siblings.get(list_name):
            opts = "; ".join(_clip(t) for _, t in siblings[list_name][:_MAX_SIBLINGS])
            parts.append(f"Answer options: {opts}.")
        return " ".join(parts)

    return note


def ui_contexts(english: dict):
    """A function ``key -> note`` for the keys of the English UI strings.

    The note names the key and the English of other keys sharing its first
    camel-case word (``loginTitle`` -> ``loginHelp``), capped.
    """
    groups = {}
    for key in english:
        groups.setdefault(_prefix(key), []).append(key)

    def note(key) -> str:
        near = [k for k in groups.get(_prefix(key), ()) if k != key][:_MAX_NEIGHBOURS]
        parts = [f'Text of the mobile app screen label "{key}".']
        if near:
            parts.append("Nearby texts: " + "; ".join(f'{k} = "{_clip(english[k])}"' for k in near) + ".")
        return " ".join(parts)

    return note


def _prefix(key: str) -> str:
    m = _CAMEL_RE.match(key)
    return m.group(0) if m else key
