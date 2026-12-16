"""Case numbers: other labels of a case, the per-project number sequences
and the phone codes (docs/policy/case-numbers.md, bead digitva-awv5d).

A case number is ``<project_id>-<6+ digits>`` drawn from the project's own
PostgreSQL sequence ``case_number_seq_<project_id>``. A phone code is one
letter (no I, L, O or S) and 4 digits, given to every ``auth_devices`` row at
insert and recorded for good in ``map_issued_device_codes``. The helpers take a connection so the mapper listeners below can run
them inside a flush; ``app.services.case_number_service`` holds the rules.
"""

import re
import secrets
import uuid
from datetime import UTC, datetime

import sqlalchemy as sa
import sqlalchemy.orm as so

from app import db
from app.models.auth_devices import AuthDevice
from app.models.va_project_master import VaProjectMaster

ALIAS_KINDS = ("old_unique_id", "moved_project", "phone")

#: Letters a phone code may start with: I, L and O read as 1 or 0, and S is
#: the training session codes' letter (S001, S1000), owner 2026-12-16.
DEVICE_CODE_LETTERS = "ABCDEFGHJKMNPQRTUVWXYZ"
#: A code that can be issued; new unit codes of this shape are refused. S1000
#: (a training session's unit) and I0001 are never issued, so they are allowed.
DEVICE_CODE_RE = re.compile(r"^[A-HJKMNP-RT-Z][0-9]{4}$")
_DEVICE_CODE_TRIES = 50


def _utcnow():
    return datetime.now(UTC)


class MapCaseNumberAlias(db.Model):
    """Another label that finds a case: an old ``unique_id`` (``XM01-000045``),
    a number from an earlier project, or a phone alias (``K4821-003``).
    Labels for search only, never access keys. One text may name several
    cases (an old id that is now another case's number, a phone alias equal
    to an old id): unique per target, never per text, so no old id is lost."""

    __tablename__ = "map_case_number_aliases"
    __table_args__ = (
        sa.CheckConstraint(
            "kind IN (" + ", ".join(f"'{k}'" for k in ALIAS_KINDS) + ")", name="kind"
        ),
        sa.CheckConstraint("death_id IS NOT NULL OR va_sid IS NOT NULL", name="target"),
        # Leading alias column: the search index too.
        sa.UniqueConstraint("alias", "death_id", name="uq_map_case_number_aliases_alias_death_id"),
        sa.UniqueConstraint("alias", "va_sid", name="uq_map_case_number_aliases_alias_va_sid"),
    )

    alias_id: so.Mapped[int] = so.mapped_column(sa.BigInteger, sa.Identity(), primary_key=True)
    alias: so.Mapped[str] = so.mapped_column(sa.String(64), nullable=False)
    kind: so.Mapped[str] = so.mapped_column(sa.String(16), nullable=False)
    death_id: so.Mapped[uuid.UUID | None] = so.mapped_column(
        sa.Uuid(as_uuid=True), sa.ForeignKey("va_death_register.death_id"), nullable=True, index=True
    )
    va_sid: so.Mapped[str | None] = so.mapped_column(
        sa.String(64), sa.ForeignKey("va_submissions.va_sid"), nullable=True, index=True
    )
    created_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=_utcnow
    )


class MapIssuedDeviceCode(db.Model):
    """Every phone code ever issued, kept when its device row is deleted (the
    public-demo purge), so a code is never issued twice. No foreign key."""

    __tablename__ = "map_issued_device_codes"

    device_code: so.Mapped[str] = so.mapped_column(sa.String(8), primary_key=True)
    issued_at: so.Mapped[datetime] = so.mapped_column(
        sa.DateTime(timezone=True), nullable=False, default=_utcnow
    )


def case_number_sequence(connection, project_id: str) -> str:
    """The quoted name of *project_id*'s sequence, for SQL text and regclass."""
    return connection.dialect.identifier_preparer.quote_identifier(f"case_number_seq_{project_id}")


def ensure_case_number_sequence(connection, project_id: str) -> str:
    """Create *project_id*'s sequence when it is missing, starting above the
    project's highest ``death_number``; returns its quoted name."""
    name = case_number_sequence(connection, project_id)
    if connection.execute(sa.text("SELECT to_regclass(:n)"), {"n": name}).scalar() is None:
        top = connection.execute(
            sa.text("SELECT coalesce(max(death_number), 0) FROM va_death_register WHERE project_id = :p"),
            {"p": project_id},
        ).scalar()
        # ponytail: two first allocations racing here can both CREATE; one
        # fails and retries the request. Projects get theirs at insert below.
        connection.execute(sa.text(f"CREATE SEQUENCE IF NOT EXISTS {name} START {int(top) + 1}"))
    return name


def new_device_code(connection) -> str:
    """Issue a phone code never issued before (``map_issued_device_codes``,
    which keeps it) that is no unit code or project id."""
    for _ in range(_DEVICE_CODE_TRIES):
        code = secrets.choice(DEVICE_CODE_LETTERS) + f"{secrets.randbelow(10000):04d}"
        taken = connection.execute(
            sa.text(
                "SELECT EXISTS (SELECT 1 FROM map_issued_device_codes WHERE device_code = :c)"
                " OR EXISTS (SELECT 1 FROM auth_devices WHERE device_code = :c)"
                " OR EXISTS (SELECT 1 FROM mas_org_unit WHERE unit_code = :c)"
                " OR EXISTS (SELECT 1 FROM va_project_master WHERE project_id = :c)"
            ),
            {"c": code},
        ).scalar()
        if not taken:
            # ponytail: two enrolments drawing the same code at once: the
            # primary key refuses the second (1 in 220,000 odds a draw).
            connection.execute(
                sa.text("INSERT INTO map_issued_device_codes (device_code, issued_at) VALUES (:c, now())"),
                {"c": code},
            )
            return code
    raise RuntimeError("No free device code found.")


@sa.event.listens_for(VaProjectMaster, "after_insert")
def _create_case_number_sequence(_mapper, connection, target):
    ensure_case_number_sequence(connection, target.project_id)


@sa.event.listens_for(AuthDevice, "before_insert")
def _assign_device_code(_mapper, connection, target):
    if target.device_code is None:
        target.device_code = new_device_code(connection)
