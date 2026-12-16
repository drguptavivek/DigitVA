"""case numbers: per-project sequences, phone codes, aliases, interview numbers

docs/policy/case-numbers.md (bead digitva-awv5d). Additive only:

- auth_devices.device_code (nullable, unique): the phone code (K4821).
- va_death_register.phone_alias (nullable, unique) and a unique
  (project_id, death_number): death_number becomes the per-project number.
  Refuses to run while any (project_id, death_number) repeats.
- va_submissions.case_number / interview_seq, unique together.
- map_case_number_aliases: old ids, earlier projects' numbers, phone aliases;
  unique per (alias, target), so one text may name several cases.
- map_issued_device_codes: every phone code ever issued (never reissued, even
  after its device row is deleted).
- One sequence "case_number_seq_<project_id>" per existing project, starting
  above that project's highest death_number.

Existing rows are renumbered by ``flask case-numbers backfill``, not here.
Downgrade first puts back the ids the backfill rewrote (va_death_register and
open drafts, from the ``old_unique_id`` aliases), refusing if a restore would
collide, then drops all of it (the sequences included).

Revision ID: b6d2f8a4c1e9
Revises: e3b9d1a7c5f2
Create Date: 2026-12-15
"""

import sqlalchemy as sa
from alembic import op

revision = "b6d2f8a4c1e9"
down_revision = "e3b9d1a7c5f2"
branch_labels = None
depends_on = None


def _sequence(project_id):
    return '"case_number_seq_' + project_id.replace('"', '""') + '"'


def upgrade():
    bind = op.get_bind()
    repeated = bind.execute(sa.text(
        "SELECT count(*) FROM (SELECT 1 FROM va_death_register "
        "GROUP BY project_id, death_number HAVING count(*) > 1) x"
    )).scalar()
    if repeated:
        raise RuntimeError(
            f"{repeated} (project_id, death_number) pairs repeat in va_death_register; "
            "resolve them before adding case numbers."
        )

    op.add_column("auth_devices", sa.Column("device_code", sa.String(length=8), nullable=True))
    op.create_unique_constraint(op.f("auth_devices_device_code_key"), "auth_devices", ["device_code"])

    op.add_column("va_death_register", sa.Column("phone_alias", sa.String(length=32), nullable=True))
    op.create_unique_constraint(op.f("va_death_register_phone_alias_key"), "va_death_register", ["phone_alias"])
    op.create_unique_constraint(
        "uq_va_death_register_project_death_number", "va_death_register", ["project_id", "death_number"]
    )

    op.add_column("va_submissions", sa.Column("case_number", sa.String(length=64), nullable=True))
    op.add_column("va_submissions", sa.Column("interview_seq", sa.Integer(), nullable=True))
    op.create_unique_constraint(
        "uq_va_submissions_case_number_interview_seq", "va_submissions", ["case_number", "interview_seq"]
    )

    op.create_table(
        "map_case_number_aliases",
        sa.Column("alias_id", sa.BigInteger(), sa.Identity(), nullable=False),
        sa.Column("alias", sa.String(length=64), nullable=False),
        sa.Column("kind", sa.String(length=16), nullable=False),
        sa.Column("death_id", sa.Uuid(), nullable=True),
        sa.Column("va_sid", sa.String(length=64), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint(
            "kind IN ('old_unique_id', 'moved_project', 'phone')",
            name=op.f("ck_map_case_number_aliases_kind"),
        ),
        sa.CheckConstraint(
            "death_id IS NOT NULL OR va_sid IS NOT NULL",
            name=op.f("ck_map_case_number_aliases_target"),
        ),
        sa.ForeignKeyConstraint(
            ["death_id"], ["va_death_register.death_id"],
            name=op.f("fk_map_case_number_aliases_death_id_va_death_register"),
        ),
        sa.ForeignKeyConstraint(
            ["va_sid"], ["va_submissions.va_sid"],
            name=op.f("fk_map_case_number_aliases_va_sid_va_submissions"),
        ),
        sa.PrimaryKeyConstraint("alias_id", name=op.f("pk_map_case_number_aliases")),
        # One text may name several cases; unique per target only.
        sa.UniqueConstraint("alias", "death_id", name="uq_map_case_number_aliases_alias_death_id"),
        sa.UniqueConstraint("alias", "va_sid", name="uq_map_case_number_aliases_alias_va_sid"),
    )
    op.create_index(op.f("ix_map_case_number_aliases_death_id"), "map_case_number_aliases", ["death_id"])
    op.create_index(op.f("ix_map_case_number_aliases_va_sid"), "map_case_number_aliases", ["va_sid"])

    op.create_table(
        "map_issued_device_codes",
        sa.Column("device_code", sa.String(length=8), nullable=False),
        sa.Column("issued_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("device_code", name=op.f("pk_map_issued_device_codes")),
    )

    rows = bind.execute(sa.text(
        "SELECT p.project_id, coalesce(max(r.death_number), 0) FROM va_project_master p "
        "LEFT JOIN va_death_register r ON r.project_id = p.project_id GROUP BY p.project_id"
    )).all()
    for project_id, top in rows:
        op.execute(f"CREATE SEQUENCE IF NOT EXISTS {_sequence(project_id)} START {int(top) + 1}")


#: Each renumbered case and its old id: the backfill's ``old_unique_id``
#: aliases (training copies' aliases name a va_sid, not a case).
_OLD_IDS = (
    "SELECT death_id, alias AS old_id FROM map_case_number_aliases "
    "WHERE kind = 'old_unique_id' AND death_id IS NOT NULL"
)


def _restore_old_unique_ids(bind):
    """Put back the ``unique_id`` the backfill replaced, set-based. Refuses
    (the transaction rolls back, nothing is dropped) when a case has more
    than one old id, several cases share one, or an old id is now another
    case's id: ``unique_id`` is unique, so those cannot all go back."""
    ambiguous = bind.execute(sa.text(
        f"SELECT count(*) FROM (SELECT death_id FROM ({_OLD_IDS}) o GROUP BY death_id HAVING count(*) > 1) x"
    )).scalar()
    shared = bind.execute(sa.text(
        f"SELECT count(*) FROM (SELECT old_id FROM ({_OLD_IDS}) o GROUP BY old_id HAVING count(*) > 1) x"
    )).scalar()
    taken = bind.execute(sa.text(
        f"SELECT count(*) FROM ({_OLD_IDS}) o JOIN va_death_register r "
        "ON r.unique_id = o.old_id AND r.death_id <> o.death_id"
    )).scalar()
    if ambiguous or shared or taken:
        raise RuntimeError(
            f"Cannot restore old case ids: {ambiguous} cases have several, {shared} are shared by several "
            f"cases, {taken} are now another case's id. "
            "Resolve them before downgrading; nothing was changed."
        )
    # Drafts first: they still match the case's current (new) number.
    bind.execute(sa.text(
        f"UPDATE va_web_intake_drafts d SET unique_id = o.old_id FROM ({_OLD_IDS}) o, va_death_register r "
        "WHERE d.death_id = o.death_id AND r.death_id = o.death_id AND d.unique_id = r.unique_id"
    ))
    bind.execute(sa.text(
        f"UPDATE va_death_register r SET unique_id = o.old_id FROM ({_OLD_IDS}) o "
        "WHERE r.death_id = o.death_id AND r.unique_id <> o.old_id"
    ))


def downgrade():
    _restore_old_unique_ids(op.get_bind())
    for (project_id,) in op.get_bind().execute(sa.text("SELECT project_id FROM va_project_master")).all():
        op.execute(f"DROP SEQUENCE IF EXISTS {_sequence(project_id)}")
    op.drop_table("map_issued_device_codes")
    op.drop_index(op.f("ix_map_case_number_aliases_va_sid"), table_name="map_case_number_aliases")
    op.drop_index(op.f("ix_map_case_number_aliases_death_id"), table_name="map_case_number_aliases")
    op.drop_table("map_case_number_aliases")
    op.drop_constraint("uq_va_submissions_case_number_interview_seq", "va_submissions", type_="unique")
    op.drop_column("va_submissions", "interview_seq")
    op.drop_column("va_submissions", "case_number")
    op.drop_constraint("uq_va_death_register_project_death_number", "va_death_register", type_="unique")
    op.drop_constraint(op.f("va_death_register_phone_alias_key"), "va_death_register", type_="unique")
    op.drop_column("va_death_register", "phone_alias")
    op.drop_constraint(op.f("auth_devices_device_code_key"), "auth_devices", type_="unique")
    op.drop_column("auth_devices", "device_code")
