"""DatabaseScheduler.schedule_changed reads only row id=1 of
celery_periodictaskchanged; seeding must bump that row (digitva-ns2y).

The library's own query is not used: its models live in a ``celery_schema``
translated schema, so the tests read id=1 directly, as it does.
"""

from contextlib import contextmanager
from unittest import mock

import sqlalchemy as sa

from app import db
from app.tasks import sync_tasks
from app.tasks.beat_signal import signal_beat_schedule_changed
from tests.base import BaseTestCase

_LAST = sa.text("SELECT last_update FROM public.celery_periodictaskchanged WHERE id = 1")


class BeatScheduleChangedTests(BaseTestCase):
    def setUp(self):
        super().setUp()
        # Own connection: BaseTestCase's session commit does not persist.
        with db.engine.begin() as conn:
            conn.execute(sa.text(
                "CREATE TABLE IF NOT EXISTS public.celery_periodictaskchanged ("
                "id serial PRIMARY KEY, last_update timestamptz NOT NULL)"
            ))
            conn.execute(sa.text("DELETE FROM public.celery_periodictaskchanged"))
        self.addCleanup(self._clean)

    def _clean(self):
        with db.engine.begin() as conn:
            conn.execute(sa.text("DELETE FROM public.celery_periodictaskchanged"))

    def test_helper_creates_id_1_then_bumps_it(self):
        with db.engine.begin() as conn:
            signal_beat_schedule_changed(conn)
            first = conn.execute(_LAST).scalar()
            signal_beat_schedule_changed(conn)
        with db.engine.connect() as conn:
            rows = conn.execute(sa.text(
                "SELECT id FROM public.celery_periodictaskchanged")).all()
            second = conn.execute(_LAST).scalar()
        self.assertIsNotNone(first)
        self.assertEqual([r[0] for r in rows], [1])
        self.assertGreaterEqual(second, first)
        # NOW() is the transaction start, so a later transaction is strictly newer.
        with db.engine.begin() as conn:
            signal_beat_schedule_changed(conn)
            third = conn.execute(_LAST).scalar()
        self.assertGreater(third, first)

    def test_seeding_run_archive_sweep_advances_id_1(self):
        """Stand-in for the other beat tables; the changed-table calls reach
        the real connection."""
        with db.engine.begin() as conn:
            signal_beat_schedule_changed(conn)
            seen = conn.execute(_LAST).scalar()  # what the scheduler last recorded
        real = db.engine

        class Conn:
            def __init__(self, inner):
                self.inner = inner

            def execute(self, statement, params=None):
                sql = str(statement)
                if "celery_periodictaskchanged" in sql:
                    return self.inner.execute(statement, params)
                result = mock.Mock()
                result.scalar.return_value = None
                return result

        @contextmanager
        def begin():
            with real.begin() as inner:
                yield Conn(inner)

        with mock.patch("app.db", mock.Mock(engine=mock.Mock(begin=begin))):
            sync_tasks.ensure_smartva_run_archive_scheduled()

        with db.engine.connect() as conn:
            after = conn.execute(_LAST).scalar()
            count = conn.execute(sa.text(
                "SELECT count(*) FROM public.celery_periodictaskchanged")).scalar()
        self.assertGreater(after, seen)
        self.assertEqual(count, 1)
