"""Translator workbench revalidation ledger and cached AI proposals (digitva-gqp5t).

``MapTranslationReview`` tracks question-by-question and screen-by-screen
revalidation across ``confirmed`` (reviewed with no edit needed),
``corrected`` (saved edits in the workbench), and ``flagged`` (marked for
follow-up). Storing ``content_hash`` lets the workbench automatically detect
when underlying translations changed externally and mark the review stale.

``MapTranslationProposal`` caches per-field alternatives returned by the
configured Vertex AI (Flash, Argon), Anthropic (Sonnet), and OpenAI (GPT)
models for a single question or UI screen so translators can compare and copy
them without redundant model calls.
"""

import uuid
from datetime import UTC, datetime

import sqlalchemy as sa
import sqlalchemy.orm as so

from app import db

SCOPE_INSTRUMENT = "instrument"
SCOPE_UI_SCREEN = "ui_screen"
REVIEW_SCOPES = (SCOPE_INSTRUMENT, SCOPE_UI_SCREEN)

REVIEW_CONFIRMED = "confirmed"
REVIEW_CORRECTED = "corrected"
REVIEW_FLAGGED = "flagged"
REVIEW_STATUSES = (REVIEW_CONFIRMED, REVIEW_CORRECTED, REVIEW_FLAGGED)


class MapTranslationReview(db.Model):
    """Latest revalidation decision for one question or UI screen in a locale."""

    __tablename__ = "map_translation_reviews"
    __table_args__ = (
        sa.CheckConstraint(
            "scope_type IN ('instrument', 'ui_screen')",
            name="scope_type",
        ),
        sa.CheckConstraint(
            "status IN ('confirmed', 'corrected', 'flagged')",
            name="status",
        ),
        sa.Index(
            "ix_map_translation_reviews_locale_scope_status",
            "locale_code",
            "scope_type",
            "scope_code",
            "status",
        ),
    )

    scope_type: so.Mapped[str] = so.mapped_column(sa.String(16), primary_key=True)
    scope_code: so.Mapped[str] = so.mapped_column(sa.String(32), primary_key=True)
    locale_code: so.Mapped[str] = so.mapped_column(sa.String(16), primary_key=True)
    item_key: so.Mapped[str] = so.mapped_column(sa.String(255), primary_key=True)
    status: so.Mapped[str] = so.mapped_column(sa.String(16), nullable=False)
    content_hash: so.Mapped[str] = so.mapped_column(sa.String(64), nullable=False)
    note: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    reviewed_by_user_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True),
        sa.ForeignKey("va_users.user_id", ondelete="SET NULL"),
        nullable=True,
    )
    reviewed_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(UTC)
    )


class MapTranslationProposal(db.Model):
    """Cached multi-model proposal for one field of a question or UI screen."""

    __tablename__ = "map_translation_proposals"
    __table_args__ = (
        sa.CheckConstraint(
            "scope_type IN ('instrument', 'ui_screen')",
            name="scope_type",
        ),
        sa.Index(
            "ix_map_translation_proposals_lookup",
            "scope_type",
            "scope_code",
            "locale_code",
            "item_key",
        ),
    )

    scope_type: so.Mapped[str] = so.mapped_column(sa.String(16), primary_key=True)
    scope_code: so.Mapped[str] = so.mapped_column(sa.String(32), primary_key=True)
    locale_code: so.Mapped[str] = so.mapped_column(sa.String(16), primary_key=True)
    item_key: so.Mapped[str] = so.mapped_column(sa.String(255), primary_key=True)
    field_key: so.Mapped[str] = so.mapped_column(sa.String(192), primary_key=True)
    model_key: so.Mapped[str] = so.mapped_column(sa.String(32), primary_key=True)
    provider: so.Mapped[str] = so.mapped_column(sa.String(32), nullable=False)
    model_id: so.Mapped[str] = so.mapped_column(sa.String(80), nullable=False)
    proposed_text: so.Mapped[str] = so.mapped_column(sa.Text, nullable=False)
    source_hash: so.Mapped[str] = so.mapped_column(sa.String(64), nullable=False)
    generated_by_user_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True),
        sa.ForeignKey("va_users.user_id", ondelete="SET NULL"),
        nullable=True,
    )
    generated_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(UTC)
    )
