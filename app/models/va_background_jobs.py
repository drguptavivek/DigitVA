"""One long export or import run on the Celery worker instead of a web request.

Policy: docs/policy/background-jobs.md. ``payload`` holds an import's parsed
rows only until the job ends; the Celery message carries just ``job_id``.
"""

import uuid
from datetime import UTC, datetime

import sqlalchemy as sa
import sqlalchemy.orm as so
from sqlalchemy.dialects.postgresql import JSONB

from app import db

JOB_KIND_DM_EXPORT = "dm_export"
JOB_KIND_MEMBERS_IMPORT = "members_import"

JOB_PENDING = "pending"
JOB_RUNNING = "running"
JOB_DONE = "done"
JOB_FAILED = "failed"


class VaBackgroundJob(db.Model):
    __tablename__ = "va_background_jobs"
    __table_args__ = (
        sa.Index("ix_va_background_jobs_user_created", "user_id", "created_at"),
        sa.Index("ix_va_background_jobs_status_started", "status", "started_at"),
    )

    job_id: so.Mapped[uuid.UUID] = so.mapped_column(sa.Uuid, primary_key=True, default=uuid.uuid4)
    kind: so.Mapped[str] = so.mapped_column(sa.String(32), nullable=False)
    user_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid, sa.ForeignKey("va_users.user_id"), nullable=False
    )
    status: so.Mapped[str] = so.mapped_column(sa.String(16), nullable=False, default=JOB_PENDING)
    params: so.Mapped[dict] = so.mapped_column(JSONB, nullable=False)
    payload: so.Mapped[dict | list | None] = so.mapped_column(JSONB)
    result: so.Mapped[dict | None] = so.mapped_column(JSONB)
    export_key: so.Mapped[str | None] = so.mapped_column(sa.Text)
    error_code: so.Mapped[str | None] = so.mapped_column(sa.String(32))
    error_message: so.Mapped[str | None] = so.mapped_column(sa.Text)
    created_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=lambda: datetime.now(UTC)
    )
    started_at: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True))
    finished_at: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True))
