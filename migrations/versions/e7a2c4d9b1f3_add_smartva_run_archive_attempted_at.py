"""add archive_attempted_at to va_smartva_form_runs

The scheduled SmartVA run archive sweep (digitva-j68i) retries a ``failed``
run, and an archived run whose local delete failed, only after
``SMARTVA_RUN_ARCHIVE_RETRY_HOURS``; otherwise a permanent failure would open a
``partial`` sync row on every hourly tick. No existing column records when the
last attempt happened (``archived_at`` is the verified-archive time and is
NULL on a failure), so this adds one.

Additive only: one nullable column, no backfill. NULL means "never stamped"
and is eligible for retry at once, which is how every existing row behaves
today. Downgrade drops the column; only the cool-off bookkeeping is lost.

Revision ID: e7a2c4d9b1f3
Revises: c5e8a1d3f7b2
Create Date: 2026-12-07
"""
import sqlalchemy as sa
from alembic import op

revision = "e7a2c4d9b1f3"
down_revision = "c5e8a1d3f7b2"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "va_smartva_form_runs",
        sa.Column("archive_attempted_at", sa.DateTime(timezone=True), nullable=True),
    )


def downgrade():
    op.drop_column("va_smartva_form_runs", "archive_attempted_at")
