"""Admin JSON API and panel for instrument display translations.

Thin HTTP layer over ``app.services.instrument_translation_service``; every
rule -- what an edit may touch, what an import writes -- lives there. Routes
hang off the ``admin`` blueprint
(``/admin/api/instrument-translations/...``) the same way
``app/routes/admin_organization.py`` and ``app/routes/admin_icd11.py`` do.

API first (decided 2026-09-19): every route here returns JSON and the panel is
a JavaScript client of them. The panel template receives no state through
template context beyond the instrument code it defaults to and whether the
viewer is an admin (which cards to show).

Translators (owner 2026-12-12): a user allocated languages in
``auth_translator_locales`` may read, edit, accept, export XLIFF and JSON for,
approve and activate those languages only; deactivating, import, adding a
language, machine drafts and the translator list stay admin only. Policy:
docs/policy/translator-access.md.

Plan: docs/planning/web-capture-project-configuration-plan.md (WP6).
"""

import logging
import tempfile
from pathlib import Path

from flask import Response, jsonify, render_template, request
from flask_login import current_user
from werkzeug.utils import secure_filename

from app import db, limiter
from app.decorators import role_required
from app.models.mas_instrument_locales import SOURCE_EDITED, SOURCE_IMPORTED
from app.routes._json import _json_dict, _json_error
from app.routes.admin import admin
from app.services import instrument_translation_machine_job as machine_job
from app.services import machine_translation_service as azure
from app.services.authz.translators import (
    TranslatorGrantError,
    can_translate,
    known_locale_codes,
    known_locale_names,
    list_translators,
    set_translator_locales,
    translator_locales,
)
from app.services.instrument_translation_pdf import (
    PDF_ORIENTATIONS,
    PDF_SECTIONS,
    PDF_VERSIONS,
    pdf_filename,
    render_instrument_pdf,
)
from app.services.instrument_translation_service import (
    BASE_INSTRUMENT_CODE,
    MAX_STRING_PAGE_SIZE,
    XLIFF_EXTENSIONS,
    XLIFF_MEDIA_TYPE,
    InstrumentTranslationError,
    InvalidTranslationText,
    accept_machine_translation,
    create_locale,
    export_translations,
    export_xliff,
    import_translations,
    import_xliff,
    list_questions,
    list_strings,
    locale_status,
    set_locale_active,
    set_locale_lifecycle_state,
    update_string,
    xliff_filename,
)
from app.utils.va_permission.va_permission_01_abortwithflash import (
    va_permission_abortwithflash,
)

log = logging.getLogger(__name__)

_API = "/api/instrument-translations"

#: Upload ceiling. The largest committed source workbook is under 300 KB, so
#: 5 MB is generous; the point is that an unbounded upload is never read into
#: memory or written to disk.
MAX_UPLOAD_BYTES = 5 * 1024 * 1024

#: Read the upload in chunks so the cap is enforced before the file exists.
_UPLOAD_CHUNK = 64 * 1024


def _guard(locale: str | None = None):
    """Admin, or -- when *locale* is given -- a translator allocated it.

    Checked in the body, as the ICD-11 panel routes do: a route open to
    translators carries ``role_required("admin", "translator")``, which admits
    any translator, so this is where the language is checked. Without *locale*
    the route is admin only. Policy: docs/policy/translator-access.md.
    """
    if current_user.is_admin():
        return None
    if locale is None:
        return _json_error("Admin access required.", 403)
    if not can_translate(current_user, locale):
        return _json_error("You are not a translator for this language.", 403)
    return None


def _instrument(raw: str | None) -> str:
    if not isinstance(raw, str):
        return BASE_INSTRUMENT_CODE
    return (raw or BASE_INSTRUMENT_CODE).strip().upper()


# ---------------------------------------------------------------------------
# Panel
# ---------------------------------------------------------------------------


@admin.get("/panels/instrument-translations")
@role_required("admin", "translator")
def admin_panel_instrument_translations():
    """The panel; a translator gets it without the admin-only cards."""
    return render_template(
        "admin/panels/instrument_translations.html",
        instrument_code=_instrument(request.args.get("instrument_code")),
        is_admin=current_user.is_admin(),
    )


@admin.get("/instrument-translations/<instrument_code>/<locale>")
@role_required("admin", "translator")
def admin_instrument_translations_editor(instrument_code, locale):
    """The per-question translation workspace (digitva-8go).

    A page of its own, not an admin-console panel: the console shell tracks
    only one query parameter (``panel``), and this editor needs ``?page=``
    and ``?q=`` to survive a reload, a bookmark and browser back/forward --
    the whole reason it is a page rather than the string list the old panel
    buried a click away.
    """
    if not can_translate(current_user, locale):
        va_permission_abortwithflash("You are not a translator for this language.", 403)
    return render_template(
        "admin/instrument_translations_editor.html",
        instrument_code=_instrument(instrument_code),
        locale=(locale or "").strip(),
    )


# ---------------------------------------------------------------------------
# Locales
# ---------------------------------------------------------------------------


@admin.get(f"{_API}/locales")
@role_required("admin", "translator")
def admin_instrument_translation_locales():
    """Every locale for an admin; a translator's own languages only."""
    instrument_code = _instrument(request.args.get("instrument_code"))
    try:
        rows = locale_status(instrument_code)
    except InstrumentTranslationError as exc:
        return _json_error(str(exc), 400)
    if not current_user.is_admin():
        mine = translator_locales(current_user)
        rows = [row for row in rows if row["locale_code"] in mine]
    return jsonify({"instrument_code": instrument_code, "locales": rows})


@admin.post(f"{_API}/locales")
@role_required("admin")
def admin_instrument_translation_add_locale():
    """Add a language as a draft, inactive locale and queue its machine drafts.

    Approval and activation stay manual (decided 2026-09-20). ``machine`` tells
    the page what happened to drafting: queued, unsupported (the provider does not
    offer the language), not_configured or busy (a run is in progress).
    """
    if err := _guard():
        return err
    payload, err = _json_dict(request)
    if err is not None:
        return err
    code, name = payload.get("locale"), payload.get("language_name")
    if not isinstance(code, str) or not isinstance(name, str):
        return _json_error("locale and language_name are required.", 400)
    instrument_code = _instrument(payload.get("instrument_code"))
    try:
        create_locale(instrument_code, code, name, actor_id=current_user.user_id)
    except InstrumentTranslationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    db.session.commit()
    code = code.strip()
    if not machine_job.provider_code(code):
        machine = "unsupported"
    elif not azure.provider().is_configured():
        machine = "not_configured"
    elif machine_job.is_running():
        machine = "busy"
    else:
        from app.tasks.instrument_translation_tasks import machine_translate_instrument

        machine_translate_instrument.delay([code])
        machine = "queued"
    log.info(
        "instrument locale added | by=%s | locale=%s | machine=%s",
        current_user.user_id, code, machine,
    )
    return jsonify({"locale": code, "machine": machine}), 201


@admin.post(f"{_API}/<instrument_code>/<locale>/import")
@role_required("admin")
def admin_instrument_translation_import(instrument_code, locale):
    if err := _guard():
        return err
    uploaded = request.files.get("file")
    if uploaded is None or not uploaded.filename:
        return _json_error("Upload the source workbook as 'file'.", 400)
    name = secure_filename(uploaded.filename)
    if not name.lower().endswith(".xlsx"):
        return _json_error("Only .xlsx workbooks are accepted.", 400)

    cross_check = request.form.get("cross_check") == "1"
    language_name = (request.form.get("language_name") or "").strip() or None
    acknowledge_demotion = request.form.get("acknowledge_demotion") == "1"

    with tempfile.TemporaryDirectory() as tmpdir:
        # The upload keeps its own (sanitised) name inside a private,
        # process-temp directory -- one of the two roots import_translations'
        # path containment allows a workbook to be read from.
        path = Path(tmpdir) / name
        written = 0
        with path.open("wb") as handle:
            while chunk := uploaded.stream.read(_UPLOAD_CHUNK):
                written += len(chunk)
                if written > MAX_UPLOAD_BYTES:
                    return _json_error(
                        f"The workbook is larger than {MAX_UPLOAD_BYTES // (1024 * 1024)} MB.",
                        400,
                    )
                handle.write(chunk)
        try:
            report = import_translations(
                instrument_code,
                locale,
                path,
                cross_check=cross_check,
                actor_id=current_user.user_id,
                language_name=language_name,
                acknowledge_demotion=acknowledge_demotion,
            )
        except InstrumentTranslationError as exc:
            db.session.rollback()
            return _json_error(str(exc), 400)
        except Exception:  # malformed workbook
            db.session.rollback()
            log.exception(
                "instrument translation import failed | %s/%s", instrument_code, locale
            )
            return _json_error("The workbook could not be read.", 400)

    if cross_check:
        db.session.rollback()
    else:
        db.session.commit()
    return jsonify({"report": report.as_dict()})


@admin.post(f"{_API}/<instrument_code>/<locale>/activate")
@role_required("admin", "translator")
def admin_instrument_translation_activate(instrument_code, locale):
    return _set_active(instrument_code, locale, True)


@admin.post(f"{_API}/<instrument_code>/<locale>/deactivate")
@role_required("admin")
def admin_instrument_translation_deactivate(instrument_code, locale):
    return _set_active(instrument_code, locale, False)


def _set_active(instrument_code, locale, active):
    # Deactivation is admin only (owner 2026-12-12); activation is the translator's.
    if err := _guard(locale if active else None):
        return err
    try:
        result = set_locale_active(
            instrument_code, locale, active, actor_id=current_user.user_id,
        )
    except InstrumentTranslationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    db.session.commit()
    return jsonify(result)


@admin.post(f"{_API}/<instrument_code>/<locale>/lifecycle")
@role_required("admin", "translator")
def admin_instrument_translation_lifecycle(instrument_code, locale):
    """Move a locale between draft, in_review and approved."""
    if err := _guard(locale):
        return err
    payload, err = _json_dict(request)
    if err is not None:
        return err
    raw_state = payload.get("state")
    state = raw_state.strip() if isinstance(raw_state, str) else ""
    if not state:
        return _json_error("state is required.", 400)
    try:
        result = set_locale_lifecycle_state(
            instrument_code, locale, state, actor_id=current_user.user_id,
        )
    except InstrumentTranslationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    db.session.commit()
    return jsonify(result)


# ---------------------------------------------------------------------------
# Strings
# ---------------------------------------------------------------------------


@admin.get(f"{_API}/<instrument_code>/<locale>/strings")
@role_required("admin", "translator")
def admin_instrument_translation_strings(instrument_code, locale):
    if err := _guard(locale):
        return err
    try:
        page = int(request.args.get("page") or 1)
        page_size = int(request.args.get("page_size") or 50)
    except ValueError:
        return _json_error("page and page_size must be whole numbers.", 400)
    try:
        return jsonify(
            list_strings(
                instrument_code,
                locale,
                search=request.args.get("q"),
                page=page,
                # Clamped again in the service; the ceiling is never the
                # caller's to choose.
                page_size=min(page_size, MAX_STRING_PAGE_SIZE),
            )
        )
    except InstrumentTranslationError as exc:
        return _json_error(str(exc), 400)


@admin.get(f"{_API}/<instrument_code>/<locale>/questions")
@role_required("admin", "translator")
def admin_instrument_translation_questions(instrument_code, locale):
    """One page of the questionnaire in form order, one row per question."""
    if err := _guard(locale):
        return err
    try:
        page = int(request.args.get("page") or 1)
        page_size = int(request.args.get("page_size") or 50)
    except ValueError:
        return _json_error("page and page_size must be whole numbers.", 400)
    try:
        return jsonify(
            list_questions(
                instrument_code,
                locale,
                search=request.args.get("q"),
                missing=request.args.get("missing", "all"),
                extension=request.args.get("extension", "all"),
                page=page,
                # Clamped again in the service; the ceiling is never the
                # caller's to choose.
                page_size=min(page_size, MAX_STRING_PAGE_SIZE),
            )
        )
    except InstrumentTranslationError as exc:
        return _json_error(str(exc), 400)


@admin.put(f"{_API}/<instrument_code>/<locale>/strings")
@role_required("admin", "translator")
def admin_instrument_translation_put_string(instrument_code, locale):
    if err := _guard(locale):
        return err
    payload, err = _json_dict(request)
    if err is not None:
        return err
    fields = {
        key: payload.get(key) for key in ("item_kind", "item_key", "field", "text")
    }
    for key, value in fields.items():
        if not isinstance(value, str) or not value.strip():
            return _json_error(f"{key} is required.", 400)
    try:
        result = update_string(
            instrument_code,
            locale,
            item_kind=fields["item_kind"],
            item_key=fields["item_key"],
            field=fields["field"],
            text=fields["text"],
            actor_id=current_user.user_id,
        )
    except InvalidTranslationText as exc:
        db.session.rollback()
        return jsonify({"error": str(exc), "code": exc.code}), 422
    except InstrumentTranslationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    db.session.commit()
    return jsonify(result)


@admin.post(f"{_API}/<instrument_code>/<locale>/strings/accept")
@role_required("admin", "translator")
def admin_instrument_translation_accept_string(instrument_code, locale):
    """Promote one machine-translated string to 'edited' without retyping it."""
    if err := _guard(locale):
        return err
    payload, err = _json_dict(request)
    if err is not None:
        return err
    fields = {key: payload.get(key) for key in ("item_kind", "item_key", "field")}
    for key, value in fields.items():
        if not isinstance(value, str) or not value.strip():
            return _json_error(f"{key} is required.", 400)
    try:
        result = accept_machine_translation(
            instrument_code,
            locale,
            item_kind=fields["item_kind"],
            item_key=fields["item_key"],
            field=fields["field"],
            actor_id=current_user.user_id,
        )
    except InstrumentTranslationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    db.session.commit()
    return jsonify(result)


# ---------------------------------------------------------------------------
# Machine drafts (digitva-m2ve)
# ---------------------------------------------------------------------------


@admin.get(f"{_API}/machine-translate")
@role_required("admin")
def admin_instrument_translation_machine_status():
    """Whether the machine provider is configured, whether a run is going, and the last run."""
    if err := _guard():
        return err
    return jsonify(
        {
            "configured": azure.provider().is_configured(),
            "running": machine_job.is_running(),
            "last_run": machine_job.last_run(),
            "locales": machine_job.supported_locales(),
        }
    )


@admin.post(f"{_API}/machine-translate")
@role_required("admin")
def admin_instrument_translation_machine_translate():
    """Queue the drafting job for every machine language or a chosen few."""
    if err := _guard():
        return err
    payload, err = _json_dict(request)
    if err is not None:
        return err
    overrides = {k: payload[k] for k in ("provider", "model", "location") if payload.get(k) is not None}
    try:
        azure.validate_overrides(**overrides)
    except ValueError as exc:
        return _json_error(str(exc), 400)
    chosen = payload.get("locales") or []
    supported = machine_job.supported_locales(provider=overrides.get("provider"))
    if not isinstance(chosen, list) or any(c not in supported for c in chosen):
        return _json_error("Choose set-up locales that the machine translation service supports.", 400)
    prov = azure.provider(overrides.get("provider"))
    if not prov.is_configured(overrides):
        return _json_error(f"{prov.NAME} is not configured.", 409)
    if machine_job.is_running():
        return _json_error("A machine-translation run is already in progress.", 409)
    from app.tasks.instrument_translation_tasks import machine_translate_instrument

    machine_translate_instrument.delay(chosen or None, **({"overrides": overrides} if overrides else {}))
    log.info(
        "instrument machine translation queued | by=%s | locales=%s",
        current_user.user_id, chosen or "all",
    )
    return jsonify({"queued": True}), 202


# ---------------------------------------------------------------------------
# XLIFF 2.0 interchange
# ---------------------------------------------------------------------------


@admin.get(f"{_API}/<instrument_code>/<locale>/xliff")
@role_required("admin", "translator")
def admin_instrument_translation_export_xliff(instrument_code, locale):
    """One locale as an XLIFF 2.0 document, for a translator's CAT tool."""
    if err := _guard(locale):
        return err
    try:
        document = export_xliff(instrument_code, locale)
    except InstrumentTranslationError as exc:
        return _json_error(str(exc), 404)
    response = Response(document, mimetype=XLIFF_MEDIA_TYPE)
    # The name is built from a sanitised code and locale, never from input
    # that reaches the header as written.
    response.headers["Content-Disposition"] = (
        f"attachment; filename={xliff_filename(instrument_code, locale)}"
    )
    return response


def _bool_arg(name: str, *, default: bool) -> bool:
    raw = request.args.get(name)
    if raw is None or raw == "":
        return default
    val = raw.strip().lower()
    if val in ("1", "true", "yes"):
        return True
    if val in ("0", "false", "no"):
        return False
    raise InstrumentTranslationError(f"{name} must be 0 or 1.")


@admin.get(f"{_API}/<instrument_code>/<locale>/pdf")
@role_required("admin", "translator")
@limiter.limit("12 per minute")
def admin_instrument_translation_export_pdf(instrument_code, locale):
    """Render one locale's questionnaire as a compact printable review PDF."""
    if err := _guard(locale):
        return err
    version = (request.args.get("version") or "published").strip().lower()
    orientation = (request.args.get("orientation") or "auto").strip().lower()
    section = (request.args.get("section") or "all").strip().lower()
    if version not in PDF_VERSIONS:
        return _json_error(f"version must be one of {', '.join(PDF_VERSIONS)}.", 400)
    if orientation not in PDF_ORIENTATIONS:
        return _json_error(f"orientation must be one of {', '.join(PDF_ORIENTATIONS)}.", 400)
    if section not in PDF_SECTIONS:
        return _json_error(f"section must be one of {', '.join(PDF_SECTIONS)}.", 400)
    try:
        include_guidance = _bool_arg("include_guidance", default=False)
        highlight_issues = _bool_arg("highlight_issues", default=True)
        only_issues = _bool_arg("only_issues", default=False)
    except InstrumentTranslationError as exc:
        return _json_error(str(exc), 400)

    try:
        pdf_bytes, _summary = render_instrument_pdf(
            instrument_code,
            locale,
            version=version,
            include_guidance=include_guidance,
            highlight_issues=highlight_issues,
            only_issues=only_issues,
            orientation=orientation,
            section=section,
            # Pending district-staff suggestions are admin-only (translator-access.md).
            include_suggestions=current_user.is_admin(),
        )
    except InstrumentTranslationError as exc:
        msg = str(exc)
        status = 404 if msg.startswith("No ") and "translation exists" in msg else 400
        return _json_error(msg, status)

    response = Response(pdf_bytes, mimetype="application/pdf")
    response.headers["Content-Disposition"] = (
        f"attachment; filename={pdf_filename(instrument_code, locale, version)}"
    )
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "private, no-store"
    return response


@admin.post(f"{_API}/<instrument_code>/<locale>/xliff")
@role_required("admin")
def admin_instrument_translation_import_xliff(instrument_code, locale):
    """Write the targets of an uploaded XLIFF 2.0 document back into a locale."""
    if err := _guard():
        return err
    uploaded = request.files.get("file")
    if uploaded is None or not uploaded.filename:
        return _json_error("Upload the XLIFF document as 'file'.", 400)
    name = secure_filename(uploaded.filename)
    if not name.lower().endswith(XLIFF_EXTENSIONS):
        return _json_error(
            f"Only {' and '.join(XLIFF_EXTENSIONS)} documents are accepted.", 400
        )
    mark_as = request.form.get("as") or SOURCE_IMPORTED
    if mark_as not in (SOURCE_IMPORTED, SOURCE_EDITED):
        return _json_error(
            f"'as' must be {SOURCE_IMPORTED!r} or {SOURCE_EDITED!r}.", 400
        )
    acknowledge_demotion = request.form.get("acknowledge_demotion") == "1"

    # Read under the cap before anything parses it, the same way the workbook
    # upload does: an unbounded document is never fully read into memory.
    chunks: list[bytes] = []
    size = 0
    while chunk := uploaded.stream.read(_UPLOAD_CHUNK):
        size += len(chunk)
        if size > MAX_UPLOAD_BYTES:
            return _json_error(
                f"The document is larger than {MAX_UPLOAD_BYTES // (1024 * 1024)} MB.",
                400,
            )
        chunks.append(chunk)
    try:
        document = b"".join(chunks).decode("utf-8")
    except UnicodeDecodeError:
        return _json_error("The document is not UTF-8 text.", 400)

    try:
        report = import_xliff(
            instrument_code,
            locale,
            document,
            actor_id=current_user.user_id,
            mark_as=mark_as,
            acknowledge_demotion=acknowledge_demotion,
        )
    except InstrumentTranslationError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    except Exception:  # malformed document the parser accepted but we cannot use
        db.session.rollback()
        log.exception(
            "instrument translation xliff import failed | %s/%s", instrument_code, locale
        )
        return _json_error("The document could not be read.", 400)
    db.session.commit()
    return jsonify({"report": report})


@admin.get(f"{_API}/<instrument_code>/<locale>/export")
@role_required("admin", "translator")
def admin_instrument_translation_export(instrument_code, locale):
    if err := _guard(locale):
        return err
    try:
        return jsonify(export_translations(instrument_code, locale))
    except InstrumentTranslationError as exc:
        return _json_error(str(exc), 404)


# ---------------------------------------------------------------------------
# Translators (owner 2026-12-12, docs/policy/translator-access.md)
# ---------------------------------------------------------------------------


@admin.get("/api/translators")
@role_required("admin")
def admin_translators():
    """One page of translators with their languages, and the grantable codes."""
    if err := _guard():
        return err
    try:
        page = int(request.args.get("page") or 1)
        page_size = int(request.args.get("page_size") or 50)
    except ValueError:
        return _json_error("page and page_size must be whole numbers.", 400)
    data = list_translators(page, page_size)
    data["known_locales"] = sorted(known_locale_codes())
    data["locale_names"] = known_locale_names(data["known_locales"])
    return jsonify(data)


@admin.put("/api/translators")
@role_required("admin")
def admin_set_translator():
    """Set a user's full translator language list; an empty list revokes all."""
    if err := _guard():
        return err
    payload, err = _json_dict(request)
    if err is not None:
        return err
    try:
        result = set_translator_locales(
            current_user,
            payload.get("email"),
            payload.get("locales"),
            request_ip=request.remote_addr,
        )
    except TranslatorGrantError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    db.session.commit()
    return jsonify(result)
