"""Add published training corpus media and per-case references.

Revision ID: a47f39ade286
Revises: b6d2f8a4c1e9
"""

import sqlalchemy as sa
from alembic import op

revision = "a47f39ade286"
down_revision = "b6d2f8a4c1e9"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "mas_training_corpus_media",
        sa.Column("corpus_name", sa.String(64), primary_key=True),
        sa.Column("source_va_sid", sa.String(64), primary_key=True),
        sa.Column("payload_version_id", sa.Uuid, primary_key=True),
        sa.Column("store_name", sa.String(16), nullable=False),
        sa.Column("attachments", sa.JSON, nullable=False),
        sa.Column("skipped", sa.Integer, nullable=False),
        sa.Column("not_stored", sa.Integer, nullable=False),
    )
    op.add_column(
        "va_submission_attachments",
        sa.Column("training_media_name", sa.String(64), nullable=True),
    )


def downgrade():
    if op.get_bind().execute(sa.text(
        "SELECT EXISTS (SELECT 1 FROM mas_training_corpus_media)"
    )).scalar_one():
        raise RuntimeError("Published training corpus media must be retained.")
    op.drop_column("va_submission_attachments", "training_media_name")
    op.drop_table("mas_training_corpus_media")
