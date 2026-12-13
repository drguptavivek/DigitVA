"""Azure Translator v3 client for machine-drafted UI strings (digitva-cqw9).

Policy: docs/policy/ui-strings.md ("Machine candidates"). Only English UI text
is sent: never a user's data. The key is read from config, never logged and
never put in a message that reaches a caller.

``{name}`` and ``${name}`` placeholders are wrapped in a ``notranslate`` span
and the request is sent as HTML, so Azure leaves them alone. The span is
unwrapped afterwards; a placeholder Azure still mangled shows up as a changed
placeholder set, which the caller rejects.
"""

import html
import logging
import re
import sys
import time

import requests
from flask import current_app

log = logging.getLogger(__name__)

#: Our request size, well under Azure's 1000 texts / 50,000 characters, so one
#: 429 costs little and the per-minute budget below is spent in small steps.
MAX_ITEMS = 100
MAX_CHARS = 10_000
MAX_ATTEMPTS = 6  # five retries
_BACKOFF_SECONDS = (1, 2, 4, 8, 16)  # network errors and other 5xx
_RATE_LIMIT_WAIT = 60  # 429/503 without Retry-After: the limit is per minute
_MAX_RETRY_AFTER = 120
_WINDOW_SECONDS = 60
_DEFAULT_CHARS_PER_MINUTE = 30_000  # F0 allows about 33,300
_TIMEOUT = (5, 30)  # connect, read

# Markup tags are shielded too (a questionnaire guidance note carries <span ...>).
_PLACEHOLDER_RE = re.compile(r"\$\{[^}]*\}|\{\w+\}|</?[A-Za-z][^<>]*>")
_SPAN_RE = re.compile(r'<span class="notranslate">(.*?)</span>', re.DOTALL)

_sleep = time.sleep  # seams: tests inject a fake clock and do not wait
_clock = time.monotonic
_sent: list[tuple[float, int]] = []  # (time, characters) of recent requests, oldest first


class MachineTranslationError(RuntimeError):
    """The provider could not translate. The message never holds the key."""


class NotConfigured(MachineTranslationError):
    """The provider's settings are absent."""


NAME = "Azure Translator"


#: Indic scripts by Unicode block. A draft in one language must not carry letters of
#: another script: a model can slip into a neighbouring script mid-sentence (Odia
#: text with Bengali letters), and the other checks (markup, placeholders) pass it.
_SCRIPT_BLOCKS = {
    "deva": (0x0900, 0x097F), "beng": (0x0980, 0x09FF), "guru": (0x0A00, 0x0A7F),
    "gujr": (0x0A80, 0x0AFF), "orya": (0x0B00, 0x0B7F), "taml": (0x0B80, 0x0BFF),
    "telu": (0x0C00, 0x0C7F), "knda": (0x0C80, 0x0CFF), "mlym": (0x0D00, 0x0D7F),
    "sinh": (0x0D80, 0x0DFF), "thai": (0x0E00, 0x0E7F), "laoo": (0x0E80, 0x0EFF),
    "mymr": (0x1000, 0x109F),
}
_LOCALE_SCRIPT = {
    "hi": "deva", "kok": "deva", "mr": "deva", "ne": "deva", "mai": "deva", "bho": "deva",
    "bn": "beng", "as": "beng", "pa": "guru", "gu": "gujr", "or": "orya",
    "ta": "taml", "te": "telu", "kn": "knda", "ml": "mlym",
    "si": "sinh", "th": "thai", "lo": "laoo", "my": "mymr",
}


def script_ok(locale: str, text: str) -> bool:
    """False when ``text`` has letters of an Indic script other than the language's own.

    The danda (U+0964/0965) is shared by every script and is allowed. A language
    this table does not know (Urdu, Sindhi, Khasi) is not checked.
    """
    own = _LOCALE_SCRIPT.get((locale or "").split("-")[0])
    if own is None:
        return True
    for ch in text or "":
        code = ord(ch)
        if code in (0x0964, 0x0965):
            continue
        for name, (low, high) in _SCRIPT_BLOCKS.items():
            if low <= code <= high and name != own:
                return False
    return True


def provider(name=None):
    """The active machine-drafting module: Azure (default), Vertex AI, or Anthropic.

    ``name`` (a per-run override) wins; else ``MACHINE_TRANSLATION_PROVIDER``. An
    unknown value falls back to Azure with a warning so an admin page never
    fails on a typo. All modules share the interface and the error classes.
    """
    name = (name or current_app.config.get("MACHINE_TRANSLATION_PROVIDER") or "azure").strip().lower()
    if name == "vertex":
        from app.services import vertex_translation_service

        return vertex_translation_service
    if name == "anthropic":
        from app.services import anthropic_translation_service

        return anthropic_translation_service
    if name != "azure":
        log.warning("unknown MACHINE_TRANSLATION_PROVIDER %r; using azure", name)
    return sys.modules[__name__]


_MODEL_RE = re.compile(r"^[A-Za-z0-9._-]{1,64}$")
_LOCATION_RE = re.compile(r"^[a-z0-9-]{1,32}$")


def validate_overrides(provider=None, model=None, location=None) -> None:
    """Raise ValueError (naming the field, never a value) for a bad per-run override.

    ``model`` applies only to Vertex or Anthropic, and ``location`` applies only
    to Vertex.
    """
    if provider is not None and provider not in ("azure", "vertex", "anthropic"):
        raise ValueError("provider must be azure, vertex, or anthropic.")
    for name, value, pattern in (("model", model, _MODEL_RE), ("location", location, _LOCATION_RE)):
        if value is not None and not (isinstance(value, str) and pattern.fullmatch(value)):
            raise ValueError(f"{name} is not a valid value.")
    if model is not None or location is not None:
        effective = (provider or current_app.config.get("MACHINE_TRANSLATION_PROVIDER") or "azure").strip().lower()
        if location is not None and effective != "vertex":
            raise ValueError("location applies only to the vertex provider.")
        if model is not None and effective not in ("vertex", "anthropic"):
            raise ValueError("model applies only to the vertex or anthropic providers.")


def is_configured(settings=None) -> bool:
    """``settings`` (per-run overrides) is accepted for the shared interface; Azure has none."""
    cfg = current_app.config
    return bool(cfg.get("AZURE_TRANSLATOR_KEY") and cfg.get("AZURE_TRANSLATOR_REGION"))


def mask(text: str) -> str:
    """Escape the text for HTML and shield each placeholder from translation."""
    parts, last = [], 0
    for m in _PLACEHOLDER_RE.finditer(text):
        parts.append(html.escape(text[last:m.start()], quote=False))
        parts.append(f'<span class="notranslate">{m.group(0)}</span>')
        last = m.end()
    parts.append(html.escape(text[last:], quote=False))
    return "".join(parts)


def unmask(text: str) -> str:
    return html.unescape(_SPAN_RE.sub(lambda m: m.group(1), text))


def _chunks(items: list[str]):
    chunk, size = [], 0
    for item in items:
        if chunk and (len(chunk) >= MAX_ITEMS or size + len(item) > MAX_CHARS):
            yield chunk
            chunk, size = [], 0
        chunk.append(item)
        size += len(item)
    if chunk:
        yield chunk


def _pace(chars: int) -> None:
    """Sleep, if needed, so the characters sent in any 60 s stay within budget.

    The window is per process (module state), so it spans languages and jobs.
    """
    budget = current_app.config.get("AZURE_TRANSLATOR_CHARS_PER_MINUTE") or _DEFAULT_CHARS_PER_MINUTE
    now = _clock()
    _sent[:] = [(t, c) for t, c in _sent if now - t < _WINDOW_SECONDS]
    used, wait = sum(c for _, c in _sent), 0.0
    for t, c in _sent:  # oldest first: how long until enough has left the window
        if used + chars <= budget:
            break
        used -= c
        wait = t + _WINDOW_SECONDS - now
    if wait > 0:
        _sleep(wait)
        now += wait
    _sent.append((now, chars))


def _post(url: str, headers: dict, body: list[dict]) -> list[dict]:
    """One paced request, retried on 429, 5xx and network failures.

    429/503 wait for ``Retry-After`` (else a minute: the limit is per minute).
    """
    chars = sum(len(b["Text"]) for b in body)
    for attempt in range(MAX_ATTEMPTS):
        retry_after = None
        _pace(chars)
        try:
            response = requests.post(url, headers=headers, json=body, timeout=_TIMEOUT)
        except requests.RequestException as exc:
            # The class only: a message can carry the URL.
            log.warning("azure translator request failed: %s", type(exc).__name__)
            status = None
        else:
            status = response.status_code
            if status == 200:
                return response.json()
            if status != 429 and status < 500:
                raise MachineTranslationError(f"Azure Translator refused the request ({status}).")
            log.warning("azure translator answered %s", status)
            if status in (429, 503):
                try:
                    retry_after = min(float(response.headers.get("Retry-After", "")), _MAX_RETRY_AFTER)
                except ValueError:
                    retry_after = _RATE_LIMIT_WAIT
        if attempt < MAX_ATTEMPTS - 1:
            _sleep(retry_after if retry_after is not None else _BACKOFF_SECONDS[attempt])
    raise MachineTranslationError(
        "Azure Translator did not answer"
        + (f" (last status {status})." if status else " (network error).")
    )


def translate_batch(texts: list[str], target: str, settings=None) -> list[str]:
    """English ``texts`` into ``target``, same order. Raises on any failure."""
    return [t for part in translate_chunks(texts, target, settings) for t in part]


def translate_chunks(texts: list[str], target: str, settings=None):
    """Yield the translation of each request-sized slice of ``texts`` in order.

    A caller that saves each slice as it arrives keeps the earlier ones when a
    later request fails (the error is raised at that point).
    """
    if not is_configured():
        raise NotConfigured("Azure Translator is not configured.")
    cfg = current_app.config
    url = f"{cfg['AZURE_TRANSLATOR_ENDPOINT']}/translate"
    url += f"?api-version=3.0&from=en&to={target}&textType=html"
    headers = {
        "Ocp-Apim-Subscription-Key": cfg["AZURE_TRANSLATOR_KEY"],
        "Ocp-Apim-Subscription-Region": cfg["AZURE_TRANSLATOR_REGION"],
        "Content-Type": "application/json",
    }
    for chunk in _chunks([mask(t) for t in texts]):
        data = _post(url, headers, [{"Text": t} for t in chunk])
        if not isinstance(data, list) or len(data) != len(chunk):
            raise MachineTranslationError("Azure Translator returned an unexpected answer.")
        try:
            part = [unmask(d["translations"][0]["text"]) for d in data]
        except (KeyError, IndexError, TypeError):
            raise MachineTranslationError("Azure Translator returned an unexpected answer.") from None
        yield part
