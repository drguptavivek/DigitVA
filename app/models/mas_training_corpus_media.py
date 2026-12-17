"""Published training corpus media, keyed by corpus and source payload version."""

import uuid

import sqlalchemy as sa
import sqlalchemy.orm as so

from app import db

# Use a separate namespace from per-form media and its repair/cleanup tools.
TRAINING_CORPUS_MEDIA_FORM = "training-corpus/objects"


class MasTrainingCorpusMedia(db.Model):
    __tablename__ = "mas_training_corpus_media"

    corpus_name: so.Mapped[str] = so.mapped_column(sa.String(64), primary_key=True)
    source_va_sid: so.Mapped[str] = so.mapped_column(sa.String(64), primary_key=True)
    payload_version_id: so.Mapped[uuid.UUID] = so.mapped_column(sa.Uuid, primary_key=True)
    store_name: so.Mapped[str] = so.mapped_column(sa.String(16))
    attachments: so.Mapped[list] = so.mapped_column(sa.JSON)
    skipped: so.Mapped[int]
    not_stored: so.Mapped[int]
