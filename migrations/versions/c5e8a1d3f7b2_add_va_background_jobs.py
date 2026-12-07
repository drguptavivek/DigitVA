"""Add ``va_background_jobs``: exports and imports run on the Celery worker.

Additive (docs/policy/background-jobs.md, digitva-q9kt). No backfill. Downgrade
drops only this table: jobs in flight are lost (their clients see a 404 and
start again); stored exports stay in the object store until their retention.

Revision ID: c5e8a1d3f7b2
Revises: a4d7e2c9b1f6
Create Date: 2026-12-07
"""
import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision = "c5e8a1d3f7b2"
down_revision = "a4d7e2c9b1f6"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "va_background_jobs",
        sa.Column("job_id", sa.Uuid(), nullable=False),
        sa.Column("kind", sa.String(length=32), nullable=False),
        sa.Column("user_id", sa.Uuid(), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("params", postgresql.JSONB(), nullable=False),
        sa.Column("payload", postgresql.JSONB(), nullable=True),
        sa.Column("result", postgresql.JSONB(), nullable=True),
        sa.Column("export_key", sa.Text(), nullable=True),
        sa.Column("error_code", sa.String(length=32), nullable=True),
        sa.Column("error_message", sa.Text(), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.ForeignKeyConstraint(["user_id"], ["va_users.user_id"]),
        sa.PrimaryKeyConstraint("job_id"),
    )
    op.create_index(
        "ix_va_background_jobs_user_created", "va_background_jobs", ["user_id", "created_at"]
    )
    op.create_index(
        "ix_va_background_jobs_status_started", "va_background_jobs", ["status", "started_at"]
    )


def downgrade():
    op.drop_index("ix_va_background_jobs_status_started", table_name="va_background_jobs")
    op.drop_index("ix_va_background_jobs_user_created", table_name="va_background_jobs")
    op.drop_table("va_background_jobs")
