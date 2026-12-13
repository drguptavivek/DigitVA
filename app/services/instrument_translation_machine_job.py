"""Machine-draft the missing questionnaire translations (digitva-m2ve).

Policy: docs/policy/va-form-project-configuration.md ("Azure machine drafts for
missing questionnaire strings"). For each locale the job finds the reference
items with no ``map_instrument_translations`` row and no pending suggestion,
asks the machine provider (Azure Translator, or Vertex AI with context) and inserts ``source='machine'`` rows with
``ON CONFLICT DO NOTHING``: an existing row is never touched and nothing it
writes is served until an administrator accepts or edits it.

One run at a time (a Redis lock); the last run's counts are kept in Redis for
the admin page. Shared by the Celery task, the admin route and the CLI.
"""

import json
import logging
import uuid
from datetime import UTC, datetime

import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import insert as pg_insert

from app import db
from app.models.map_instrument_translation_suggestions import (
    SUGGESTION_PENDING,
    MapInstrumentTranslationSuggestions as Suggestions,
)
from app.models.mas_instrument_locales import (
    FIELD_LABEL,
    ITEM_KIND_QUESTION,
    SOURCE_EDITED,
    SOURCE_IMPORTED,
    SOURCE_MACHINE,
    MapInstrumentTranslations as Translations,
    MasInstrumentLocales,
)
from app.services import machine_translation_context as contexts
from app.services import machine_translation_service as azure
from app.services import ui_string_machine_job as ui_job
from app.services import ui_string_service as uis
from app.services.instrument_translation_service import (
    _REFERENCE_RE,
    _TAG_RE,
    BASE_INSTRUMENT_CODE,
    MAX_TRANSLATION_TEXT_CHARS,
    InstrumentTranslationError,
    InvalidTranslationText,
    reference_items,
    validate_translation_text,
)

log = logging.getLogger(__name__)

LOCK_KEY = "digitva_instrument_machine_translate:lock"
STATUS_KEY = "digitva_instrument_machine_translate:status"
AlreadyRunning = ui_job.AlreadyRunning


#: Our locale code (the XLSForm/ODK language code) to Azure Translator's
#: language code, for the Indian languages Azure Translator supports (v3
#: language list). A region suffix is ignored (``hi-IN`` -> ``hi``). Khasi
#: (``kha``) is not supported, so it is created but drafted by hand or XLIFF.
AZURE_CODES = {
    "af": "af", "as": "as", "bho": "bho", "bn": "bn", "es": "es", "fil": "fil",
    "fr": "fr", "gu": "gu", "hi": "hi", "id": "id", "kn": "kn", "kok": "gom",
    "lo": "lo", "mai": "mai", "ml": "ml", "mr": "mr", "ms": "ms",
    "my": "my", "ne": "ne", "or": "or", "pa": "pa", "pt": "pt",
    "sd": "sd", "si": "si", "sw": "sw", "ta": "ta", "te": "te", "th": "th",
    "ur": "ur", "vi": "vi", "zu": "zu",
}


def azure_code(locale: str) -> str | None:
    """Azure's code for ``locale``, or ``None`` when Azure does not support it."""
    return AZURE_CODES.get((locale or "").split("-")[0])


def provider_code(locale: str, prov=None) -> str | None:
    """Target language code for ``locale`` under ``prov``, or ``None`` if unsupported."""
    if prov is None:
        prov = azure.provider()
    base = (locale or "").split("-")[0]
    if getattr(prov, "ACCEPTS_CONTEXT", False):
        from app.services import vertex_translation_service as vertex

        return base if base in vertex.LANGUAGE_NAMES else None
    return azure_code(locale)


def supported_locales(instrument_code: str = BASE_INSTRUMENT_CODE, provider=None) -> list[str]:
    """Set-up locales of the instrument that the active (or given) provider supports, sorted."""
    prov = azure.provider(provider) if (provider is None or isinstance(provider, str)) else provider
    have = db.session.scalars(
        sa.select(MasInstrumentLocales.locale_code)
        .where(MasInstrumentLocales.instrument_code == instrument_code)
    )
    return sorted(c for c in have if provider_code(c, prov))


def _redis():
    return ui_job._redis()


def last_run() -> dict | None:
    """The running or last-finished run, or ``None`` (also without Redis)."""
    client = _redis()
    if client is None:
        return None
    try:
        raw = client.get(STATUS_KEY)
    except Exception:  # noqa: BLE001 - status is informational
        return None
    return json.loads(raw) if raw else None


def _lock_key(locale: str) -> str:
    """One lock per language: different languages may be drafted at the same time."""
    return f"{LOCK_KEY}:{locale}"


def _acquire_all(client, token: str, keys: list[str]) -> bool:
    """Take every key or none. The old single ``LOCK_KEY`` still blocks."""
    if client is None:
        return True  # ponytail: no Redis, no mutual exclusion; runs are idempotent
    if client.exists(LOCK_KEY):
        return False
    taken = []
    for key in keys:
        if client.set(key, token, nx=True, ex=ui_job.LOCK_TTL_SECONDS):
            taken.append(key)
        else:
            for done in taken:
                ui_job._release(client, token, done)
            return False
    return True


def is_running() -> bool:
    """Whether any language is being drafted."""
    client = _redis()
    try:
        return bool(client is not None and (
            client.exists(LOCK_KEY) or next(client.scan_iter(match=f"{LOCK_KEY}:*", count=100), None)
        ))
    except Exception:  # noqa: BLE001 - the run itself will meet the lock
        return False


def _acceptable(candidate: str, english: str) -> bool:
    """Valid text whose references, placeholders and tags are the English's."""
    candidate = (candidate or "").strip()
    if not candidate or len(candidate) > MAX_TRANSLATION_TEXT_CHARS:
        return False
    try:
        validate_translation_text(candidate, english)
    except InvalidTranslationText:
        return False
    return (
        sorted(_REFERENCE_RE.findall(candidate)) == sorted(_REFERENCE_RE.findall(english))
        and uis._placeholders(candidate) == uis._placeholders(english)
        and sorted(_TAG_RE.findall(candidate)) == sorted(_TAG_RE.findall(english))
    )


def _missing(instrument_code: str, locale: str, reference: dict) -> list[tuple]:
    """Reference keys with no translation row and no pending suggestion."""
    held = set(
        db.session.execute(
            sa.select(Translations.item_kind, Translations.item_key, Translations.field)
            .where(
                Translations.instrument_code == instrument_code,
                Translations.locale_code == locale,
            )
        ).tuples()
    )
    held |= set(
        db.session.execute(
            sa.select(Suggestions.item_kind, Suggestions.item_key, Suggestions.field)
            .where(
                Suggestions.instrument_code == instrument_code,
                Suggestions.locale_code == locale,
                Suggestions.status == SUGGESTION_PENDING,
            )
        ).tuples()
    )
    return sorted(k for k, text in reference.items() if k not in held and (text or "").strip())


def _run_locale(instrument_code, locale, reference, dry_run, limit, client=None, token="",
                context=None, overrides=None, use_context: bool = False, questions=None) -> dict:
    result = {"created": 0, "rejected": 0, "skipped": 0, "errors": 0}
    if db.session.get(MasInstrumentLocales, (instrument_code, locale)) is None:
        result.update(errors=1, error=f"No {locale!r} translation exists for {instrument_code}.")
        return result
    todo = _missing(instrument_code, locale, reference)
    result["skipped"] = len(reference) - len(todo)
    if limit is not None:
        todo = todo[:limit]
    if dry_run:
        result["would_create"] = len(todo)
        return result
    if not todo:
        return result
    if use_context and context is None:
        human_labels = {
            (ITEM_KIND_QUESTION, item_key, FIELD_LABEL): text
            for item_key, text in db.session.execute(
                sa.select(Translations.item_key, Translations.text).where(
                    Translations.instrument_code == instrument_code,
                    Translations.locale_code == locale,
                    Translations.item_kind == ITEM_KIND_QUESTION,
                    Translations.field == FIELD_LABEL,
                    Translations.source.in_((SOURCE_IMPORTED, SOURCE_EDITED)),
                )
            ).tuples()
            if (text or "").strip()
        }
        context = contexts.instrument_contexts(reference, questions=questions, translated=human_labels)
    # Each request's drafts are committed before the next is sent, so a later
    # failure keeps them and a rerun drafts only what is still missing.
    now, pos = datetime.now(UTC), 0
    # End the read transaction: a model call can outlast the database's
    # idle_in_transaction_session_timeout (30 s), which would kill the connection.
    # Nothing is pending here, so commit (a rollback would drop a caller's fixtures).
    db.session.commit()
    try:
        # ``context`` is set only for a provider that can use it (Vertex / Anthropic).
        prov = azure.provider((overrides or {}).get("provider"))
        target_code = provider_code(locale, prov)
        extra = ([context(k) for k in todo],) if context else ()
        kw = {"settings": overrides} if overrides else {}
        for translated in prov.translate_chunks(
            [reference[k] for k in todo], target_code, *extra, **kw
        ):
            keys, pos = todo[pos:pos + len(translated)], pos + len(translated)
            for key, text in zip(keys, translated):
                if not _acceptable(text, reference[key]) or not azure.script_ok(locale, text):
                    result["rejected"] += 1
                    continue
                kind, item_key, field = key
                inserted = db.session.execute(
                    pg_insert(Translations)
                    .values(
                        instrument_code=instrument_code, locale_code=locale,
                        item_kind=kind, item_key=item_key, field=field,
                        text=text.strip(), source=SOURCE_MACHINE,
                        updated_by=None, updated_at=now,
                    )
                    .on_conflict_do_nothing()
                )
                if inserted.rowcount:
                    result["created"] += 1
                else:
                    result["skipped"] += 1
            db.session.commit()
            ui_job._refresh(client, token, _lock_key(locale))
    except azure.MachineTranslationError as exc:
        db.session.rollback()
        log.warning("machine translation of %s failed: %s", locale, exc)
        result.update(errors=1, error=str(exc))
    return result


def run(locales=None, dry_run: bool = False, limit: int | None = None,
        instrument_code: str = BASE_INSTRUMENT_CODE, overrides: dict | None = None) -> dict:
    """Create machine drafts; per-locale counts are under ``results``.

    ``overrides`` is an optional ``{"provider", "model", "location"}`` dict for
    this run only; it is validated and passed down, never written to the config.
    The provider is otherwise ``MACHINE_TRANSLATION_PROVIDER`` (Azure by default).
    Raises :class:`~app.services.machine_translation_service.NotConfigured`
    (unless ``dry_run``), :class:`AlreadyRunning`, or ``InstrumentTranslationError``
    for a locale outside the machine set.
    """
    overrides = {k: v for k, v in (overrides or {}).items() if v is not None}
    azure.validate_overrides(**overrides)
    prov = azure.provider(overrides.get("provider"))
    chosen = list(locales) if locales else supported_locales(instrument_code, prov)
    for code in chosen:
        if not provider_code(code, prov):
            raise InstrumentTranslationError(f"{code!r} is not a machine-translation locale.")
    if not dry_run and not prov.is_configured(overrides):
        raise azure.NotConfigured(f"{prov.NAME} is not configured.")
    reference = reference_items(instrument_code)
    use_context = not dry_run and getattr(prov, "ACCEPTS_CONTEXT", False)
    questions = contexts.load_questions() if use_context else None
    log.info("machine translation of %s with %s", instrument_code, prov.NAME)

    client = _redis()
    token = uuid.uuid4().hex
    if not _acquire_all(client, token, [_lock_key(code) for code in chosen]):
        raise AlreadyRunning("A machine-translation run is already in progress for one of these languages.")
    status = {
        "state": "running", "dry_run": dry_run, "instrument_code": instrument_code,
        "provider": prov.NAME,
        "started_at": datetime.now(UTC).isoformat(), "results": {},
    }
    status.update({k: overrides[k] for k in ("model", "location") if overrides.get(k)})
    if not dry_run:
        ui_job._save(client, status, STATUS_KEY)
    try:
        for code in chosen:
            status["results"][code] = _run_locale(
                instrument_code, code, reference, dry_run, limit, client, token,
                overrides=overrides, use_context=use_context, questions=questions,
            )
            if not dry_run:
                ui_job._save(client, status, STATUS_KEY)
        status["state"] = "done"
    except Exception:
        db.session.rollback()
        status["state"] = "failed"
        raise
    finally:
        status["finished_at"] = datetime.now(UTC).isoformat()
        if not dry_run:
            ui_job._save(client, status, STATUS_KEY)
        for code in chosen:
            ui_job._release(client, token, _lock_key(code))
    return status
