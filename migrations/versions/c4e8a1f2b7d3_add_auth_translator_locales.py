"""add auth_translator_locales

An administrator allocates a user as a translator for specific languages
(owner 2026-12-12, docs/policy/translator-access.md). One row per (user,
language); the list serves both the questionnaire translations and the UI
strings.

Additive only: one new table, no backfill. Downgrade drops the table; only the
translator assignments are lost, and administrators keep every permission they
had.

Revision ID: c4e8a1f2b7d3
Revises: f3b8d2a6c1e9
Create Date: 2026-12-12
"""
import sqlalchemy as sa
from alembic import op

revision = "c4e8a1f2b7d3"
down_revision = "f3b8d2a6c1e9"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "auth_translator_locales",
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("locale_code", sa.String(length=16), nullable=False),
        sa.Column("granted_by_user_id", sa.Uuid(), nullable=True),
        sa.Column("granted_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(
            ["user_id"], ["va_users.user_id"],
            name="fk_auth_translator_locales_user_id_va_users", ondelete="CASCADE",
        ),
        sa.ForeignKeyConstraint(
            ["granted_by_user_id"], ["va_users.user_id"],
            name="fk_auth_translator_locales_granted_by_user_id_va_users", ondelete="SET NULL",
        ),
        sa.PrimaryKeyConstraint("user_id", "locale_code", name="pk_auth_translator_locales"),
    )


def downgrade():
    op.drop_table("auth_translator_locales")
