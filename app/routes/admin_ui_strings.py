"""Admin page and JSON API for correcting the Expo UI strings (digitva-fsjz).

Thin HTTP layer over ``app.services.ui_string_service``; every rule lives
there. Admin only, as the questionnaire translations editor is (decided
2026-10-12), except that a translator allocated a language may edit, accept,
revert, export and publish that language (never unpublish) (owner 2026-12-12,
docs/policy/translator-access.md). Policy: docs/policy/ui-strings.md.

The panel renders the table on the server, the Google Translate link included,
so the page is complete without script. The script only sends the edit and
revert calls and reloads the panel after each one.
"""

import json
import logging
from urllib.parse import urlencode

from flask import Response, jsonify, render_template, request
from flask_login import current_user

from app import db
from app.decorators import role_required
from app.models.mas_ui_locale import MasUiLocale
from app.routes._json import _json_dict, _json_error
from app.routes.admin import admin
from app.services import machine_translation_service as azure
from app.services import ui_string_machine_job as machine_job
from app.services.authz.translators import can_translate, translator_locales
from app.services.ui_string_service import (
    FILTERS,
    MACHINE_LOCALES,
    InvalidUiStringText,
    NothingToPublish,
    UiStringError,
    accept,
    export,
    locales,
    revert,
    reviewable_locales,
    set_override,
    set_ui_language,
    strings_for_admin,
    ui_languages_for_admin,
)

log = logging.getLogger(__name__)

_API = "/api/ui-strings"
_PANEL = "/admin/panels/ui-strings"
_DEFAULT_PAGE_SIZE = 50


def _guard(locale: str | None = None):
    """Admin, or -- when *locale* is given -- a translator allocated it.

    Checked in the body as the translations editor does: role_required admits
    any translator, so the language is checked here. Without *locale* the
    route is admin only.
    """
    if current_user.is_admin():
        return None
    if locale is None:
        return _json_error("Admin access required.", 403)
    if not can_translate(current_user, locale):
        return _json_error("You are not a translator for this language.", 403)
    return None


def _panel_url(locale: str, status: str, page: int) -> str:
    return _PANEL + "?" + urlencode({"locale": locale, "status": status, "page": page})


@admin.get("/panels/ui-strings")
@role_required("admin", "translator")
def admin_panel_ui_strings():
    """The UI string table for one locale, one filter and one page.

    A translator sees only their languages and none of the admin-only cards.
    """
    locale = (request.args.get("locale") or "").strip()
    status = (request.args.get("status") or "all").strip()
    try:
        page = int(request.args.get("page") or 1)
    except ValueError:
        page = 1
    # No Expo export means no reference text: show the hint, not a locale list.
    available = reviewable_locales() if locales() else []
    is_admin = current_user.is_admin()
    ui_languages = ui_languages_for_admin()
    if not is_admin:
        mine = translator_locales(current_user)
        if locale and locale not in mine:
            return _json_error("You are not a translator for this language.", 403)
        available = [code for code in available if code in mine]
        ui_languages = [lang for lang in ui_languages if lang["locale"] in mine]
    if not locale and available:
        locale = available[0]

    error = None
    data = None
    if locale:
        try:
            data = strings_for_admin(locale, status, page, _DEFAULT_PAGE_SIZE)
        except UiStringError as exc:
            error = str(exc)
    if data is not None:
        last_page = max(1, -(-data["total"] // data["page_size"]))
    else:
        last_page = 1

    return render_template(
        "admin/panels/ui_strings.html",
        locales=available,
        locale=locale,
        status=status if status in FILTERS else "all",
        filters=FILTERS,
        data=data,
        error=error,
        page=data["page"] if data else 1,
        last_page=last_page,
        panel_url=_panel_url,
        machine_locales=MACHINE_LOCALES,
        mt_configured=azure.provider().is_configured(),
        mt_running=machine_job.is_running(),
        mt_last=machine_job.last_run(),
        ui_languages=ui_languages,
        is_admin=is_admin,
    )


@admin.get(f"{_API}/<locale>/export")
@role_required("admin", "translator")
def admin_ui_string_export(locale):
    """The bundled JSON with the corrections applied, as a download."""
    if err := _guard(locale):
        return err
    try:
        body = export(locale)
    except UiStringError as exc:
        return _json_error(str(exc), 404)
    text = json.dumps(body, ensure_ascii=False, indent=2)
    return Response(
        text,
        mimetype="application/json",
        headers={"Content-Disposition": f'attachment; filename="{locale}.json"'},
    )


@admin.post(f"{_API}/machine-translate")
@role_required("admin")
def admin_ui_string_machine_translate():
    """Queue the machine-translation job for all allowed locales or a chosen few."""
    if err := _guard():
        return err
    payload, err = _json_dict(request)
    if err is not None:
        return err
    chosen = payload.get("locales") or []
    if not isinstance(chosen, list) or any(c not in MACHINE_LOCALES for c in chosen):
        return _json_error("Choose locales from the machine-translation list.", 400)
    overrides = {k: payload[k] for k in ("provider", "model", "location") if payload.get(k) is not None}
    try:
        azure.validate_overrides(**overrides)
    except ValueError as exc:
        return _json_error(str(exc), 400)
    prov = azure.provider(overrides.get("provider"))
    if not prov.is_configured(overrides):
        return _json_error(f"{prov.NAME} is not configured.", 409)
    if machine_job.is_running():
        return _json_error("A machine-translation run is already in progress.", 409)
    from app.tasks.ui_string_tasks import machine_translate_ui_strings

    machine_translate_ui_strings.delay(chosen or None, **({"overrides": overrides} if overrides else {}))
    log.info("ui string machine translation queued | by=%s | locales=%s", current_user.user_id, chosen or "all")
    return jsonify({"queued": True}), 202


@admin.put("/api/ui-languages/<locale>")
@role_required("admin", "translator")
def admin_ui_language_put(locale):
    """Add or change a UI language: native name, BCP 47 tag, direction, published.

    No ``published`` in the body keeps the language's current state. A
    translator may only publish a language of theirs that already
    exists: the stored name, tag and direction are kept whatever the body says.
    """
    clean_locale = (locale or "").strip()
    if err := _guard(clean_locale):
        return err
    payload, err = _json_dict(request)
    if err is not None:
        return err
    fields = (payload.get("native_name"), payload.get("bcp47_tag"), payload.get("direction"))
    if not current_user.is_admin():
        row = db.session.get(MasUiLocale, clean_locale)
        if row is None:
            return _json_error("Only an admin can add a UI language.", 403)
        if payload.get("published") is not True:
            # Unpublishing is a deactivation: admin only (owner 2026-12-12).
            return _json_error("A translator may only publish a language.", 403)
        fields = (row.native_name, row.bcp47_tag, row.direction)
    else:
        existing_row = db.session.get(MasUiLocale, clean_locale)
        if existing_row is not None:
            fields = (
                payload.get("native_name") if payload.get("native_name") is not None else existing_row.native_name,
                payload.get("bcp47_tag") if payload.get("bcp47_tag") is not None else existing_row.bcp47_tag,
                payload.get("direction") if payload.get("direction") is not None else existing_row.direction,
            )
    try:
        result = set_ui_language(
            clean_locale,
            *fields,
            payload.get("published"),
            current_user.user_id,
        )
    except NothingToPublish as exc:
        db.session.rollback()
        return jsonify({"error": str(exc), "code": "nothing_to_publish"}), 422
    except UiStringError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    db.session.commit()
    return jsonify(result)


@admin.post(f"{_API}/<locale>/accept")
@role_required("admin", "translator")
def admin_ui_string_accept(locale):
    """Accept one machine candidate as it is, so it starts being served."""
    if err := _guard(locale):
        return err
    payload, err = _json_dict(request)
    if err is not None:
        return err
    key = payload.get("key")
    if not isinstance(key, str) or not key:
        return _json_error("key is required.", 400)
    try:
        result = accept(locale, key, current_user.user_id)
    except UiStringError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    db.session.commit()
    return jsonify(result)


@admin.put(f"{_API}/<locale>/<path:string_key>")
@role_required("admin", "translator")
def admin_ui_string_put(locale, string_key):
    if err := _guard(locale):
        return err
    payload, err = _json_dict(request)
    if err is not None:
        return err
    text = payload.get("text")
    if not isinstance(text, str) or not text.strip():
        return _json_error("text is required.", 400)
    try:
        result = set_override(locale, string_key, text, current_user.user_id)
    except InvalidUiStringText as exc:
        db.session.rollback()
        return jsonify({"error": str(exc), "code": "invalid_translation"}), 422
    except UiStringError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    db.session.commit()
    return jsonify(result)


@admin.delete(f"{_API}/<locale>/<path:string_key>")
@role_required("admin", "translator")
def admin_ui_string_delete(locale, string_key):
    if err := _guard(locale):
        return err
    try:
        result = revert(locale, string_key, current_user.user_id)
    except UiStringError as exc:
        db.session.rollback()
        return _json_error(str(exc), 400)
    db.session.commit()
    return jsonify(result)
