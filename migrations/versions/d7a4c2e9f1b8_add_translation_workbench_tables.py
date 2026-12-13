"""add map_translation_reviews and map_translation_proposals

Tracks question-by-question and screen-by-screen translator revalidation
decisions (confirmed / corrected / flagged + content_hash for automatic
staleness detection) and cached single-item multi-model proposals (Vertex
Flash/Argon, Anthropic Sonnet, and OpenAI GPT).

Additive only: two new tables, no backfill. Downgrade drops both tables.

Revision ID: d7a4c2e9f1b8
Revises: c4e8a1f2b7d3
Create Date: 2026-12-13
"""

import sqlalchemy as sa
from alembic import op

revision = "d7a4c2e9f1b8"
down_revision = "c4e8a1f2b7d3"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "map_translation_reviews",
        sa.Column("scope_type", sa.String(length=16), nullable=False),
        sa.Column("scope_code", sa.String(length=32), nullable=False),
        sa.Column("locale_code", sa.String(length=16), nullable=False),
        sa.Column("item_key", sa.String(length=255), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("content_hash", sa.String(length=64), nullable=False),
        sa.Column("note", sa.Text(), nullable=True),
        sa.Column("reviewed_by_user_id", sa.Uuid(), nullable=True),
        sa.Column("reviewed_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint(
            "scope_type IN ('instrument', 'ui_screen')",
            name=op.f("ck_map_translation_reviews_scope_type"),
        ),
        sa.CheckConstraint(
            "status IN ('confirmed', 'corrected', 'flagged')",
            name=op.f("ck_map_translation_reviews_status"),
        ),
        sa.ForeignKeyConstraint(
            ["reviewed_by_user_id"],
            ["va_users.user_id"],
            name="fk_map_translation_reviews_reviewed_by_user_id_va_users",
            ondelete="SET NULL",
        ),
        sa.PrimaryKeyConstraint(
            "scope_type",
            "scope_code",
            "locale_code",
            "item_key",
            name="pk_map_translation_reviews",
        ),
    )
    op.create_index(
        "ix_map_translation_reviews_locale_scope_status",
        "map_translation_reviews",
        ["locale_code", "scope_type", "scope_code", "status"],
        unique=False,
    )

    op.create_table(
        "map_translation_proposals",
        sa.Column("scope_type", sa.String(length=16), nullable=False),
        sa.Column("scope_code", sa.String(length=32), nullable=False),
        sa.Column("locale_code", sa.String(length=16), nullable=False),
        sa.Column("item_key", sa.String(length=255), nullable=False),
        sa.Column("field_key", sa.String(length=192), nullable=False),
        sa.Column("model_key", sa.String(length=32), nullable=False),
        sa.Column("provider", sa.String(length=32), nullable=False),
        sa.Column("model_id", sa.String(length=80), nullable=False),
        sa.Column("proposed_text", sa.Text(), nullable=False),
        sa.Column("source_hash", sa.String(length=64), nullable=False),
        sa.Column("generated_by_user_id", sa.Uuid(), nullable=True),
        sa.Column("generated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint(
            "scope_type IN ('instrument', 'ui_screen')",
            name=op.f("ck_map_translation_proposals_scope_type"),
        ),
        sa.ForeignKeyConstraint(
            ["generated_by_user_id"],
            ["va_users.user_id"],
            name="fk_map_translation_proposals_generated_by_user_id_va_users",
            ondelete="SET NULL",
        ),
        sa.PrimaryKeyConstraint(
            "scope_type",
            "scope_code",
            "locale_code",
            "item_key",
            "field_key",
            "model_key",
            name="pk_map_translation_proposals",
        ),
    )
    op.create_index(
        "ix_map_translation_proposals_lookup",
        "map_translation_proposals",
        ["scope_type", "scope_code", "locale_code", "item_key"],
        unique=False,
    )


def downgrade():
    op.drop_index("ix_map_translation_proposals_lookup", table_name="map_translation_proposals")
    op.drop_table("map_translation_proposals")
    op.drop_index("ix_map_translation_reviews_locale_scope_status", table_name="map_translation_reviews")
    op.drop_table("map_translation_reviews")
