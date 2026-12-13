"""Google Vertex AI (Gemini) client for machine-drafted translations, in context.

Policy: docs/policy/ui-strings.md ("Machine providers"). The second provider
beside Azure Translator (``machine_translation_service``) with the same
interface, plus an optional English ``context`` per text so a word is
translated in its sense ("Head" in "Relationship to head of household" is the
household's head). Only English source text and English context are sent,
never user data. Credentials are Application Default Credentials from the
environment: nothing secret is read from config or logged.

Placeholders and markup are shielded with the Azure module's ``mask`` /
``unmask`` (a ``notranslate`` span the prompt tells the model to keep); a
placeholder the model still mangles shows up as a changed placeholder set,
which the caller rejects.
"""

import json
import logging
import re
import time
from functools import lru_cache
from pathlib import Path

from flask import current_app

from app.services.machine_translation_service import (
    MachineTranslationError,
    NotConfigured,
    _chunks,
    mask,
    unmask,
)

log = logging.getLogger(__name__)

#: Approved words for the questionnaire's key terms, one table per language
#: (built by scripts/build_machine_glossary.py from the UI packs' glossaries).
GLOSSARY_PATH = Path(__file__).resolve().parents[2] / "resource" / "machine_translation_glossary.json"

NAME = "Google Vertex AI"
ACCEPTS_CONTEXT = True  # the jobs pass ``contexts`` only to a provider that says so

LANGUAGE_NAMES = {
    "af": "Afrikaans", "as": "Assamese", "bho": "Bhojpuri (Devanagari script)",
    "bn": "Bengali", "ceb": "Cebuano (Bisaya)", "es": "Spanish",
    "fil": "Filipino (Tagalog)", "fr": "French", "gu": "Gujarati", "hi": "Hindi",
    "id": "Indonesian", "kha": "Khasi", "kn": "Kannada", "kok": "Konkani (Devanagari script)",
    "lo": "Lao", "mai": "Maithili (Devanagari script)", "ml": "Malayalam",
    "mr": "Marathi", "ms": "Malay",
    "my": "Burmese (Myanmar Unicode script, not Zawgyi)", "ne": "Nepali",
    "or": "Odia", "pa": "Punjabi", "pt": "Portuguese", "sd": "Sindhi",
    "si": "Sinhala", "sw": "Swahili", "ta": "Tamil", "te": "Telugu",
    "th": "Thai", "ur": "Urdu", "vi": "Vietnamese", "zu": "Zulu",
}

MAX_ATTEMPTS = 9  # eight retries: a long run must ride out a short network or token-endpoint outage
_BACKOFF_SECONDS = (2, 4, 8, 16, 32, 60, 60, 60)  # 429, 5xx and network errors
_MIN_INTERVAL = 1.0  # seconds between requests: small steps, one 429 costs little

_sleep = time.sleep  # seams: tests inject a fake clock and do not wait
_clock = time.monotonic
_last_request = [None]  # monotonic time of the last request, per process

_PROMPT = """You translate verbal-autopsy questionnaire (WHO 2022 VA) text from English to {language} for field interviewers.

Rules:
- Each item has "text" (translate this) and "context" (English, where the text sits in the questionnaire; never translate or output it).
- Resolve isolated homonyms strictly from "context": a household "head" is the head of the family (relationships are kinship terms, not honorifics); "Dry"/"Wet" = dry/rainy season; "Widowed" = gender-neutral; "Pipe" = tobacco smoking pipe; "Naturalized citizen" = legal citizenship by registration/naturalization; "Positive"/"Negative" = medical test result; "Cashless"/"Reimbursement" = direct hospital payment / paid back later; "Amniotic liquor" = water from the womb; "Abdominal mass" = hard lump in belly; "Period overdue" = missed menstrual period.
- Write clear, natural, everyday {language} in its own script, suitable for community health workers and village respondents; avoid overly formal, textbook, or archaic/Sanskritised words and keep standard medical terms understandable. Use plain spoken clinical phrases that sound natural when read aloud: "blunt force" = hit by a heavy non-sharp object; "strangled" = neutral (do not presume murder); "macerated" = soft/pulpy body with peeling skin; "groin" = thigh crease; "forceps/vacuum" = assisted vaginal delivery (never "normal delivery"); "blood transfusion" = patient received blood; "placenta" = afterbirth; "attempted to end pregnancy" = tried to terminate.
- Where a technical or medical term has no everyday word, give the common term followed by a short explanation in brackets so an interviewer can explain it to a respondent.
- Write "COVID-19" and "ORS" in native {language} script (with brief gloss if helpful); expand opaque acronyms ("TT" = tetanus vaccine, "ART" = HIV/AIDS medicine, "COPD" = chronic breathing/lung illness, "HCF" = hospital or health facility, "CRVS" = civil birth/death registration office), gloss Indian programme terms ("Ayushman Bharat", "PVTG", "AAY", "ESI", "CGHS") plainly in local speech, and translate "YES", "NO", "DK", "Ref" inside guidance/skip notes into local speech rather than leaving raw English.
- Follow any bounded vocabulary list below strictly (adapting only grammatical form), and stay consistent with any existing target-language question wording given in "context".
- Refer to the deceased respectfully (never "died" in a blunt or crude form), and use one consistent word for "respondent" throughout (never court "defendant").
- Keep ASCII digits 0-9 for thresholds and entry codes, preserve exact <, <=, >=, skip, and negation directions, keep "(Id...)" prefixes untransliterated, and never translate known WHO English source typos literally ("chest paint" -> chest pain, "misscarriage" -> miscarriage, "last less for less than" -> less than 8 months, "infection of cancer" -> infection or cancer, "office.HIGH" -> split cleanly).
- Preserve placeholders such as {{name}} and ${{name}}, markup tags (including <span class="notranslate">...</span>), codes and numbering exactly as written.
- Reply with only a JSON array of {count} strings: the translations, in the same order.
{glossary}
Items:
{items}
"""


#: A hung call must not hold the run lock; one request gets this long.
_REQUEST_TIMEOUT_MS = 240_000  # a thinking model (gemini-4-argon) can take minutes on a long batch
#: Items per request. Far below Azure's 100: an Odia or Tamil reply of 100
#: strings can hit the model's output limit and come back as cut-off JSON.
_VERTEX_CHUNK_ITEMS = 25
#: English characters per request. Indic text costs 2-3 tokens per character, so
#: long guidance notes need a small batch to stay under the output limit.
_VERTEX_CHUNK_CHARS = 3000
_MAX_OUTPUT_TOKENS = 32768
_NETWORK_LIBS = {"httpx", "httpcore", "requests", "urllib3", "ssl", "socket"}


def _transient(exc: Exception, status) -> bool:
    """429, 5xx and network failures are retried; a missing credential or a
    bad project or location (no HTTP status, not a network error) is not."""
    if isinstance(status, int):
        return status == 429 or status >= 500
    return (
        isinstance(exc, (OSError, TimeoutError))
        or type(exc).__module__.split(".")[0] in _NETWORK_LIBS
        # google-auth wraps a failed token request ("TransportError"), which is a
        # network fault; a RefreshError (bad key) is not.
        or type(exc).__name__ == "TransportError"
    )


def _as_text(item):
    """A string as is; an object the model wrapped it in ({"text": ...}) unwrapped."""
    if isinstance(item, dict):
        for key in ("text", "translation", "translated"):
            if isinstance(item.get(key), str):
                return item[key]
    return item


def _glossary_block(target: str, texts: list[str], notes: list[str]) -> str:
    """The approved words for the terms this request uses (the UI packs' glossaries)."""
    terms = _glossary().get((target or "").split("-")[0], {})
    haystack = " ".join(texts + [n or "" for n in notes]).lower()
    used = sorted(
        ((en, word) for en, word in terms.items() if re.search(rf"\b{re.escape(en)}\b", haystack)),
        key=lambda item: (-len(item[0]), item[0]),
    )
    if not used:
        return ""
    lines = "\n".join(f"- {en} = {word}" for en, word in used[:50])
    return (
        "\nBounded glossary (use these exact words for these terms, changing only grammatical inflection; "
        "do not substitute formal or Sanskritised synonyms):\n" + lines + "\n"
    )


@lru_cache(maxsize=1)
def _glossary() -> dict:
    try:
        return json.loads(GLOSSARY_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        log.warning("machine translation glossary not readable; drafting without it")
        return {}


def _split(part: list[str]):
    """Slices of at most _VERTEX_CHUNK_ITEMS texts and _VERTEX_CHUNK_CHARS characters
    (a single longer text goes alone)."""
    piece, size = [], 0
    for text in part:
        if piece and (len(piece) >= _VERTEX_CHUNK_ITEMS or size + len(text) > _VERTEX_CHUNK_CHARS):
            yield piece
            piece, size = [], 0
        piece.append(text)
        size += len(text)
    if piece:
        yield piece


def is_configured(settings=None) -> bool:
    return bool(current_app.config.get("VERTEX_PROJECT"))


@lru_cache(maxsize=4)
def _client(project: str, location: str):
    """One client per project and location for the process. Building one per request
    fetches a fresh access token each time, which floods Google's token endpoint on a
    long run (and fails with transport errors); a held client caches and renews it.
    (It also stays referenced: genai closes its HTTP client when the Client is collected.)"""
    from google import genai
    from google.genai import types

    return genai.Client(
        vertexai=True, project=project, location=location,
        http_options=types.HttpOptions(timeout=_REQUEST_TIMEOUT_MS),
    )


def _generate(prompt: str, settings=None) -> str:
    """One model call returning the reply text (tests patch this seam).

    ``settings`` holds the run's ``model`` and ``location`` overrides; the config
    is only read.
    """
    settings = settings or {}
    from google.genai import types

    cfg = current_app.config
    client = _client(cfg["VERTEX_PROJECT"], settings.get("location") or cfg.get("VERTEX_LOCATION") or "asia-south1")
    response = client.models.generate_content(
        model=settings.get("model") or cfg.get("VERTEX_TRANSLATION_MODEL") or "gemini-3.5-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json", response_schema=list[str], temperature=0,
            max_output_tokens=_MAX_OUTPUT_TOKENS
        ),
    )
    return response.text or ""


def _call(prompt: str, settings=None) -> str:
    """One paced request, retried on 429, 5xx and network failures."""
    status = None
    for attempt in range(MAX_ATTEMPTS):
        now = _clock()
        if _last_request[0] is not None and now - _last_request[0] < _MIN_INTERVAL:
            _sleep(_MIN_INTERVAL - (now - _last_request[0]))
        _last_request[0] = _clock()
        try:
            return _generate(prompt, settings)
        except Exception as exc:  # noqa: BLE001 - SDK errors vary; only the class and code are kept
            status = getattr(exc, "code", None)
            if not _transient(exc, status):
                log.warning("vertex translation refused: %s %s", type(exc).__name__, status)
                raise MachineTranslationError(
                    f"Vertex AI refused the request ({status})." if isinstance(status, int)
                    else "Vertex AI could not be called: check the project, location and credentials."
                ) from None
            # The class only: a message can carry the project or the request.
            log.warning("vertex translation request failed: %s %s", type(exc).__name__, status)
        if attempt < MAX_ATTEMPTS - 1:
            _sleep(_BACKOFF_SECONDS[attempt])
    raise MachineTranslationError(
        "Vertex AI did not answer" + (f" (last status {status})." if status else " (network error).")
    )


def _translate_piece(chunk: list[str], notes: list[str], target: str, language: str,
                     settings=None) -> list[str]:
    """One request; a reply that is not a clean array of strings is retried as two
    halves (down to one text), since the fault is usually one item's quoting."""
    items = json.dumps(
        [{"text": t, "context": c or ""} for t, c in zip(chunk, notes)], ensure_ascii=False, indent=1
    )
    glossary = _glossary_block(target, chunk, notes)
    reply = _call(_PROMPT.format(language=language, count=len(chunk), items=items, glossary=glossary), settings)
    try:
        data = json.loads(reply)
    except ValueError:
        data = None
    if isinstance(data, list):
        data = [_as_text(d) for d in data]
    if isinstance(data, list) and len(data) == len(chunk) and all(isinstance(d, str) for d in data):
        return data
    # Sizes and shape only: never the text.
    log.warning(
        "vertex translation answer rejected: sent=%d chars=%d reply_chars=%d parsed=%s got=%s item_types=%s",
        len(chunk), sum(len(t) for t in chunk), len(reply), type(data).__name__,
        len(data) if isinstance(data, list) else "-",
        sorted({type(d).__name__ for d in data}) if isinstance(data, list) else "-",
    )
    if len(chunk) == 1:
        raise MachineTranslationError("Vertex AI returned an unexpected answer.")
    half = len(chunk) // 2
    return (_translate_piece(chunk[:half], notes[:half], target, language, settings)
            + _translate_piece(chunk[half:], notes[half:], target, language, settings))


def translate_batch(texts: list[str], target: str, contexts: list[str] | None = None,
                    settings=None) -> list[str]:
    """English ``texts`` into ``target``, same order. Raises on any failure."""
    return [t for part in translate_chunks(texts, target, contexts, settings) for t in part]


def translate_chunks(texts: list[str], target: str, contexts: list[str] | None = None, settings=None):
    """Yield the translation of each request-sized slice of ``texts`` in order.

    ``contexts`` is an optional list parallel to ``texts``: a short English note
    on where each text sits. A caller that saves each slice as it arrives keeps
    the earlier ones when a later request fails (the error is raised there).
    """
    if not is_configured():
        raise NotConfigured(f"{NAME} is not configured.")
    if contexts is not None and len(contexts) != len(texts):
        raise MachineTranslationError("Vertex AI needs one context per text.")
    language = LANGUAGE_NAMES.get((target or "").split("-")[0], target)
    pos = 0
    pieces = [
        piece for part in _chunks([mask(t) for t in texts]) for piece in _split(part)
    ]
    for chunk in pieces:
        notes = contexts[pos:pos + len(chunk)] if contexts is not None else [""] * len(chunk)
        pos += len(chunk)
        yield [unmask(d) for d in _translate_piece(chunk, notes, target, language, settings)]
