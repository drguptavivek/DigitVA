"""add user_deactivated_at to va_users

The project users "Export MIS" reports when an account was deactivated. No
column recorded it: the status flips in several places and none writes an
event. A model hook (``va_users._stamp_deactivation``) now stamps it on every
ORM status change.

Additive only: one nullable column, no backfill (the past dates are not
known). Downgrade drops the column; only those dates are lost.

Revision ID: f3b8d2a6c1e9
Revises: e7a2c4d9b1f3
Create Date: 2026-12-11
"""
import sqlalchemy as sa
from alembic import op

revision = "f3b8d2a6c1e9"
down_revision = "e7a2c4d9b1f3"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("va_users", sa.Column("user_deactivated_at", sa.DateTime(timezone=True), nullable=True))


def downgrade():
    op.drop_column("va_users", "user_deactivated_at")
