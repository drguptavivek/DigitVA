"""OpenAI GPT client for single-item translation proposals, in context.

Shares the exact same interface, prompt rules, bounded glossary, and English
``context`` support as :mod:`app.services.vertex_translation_service` and
:mod:`app.services.anthropic_translation_service`. Only English source text and
English context are sent, never user data. The API key is read from config and
never logged or put in an error message.
"""

import json
import logging
import re
import time
from functools import lru_cache

import httpx
from flask import current_app

from app.services.machine_translation_service import (
    MachineTranslationError,
    NotConfigured,
    _chunks,
    mask,
    unmask,
)
from app.services.vertex_translation_service import (
    _PROMPT,
    LANGUAGE_NAMES,
    _as_text,
    _glossary_block,
    _split,
)

log = logging.getLogger(__name__)

NAME = "OpenAI"
ACCEPTS_CONTEXT = True

MAX_ATTEMPTS = 9
_BACKOFF_SECONDS = (2, 4, 8, 16, 32, 60, 60, 60)
_MIN_INTERVAL = 0.5
_MAX_COMPLETION_TOKENS = 16384
_REQUEST_TIMEOUT_SECONDS = 180.0
_DEFAULT_MODEL = "gpt-6.2-sol"
_CHAT_COMPLETIONS_URL = "https://api.openai.com/v1/chat/completions"
_SYSTEM_INSTRUCTION = (
    "You are a careful medical questionnaire translator. "
    "Reply with only a valid JSON array of strings matching the exact item count."
)
_NETWORK_LIBS = {"httpx", "httpcore", "requests", "urllib3", "ssl", "socket"}
_FENCE_START_RE = re.compile(r"^```(?:json)?\s*\n?", re.IGNORECASE)
_FENCE_END_RE = re.compile(r"\n?```\s*$")

_sleep = time.sleep
_clock = time.monotonic
_last_request = [None]


def _transient(exc: Exception, status) -> bool:
    if isinstance(
        exc,
        (
            httpx.ConnectError,
            httpx.ReadTimeout,
            httpx.WriteTimeout,
            httpx.PoolTimeout,
            httpx.RemoteProtocolError,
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
    return bool(current_app.config.get("OPENAI_API_KEY"))


@lru_cache(maxsize=2)
def _client(api_key: str) -> httpx.Client:
    """Reuse one HTTPX client per key for connection pooling without logging headers."""
    return httpx.Client(
        timeout=_REQUEST_TIMEOUT_SECONDS,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
    )


def _generate(prompt: str, settings=None) -> str:
    """One model call returning the reply text (tests patch this seam)."""
    settings = settings or {}
    cfg = current_app.config
    client = _client(cfg["OPENAI_API_KEY"])
    model = settings.get("model") or cfg.get("OPENAI_TRANSLATION_MODEL") or _DEFAULT_MODEL
    response = client.post(
        _CHAT_COMPLETIONS_URL,
        json={
            "model": model,
            "max_completion_tokens": _MAX_COMPLETION_TOKENS,
            "messages": [
                {"role": "system", "content": _SYSTEM_INSTRUCTION},
                {"role": "user", "content": prompt},
            ],
        },
    )
    if response.status_code >= 400:
        err = MachineTranslationError(f"OpenAI returned status {response.status_code}.")
        err.status_code = response.status_code
        raise err
    payload = response.json()
    choices = payload.get("choices") or []
    if not choices:
        return ""
    message = choices[0].get("message") or {}
    content = message.get("content")
    return content if isinstance(content, str) else ""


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
        except Exception as exc:  # noqa: BLE001 - network errors vary; only class and HTTP status logged
            status = getattr(exc, "status_code", None)
            if not _transient(exc, status):
                log.warning("openai translation refused: %s %s", type(exc).__name__, status)
                raise MachineTranslationError(
                    f"OpenAI refused the request ({status})."
                    if isinstance(status, int)
                    else "OpenAI could not be called: check the API key and model."
                ) from None
            log.warning("openai translation request failed: %s %s", type(exc).__name__, status)
        if attempt < MAX_ATTEMPTS - 1:
            _sleep(_BACKOFF_SECONDS[attempt])
    raise MachineTranslationError(
        "OpenAI did not answer"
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
        "openai translation answer rejected: sent=%d chars=%d reply_chars=%d parsed=%s got=%s",
        len(chunk),
        sum(len(t) for t in chunk),
        len(reply),
        type(data).__name__,
        len(data) if isinstance(data, list) else "-",
    )
    if len(chunk) == 1:
        raise MachineTranslationError("OpenAI returned an unexpected answer.")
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
        raise MachineTranslationError("OpenAI needs one context per text.")
    language = LANGUAGE_NAMES.get((target or "").split("-")[0], target)
    pos = 0
    pieces = [
        piece for part in _chunks([mask(t) for t in texts]) for piece in _split(part)
    ]
    for chunk in pieces:
        notes = contexts[pos : pos + len(chunk)] if contexts is not None else [""] * len(chunk)
        pos += len(chunk)
        yield [unmask(d) for d in _translate_piece(chunk, notes, target, language, settings)]
