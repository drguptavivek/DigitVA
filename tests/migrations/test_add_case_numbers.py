"""``b6d2f8a4c1e9`` adds case numbers (docs/policy/case-numbers.md, bead
digitva-awv5d): the per-project sequences, phone codes, aliases and
interview numbers.

Builds a throwaway database at the previous head with two cases in one
project, upgrades, checks the columns, the table and that the project's
sequence starts above its highest number, then downgrades and upgrades again.

Run (inside Docker)::

    docker compose exec -T minerva_app_service uv run pytest \
        tests/migrations/test_add_case_numbers.py -q
"""
import unittest

import sqlalchemy as sa
from flask_migrate import downgrade as alembic_downgrade
from flask_migrate import upgrade as alembic_upgrade

from config import TestConfig
from tests.migrations.template_database import create_migration_database_sql

# Its own database, dropped and recreated here; never the suite's database.
DB_NAME = "minerva_test_case_numbers_mig"

PREVIOUS_HEAD = "e3b9d1a7c5f2"
REVISION = "b6d2f8a4c1e9"
ODK_SYNC_USER_ID = "a906d0c7-cff9-43bf-ab59-cabaf703535a"


def _server_url(database):
    return sa.engine.make_url(TestConfig.SQLALCHEMY_DATABASE_URI).set(database=database)


class CaseNumbersMigrationConfig(TestConfig):
    SQLALCHEMY_DATABASE_URI = _server_url(DB_NAME).render_as_string(hide_password=False)


def _admin_execute(*statements):
    engine = sa.create_engine(_server_url("postgres"), isolation_level="AUTOCOMMIT")
    try:
        with engine.connect() as conn:
            for statement in statements:
                conn.execute(sa.text(statement))
    finally:
        engine.dispose()


def _drop_database():
    _admin_execute(
        "SELECT pg_terminate_backend(pid) FROM pg_stat_activity "
        f"WHERE datname = '{DB_NAME}' AND pid <> pg_backend_pid()",
        f'DROP DATABASE IF EXISTS "{DB_NAME}"',
    )


class AddCaseNumbersMigrationTest(unittest.TestCase):
    """Builds its own database; never touches the shared session schema."""

    def test_upgrade_adds_numbers_and_sequences_and_downgrade_removes_them(self):
        from app import db
        from tests.base import create_app_without_celery_takeover

        def columns(table):
            found = {c["name"] for c in sa.inspect(db.engine).get_columns(table)}
            db.session.remove()
            return found

        def scalar(sql):
            value = db.session.execute(sa.text(sql)).scalar()
            db.session.remove()
            return value

        def execute(sql):
            db.session.execute(sa.text(sql))
            db.session.commit()

        _drop_database()
        _admin_execute(create_migration_database_sql(DB_NAME, PREVIOUS_HEAD))
        try:
            app = create_app_without_celery_takeover(CaseNumbersMigrationConfig)
            with app.app_context():
                alembic_upgrade(revision=PREVIOUS_HEAD)
                execute(
                    "INSERT INTO va_project_master (project_id, project_name, project_nickname, project_status,"
                    " project_registered_at, project_updated_at) VALUES ('MIGP01', 'p', 'p', 'active', now(), now());"
                    "INSERT INTO va_site_master (site_id, site_name, site_abbr, site_status, site_registered_at,"
                    " site_updated_at) VALUES ('MS01', 's', 's', 'active', now(), now());"
                    "INSERT INTO va_death_register (death_id, project_id, site_id, death_number, unique_id,"
                    " registered_by, status, created_at, updated_at) VALUES"
                    f" (gen_random_uuid(), 'MIGP01', 'MS01', 41, 'U1-000041', '{ODK_SYNC_USER_ID}', 'cancelled', now(), now()),"
                    f" (gen_random_uuid(), 'MIGP01', 'MS01', 97, 'U1-000097', '{ODK_SYNC_USER_ID}', 'cancelled', now(), now())"
                )
                self.assertIn("death_number", columns("va_death_register"))
                self.assertNotIn("phone_alias", columns("va_death_register"))

                alembic_upgrade(revision=REVISION)
                self.assertIn("device_code", columns("auth_devices"))
                self.assertIn("phone_alias", columns("va_death_register"))
                self.assertTrue({"case_number", "interview_seq"} <= columns("va_submissions"))
                self.assertIn("alias", columns("map_case_number_aliases"))
                self.assertIn("device_code", columns("map_issued_device_codes"))
                # Above the project's highest number (97), not the global sequence.
                self.assertEqual(scalar("SELECT nextval('\"case_number_seq_MIGP01\"')"), 98)
                # Existing ids are left for the backfill.
                self.assertEqual(scalar("SELECT count(*) FROM va_death_register WHERE unique_id LIKE 'U1-%'"), 2)

                alembic_downgrade(revision=PREVIOUS_HEAD)
                self.assertNotIn("phone_alias", columns("va_death_register"))
                self.assertNotIn("device_code", columns("auth_devices"))
                self.assertIsNone(scalar("SELECT to_regclass('\"case_number_seq_MIGP01\"')"))
                self.assertIsNone(scalar("SELECT to_regclass('map_case_number_aliases')"))
                self.assertIsNone(scalar("SELECT to_regclass('map_issued_device_codes')"))

                alembic_upgrade(revision=REVISION)
                self.assertIn("phone_alias", columns("va_death_register"))
                db.engine.dispose()
        finally:
            _drop_database()

    def test_downgrade_after_an_applied_backfill_restores_the_old_ids(self):
        """The backfill rewrites va_death_register.unique_id and open drafts in
        place; downgrade puts the old ids back from the aliases before it
        drops them, and refuses (dropping nothing) when one would collide."""
        from app import db
        from app.services import case_number_service
        from tests.base import create_app_without_celery_takeover

        def scalar(sql):
            value = db.session.execute(sa.text(sql)).scalar()
            db.session.remove()
            return value

        def execute(sql):
            db.session.execute(sa.text(sql))
            db.session.commit()

        _drop_database()
        _admin_execute(create_migration_database_sql(DB_NAME, PREVIOUS_HEAD))
        try:
            app = create_app_without_celery_takeover(CaseNumbersMigrationConfig)
            with app.app_context():
                alembic_upgrade(revision=PREVIOUS_HEAD)
                execute(
                    "INSERT INTO va_project_master (project_id, project_name, project_nickname, project_status,"
                    " project_registered_at, project_updated_at) VALUES ('MIGP01', 'p', 'p', 'active', now(), now());"
                    "INSERT INTO va_research_projects (project_id, project_name, project_nickname, project_status,"
                    " project_registered_at, project_updated_at) VALUES ('MIGP01', 'p', 'p', 'active', now(), now());"
                    "INSERT INTO va_site_master (site_id, site_name, site_abbr, site_status, site_registered_at,"
                    " site_updated_at) VALUES ('MS01', 's', 's', 'active', now(), now());"
                    "INSERT INTO va_sites (site_id, project_id, site_name, site_abbr, site_status, site_registered_at,"
                    " site_updated_at) VALUES ('MS01', 'MIGP01', 's', 's', 'active', now(), now());"
                    "INSERT INTO va_forms (form_id, project_id, site_id, odk_form_id, odk_project_id, form_type,"
                    " form_smartvahiv, form_smartvamalaria, form_smartvahce, form_smartvafreetext,"
                    " form_smartvacountry, form_status, form_registered_at, form_updated_at) VALUES"
                    " ('MIGP01MS0101', 'MIGP01', 'MS01', 'WEB', '0', 'WHO VA 2022', 'False', 'False', 'True',"
                    " 'True', 'IND', 'active', now(), now());"
                    "INSERT INTO va_death_register (death_id, project_id, site_id, death_number, unique_id,"
                    " registered_by, status, created_at, updated_at) VALUES"
                    f" (gen_random_uuid(), 'MIGP01', 'MS01', 41, 'U1-000041', '{ODK_SYNC_USER_ID}', 'cancelled', now(), now()),"
                    f" (gen_random_uuid(), 'MIGP01', 'MS01', 97, 'U1-000097', '{ODK_SYNC_USER_ID}', 'cancelled', now(), now());"
                    "INSERT INTO va_web_intake_drafts (draft_id, project_id, site_id, death_id, form_id, user_id,"
                    " unique_id, meta, prefill, status, created_at, updated_at)"
                    f" SELECT gen_random_uuid(), 'MIGP01', 'MS01', death_id, 'MIGP01MS0101', '{ODK_SYNC_USER_ID}',"
                    " unique_id, '{}'::jsonb, '{}'::jsonb, 'draft', now(), now()"
                    " FROM va_death_register WHERE unique_id = 'U1-000041'"
                )
                alembic_upgrade(revision=REVISION)
                db.session.remove()
                # The text of one case's old id is already another case's label
                # (any kind): under a key on the text alone the backfill would drop it.
                execute(
                    "INSERT INTO map_case_number_aliases (alias, kind, death_id, created_at)"
                    " SELECT 'U1-000097', 'phone', death_id, now() FROM va_death_register WHERE death_number = 41"
                )

                case_number_service.backfill(apply=True, batch_size=1, actor="migration-test")
                db.session.remove()
                # Both cases keep the shared text.
                self.assertEqual(scalar(
                    "SELECT string_agg(a.kind || ':' || r.death_number, ',' ORDER BY a.kind) FROM map_case_number_aliases a"
                    " JOIN va_death_register r ON r.death_id = a.death_id WHERE a.alias = 'U1-000097'"),
                    "old_unique_id:97,phone:41")
                # Present first: the backfill rewrote both cases and the draft.
                self.assertEqual(scalar(
                    "SELECT string_agg(unique_id, ',' ORDER BY death_number) FROM va_death_register"),
                    "MIGP01-000041,MIGP01-000097")
                self.assertEqual(scalar("SELECT unique_id FROM va_web_intake_drafts"), "MIGP01-000041")
                self.assertEqual(scalar("SELECT count(*) FROM map_case_number_aliases WHERE kind = 'old_unique_id'"), 2)
                # Two old_unique_id rows with one text for two cases cannot both go back
                # (unique_id is unique): downgrade refuses that too.
                execute(
                    "INSERT INTO map_case_number_aliases (alias, kind, death_id, created_at)"
                    " SELECT 'U1-000041', 'old_unique_id', death_id, now() FROM va_death_register WHERE death_number = 97"
                )
                with self.assertRaises(SystemExit):
                    alembic_downgrade(revision=PREVIOUS_HEAD)
                db.session.remove()
                execute("DELETE FROM map_case_number_aliases a USING va_death_register r WHERE r.death_id = a.death_id"
                        " AND a.alias = 'U1-000041' AND r.death_number = 97")

                # A new case that took an old id would collide: refused, nothing dropped.
                execute(
                    "INSERT INTO va_death_register (death_id, project_id, site_id, death_number, unique_id,"
                    f" registered_by, status, created_at, updated_at) VALUES (gen_random_uuid(), 'MIGP01', 'MS01',"
                    f" 500, 'U1-000097', '{ODK_SYNC_USER_ID}', 'cancelled', now(), now())"
                )
                with self.assertRaises(SystemExit):
                    alembic_downgrade(revision=PREVIOUS_HEAD)
                db.session.remove()
                self.assertIsNotNone(scalar("SELECT to_regclass('map_case_number_aliases')"))
                self.assertEqual(scalar("SELECT unique_id FROM va_death_register WHERE death_number = 41"),
                                 "MIGP01-000041")
                execute("DELETE FROM va_death_register WHERE death_number = 500")

                alembic_downgrade(revision=PREVIOUS_HEAD)
                db.session.remove()
                self.assertIsNone(scalar("SELECT to_regclass('map_case_number_aliases')"))
                self.assertEqual(scalar(
                    "SELECT string_agg(unique_id, ',' ORDER BY death_number) FROM va_death_register"),
                    "U1-000041,U1-000097")
                self.assertEqual(scalar("SELECT unique_id FROM va_web_intake_drafts"), "U1-000041")
                db.engine.dispose()
        finally:
            _drop_database()

    def test_upgrade_refuses_repeated_project_numbers(self):
        from app import db
        from tests.base import create_app_without_celery_takeover

        _drop_database()
        _admin_execute(create_migration_database_sql(DB_NAME, PREVIOUS_HEAD))
        try:
            app = create_app_without_celery_takeover(CaseNumbersMigrationConfig)
            with app.app_context():
                alembic_upgrade(revision=PREVIOUS_HEAD)
                db.session.execute(sa.text(
                    "INSERT INTO va_project_master (project_id, project_name, project_nickname, project_status,"
                    " project_registered_at, project_updated_at) VALUES ('MIGP01', 'p', 'p', 'active', now(), now());"
                    "INSERT INTO va_site_master (site_id, site_name, site_abbr, site_status, site_registered_at,"
                    " site_updated_at) VALUES ('MS01', 's', 's', 'active', now(), now());"
                    "INSERT INTO va_death_register (death_id, project_id, site_id, death_number, unique_id,"
                    " registered_by, status, created_at, updated_at) VALUES"
                    f" (gen_random_uuid(), 'MIGP01', 'MS01', 5, 'U1-000005', '{ODK_SYNC_USER_ID}', 'cancelled', now(), now()),"
                    f" (gen_random_uuid(), 'MIGP01', 'MS01', 5, 'U2-000005', '{ODK_SYNC_USER_ID}', 'cancelled', now(), now())"
                ))
                db.session.commit()
                db.session.remove()
                # flask_migrate logs the RuntimeError and exits.
                with self.assertRaises(SystemExit):
                    alembic_upgrade(revision=REVISION)
                self.assertIsNone(db.session.execute(sa.text("SELECT to_regclass('map_case_number_aliases')")).scalar())
                db.engine.dispose()
        finally:
            _drop_database()
