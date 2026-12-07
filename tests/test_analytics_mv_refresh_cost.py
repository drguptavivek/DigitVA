"""Cheaper analytics MV refresh: hourly skip, queued DM refresh, local work_mem."""
from unittest import mock

import sqlalchemy as sa

from app import cache, db
from app.models import VaSyncRun
from app.services import dm_dashboard_cache
from app.services import submission_analytics_mv as mv
from app.tasks import sync_tasks
from app.tasks.common import ANALYTICS_MV_TRIGGER
from tests.authz.fixture import AuthzFixtureMixin
from tests.base import BaseTestCase

DM_API = "/api/v1/data-management"
FP = mock.patch.object


class _MvTestCase(BaseTestCase):
    """The refresh opens its own connections, so this class commits for real
    (see tests/base.py) and cleans up. A test database has no MVs: build the
    core one (with the unique index CONCURRENTLY needs)."""

    isolate_in_transaction = False

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        for name in mv._ANALYTICS_MV_NAMES:
            db.session.execute(sa.text(f"DROP MATERIALIZED VIEW IF EXISTS {name} CASCADE"))
        db.session.execute(sa.text(mv.build_submission_analytics_core_mv_sql(
            include_org_unit=True, project_clock=True)))
        db.session.execute(sa.text(
            f"CREATE UNIQUE INDEX ix_fpt_core ON {mv.CORE_MV_NAME} (va_sid)"))
        db.session.commit()

    @classmethod
    def tearDownClass(cls):
        try:
            db.session.execute(sa.text(f"DROP MATERIALIZED VIEW IF EXISTS {mv.CORE_MV_NAME} CASCADE"))
            db.session.commit()
        finally:
            super().tearDownClass()

    def tearDown(self):
        db.session.rollback()
        db.session.execute(sa.text("DELETE FROM va_sync_runs WHERE triggered_by = 'analytics_mv'"))
        db.session.execute(sa.text("DELETE FROM va_project_master WHERE project_id = 'FPT01'"))
        db.session.commit()
        super().tearDown()


class HourlySkipTests(_MvTestCase):
    def setUp(self):
        super().setUp()
        cache.delete(sync_tasks.ANALYTICS_MV_FINGERPRINT_KEY)
        self.addCleanup(cache.delete, sync_tasks.ANALYTICS_MV_FINGERPRINT_KEY)

    def _run(self):
        with mock.patch(
            "app.services.submission_analytics_mv.refresh_submission_analytics_mv"
        ) as refresh, mock.patch.object(sync_tasks.rebuild_cod_bucket_rows_task, "delay"):
            sync_tasks.refresh_submission_analytics_mv_task.run()
        return refresh

    def test_fingerprint_covers_base_tables_not_the_views(self):
        names = [r[0] for r in db.session.execute(sa.text(mv._MV_INPUT_WRITES_SQL), {
            "names": list(mv._ANALYTICS_MV_NAMES)})]
        self.assertIn("public.va_submissions", names)
        self.assertIn("public.va_project_master", names)
        self.assertFalse([n for n in names if n.endswith("_mv")])

    def test_second_run_skips_and_records_it(self):
        self.assertEqual(self._run().call_count, 1)
        self.assertEqual(self._run().call_count, 0)
        skipped = (
            db.session.query(VaSyncRun)
            .filter_by(triggered_by=ANALYTICS_MV_TRIGGER)
            .order_by(VaSyncRun.started_at.desc())
            .first()
        )
        self.assertEqual(skipped.status, "success")
        self.assertIn("Skipped", skipped.progress_log)

    def test_a_committed_write_to_an_input_table_changes_the_fingerprint(self):
        before = mv.analytics_mv_input_fingerprint()
        self.assertEqual(before, mv.analytics_mv_input_fingerprint())
        db.session.execute(sa.text(
            "INSERT INTO va_project_master (project_id, project_code, project_name, "
            "project_nickname, project_status, project_registered_at, project_updated_at) "
            "VALUES ('FPT01', 'FPT01', 'fp', 'fp', 'active', now(), now())"
        ))
        db.session.commit()
        db.session.execute(sa.text("SELECT pg_stat_force_next_flush()"))
        db.session.commit()
        self.assertNotEqual(before, mv.analytics_mv_input_fingerprint())

    def test_skips_are_capped_by_the_stored_value_expiring(self):
        # A write counted before it committed, or a COD rebuild that failed to
        # queue, must still get a full refresh within the cap.
        self.assertLessEqual(sync_tasks.ANALYTICS_MV_MAX_SKIP_SECONDS, 6 * 3600)
        with mock.patch.object(cache, "set", wraps=cache.set) as stored:
            self._run()
        key_calls = [c for c in stored.call_args_list if c.args[0] == sync_tasks.ANALYTICS_MV_FINGERPRINT_KEY]
        self.assertEqual(len(key_calls), 1)
        self.assertEqual(key_calls[0].kwargs["timeout"], sync_tasks.ANALYTICS_MV_MAX_SKIP_SECONDS)

    def test_missing_stored_fingerprint_refreshes(self):
        cache.delete(sync_tasks.ANALYTICS_MV_FINGERPRINT_KEY)
        self.assertEqual(self._run().call_count, 1)

    def test_failed_refresh_stores_nothing(self):
        with mock.patch(
            "app.services.submission_analytics_mv.refresh_submission_analytics_mv",
            side_effect=RuntimeError("boom"),
        ), self.assertRaises(RuntimeError):
            sync_tasks.refresh_submission_analytics_mv_task.run()
        self.assertIsNone(cache.get(sync_tasks.ANALYTICS_MV_FINGERPRINT_KEY))


class WorkMemTests(_MvTestCase):
    def test_refresh_sets_work_mem_local_in_the_refresh_transaction(self):
        for concurrently in (False, True):
            seen = []

            def spy(conn, cursor, statement, *a):
                seen.append(statement)

            sa.event.listen(db.engine, "before_cursor_execute", spy)
            try:
                mv._refresh_one(mv.CORE_MV_NAME, concurrently=concurrently)
            finally:
                sa.event.remove(db.engine, "before_cursor_execute", spy)
            set_at = next(i for i, s in enumerate(seen) if "SET LOCAL work_mem = '64MB'" in s)
            refresh_at = next(i for i, s in enumerate(seen) if s.startswith("REFRESH MATERIALIZED VIEW"))
            self.assertLess(set_at, refresh_at)
        self.assertNotEqual(db.session.scalar(sa.text("SHOW work_mem")), "64MB")


class DmRefreshQueueTests(AuthzFixtureMixin, BaseTestCase):
    def test_routes_queue_the_task_and_do_not_refresh_inline(self):
        self._login(str(self.user("dm_ta").user_id))
        routes = "app.routes.api.data_management"
        for action, service, result in (
            ("accept-upstream-change", "dm_accept_upstream_change", None),
            ("reject-upstream-change", "dm_reject_upstream_change", None),
            ("cancel-revision-request", "dm_cancel_revision_request", "coder_finalized"),
        ):
            with mock.patch(f"{routes}.{service}", return_value=result), \
                    mock.patch.object(sync_tasks, "queue_dm_dashboard_refresh") as queued, \
                    mock.patch(
                        "app.services.submission_analytics_mv.refresh_submission_analytics_mv"
                    ) as inline:
                response = self.client.post(
                    f"{DM_API}/submissions/ta-d1/{action}", headers=self._csrf_headers()
                )
            self.assertEqual(response.status_code, 200, (action, response.get_json()))
            queued.assert_called_once_with()
            inline.assert_not_called()

    def test_task_bumps_the_cache_after_the_refresh_and_not_when_it_fails(self):
        order = []
        with mock.patch(
            "app.services.submission_analytics_mv.refresh_submission_analytics_mv",
            side_effect=lambda **kw: order.append(("refresh", kw)),
        ), mock.patch.object(dm_dashboard_cache, "bump", side_effect=lambda: order.append("bump")):
            sync_tasks.refresh_dm_dashboard_analytics_task.run()
        self.assertEqual(order, [("refresh", {"concurrently": True}), "bump"])
        with mock.patch(
            "app.services.submission_analytics_mv.refresh_submission_analytics_mv",
            side_effect=RuntimeError("boom"),
        ), mock.patch.object(dm_dashboard_cache, "bump") as bump, self.assertRaises(RuntimeError):
            sync_tasks.refresh_dm_dashboard_analytics_task.run()
        bump.assert_not_called()

    def test_pending_key_dedupes_until_the_task_starts(self):
        client = sync_tasks._lock_client()
        self.assertIsNotNone(client)
        client.delete(sync_tasks._dm_refresh_pending_key())
        self.addCleanup(client.delete, sync_tasks._dm_refresh_pending_key())
        with mock.patch.object(sync_tasks.refresh_dm_dashboard_analytics_task, "delay") as delay:
            sync_tasks.queue_dm_dashboard_refresh()
            sync_tasks.queue_dm_dashboard_refresh()
            self.assertEqual(delay.call_count, 1)
            with mock.patch(
                "app.services.submission_analytics_mv.refresh_submission_analytics_mv"
            ):
                sync_tasks.refresh_dm_dashboard_analytics_task.run()
            sync_tasks.queue_dm_dashboard_refresh()  # a later action is not lost
            self.assertEqual(delay.call_count, 2)
