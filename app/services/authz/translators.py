"""Translator access: who may work on which language (owner 2026-12-12).

An administrator allocates a user as a translator for specific languages in
``auth_translator_locales``. One list serves the questionnaire (instrument)
translations and the UI strings. Both admin route modules
(app/routes/admin_translations.py, app/routes/admin_ui_strings.py) ask
``can_translate`` per request and per language; the ``role_required``
``"translator"`` gate opens only the door. Kept out of ``ResolvedGrants`` and
its Redis cache on purpose: a revoke applies on the very next request.

Policy: docs/policy/translator-access.md.
"""

import sqlalchemy as sa
from flask import has_request_context, request

from app import db
from app.logging.va_logger import grant_audit_logger
from app.models import AuthTranslatorLocale, MasInstrumentLocales, VaStatuses, VaUsers
from app.services.security_event_service import record_security_event

#: The reference language. It is never translated, so never granted.
BASE_LOCALE = "en"

#: Ceiling on one page of the administrator's translator list.
MAX_TRANSLATOR_PAGE_SIZE = 100

# Per-request memo, kept in the WSGI environ rather than ``flask.g`` for the
# reason resolve_grants gives: the app context can outlive a request.
_ENVIRON_KEY = "digitva.authz.translator_locales"


class TranslatorGrantError(ValueError):
    """A grant request the caller may be told about (bad email, unknown code)."""


def _load(user_id) -> frozenset[str]:
    return frozenset(
        db.session.scalars(
            sa.select(AuthTranslatorLocale.locale_code).where(
                AuthTranslatorLocale.user_id == user_id
            )
        )
    )


def translator_locales(user) -> frozenset[str]:
    """The language codes *user* is allocated to translate; empty for anyone else."""
    if user is None or not getattr(user, "is_authenticated", False):
        return frozenset()
    if not has_request_context():
        return _load(user.user_id)
    memo = request.environ.setdefault(_ENVIRON_KEY, {})
    if user.user_id not in memo:
        memo[user.user_id] = _load(user.user_id)
    return memo[user.user_id]


def is_translator(user) -> bool:
    """Whether *user* holds any translator language: the ``role_required`` gate."""
    return bool(translator_locales(user))


def can_translate(user, locale_code) -> bool:
    """Admin, or a translator allocated exactly *locale_code*."""
    if user.is_admin():
        return True
    return isinstance(locale_code, str) and locale_code.strip() in translator_locales(user)


def known_locale_codes() -> set[str]:
    """Codes a translator may be granted: every set-up instrument locale and
    every language the UI strings page lists, never the reference."""
    from app.services.ui_string_service import reviewable_locales

    instrument = set(
        db.session.scalars(sa.select(MasInstrumentLocales.locale_code).distinct())
    )
    return (instrument | set(reviewable_locales())) - {BASE_LOCALE}


def known_locale_names(codes) -> dict[str, str]:
    """A display name per code: the instrument language name, else the UI
    language's native name, else the code itself."""
    from app.models.mas_ui_locale import MasUiLocale

    names = dict(
        db.session.execute(sa.select(MasUiLocale.locale_code, MasUiLocale.native_name)).all()
    )
    names.update(
        (code, name)
        for code, name in db.session.execute(
            sa.select(MasInstrumentLocales.locale_code, MasInstrumentLocales.language_name)
        ).all()
        if name
    )
    return {code: names.get(code) or code for code in codes}


def set_translator_locales(actor, email, codes, *, request_ip=None) -> dict:
    """Make *codes* the full language list of the user with *email*.

    Adds the missing rows and deletes the rest; an empty list revokes every
    language. Each grant and revoke is written to grants.log by user id, never
    by email. Caller commits. Raises ``TranslatorGrantError`` for an unknown
    email, a code that is not a known language, or a malformed request.
    """
    if not isinstance(email, str) or not email.strip():
        raise TranslatorGrantError("email is required.")
    if not isinstance(codes, list) or not all(isinstance(c, str) for c in codes):
        raise TranslatorGrantError("locales must be a list of language codes.")
    wanted = {c.strip() for c in codes if c.strip()}
    unknown = wanted - known_locale_codes()
    if unknown:
        raise TranslatorGrantError(
            "Not a known language: " + ", ".join(sorted(unknown)) + "."
        )
    user = db.session.scalar(
        sa.select(VaUsers).where(sa.func.lower(VaUsers.email) == email.strip().lower())
    )
    if user is None:
        raise TranslatorGrantError("No user has that email.")

    current = _load(user.user_id)
    if (wanted - current) and user.user_status != VaStatuses.active:
        raise TranslatorGrantError("Only active accounts can be granted translator access.")
    for code in sorted(wanted - current):
        db.session.add(
            AuthTranslatorLocale(
                user_id=user.user_id, locale_code=code, granted_by_user_id=actor.user_id
            )
        )
        _audit("translator_granted", actor, user, code, request_ip)
    removed = sorted(current - wanted)
    if removed:
        db.session.execute(
            sa.delete(AuthTranslatorLocale).where(
                AuthTranslatorLocale.user_id == user.user_id,
                AuthTranslatorLocale.locale_code.in_(removed),
            )
        )
        for code in removed:
            _audit("translator_revoked", actor, user, code, request_ip)
    db.session.flush()
    if has_request_context():
        request.environ.get(_ENVIRON_KEY, {}).pop(user.user_id, None)
    return {
        "user_id": str(user.user_id),
        "email": user.email,
        "name": user.name,
        "locales": sorted(wanted),
    }


def _audit(action, actor, target, code, request_ip):
    # The database keeps the trace too: a revoke deletes the grant row.
    record_security_event(
        user_id=target.user_id, actor_user_id=actor.user_id,
        event_type=action, detail={"locale": code},
    )
    grant_audit_logger.info(
        "action=%s actor=%s target=%s locale=%s ip=%s",
        action, actor.user_id, target.user_id, code, request_ip or "-",
    )


def list_translators(page: int = 1, page_size: int = 50) -> dict:
    """One page of users holding any translator language, by email, with
    their languages. Two queries whatever the page size."""
    page_size = max(1, min(page_size, MAX_TRANSLATOR_PAGE_SIZE))
    page = max(1, page)
    holds = sa.exists().where(AuthTranslatorLocale.user_id == VaUsers.user_id)
    total = db.session.scalar(sa.select(sa.func.count()).select_from(VaUsers).where(holds))
    users = db.session.execute(
        sa.select(VaUsers.user_id, VaUsers.email, VaUsers.name)
        .where(holds)
        .order_by(VaUsers.email, VaUsers.user_id)
        .limit(page_size)
        .offset((page - 1) * page_size)
    ).all()
    codes: dict = {u.user_id: [] for u in users}
    if codes:
        for user_id, code in db.session.execute(
            sa.select(AuthTranslatorLocale.user_id, AuthTranslatorLocale.locale_code)
            .where(AuthTranslatorLocale.user_id.in_(list(codes)))
            .order_by(AuthTranslatorLocale.locale_code)
        ):
            codes[user_id].append(code)
    return {
        "translators": [
            {
                "user_id": str(u.user_id),
                "email": u.email,
                "name": u.name,
                "locales": codes[u.user_id],
            }
            for u in users
        ],
        "total": total,
        "page": page,
        "page_size": page_size,
    }
