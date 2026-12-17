"""Opt-in migration database template. Load with -p tests.migrations.template_database."""

import os
import re
import subprocess
import sys
from functools import cache
from pathlib import Path
from time import monotonic
from uuid import uuid4

import pytest
import sqlalchemy as sa
from alembic.script import ScriptDirectory

TEMPLATE_REVISION = "6c11b620f48f"
_MIGRATIONS = Path(__file__).resolve().parents[2] / "migrations"
_TEST_DATABASE = re.compile(r"minerva_test_[a-zA-Z0-9_]{1,50}")
_TEMPLATE_DATABASE = re.compile(r"minerva_test_tpl_[a-f0-9]{32}")
_WORKER_KEY = "digitva_migration_template"
_template_name = None


@cache
def _can_clone(starting_revision, before_upgrade):
    if before_upgrade and starting_revision == TEMPLATE_REVISION:
        return False
    scripts = ScriptDirectory(str(_MIGRATIONS))
    return any(
        script.revision == TEMPLATE_REVISION
        for script in scripts.iterate_revisions(starting_revision, "base")
    )


def create_migration_database_sql(
    database: str, starting_revision: str, *, before_upgrade: bool = False
) -> str:
    """Keep an upgrade under test ahead of the template, even after re-chaining."""
    if not _TEST_DATABASE.fullmatch(database) or _TEMPLATE_DATABASE.fullmatch(database):
        raise ValueError("Expected a migration scratch database name")
    sql = f'CREATE DATABASE "{database}"'
    if _template_name is not None and _can_clone(starting_revision, before_upgrade):
        if not _TEMPLATE_DATABASE.fullmatch(_template_name):
            raise ValueError("Invalid migration template name")
        return f'{sql} TEMPLATE "{_template_name}"'
    return sql


def _base_url():
    raw_url = os.environ.get("TEST_DATABASE_URL")
    if not raw_url:
        raise ValueError("The migration template requires an explicit TEST_DATABASE_URL")
    url = sa.engine.make_url(raw_url)
    if (
        url.get_backend_name() != "postgresql"
        or not _TEST_DATABASE.fullmatch(url.database or "")
        or _TEMPLATE_DATABASE.fullmatch(url.database or "")
        or {"database", "dbname"}.intersection(url.query)
    ):
        raise ValueError("The migration template requires a dedicated PostgreSQL test database")
    return url


def _build_template(url, name):
    from alembic.runtime.migration import MigrationContext
    from flask_migrate import upgrade

    from app import create_app, db
    from config import TestConfig

    class TemplateConfig(TestConfig):
        SQLALCHEMY_DATABASE_URI = url.set(database=name).render_as_string(hide_password=False)

    app = create_app(TemplateConfig, register_routes=False)
    with app.app_context():
        try:
            with db.engine.connect() as conn:
                if conn.exec_driver_sql("SELECT current_database()").scalar_one() != name:
                    raise RuntimeError("Migration template is bound to the wrong database")
            upgrade(directory=str(_MIGRATIONS), revision=TEMPLATE_REVISION)
            with db.engine.connect() as conn:
                heads = MigrationContext.configure(conn).get_current_heads()
            if heads != (TEMPLATE_REVISION,):
                raise RuntimeError(f"Unexpected migration template revision: {heads!r}")
        finally:
            db.engine.dispose()


def _manage_template(action, name):
    if not _TEMPLATE_DATABASE.fullmatch(name):
        raise ValueError("Invalid migration template name")
    url = _base_url()
    maintenance = sa.create_engine(url.set(database="postgres"), isolation_level="AUTOCOMMIT")
    try:
        with maintenance.connect() as conn:
            if action == "create":
                conn.exec_driver_sql(f'CREATE DATABASE "{name}"')
            elif action == "drop":
                conn.exec_driver_sql(f'DROP DATABASE IF EXISTS "{name}"')
            else:
                raise ValueError("Expected create or drop")
    finally:
        maintenance.dispose()
    if action == "create":
        _build_template(url, name)


def _run_builder(action, name):
    subprocess.run(
        [sys.executable, "-m", "tests.migrations.template_database", action, name], check=True
    )


def pytest_configure(config):
    global _template_name

    if config.option.collectonly:
        return
    if hasattr(config, "workerinput"):
        _template_name = config.workerinput[_WORKER_KEY]
        return
    workers = getattr(config.option, "numprocesses", None)
    dist = getattr(config.option, "dist", "no")
    if (workers and dist not in {"load", "loadfile"}) or (not workers and dist != "no"):
        raise pytest.UsageError("Use serial pytest or -n with xdist loadfile for the migration template")

    _base_url()
    name = f"minerva_test_tpl_{uuid4().hex}"

    def drop_template():
        global _template_name
        _template_name = None
        _run_builder("drop", name)

    config.add_cleanup(drop_template)
    start = monotonic()
    _run_builder("create", name)
    _template_name = name
    print(f"Migration template built in {monotonic() - start:.2f}s", flush=True)


@pytest.hookimpl(optionalhook=True)
def pytest_configure_node(node):
    node.workerinput[_WORKER_KEY] = _template_name


if __name__ == "__main__":
    _manage_template(*sys.argv[1:])
