"""The scheduled form of ``run_smartva_run_archive`` and its beat seeder.

Runs against moto. Task bodies go through ``.run()`` as in
tests/test_attachment_s3_upload_task.py.

Policy baseline: docs/policy/smartva-generation-policy.md (rule 6).
"""

import json
import os
from contextlib import contextmanager
from datetime import UTC, datetime, timedelta
from unittest import mock
from unittest.mock import patch

import sqlalchemy as sa
from celery.exceptions import SoftTimeLimitExceeded

from app import db
from app.models import VaSmartvaFormRun
from app.models import va_sync_runs as va_sync_runs_module
from app.models.va_sync_runs import VaSyncRun
from app.services import smartva_run_archive_service as archive_svc
from app.tasks import sync_tasks
from tests.base import BaseTestCase
from tests.services.test_smartva_run_archive import S3ArchiveBase
from tests.test_attachment_s3_upload_task import _FakeLockClient

TRIGGERS = ("smartva-archive", sync_tasks.SMARTVA_ARCHIVE_SWEEP_TRIGGER)


class SmartvaRunArchiveSweepTests(S3ArchiveBase):
    def setUp(self):
        super().setUp()
        patcher = patch.object(sync_tasks, "_log_progress", lambda *a, **k: None)
        patcher.start()
        self.addCleanup(patcher.stop)
        lock_patcher = patch.object(sync_tasks, "_lock_client", lambda: None)
        lock_patcher.start()
        self.addCleanup(lock_patcher.stop)
        self.addCleanup(self._delete_runs)

    def _delete_runs(self):
        """The task commits, so the per-test savepoint cannot undo its rows."""
        db.session.execute(
            sa.delete(VaSyncRun).where(VaSyncRun.triggered_by.in_(TRIGGERS))
        )
        db.session.execute(
            sa.delete(VaSmartvaFormRun).where(
                VaSmartvaFormRun.form_id == self.FORM_ID
            )
        )
        db.session.commit()

    def _rows(self):
        return list(
            db.session.scalars(
                sa.select(VaSyncRun).where(VaSyncRun.triggered_by.in_(TRIGGERS))
            ).all()
        )

    def _sweep(self, **kwargs):
        kwargs.setdefault("form_id", self.FORM_ID)
        kwargs.setdefault("scheduled", True)
        kwargs.setdefault("triggered_by", sync_tasks.SMARTVA_ARCHIVE_SWEEP_TRIGGER)
        return sync_tasks.run_smartva_run_archive.run(**kwargs)

    def test_the_local_store_writes_no_run_row(self):
        self._make_form_run()
        self.app.config["ATTACHMENT_STORE"] = "local"
        self.app.extensions.pop("attachment_store", None)

        self.assertEqual(self._sweep()["skipped"], "local_store")
        self.assertEqual(self._rows(), [])

    def test_an_empty_backlog_writes_no_run_row(self):
        self.assertEqual(self._sweep()["skipped"], "empty_backlog")
        self.assertEqual(self._rows(), [])

    def test_a_held_lock_writes_no_run_row_and_archives_nothing(self):
        form_run, rel_path = self._make_form_run()
        client = _FakeLockClient()
        client.set(sync_tasks.SMARTVA_ARCHIVE_LOCK_KEY, "other", nx=True, ex=60)
        with patch.object(sync_tasks, "_lock_client", lambda: client):
            result = self._sweep()

        self.assertEqual(result["skipped"], "locked")
        self.assertEqual(self._rows(), [])
        self.assertEqual(form_run.archive_state, VaSmartvaFormRun.ARCHIVE_STATE_LOCAL)

    def test_work_present_archives_frees_the_disk_and_records_a_row(self):
        form_run, rel_path = self._make_form_run()

        result = self._sweep()

        self.assertEqual(result["archived"], 1)
        self.assertEqual(result["deleted_local"], 1)
        rows = self._rows()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0].status, "success")
        self.assertEqual(rows[0].records_updated, 1)
        self.assertEqual(form_run.archive_state, VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED)

    def test_the_button_always_gets_a_row_even_when_idle(self):
        self.app.config["ATTACHMENT_STORE"] = "local"
        self.app.extensions.pop("attachment_store", None)

        sync_tasks.run_smartva_run_archive.run(form_id=self.FORM_ID)

        self.assertEqual(len(self._rows()), 1)

    def test_the_button_gets_a_row_when_the_lock_is_held(self):
        self._make_form_run()
        client = _FakeLockClient()
        client.set(sync_tasks.SMARTVA_ARCHIVE_LOCK_KEY, "other", nx=True, ex=60)
        with patch.object(sync_tasks, "_lock_client", lambda: client):
            result = sync_tasks.run_smartva_run_archive.run(form_id=self.FORM_ID)

        self.assertEqual(result["skipped"], "locked")
        row = self._rows()[0]
        self.assertEqual(row.status, "partial")
        self.assertIn("nothing archived", row.error_message)

    def test_a_scheduled_failure_never_raises_and_marks_the_row(self):
        self._make_form_run()
        with patch.object(
            archive_svc, "archive_run_backlog", side_effect=RuntimeError("boom")
        ):
            result = self._sweep()

        self.assertEqual(result["skipped"], "error")
        row = self._rows()[0]
        self.assertEqual(row.status, "error")
        self.assertIn("RuntimeError", row.error_message)
        self.assertNotIn("boom", row.error_message)

    def test_a_scheduled_db_error_opening_the_row_returns_a_dict(self):
        self._make_form_run()
        broken = mock.Mock(side_effect=sa.exc.OperationalError("INSERT", {}, Exception()))
        with patch.object(va_sync_runs_module, "VaSyncRun", broken):
            result = self._sweep()

        broken.assert_called_once()
        self.assertEqual(result, {"skipped": "error"})
        self.assertEqual(self._rows(), [])

    def test_a_scheduled_interruption_returns_and_marks_the_row(self):
        self._make_form_run()
        with patch.object(
            archive_svc, "archive_run_backlog", side_effect=SoftTimeLimitExceeded()
        ):
            result = self._sweep()

        self.assertEqual(result, {"skipped": "interrupted"})
        row = self._rows()[0]
        self.assertEqual(row.status, "error")
        self.assertEqual(row.error_message, sync_tasks.INTERRUPTED_RUN_MESSAGE)

    # -- lock release -------------------------------------------------------

    def _sweep_with_lock(self, client, **kwargs):
        with patch.object(sync_tasks, "_lock_client", lambda: client):
            return self._sweep(**kwargs)

    def test_the_lock_is_released_after_a_normal_run(self):
        self._make_form_run()
        client = _FakeLockClient()

        self.assertEqual(self._sweep_with_lock(client)["archived"], 1)
        self.assertEqual(client.store, {})

    def test_the_lock_is_released_after_an_error(self):
        self._make_form_run()
        client = _FakeLockClient()
        with patch.object(
            archive_svc, "archive_run_backlog", side_effect=RuntimeError("boom")
        ):
            self.assertEqual(self._sweep_with_lock(client)["skipped"], "error")
        self.assertEqual(client.store, {})

    def test_the_lock_is_released_after_a_soft_time_limit(self):
        self._make_form_run()
        client = _FakeLockClient()
        with patch.object(
            archive_svc, "archive_run_backlog", side_effect=SoftTimeLimitExceeded()
        ):
            self.assertEqual(self._sweep_with_lock(client)["skipped"], "interrupted")
        self.assertEqual(client.store, {})

    def test_a_button_failure_still_raises(self):
        with patch.object(
            archive_svc, "archive_run_backlog", side_effect=RuntimeError("boom")
        ):
            with self.assertRaises(RuntimeError):
                sync_tasks.run_smartva_run_archive.run(form_id=self.FORM_ID)
        self.assertEqual(self._rows()[0].status, "error")

    # -- retry cool-off -----------------------------------------------------

    def _failed_run(self, *, hours_ago, state=VaSmartvaFormRun.ARCHIVE_STATE_FAILED,
                    error_code=archive_svc.ERROR_UPLOAD_FAILED):
        form_run, _rel = self._make_form_run()
        form_run.archive_state = state
        form_run.archive_error_code = error_code
        form_run.archive_attempted_at = datetime.now(UTC) - timedelta(hours=hours_ago)
        db.session.flush()
        return form_run

    def test_a_recent_failure_cools_off_and_the_tick_is_idle(self):
        self._failed_run(hours_ago=1)

        self.assertEqual(archive_svc.pending_candidate_count(self.FORM_ID), 0)
        self.assertEqual(self._sweep()["skipped"], "empty_backlog")
        self.assertEqual(self._rows(), [])

    def test_a_failure_past_the_cool_off_is_retried(self):
        old = self._failed_run(hours_ago=25)

        self.assertEqual(archive_svc._candidate_ids(self.FORM_ID, 0), [old.form_run_id])

    def test_a_recent_local_delete_failure_cools_off(self):
        recent = self._failed_run(
            hours_ago=1,
            state=VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED,
            error_code=archive_svc.ERROR_LOCAL_DELETE_FAILED,
        )
        self.assertEqual(archive_svc.pending_candidate_count(self.FORM_ID), 0)
        recent.archive_error_code = None
        db.session.flush()
        self.assertEqual(archive_svc.pending_candidate_count(self.FORM_ID), 1)

    def test_zero_retry_hours_disables_the_cool_off(self):
        self.app.config["SMARTVA_RUN_ARCHIVE_RETRY_HOURS"] = 0
        self.addCleanup(self.app.config.__setitem__, "SMARTVA_RUN_ARCHIVE_RETRY_HOURS", 24)
        self._failed_run(hours_ago=0)

        self.assertEqual(archive_svc.pending_candidate_count(self.FORM_ID), 1)

    def test_an_unscrubbed_run_fails_once_then_cools_off(self):
        form_run, rel_path = self._make_form_run()
        self._write(self._run_dir(rel_path), "intermediate.csv", b"sid,gen_5_0\nx,Asha\n")

        first = self._sweep()
        second = self._sweep()

        self.assertEqual(first["failed"], 1)
        self.assertEqual(form_run.archive_error_code, archive_svc.ERROR_UNSCRUBBED)
        self.assertIsNotNone(form_run.archive_attempted_at)
        self.assertEqual(second["skipped"], "empty_backlog")
        self.assertEqual([r.status for r in self._rows()], ["partial"])
        self.assertTrue(os.path.isdir(self._run_dir(rel_path)))

    # -- starvation ---------------------------------------------------------

    def test_failed_runs_do_not_starve_runs_never_archived(self):
        failed = []
        for _ in range(2):
            form_run, _rel = self._make_form_run()
            form_run.archive_state = VaSmartvaFormRun.ARCHIVE_STATE_FAILED
            failed.append(form_run)
        fresh, _rel = self._make_form_run()
        db.session.flush()

        # Whatever the ids, the failed runs rank behind the never-archived one.
        ids = archive_svc._candidate_ids(self.FORM_ID, limit=0)

        self.assertEqual(ids[0], fresh.form_run_id)
        self.assertEqual(set(ids[1:]), {r.form_run_id for r in failed})
        self.assertEqual(archive_svc._candidate_ids(self.FORM_ID, limit=1), [fresh.form_run_id])

    def test_an_archived_run_whose_directory_is_gone_leaves_the_backlog(self):
        form_run, _rel = self._make_form_run()
        form_run.archive_state = VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED
        form_run.disk_path = "missing-run-dir"
        db.session.flush()
        self.assertEqual(archive_svc.pending_candidate_count(self.FORM_ID), 1)

        self._sweep()

        self.assertIsNone(form_run.disk_path)
        self.assertEqual(form_run.archive_state, VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED)
        self.assertEqual(archive_svc.pending_candidate_count(self.FORM_ID), 0)
        self.assertEqual(self._sweep()["skipped"], "empty_backlog")

    def test_an_archived_run_inside_the_keep_window_is_not_a_candidate(self):
        self.app.config["SMARTVA_RUNS_KEEP_LOCAL_DAYS"] = 7
        self.addCleanup(
            self.app.config.__setitem__, "SMARTVA_RUNS_KEEP_LOCAL_DAYS", 0
        )
        recent, _ = self._make_form_run(completed_days_ago=1)
        old, _ = self._make_form_run(completed_days_ago=30)
        for form_run in (recent, old):
            form_run.archive_state = VaSmartvaFormRun.ARCHIVE_STATE_ARCHIVED
        db.session.flush()

        self.assertEqual(archive_svc.pending_candidate_count(self.FORM_ID), 1)
        self.assertEqual(
            archive_svc._candidate_ids(self.FORM_ID, 0), [old.form_run_id]
        )


class SmartvaRunArchiveSeederTests(BaseTestCase):
    def test_seeding_is_idempotent_and_repoints_the_interval(self):
        """The beat tables only exist in the migrated dev database, so the
        seeding runs against a stand-in connection that keeps their state."""
        state = {"intervals": {}, "task": None, "inserted": []}

        class Conn:
            def execute(self, statement, params=None):
                sql = str(statement)
                result = mock.Mock()
                if "SELECT id FROM public.celery_intervalschedule" in sql:
                    result.scalar.return_value = state["intervals"].get(params["every"])
                elif "INSERT INTO public.celery_intervalschedule" in sql:
                    state["intervals"][params["every"]] = len(state["intervals"]) + 1
                    result.scalar.return_value = state["intervals"][params["every"]]
                elif "SELECT schedule_id FROM public.celery_periodictask" in sql:
                    result.scalar.return_value = state["task"]
                elif "INSERT INTO public.celery_periodictask\n" in sql:
                    state["inserted"].append(params)
                    state["task"] = params["schedule_id"]
                elif "UPDATE public.celery_periodictask" in sql:
                    state["task"] = params["schedule_id"]
                return result

        @contextmanager
        def begin():
            yield Conn()

        def seed(minutes):
            self.app.config["SMARTVA_RUN_ARCHIVE_SWEEP_MINUTES"] = minutes
            with mock.patch("app.db", mock.Mock(engine=mock.Mock(begin=begin))):
                sync_tasks.ensure_smartva_run_archive_scheduled()

        self.addCleanup(
            self.app.config.__setitem__, "SMARTVA_RUN_ARCHIVE_SWEEP_MINUTES", 60
        )
        seed(60)
        seed(60)
        self.assertEqual(len(state["inserted"]), 1)
        inserted = state["inserted"][0]
        self.assertEqual(inserted["name"], sync_tasks.SMARTVA_ARCHIVE_SCHEDULE_NAME)
        self.assertEqual(inserted["task"], "app.tasks.sync_tasks.run_smartva_run_archive")
        kwargs = json.loads(inserted["kwargs"])
        self.assertTrue(kwargs["scheduled"])
        self.assertTrue(kwargs["delete_local"])
        self.assertEqual(state["task"], state["intervals"][60])

        seed(90)
        self.assertEqual(len(state["inserted"]), 1)
        self.assertEqual(state["task"], state["intervals"][90])

        # A bad value falls back to the default instead of stopping the sweep.
        seed("soon")
        self.assertEqual(
            state["task"],
            state["intervals"][sync_tasks.DEFAULT_SMARTVA_ARCHIVE_SWEEP_MINUTES],
        )
