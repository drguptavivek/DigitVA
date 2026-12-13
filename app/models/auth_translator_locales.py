"""The languages an administrator allocated a user to translate (owner 2026-12-12).

One row per (user, language). The same list serves the questionnaire
translations and the UI strings. ``locale_code`` is a plain code shared by
``mas_instrument_locales`` and ``mas_ui_locale``, with no foreign key to either;
it is validated when granted. Policy: docs/policy/translator-access.md. Rules:
app/services/authz/translators.py.
"""

import uuid
from datetime import UTC, datetime

import sqlalchemy as sa
import sqlalchemy.orm as so

from app import db


class AuthTranslatorLocale(db.Model):
    """User *user_id* may translate and approve *locale_code*."""

    __tablename__ = "auth_translator_locales"

    user_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True),
        sa.ForeignKey("va_users.user_id", ondelete="CASCADE"),
        primary_key=True,
    )
    locale_code: so.Mapped[str] = so.mapped_column(sa.String(16), primary_key=True)
    # Nullable so deleting the granting admin's account keeps the grant.
    granted_by_user_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True),
        sa.ForeignKey("va_users.user_id", ondelete="SET NULL"),
        nullable=True,
    )
    granted_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(UTC)
    )
