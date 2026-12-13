"""Anthropic Claude client for machine-drafted translations, in context.

Policy: docs/policy/ui-strings.md ("Machine providers"). The third provider
beside Azure Translator (``machine_translation_service``) and Google Vertex AI
(``vertex_translation_service``), sharing the exact same interface, prompt,
bounded glossary, and English ``context`` support. Only English source text and
English context are sent, never user data. The API key is read from config and
never logged or put in an error message.
"""

import json
import logging
import re
import time
from functools import lru_cache

from flask import current_app

from app.services.machine_translation_service import (
    MachineTranslationError,
    NotConfigured,
    _chunks,
    mask,
    unmask,
)
from app.services.vertex_translation_service import (
    LANGUAGE_NAMES,
    _PROMPT,
    _as_text,
    _glossary_block,
    _split,
)

log = logging.getLogger(__name__)

NAME = "Anthropic Claude"
ACCEPTS_CONTEXT = True

MAX_ATTEMPTS = 9
_BACKOFF_SECONDS = (2, 4, 8, 16, 32, 60, 60, 60)
_MIN_INTERVAL = 1.0
_MAX_OUTPUT_TOKENS = 16384
_REQUEST_TIMEOUT_SECONDS = 180.0
_DEFAULT_MODEL = "claude-sonnet-5-5"
_SYSTEM_INSTRUCTION = (
    "You are a careful medical questionnaire translator. "
    "Reply with only a valid JSON array of strings matching the exact item count."
)
_NETWORK_LIBS = {"httpx", "httpcore", "requests", "urllib3", "ssl", "socket"}
_FENCE_START_RE = re.compile(r"^```(?:json)?\s*\n?", re.IGNORECASE)
_FENCE_END_RE = re.compile(r"\n?```\s*$")

_sleep = time.sleep  # seams: tests inject a fake clock and do not wait
_clock = time.monotonic
_last_request = [None]


def _transient(exc: Exception, status) -> bool:
    """Retry 429, 5xx, rate-limit, connection, timeout, and network errors."""
    import anthropic

    if isinstance(
        exc,
        (
            anthropic.RateLimitError,
            anthropic.APIConnectionError,
            anthropic.APITimeoutError,
            OSError,
            TimeoutError,
        ),
    ):
        return True
    if isinstance(status, int):
        return status == 429 or status >= 500
    return type(exc).__module__.split(".")[0] in _NETWORK_LIBS


def _strip_fences(text: str) -> str:
    stripped = (text or "").strip()
    if stripped.startswith("```"):
        stripped = _FENCE_START_RE.sub("", stripped, count=1)
        stripped = _FENCE_END_RE.sub("", stripped, count=1)
    return stripped.strip()


def is_configured(settings=None) -> bool:
    return bool(current_app.config.get("ANTHROPIC_API_KEY"))


@lru_cache(maxsize=2)
def _client(api_key: str):
    """Hold one SDK client per key for the process so HTTP connections are reused."""
    import anthropic

    return anthropic.Anthropic(
        api_key=api_key,
        max_retries=0,
        timeout=_REQUEST_TIMEOUT_SECONDS,
    )


def _generate(prompt: str, settings=None) -> str:
    """One model call returning the reply text (tests patch this seam)."""
    settings = settings or {}
    cfg = current_app.config
    client = _client(cfg["ANTHROPIC_API_KEY"])
    model = (
        settings.get("model")
        or cfg.get("ANTHROPIC_TRANSLATION_MODEL")
        or cfg.get("AI_ANALYTICS_MODEL_ANTHROPIC")
        or _DEFAULT_MODEL
    )
    response = client.messages.create(
        model=model,
        max_tokens=_MAX_OUTPUT_TOKENS,
        system=[
            {
                "type": "text",
                "text": _SYSTEM_INSTRUCTION,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[{"role": "user", "content": prompt}],
    )
    return "".join(
        block.text
        for block in getattr(response, "content", ())
        if getattr(block, "type", None) == "text" and isinstance(getattr(block, "text", None), str)
    )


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
        except Exception as exc:  # noqa: BLE001 - SDK errors vary; only class and HTTP status are logged
            status = getattr(exc, "status_code", None)
            if status is None:
                status = getattr(exc, "code", None)
            if not _transient(exc, status):
                log.warning("anthropic translation refused: %s %s", type(exc).__name__, status)
                raise MachineTranslationError(
                    f"Anthropic Claude refused the request ({status})."
                    if isinstance(status, int)
                    else "Anthropic Claude could not be called: check the API key and model."
                ) from None
            log.warning("anthropic translation request failed: %s %s", type(exc).__name__, status)
        if attempt < MAX_ATTEMPTS - 1:
            _sleep(_BACKOFF_SECONDS[attempt])
    raise MachineTranslationError(
        "Anthropic Claude did not answer"
        + (f" (last status {status})." if status else " (network error).")
    )


def _translate_piece(
    chunk: list[str],
    notes: list[str],
    target: str,
    language: str,
    settings=None,
) -> list[str]:
    """One request; a reply that is not a clean array of strings is retried as two halves."""
    items = json.dumps(
        [{"text": t, "context": c or ""} for t, c in zip(chunk, notes)],
        ensure_ascii=False,
        indent=1,
    )
    glossary = _glossary_block(target, chunk, notes)
    reply = _call(
        _PROMPT.format(language=language, count=len(chunk), items=items, glossary=glossary),
        settings,
    )
    cleaned = _strip_fences(reply)
    try:
        data = json.loads(cleaned)
    except ValueError:
        data = None
    if isinstance(data, list):
        data = [_as_text(d) for d in data]
    if isinstance(data, list) and len(data) == len(chunk) and all(isinstance(d, str) for d in data):
        return data
    log.warning(
        "anthropic translation answer rejected: sent=%d chars=%d reply_chars=%d parsed=%s got=%s item_types=%s",
        len(chunk),
        sum(len(t) for t in chunk),
        len(reply),
        type(data).__name__,
        len(data) if isinstance(data, list) else "-",
        sorted({type(d).__name__ for d in data}) if isinstance(data, list) else "-",
    )
    if len(chunk) == 1:
        raise MachineTranslationError("Anthropic Claude returned an unexpected answer.")
    half = len(chunk) // 2
    return (
        _translate_piece(chunk[:half], notes[:half], target, language, settings)
        + _translate_piece(chunk[half:], notes[half:], target, language, settings)
    )


def translate_batch(
    texts: list[str],
    target: str,
    contexts: list[str] | None = None,
    settings=None,
) -> list[str]:
    """English ``texts`` into ``target``, same order. Raises on any failure."""
    return [t for part in translate_chunks(texts, target, contexts, settings) for t in part]


def translate_chunks(
    texts: list[str],
    target: str,
    contexts: list[str] | None = None,
    settings=None,
):
    """Yield the translation of each request-sized slice of ``texts`` in order."""
    if not is_configured(settings):
        raise NotConfigured(f"{NAME} is not configured.")
    if contexts is not None and len(contexts) != len(texts):
        raise MachineTranslationError("Anthropic Claude needs one context per text.")
    language = LANGUAGE_NAMES.get((target or "").split("-")[0], target)
    pos = 0
    pieces = [
        piece for part in _chunks([mask(t) for t in texts]) for piece in _split(part)
    ]
    for chunk in pieces:
        notes = contexts[pos:pos + len(chunk)] if contexts is not None else [""] * len(chunk)
        pos += len(chunk)
        yield [unmask(d) for d in _translate_piece(chunk, notes, target, language, settings)]
