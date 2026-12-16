"""Web intake: death register and questionnaire drafts.

Plan: docs/planning/who-va-2022-web-intake-plan.md
Policy: docs/policy/web-intake.md

A project may register a death first (``VaDeathRegister``) and start the WHO
VA questionnaire from it, or open the questionnaire directly; the project's
``web_intake_mode`` decides. Drafts hold the questionnaire package's draft
envelope so an interview can be resumed on any device.
"""
import uuid
from datetime import UTC, date, datetime

import sqlalchemy as sa
import sqlalchemy.orm as so
from sqlalchemy.dialects.postgresql import JSONB

from app import db

WEB_INTAKE_MODES = ("off", "direct", "death_register", "both")
#: Case states (docs/policy/web-intake.md, "States and transitions").
#: ``draft_identity`` is a direct start whose form has not yet captured the
#: minimum identity (name, date of death, sex). Only
#: ``app.services.case_transition_service`` writes ``status``.
CASE_STATES = (
    "draft_identity", "registered", "scheduled", "in_progress", "paused",
    "not_reachable", "refused", "submitted", "duplicate", "cancelled",
)
DEATH_REGISTER_STATUSES = CASE_STATES
CASE_SOURCES = ("register", "direct", "odk")
CASE_FLAGS = ("duplicate", "cancel")
#: Outcome of one contact attempt (``map_case_contact_attempts``); no notes.
CONTACT_OUTCOMES = ("reached", "no_answer", "wrong_number", "moved", "refused")
WEB_DRAFT_STATUSES = ("draft", "submitted", "discarded", "superseded", "replaced")
DEATH_SEX_VALUES = ("male", "female", "undetermined", "unknown")

# Human-readable id numbers come from this sequence (gaps are expected).
DEATH_NUMBER_SEQUENCE = "va_death_register_number_seq"


def _utcnow() -> datetime:
    return datetime.now(UTC)


def _present(column: str):
    """Column default of a presence flag: whether *column* is set in the same
    INSERT, so a Core insert (which skips the mapper listener) stays right."""
    return lambda context: context.get_current_parameters().get(column) is not None


class VaDeathRegister(db.Model):
    """The case: one death, registered first or started directly as a VA.

    Identity (name, sex, date of death) is empty only while ``status`` is
    ``draft_identity`` (a direct start) or on a cancelled abandoned start.
    """

    __tablename__ = "va_death_register"
    __table_args__ = (
        sa.UniqueConstraint("unique_id", name="uq_va_death_register_unique_id"),
        # death_number is the per-project number of the case number
        # <project_id>-<digits> (docs/policy/case-numbers.md).
        sa.UniqueConstraint("project_id", "death_number", name="uq_va_death_register_project_death_number"),
        sa.Index("ix_va_death_register_project_status", "project_id", "status"),
        # The possible-duplicate check windows candidates by date of death.
        sa.Index("ix_va_death_register_project_dod", "project_id", "date_of_death"),
        sa.Index("ix_va_death_register_org_unit", "org_unit_id"),
        sa.Index("ix_va_death_register_updated", "updated_at", "death_id"),
        # A death reporter's own list: registered_by = me, newest activity first.
        sa.Index("ix_va_death_register_registered_by", "registered_by", "updated_at", "death_id"),
        # The collection gate's daily count: my new starts since project midnight.
        sa.Index("ix_va_death_register_registered_by_created", "registered_by", "created_at"),
        # The worklist sorts by next visit, then last activity.
        sa.Index("ix_va_death_register_next_visit", "next_visit_at", "updated_at", "death_id"),
        # The worklist's "Recent" chip: newest registration first.
        sa.Index("ix_va_death_register_created", "created_at", "death_id"),
        # The area card joins cases to submissions (median days death to interview).
        sa.Index("ix_va_death_register_va_sid", "va_sid"),
        # Every coding reader asks "is this va_sid a confirmed duplicate?"
        # (app/services/duplicate_exclusion.py); only duplicate rows matter.
        sa.Index(
            "ix_va_death_register_duplicate_va_sid", "va_sid",
            postgresql_where=sa.text("status = 'duplicate'"),
        ),
        # The naming convention prefixes "ck_<table>_"; pass the discriminator.
        sa.CheckConstraint(
            "status IN (" + ", ".join(f"'{s}'" for s in CASE_STATES) + ")", name="status"
        ),
        sa.CheckConstraint("source IN ('register', 'direct', 'odk')", name="source"),
        # One case per ODK submission (digitva-l8y3); the sync's create is idempotent on it.
        sa.Index(
            "uq_va_death_register_odk_va_sid", "va_sid", unique=True,
            postgresql_where=sa.text("source = 'odk'"),
        ),
        sa.CheckConstraint(
            "status IN ('draft_identity', 'cancelled') OR "
            "(has_deceased_name AND date_of_death IS NOT NULL AND deceased_sex IS NOT NULL)",
            name="identity",
        ),
        sa.CheckConstraint("pending_flag IN ('duplicate', 'cancel')", name="pending_flag"),
        sa.CheckConstraint(
            "date_of_birth_partial IS NULL OR "
            "date_of_birth_partial ~ '^[0-9]{4}(-((0[1-9])|(1[0-2])))?$'",
            name="date_of_birth_partial_format",
        ),
        sa.CheckConstraint(
            "date_of_birth IS NULL OR date_of_birth_partial IS NULL",
            name="date_of_birth_exact_or_partial",
        ),
        # Death-site GPS fix: a full fix or none (docs/policy/web-intake.md).
        sa.CheckConstraint(
            "(latitude IS NULL OR latitude BETWEEN -90 AND 90) "
            "AND (longitude IS NULL OR longitude BETWEEN -180 AND 180)",
            name="location_range",
        ),
        # ``has_location`` is true while the fix exists, plaintext or sealed
        # (PII slice 2): the coordinates may be NULL once sealed.
        sa.CheckConstraint(
            "(latitude IS NULL) = (longitude IS NULL) "
            "AND (has_location = (captured_at IS NOT NULL)) "
            "AND (has_location OR accuracy_m IS NULL) "
            "AND (latitude IS NULL OR has_location)",
            name="location_all_or_none",
        ),
        sa.CheckConstraint("accuracy_m IS NULL OR accuracy_m >= 0", name="location_accuracy"),
        sa.Index(
            "uq_va_death_register_client_death_id",
            "client_death_id",
            unique=True,
            postgresql_where=sa.text("client_death_id IS NOT NULL"),
        ),
        # Exact phone / ABHA lookups by blind index (PII slice 2).
        sa.Index(
            "ix_va_death_register_project_informant_phone_bidx", "project_id", "informant_phone_bidx",
            postgresql_where=sa.text("informant_phone_bidx IS NOT NULL"),
        ),
        sa.Index(
            "ix_va_death_register_project_informant_phone_2_bidx", "project_id", "informant_phone_2_bidx",
            postgresql_where=sa.text("informant_phone_2_bidx IS NOT NULL"),
        ),
        sa.Index(
            "ix_va_death_register_project_abha_number_bidx", "project_id", "abha_number_bidx",
            postgresql_where=sa.text("abha_number_bidx IS NOT NULL"),
        ),
        sa.Index(
            "ix_va_death_register_project_abha_address_bidx", "project_id", "abha_address_bidx",
            postgresql_where=sa.text("abha_address_bidx IS NOT NULL"),
        ),
        # Key rotation walks the sealed rows by key id.
        sa.Index(
            "ix_va_death_register_pii_key", "pii_key_id",
            postgresql_where=sa.text("pii_sealed IS NOT NULL"),
        ),
    )

    death_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    project_id: so.Mapped[str] = so.mapped_column(
        sa.String(6), sa.ForeignKey("va_project_master.project_id"), nullable=False
    )
    site_id: so.Mapped[str] = so.mapped_column(
        sa.String(4), sa.ForeignKey("va_site_master.site_id"), nullable=False
    )
    org_unit_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("mas_org_unit.org_unit_id"), nullable=True
    )
    death_number: so.Mapped[int] = so.mapped_column(sa.BigInteger, nullable=False)
    unique_id: so.Mapped[str] = so.mapped_column(sa.String(64), nullable=False)
    deceased_name: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    deceased_sex: so.Mapped[str | None] = so.mapped_column(sa.String(16), nullable=True)
    # Ayushman Bharat Health Account identifiers of the deceased (PII).
    abha_number: so.Mapped[str | None] = so.mapped_column(sa.String(17), nullable=True)
    abha_address: so.Mapped[str | None] = so.mapped_column(sa.String(64), nullable=True)
    date_of_birth: so.Mapped[date | None] = so.mapped_column(sa.Date, nullable=True)
    # Stored as YYYY or YYYY-MM when the day (or day and month) is unknown;
    # never turn an uncertain date into a fabricated first of the month.
    date_of_birth_partial: so.Mapped[str | None] = so.mapped_column(sa.String(7), nullable=True)
    age_years: so.Mapped[int | None] = so.mapped_column(sa.Integer, nullable=True)
    date_of_death: so.Mapped[date | None] = so.mapped_column(sa.Date, nullable=True)
    # True: date_of_death is 1 July of a year-only answer (drafts._approximate_date_of_death);
    # False: an exact date; NULL: not known (rows from before the flag).
    date_of_death_year_only: so.Mapped[bool | None] = so.mapped_column(sa.Boolean, nullable=True)
    place_of_death: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    address: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    # Structured address beside the free-text one (PII).
    address_house_street: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    address_village_ward: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    address_landmark: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    # Optional GPS fix of the house (PII, same audience as the address); never
    # logged. captured_at is server time at save, not a client claim.
    latitude: so.Mapped[float | None] = so.mapped_column(sa.Float, nullable=True)
    longitude: so.Mapped[float | None] = so.mapped_column(sa.Float, nullable=True)
    accuracy_m: so.Mapped[float | None] = so.mapped_column(sa.Float, nullable=True)
    captured_at: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True), nullable=True)
    informant_name: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    # Parents' names (PII), optional; prefill WHO Id10061 / Id10062.
    father_name: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    mother_name: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    # Indian mobile numbers, stored as 10 digits (older rows may hold free text).
    informant_phone: so.Mapped[str | None] = so.mapped_column(sa.String(32), nullable=True)
    informant_phone_2: so.Mapped[str | None] = so.mapped_column(sa.String(32), nullable=True)
    remarks: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    status: so.Mapped[str] = so.mapped_column(
        sa.String(16), nullable=False, default="registered", server_default="registered"
    )
    va_sid: so.Mapped[str | None] = so.mapped_column(
        sa.String(64), sa.ForeignKey("va_submissions.va_sid"), nullable=True
    )
    registered_by: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_users.user_id"), nullable=False
    )
    # register: the register form; direct: a questionnaire started directly;
    # odk: an ODK-only interview, created by the sync (app/services/odk_case_service.py).
    source: so.Mapped[str] = so.mapped_column(
        sa.String(16), nullable=False, default="register", server_default="register"
    )
    # Who opened the first interview on this case (no assignment exists).
    started_by_user_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_users.user_id"), nullable=True
    )
    # Set while a respondent's consent withdrawal is recorded on the case
    # (va_consent_withdrawals holds who, when, how; cleared by an admin undo).
    # The case then leaves every reader through app/services/duplicate_exclusion.py.
    consent_withdrawn_at: so.Mapped[datetime | None] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=True
    )
    # An interviewer's duplicate or cancel flag, waiting for a supervisor.
    pending_flag: so.Mapped[str | None] = so.mapped_column(sa.String(16), nullable=True)
    # The kept case this one is (flagged or confirmed as) a duplicate of.
    duplicate_of_death_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_death_register.death_id"), nullable=True
    )
    # Appointment or follow-up date, and the latest contact attempt.
    next_visit_at: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True), nullable=True)
    last_contact_at: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True), nullable=True)
    # The device app's UUID for a death registered offline (Path B
    # idempotency key); NULL for a web registration. Unique where present.
    client_death_id: so.Mapped[uuid.UUID | None] = so.mapped_column(sa.Uuid(as_uuid=True), nullable=True)
    # The phone's own label of a case started offline, <device code>-<counter>
    # (K4821-003), built by the server from the uploading device's code; kept
    # for good, also in map_case_number_aliases. NULL without one.
    phone_alias: so.Mapped[str | None] = so.mapped_column(sa.String(32), nullable=True, unique=True)
    # Sealed personal columns (PII slice 2, docs/kb/pii-slice-2.md). With
    # REGISTER_PII_SPLIT_ENABLED the sealed set lives in ``pii_sealed``
    # (``{field: "v1:aes256gcm:..."}``, one DEK wrapped in ``pii_dek_wrapped``)
    # and the plaintext columns are NULL. Only
    # ``app.services.register_pii_accessor`` writes these.
    pii_sealed: so.Mapped[dict | None] = so.mapped_column(JSONB, nullable=True)
    pii_dek_wrapped: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    pii_key_id: so.Mapped[str | None] = so.mapped_column(sa.String(16), nullable=True)
    pii_blind_key_id: so.Mapped[str | None] = so.mapped_column(sa.String(8), nullable=True)
    pii_sealed_at: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True), nullable=True)
    informant_phone_bidx: so.Mapped[str | None] = so.mapped_column(sa.String(128), nullable=True)
    informant_phone_2_bidx: so.Mapped[str | None] = so.mapped_column(sa.String(128), nullable=True)
    abha_number_bidx: so.Mapped[str | None] = so.mapped_column(sa.String(128), nullable=True)
    abha_address_bidx: so.Mapped[str | None] = so.mapped_column(sa.String(128), nullable=True)
    # Presence of a value that may now be sealed. Kept by the mapper listener
    # below (plaintext non-null), by the column default on a Core insert and
    # by the seal writer; never test the
    # plaintext column for presence.
    has_deceased_name: so.Mapped[bool] = so.mapped_column(
        sa.Boolean, nullable=False, default=_present("deceased_name"), server_default=sa.false()
    )
    has_informant_phone: so.Mapped[bool] = so.mapped_column(
        sa.Boolean, nullable=False, default=_present("informant_phone"), server_default=sa.false()
    )
    has_informant_phone_2: so.Mapped[bool] = so.mapped_column(
        sa.Boolean, nullable=False, default=_present("informant_phone_2"), server_default=sa.false()
    )
    has_location: so.Mapped[bool] = so.mapped_column(
        sa.Boolean, nullable=False, default=_present("latitude"), server_default=sa.false()
    )
    created_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=_utcnow
    )
    updated_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow
    )

    def __repr__(self) -> str:
        return f"<VaDeathRegister {self.unique_id} {self.status}>"


#: presence flag -> the plaintext column it mirrors (``has_location`` mirrors
#: ``latitude``: a fix has all three coordinates or none).
PRESENCE_FLAGS = {
    "has_deceased_name": "deceased_name",
    "has_informant_phone": "informant_phone",
    "has_informant_phone_2": "informant_phone_2",
    "has_location": "latitude",
}


@sa.event.listens_for(VaDeathRegister, "before_insert")
@sa.event.listens_for(VaDeathRegister, "before_update")
def _keep_presence_flags(mapper, connection, target) -> None:
    """A plaintext writer keeps the flags right with no code of its own: a
    non-null column sets its flag; a null one clears it only while the row is
    not sealed (a sealed row's NULL plaintext says nothing about presence)."""
    sealed = target.pii_sealed is not None
    for flag, column in PRESENCE_FLAGS.items():
        present = getattr(target, column) is not None
        if present or not sealed:
            if getattr(target, flag) != present:
                setattr(target, flag, present)


class MapCaseTransition(db.Model):
    """Audit row for one case state change or flag (actor, from, to, reason).

    ``reason`` is a short code or a user-typed reason and must hold no
    personal data (names, phone numbers, addresses); the worklist and
    supervisor pages warn so, nothing enforces it. ``changes`` is the one
    column that does hold personal data (previous and new case details).
    """

    __tablename__ = "map_case_transitions"
    __table_args__ = (
        sa.Index("ix_map_case_transitions_death_created", "death_id", "created_at"),
        sa.Index("ix_map_case_transitions_actor", "actor_user_id", "death_id"),
    )

    transition_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    death_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_death_register.death_id"), nullable=False
    )
    action: so.Mapped[str] = so.mapped_column(sa.String(32), nullable=False)
    # NULL on the row that created the case.
    from_state: so.Mapped[str | None] = so.mapped_column(sa.String(16), nullable=True)
    to_state: so.Mapped[str] = so.mapped_column(sa.String(16), nullable=False)
    reason: so.Mapped[str | None] = so.mapped_column(sa.String(200), nullable=True)
    # ``{field: {"old": ..., "new": ...}}`` of a details correction or an
    # interview's identity copy; JSON-safe values (dates as ISO strings).
    # Personal data: never serialized to a client, never logged.
    changes: so.Mapped[dict | None] = so.mapped_column(JSONB, nullable=True)
    # With REGISTER_PII_SPLIT_ENABLED the old/new values of the sealed register
    # fields in ``changes`` are ``v1:aes256gcm:...`` ciphertexts under this one
    # wrapped DEK (register_pii_accessor.seal_audit_changes).
    changes_dek_wrapped: so.Mapped[str | None] = so.mapped_column(sa.Text, nullable=True)
    changes_key_id: so.Mapped[str | None] = so.mapped_column(sa.String(16), nullable=True)
    actor_user_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_users.user_id"), nullable=False
    )
    # The grant and its cadre a supervisor action relied on (decision 15);
    # NULL for team, starter and registrant moves. Names are explicit: the
    # convention's would pass Postgres' 63-character limit.
    authorizing_grant_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True),
        sa.ForeignKey("va_user_access_grants.grant_id", name="fk_map_case_transitions_authorizing_grant"),
        nullable=True,
    )
    authorizing_cadre_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True),
        sa.ForeignKey("mas_cadre.cadre_id", name="fk_map_case_transitions_authorizing_cadre"),
        nullable=True,
    )
    created_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=_utcnow
    )


class MapCaseContactAttempt(db.Model):
    """One attempt to reach a case's family: the outcome only, never notes."""

    __tablename__ = "map_case_contact_attempts"
    __table_args__ = (
        sa.Index("ix_map_case_contact_attempts_death_attempted", "death_id", "attempted_at"),
        # The worklist's "Mine" filter counts attempts the user logged.
        sa.Index("ix_map_case_contact_attempts_by_user", "by_user_id", "death_id"),
        # The area staff view counts the last 30 days' attempts across an area.
        sa.Index("ix_map_case_contact_attempts_attempted", "attempted_at"),
        sa.CheckConstraint(
            "outcome IN (" + ", ".join(f"'{o}'" for o in CONTACT_OUTCOMES) + ")", name="outcome"
        ),
        sa.Index(
            "uq_map_case_contact_attempts_client_attempt_id",
            "client_attempt_id",
            unique=True,
            postgresql_where=sa.text("client_attempt_id IS NOT NULL"),
        ),
    )

    attempt_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    death_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_death_register.death_id"), nullable=False
    )
    attempted_at: so.Mapped[datetime] = so.mapped_column(sa.DateTime(timezone=True), nullable=False)
    outcome: so.Mapped[str] = so.mapped_column(sa.String(16), nullable=False)
    next_visit_at: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True), nullable=True)
    by_user_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_users.user_id"), nullable=False
    )
    # The device app's UUID for an attempt logged offline (idempotency key);
    # NULL for a web attempt. Unique where present.
    client_attempt_id: so.Mapped[uuid.UUID | None] = so.mapped_column(sa.Uuid(as_uuid=True), nullable=True)
    created_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=_utcnow
    )


class VaWebIntakeDraft(db.Model):
    """A questionnaire draft (the package's envelope) owned by one interviewer."""

    __tablename__ = "va_web_intake_drafts"
    __table_args__ = (
        sa.Index("ix_va_web_intake_drafts_user_status", "user_id", "status"),
        sa.Index("ix_va_web_intake_drafts_project", "project_id"),
        sa.Index("ix_va_web_intake_drafts_death", "death_id"),
        # The submitter's revision finds its draft by submission id.
        sa.Index("ix_va_web_intake_drafts_va_sid", "va_sid", postgresql_where=sa.text("va_sid IS NOT NULL")),
        # A public-demo user's own submissions (authz.predicates own-case filter).
        sa.Index(
            "ix_va_web_intake_drafts_user_submitted",
            "user_id",
            "va_sid",
            postgresql_where=sa.text("status = 'submitted'"),
        ),
        sa.Index(
            "uq_va_web_intake_drafts_client_draft_id",
            "client_draft_id",
            unique=True,
            postgresql_where=sa.text("client_draft_id IS NOT NULL"),
        ),
        # One open draft per interviewer per case (parallel interviews).
        sa.Index(
            "uq_va_web_intake_drafts_user_death_open",
            "death_id",
            "user_id",
            unique=True,
            postgresql_where=sa.text("status = 'draft' AND death_id IS NOT NULL"),
        ),
        # Held and rejected interviews per site (data-manager list, gate-save clear).
        sa.Index(
            "ix_va_web_intake_drafts_collection_hold",
            "project_id",
            "site_id",
            "org_unit_id",
            postgresql_where=sa.text("collection_hold IN ('held', 'rejected')"),
        ),
        sa.CheckConstraint(
            "collection_hold IS NULL OR collection_hold IN ('held', 'released', 'rejected')",
            name="collection_hold",
        ),
    )

    draft_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    project_id: so.Mapped[str] = so.mapped_column(
        sa.String(6), sa.ForeignKey("va_project_master.project_id"), nullable=False
    )
    site_id: so.Mapped[str] = so.mapped_column(
        sa.String(4), sa.ForeignKey("va_site_master.site_id"), nullable=False
    )
    org_unit_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("mas_org_unit.org_unit_id"), nullable=True
    )
    death_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_death_register.death_id"), nullable=True
    )
    form_id: so.Mapped[str] = so.mapped_column(
        sa.String(12), sa.ForeignKey("va_forms.form_id"), nullable=False
    )
    user_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_users.user_id"), nullable=False
    )
    unique_id: so.Mapped[str] = so.mapped_column(sa.String(64), nullable=False)
    # Package draft envelope without its ``data`` member: {schemaVersion,
    # formVersion, id, instrumentId, instrumentVersion, currentSection,
    # createdAt, updatedAt}. Answers live per section in VaWebIntakeDraftSection.
    meta: so.Mapped[dict] = so.mapped_column(JSONB, nullable=False, default=dict)
    # Prefill the page applies on first load (deceased, interviewer, location).
    prefill: so.Mapped[dict] = so.mapped_column(JSONB, nullable=False, default=dict)
    current_section: so.Mapped[str | None] = so.mapped_column(sa.String(64), nullable=True)
    # draft | submitted | discarded | superseded | replaced. ``superseded`` is a
    # device upload for a case already closed (a teammate's complete submission
    # won): kept with its answers, never submitted or routed to coding.
    # ``replaced`` is the losing version of a draft edited in two places
    # (phone and browser): history only, never editable or submitted.
    status: so.Mapped[str] = so.mapped_column(
        sa.String(16), nullable=False, default="draft", server_default="draft"
    )
    va_sid: so.Mapped[str | None] = so.mapped_column(
        sa.String(64), sa.ForeignKey("va_submissions.va_sid"), nullable=True
    )
    # The device app's own draft UUID (Path B upload idempotency key); NULL
    # for a web draft. Unique where present.
    client_draft_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True), nullable=True
    )
    # SHA-256 (hex) of the exact answers JSON text a device upload sent; NULL
    # for a web draft and for uploads stored before hashing.
    answers_sha256: so.Mapped[str | None] = so.mapped_column(sa.String(64), nullable=True)
    client_valid: so.Mapped[bool | None] = so.mapped_column(sa.Boolean, nullable=True)
    client_issue_count: so.Mapped[int | None] = so.mapped_column(sa.Integer, nullable=True)
    submitted_at: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True), nullable=True)
    # Outside the collection period at first upload (app.services.collection_hold):
    # NULL not held, 'held', 'released' (cleared or released), 'rejected'.
    collection_hold: so.Mapped[str | None] = so.mapped_column(sa.String(16), nullable=True)
    collection_hold_reason: so.Mapped[str | None] = so.mapped_column(sa.String(32), nullable=True)
    collection_hold_at: so.Mapped[datetime | None] = so.mapped_column(sa.DateTime(timezone=True), nullable=True)
    created_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=_utcnow
    )
    updated_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow
    )

    sections: so.Mapped[list["VaWebIntakeDraftSection"]] = so.relationship(
        "VaWebIntakeDraftSection", back_populates="draft", lazy="select",
        cascade="all, delete-orphan", order_by="VaWebIntakeDraftSection.section_name",
    )

    def __repr__(self) -> str:
        return f"<VaWebIntakeDraft {self.draft_id} {self.status}>"


class VaWebIntakeDraftSection(db.Model):
    """One questionnaire section's answers, saved independently of the others."""

    __tablename__ = "va_web_intake_draft_sections"
    __table_args__ = (
        sa.UniqueConstraint("draft_id", "section_name", name="uq_va_web_intake_draft_sections"),
    )

    section_row_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    draft_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_web_intake_drafts.draft_id"), nullable=False, index=True
    )
    section_name: so.Mapped[str] = so.mapped_column(sa.String(64), nullable=False)
    # Answers keyed by question name for the questions of this section only.
    data: so.Mapped[dict] = so.mapped_column(JSONB, nullable=False, default=dict)
    saved_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=_utcnow, onupdate=_utcnow
    )

    draft: so.Mapped["VaWebIntakeDraft"] = so.relationship("VaWebIntakeDraft", back_populates="sections")


class VaWebIntakeAttachment(db.Model):
    """One file uploaded for a draft, waiting for its submission (``digitva-ej1``).

    ``va_submission_attachments`` is keyed by a submission id the draft does
    not have yet, so a file uploaded during the interview waits here, keyed by
    the draft and the UUID the page generated for it (``client_attachment_id``,
    the idempotency key: a retried upload finds this row and stores nothing).
    The bytes are in the attachment store under ``storage_name``; submit copies
    this row into ``va_submission_attachments`` pointing at the same object.
    The uploader's filename is never kept (it can name the deceased):
    ``filename`` is the id plus the extension of the detected type, and is the
    value the payload carries for the answer.
    """

    __tablename__ = "va_web_intake_attachments"
    __table_args__ = (
        sa.Index("uq_va_web_intake_attachments_storage_name", "storage_name", unique=True),
        # The daily purge (digitva-i9lb) selects uploads older than 30 days.
        sa.Index("ix_va_web_intake_attachments_created_at", "created_at"),
    )

    draft_id: so.Mapped[uuid.UUID] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_web_intake_drafts.draft_id"), primary_key=True
    )
    client_attachment_id: so.Mapped[uuid.UUID] = so.mapped_column(sa.Uuid(as_uuid=True), primary_key=True)
    filename: so.Mapped[str] = so.mapped_column(sa.String(255), nullable=False)
    storage_name: so.Mapped[str] = so.mapped_column(sa.String(64), nullable=False)
    local_path: so.Mapped[str | None] = so.mapped_column(sa.String(512), nullable=True)
    store_state: so.Mapped[str] = so.mapped_column(sa.String(16), nullable=False)
    # The validated type of the uploaded original (decided from its bytes).
    mime_type: so.Mapped[str] = so.mapped_column(sa.String(64), nullable=False)
    size_bytes: so.Mapped[int] = so.mapped_column(sa.BigInteger, nullable=False)
    sha256: so.Mapped[str] = so.mapped_column(sa.String(64), nullable=False)
    created_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=_utcnow
    )

    def __repr__(self) -> str:
        return f"<VaWebIntakeAttachment {self.draft_id}/{self.client_attachment_id}>"
