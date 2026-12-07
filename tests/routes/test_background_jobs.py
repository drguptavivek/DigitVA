"""Exports and the members import as background jobs (digitva-q9kt).

Contract: docs/policy/background-jobs.md. A request queues a job (the
Celery send is patched); the test runs the task body as the worker would and
then polls, downloads or reads the result.
"""
import io
import tempfile
import uuid
from datetime import UTC, datetime, timedelta
from unittest.mock import patch

import sqlalchemy as sa

from app import db, limiter
from app.models import (
    MapProjectMember,
    VaAccessRoles,
    VaAccessScopeTypes,
    VaProjectMaster,
    VaStatuses,
    VaUserAccessGrants,
)
from app.models.mas_languages import MasLanguages
from app.models.va_background_jobs import VaBackgroundJob
from app.services import background_job_service
from tests.background_jobs import run_job, start_job
from tests.base import BaseTestCase

DM = "/api/v1/data-management"
VERSION = "app.services.authz.grant_cache.global_version"


def _fake_writer(out, user, **filters):
    out.write(f"user,project\r\n{user.user_id},{filters['project']}\r\n")


class ExportJobTests(BaseTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._ensure_base_research_project_and_site()
        cls.dm_ids = []
        for name in ("one", "two"):
            user = cls._get_or_make_user(f"jobs.dm.{name}@test.local", "JobsDm123")
            if not db.session.scalar(sa.select(VaUserAccessGrants).where(
                    VaUserAccessGrants.user_id == user.user_id)):
                db.session.add(VaUserAccessGrants(
                    user_id=user.user_id, role=VaAccessRoles.data_manager,
                    scope_type=VaAccessScopeTypes.project, project_id=cls.BASE_PROJECT_ID,
                    grant_status=VaStatuses.active,
                ))
            cls.dm_ids.append(str(user.user_id))
        db.session.commit()

    def setUp(self):
        super().setUp()
        limiter.reset()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        config = patch.dict(self.app.config, {"APP_DATA": self.tmp.name, "DM_EXPORT_CACHE_TTL_SECONDS": 300})
        config.start()
        self.addCleanup(config.stop)
        self.version = patch(VERSION, return_value="v1")
        self.version.start()
        self.addCleanup(self.version.stop)
        self._login(self.dm_ids[0])

    def _start(self, query="kind=data&project=BASE01", headers=None):
        return start_job(lambda: self.client.post(
            f"{DM}/submissions/export-jobs?{query}",
            headers=self._csrf_headers() if headers is None else headers,
        ))

    def _job(self, job_id):
        db.session.expire_all()
        return db.session.get(VaBackgroundJob, uuid.UUID(job_id))

    def _done_job(self, query="kind=data&project=BASE01"):
        response, job_id = self._start(query)
        self.assertEqual(response.status_code, 202, response.get_json())
        self.assertEqual(run_job(job_id), "done")
        return response.get_json(), job_id

    def test_start_queues_a_pending_job_with_only_its_id(self):
        response, job_id = self._start()
        self.assertEqual(response.status_code, 202, response.get_json())
        body = response.get_json()
        self.assertEqual(body["job_id"], job_id)
        self.assertEqual((body["kind"], body["status"]), ("data", "pending"))
        self.assertEqual(body["status_url"], f"{DM}/export-jobs/{job_id}")
        self.assertNotIn("download_url", body)
        job = self._job(job_id)
        self.assertEqual((job.kind, job.status, str(job.user_id)), ("dm_export", "pending", self.dm_ids[0]))
        self.assertEqual(job.params["filters"]["project"], "BASE01")
        self.assertIsNotNone(job.params["scope"])
        self.assertIsNone(job.payload)

    def test_unknown_kind_is_400_and_queues_nothing(self):
        for query in ("kind=nope", ""):
            with self.subTest(query=query):
                response, job_id = self._start(query)
                self.assertEqual(response.status_code, 400)
                self.assertIsNone(job_id)

    def test_start_without_csrf_is_refused(self):
        old = self.app.config.get("WTF_CSRF_ENABLED")
        self.app.config["WTF_CSRF_ENABLED"] = True
        try:
            response, job_id = self._start(headers={})
        finally:
            self.app.config["WTF_CSRF_ENABLED"] = old
        self.assertEqual(response.status_code, 400)
        self.assertIsNone(job_id)

    def test_worker_builds_and_the_download_matches_the_synchronous_export(self):
        started, job_id = self._done_job()
        status = self.client.get(started["status_url"]).get_json()
        self.assertEqual(status["status"], "done")
        self.assertEqual(status["download_url"], f"{DM}/export-jobs/{job_id}/download")
        job = self._job(job_id)
        self.assertIsNone(job.payload)
        self.assertTrue(job.export_key.startswith("exports/submissions/"))
        downloaded = self.client.get(status["download_url"])
        self.assertEqual(downloaded.status_code, 200)
        self.assertEqual(downloaded.headers["Cache-Control"], "private, no-store")
        # The synchronous GET finds the worker's object: one cache identity.
        sync = self.client.get(f"{DM}/submissions/export.csv?project=BASE01")
        self.assertEqual(sync.headers["X-Export-Cache"], "HIT")
        self.assertEqual(sync.get_data(), downloaded.get_data())
        # And a fresh synchronous build is the same bytes.
        with patch.dict(self.app.config, {"DM_EXPORT_CACHE_TTL_SECONDS": 0}):
            fresh = self.client.get(f"{DM}/submissions/export.csv?project=BASE01")
        self.assertEqual(fresh.headers["X-Export-Cache"], "MISS")
        self.assertEqual(fresh.get_data(), downloaded.get_data())

    def test_a_cached_export_answers_done_without_queuing(self):
        self._done_job()
        response, job_id = self._start()
        self.assertIsNone(job_id)
        self.assertEqual(response.status_code, 200, response.get_json())
        body = response.get_json()
        self.assertEqual(body["status"], "done")
        self.assertEqual(self.client.get(body["download_url"]).status_code, 200)

    def test_status_and_download_are_owner_only(self):
        started, job_id = self._done_job()
        self._login(self.dm_ids[1])
        self.assertEqual(self.client.get(started["status_url"]).status_code, 404)
        self.assertEqual(self.client.get(f"{DM}/export-jobs/{job_id}/download").status_code, 404)
        self.assertEqual(self.client.get(f"{DM}/export-jobs/not-a-uuid").status_code, 404)
        self._login(self.dm_ids[0])
        self.assertEqual(self.client.get(started["status_url"]).status_code, 200)

    def test_a_changed_access_refuses_the_download(self):
        _started, job_id = self._done_job()
        url = f"{DM}/export-jobs/{job_id}/download"
        self.assertEqual(self.client.get(url).status_code, 200)
        # Someone else's grant change bumps the global version: still served.
        self.version.stop()
        with patch(VERSION, return_value="v2"):
            self.assertEqual(self.client.get(url).status_code, 200)
        self.version.start()
        # A change in this user's own access refuses it.
        with patch("app.services.background_job_service._access_projection", return_value=["other"]):
            refused = self.client.get(url)
        self.assertEqual(refused.status_code, 409)
        self.assertEqual(refused.get_json()["error_code"], "scope_changed")
        # The status poll says so first, so a page never navigates to the 409.
        status_url = f"{DM}/export-jobs/{job_id}"
        self.assertIn("download_url", self.client.get(status_url).get_json())
        with patch("app.services.background_job_service._access_projection", return_value=["other"]):
            body = self.client.get(status_url).get_json()
        self.assertEqual((body["status"], body["error_code"]), ("failed", "scope_changed"))
        self.assertNotIn("download_url", body)
        # A member who may no longer export at all (begin_export refuses) too.
        with patch("app.routes.api.data_management.begin_export", return_value=False):
            body = self.client.get(status_url).get_json()
        self.assertEqual((body["status"], body["error_code"]), ("failed", "scope_changed"))
        self.assertNotIn("download_url", body)

    def test_a_grant_change_before_the_worker_runs_does_not_fail_the_job(self):
        response, job_id = self._start()
        self.assertEqual(response.status_code, 202)
        self.version.stop()
        with patch(VERSION, return_value="v2"):
            self.assertEqual(run_job(job_id), "done")
        self.version.start()
        self.assertEqual(self.client.get(f"{DM}/export-jobs/{job_id}/download").status_code, 200)

    def test_a_repeat_start_joins_the_pending_job(self):
        first, job_id = self._start()
        self.assertEqual(first.status_code, 202)
        again, queued = self._start()
        self.assertEqual(again.status_code, 202)
        self.assertIsNone(queued)
        self.assertEqual(again.get_json()["job_id"], job_id)

    def test_active_exports_are_capped_per_user(self):
        for project in range(background_job_service.MAX_ACTIVE_EXPORTS):
            response, _job_id = self._start(f"kind=data&project=P{project}")
            self.assertEqual(response.status_code, 202)
        refused, queued = self._start("kind=data&project=EXTRA")
        self.assertEqual(refused.status_code, 429)
        self.assertIsNone(queued)
        self._login(self.dm_ids[1])
        self.assertEqual(self._start("kind=data&project=EXTRA")[0].status_code, 202)

    def test_the_startup_sweep_fails_an_old_pending_job(self):
        _response, job_id = self._start()
        self._job(job_id).created_at = datetime.now(UTC) - timedelta(hours=1)
        db.session.commit()
        self.assertEqual(background_job_service.fail_stale_jobs(), 1)
        self.assertEqual(self._job(job_id).error_code, "stale")
        self.assertIsNone(run_job(job_id))

    def test_unready_and_expired_downloads(self):
        response, job_id = self._start()
        url = f"{DM}/export-jobs/{job_id}/download"
        self.assertEqual(self.client.get(url).status_code, 409)  # pending
        run_job(job_id)
        self.assertEqual(self.client.get(url).status_code, 200)
        with patch.dict(self.app.config, {"EXPORT_RETENTION_HOURS": 1}), \
                patch("app.services.background_job_service.datetime") as clock:
            clock.now.return_value = datetime.now(UTC) + timedelta(hours=2)
            gone = self.client.get(url)
            status = self.client.get(f"{DM}/export-jobs/{job_id}").get_json()
        self.assertEqual(gone.status_code, 410)
        self.assertEqual((status["status"], status["error_code"]), ("failed", "expired"))
        self.assertNotIn("download_url", status)

    def test_a_failing_writer_fails_the_job_with_a_generic_message(self):
        response, job_id = self._start()
        with patch("app.services.data_management_service.write_dm_submissions_export_csv",
                   side_effect=RuntimeError("boom with secret@example.org")):
            self.assertEqual(run_job(job_id), "failed")
        body = self.client.get(response.get_json()["status_url"]).get_json()
        self.assertEqual((body["status"], body["error_code"]), ("failed", "failed"))
        self.assertNotIn("secret", body["error"])
        self.assertNotIn("download_url", body)

    def test_a_store_failure_fails_the_job(self):
        response, job_id = self._start()
        with patch("app.services.export_store_service.store_export", return_value=None):
            self.assertEqual(run_job(job_id), "failed")
        self.assertEqual(self._job(job_id).error_code, "store_failed")

    def test_the_job_is_claimed_at_most_once(self):
        response, job_id = self._start()
        with patch("app.services.data_management_service.write_dm_submissions_export_csv",
                   side_effect=_fake_writer) as writer:
            self.assertEqual(run_job(job_id), "done")
            self.assertIsNone(run_job(job_id))
        self.assertEqual(writer.call_count, 1)
        self.assertEqual(self._job(job_id).status, "done")

    def test_a_broker_failure_answers_503_and_fails_the_job(self):
        with patch("app.tasks.background_job_tasks.run_background_job.delay", side_effect=OSError("down")):
            response = self.client.post(f"{DM}/submissions/export-jobs?kind=data", headers=self._csrf_headers())
        self.assertEqual(response.status_code, 503)
        job = db.session.scalar(sa.select(VaBackgroundJob).where(
            VaBackgroundJob.user_id == uuid.UUID(self.dm_ids[0])).order_by(VaBackgroundJob.created_at.desc()))
        self.assertEqual((job.status, job.error_code), ("failed", "enqueue_failed"))

    def test_raw_smartva_input_uses_the_raw_writer_and_no_bom(self):
        with patch("app.services.data_management_service.write_dm_smartva_input_export_csv",
                   side_effect=lambda out, user, raw=False, **f: out.write(f"raw={raw}\r\n")):
            started, job_id = self._done_job("kind=smartva_input_raw")
            body = self.client.get(started["status_url"]).get_json()
            data = self.client.get(body["download_url"]).get_data()
        self.assertEqual(data, b"raw=True\r\n")
        self.assertTrue(self._job(job_id).export_key.startswith("exports/smartva_input_raw/"))

    def test_stale_running_jobs_fail_and_old_rows_are_deleted(self):
        response, job_id = self._start()
        job = self._job(job_id)
        job.status, job.started_at, job.payload = "running", datetime.now(UTC) - timedelta(hours=1), [{"x": 1}]
        db.session.commit()
        self.assertGreaterEqual(background_job_service.fail_stale_jobs(), 1)
        job = self._job(job_id)
        self.assertEqual((job.status, job.error_code, job.payload), ("failed", "stale", None))
        job.created_at = datetime.now(UTC) - timedelta(days=3)
        db.session.commit()
        self.assertGreaterEqual(background_job_service.delete_expired_jobs(), 1)
        self.assertIsNone(self._job(job_id))


class MembersImportJobTests(BaseTestCase):
    PROJECT = "JOBM01"
    OTHER = "JOBM02"

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        now = datetime.now(UTC)
        for project_id in (cls.PROJECT, cls.OTHER):
            if db.session.get(VaProjectMaster, project_id) is None:
                db.session.add(VaProjectMaster(
                    project_id=project_id, project_code=project_id, project_name=f"Jobs {project_id}",
                    project_nickname=project_id, project_status=VaStatuses.active,
                    project_registered_at=now, project_updated_at=now, project_structure_mode="organization",
                ))
        if db.session.get(MasLanguages, "english") is None:
            db.session.add(MasLanguages(language_code="english", language_name="English", is_active=True))
        db.session.flush()
        cls.dm = cls._get_or_make_user("jobs.import.dm@test.local", "JobsDm123")
        cls.dm_grant = VaUserAccessGrants(
            user_id=cls.dm.user_id, role=VaAccessRoles.data_manager,
            scope_type=VaAccessScopeTypes.project, project_id=cls.PROJECT, grant_status=VaStatuses.active,
        )
        db.session.add(cls.dm_grant)
        db.session.commit()
        cls.dm_id = str(cls.dm.user_id)
        cls.dm_grant_id = cls.dm_grant.grant_id

    def setUp(self):
        super().setUp()
        limiter.reset()

    def _url(self, project_id=None):
        return f"/admin/api/projects/{project_id or self.PROJECT}/users-grid/members/import"

    def _start(self, text, dry_run="1", user_id=None):
        self._login(user_id or self.dm_id)
        return start_job(lambda: self.client.post(
            self._url(),
            data={"file": (io.BytesIO(text.encode()), "users.csv"), "dry_run": dry_run},
            content_type="multipart/form-data", headers=self._csrf_headers(),
        ))

    def _members(self):
        return set(db.session.scalars(sa.select(MapProjectMember.user_id).where(
            MapProjectMember.project_id == self.PROJECT)))

    def test_dry_run_job_result_is_the_old_body_and_the_payload_is_cleared(self):
        response, job_id = self._start("name,email,phone\nNew Job,new.job@test.local,\n")
        self.assertEqual(response.status_code, 202, response.get_json())
        body = response.get_json()
        self.assertEqual((body["kind"], body["status"]), ("members_import", "pending"))
        self.assertEqual(body["status_url"], f"{self._url()}-jobs/{job_id}")
        job = db.session.get(VaBackgroundJob, uuid.UUID(job_id))
        self.assertEqual(job.payload[0]["email"], "new.job@test.local")  # the parsed rows wait in the row
        self.assertEqual(run_job(job_id), "done")
        status = self.client.get(body["status_url"]).get_json()
        self.assertEqual(status["status"], "done")
        result = status["result"]
        self.assertEqual(set(result), {"dry_run", "rows", "counts"})
        self.assertTrue(result["dry_run"])
        self.assertEqual(result["rows"][0]["action"], "create")
        self.assertEqual(result["counts"]["create"], 1)
        db.session.expire_all()
        self.assertIsNone(db.session.get(VaBackgroundJob, uuid.UUID(job_id)).payload)
        self.assertEqual(self._members(), set())

    def test_apply_job_writes_members(self):
        with patch("app.services.email_service.is_mail_configured", return_value=False):
            response, job_id = self._start("name,email,phone\nApplied Job,applied.job@test.local,\n", dry_run="0")
            self.assertEqual(run_job(job_id), "done")
        result = self.client.get(response.get_json()["status_url"]).get_json()["result"]
        self.assertEqual((result["dry_run"], result["added"]), (False, 1))
        self.assertEqual(len(self._members()), 1)

    def test_refused_rows_fail_with_the_rows_and_write_nothing(self):
        text = "name,email,phone\nOk Person,ok.job@test.local,\nBad,not-an-email,\n"
        response, job_id = self._start(text, dry_run="0")
        self.assertEqual(run_job(job_id), "failed")
        status = self.client.get(response.get_json()["status_url"]).get_json()
        self.assertEqual(status["error_code"], "refused_rows")
        self.assertEqual(status["error"], "Fix the refused rows and upload again; nothing was written.")
        self.assertEqual(len(status["rows"]), 2)
        self.assertEqual(status["counts"]["refuse"], 1)
        self.assertEqual(self._members(), set())

    def test_the_worker_reruns_the_roster_guard(self):
        response, job_id = self._start("name,email,phone\nLate,late.job@test.local,\n", dry_run="0")
        self.assertEqual(response.status_code, 202)
        db.session.execute(sa.update(VaUserAccessGrants).where(
            VaUserAccessGrants.grant_id == self.dm_grant_id).values(grant_status=VaStatuses.deactive))
        db.session.commit()
        from app.services import authz
        authz.invalidate(self.dm.user_id)
        self.assertEqual(run_job(job_id), "failed")
        job = db.session.get(VaBackgroundJob, uuid.UUID(job_id))
        db.session.refresh(job)
        self.assertEqual((job.error_code, job.payload), ("forbidden", None))
        self.assertEqual(self._members(), set())

    def test_a_deactivated_starter_fails_the_job_and_writes_nothing(self):
        response, job_id = self._start("name,email,phone\nGone,gone.job@test.local,\n", dry_run="0")
        self.assertEqual(response.status_code, 202)
        self.dm.user_status = VaStatuses.deactive
        db.session.commit()
        try:
            self.assertEqual(run_job(job_id), "failed")
            job = db.session.get(VaBackgroundJob, uuid.UUID(job_id))
            db.session.refresh(job)
            self.assertEqual((job.error_code, job.payload), ("forbidden", None))
            self.assertEqual(self._members(), set())
        finally:
            self.dm.user_status = VaStatuses.active
            db.session.commit()

    def test_parse_errors_stay_immediate(self):
        response, job_id = self._start("wrong,headers\n1,2\n")
        self.assertEqual(response.status_code, 400)
        self.assertIsNone(job_id)

    def test_status_is_owner_and_project_only(self):
        response, job_id = self._start("name,email,phone\nNew Job,new.job@test.local,\n")
        status_url = response.get_json()["status_url"]
        self._login(self.base_admin_id)  # an admin passes the guard but is not the owner
        self.assertEqual(self.client.get(status_url).status_code, 404)
        self._login(self.dm_id)
        self.assertEqual(self.client.get(status_url).status_code, 200)
        self.assertEqual(self.client.get(f"{DM}/export-jobs/{job_id}").status_code, 404)  # no export job

    def test_status_under_another_project_is_404(self):
        response, job_id = self._start("name,email,phone\nNew Job,new.job@test.local,\n",
                                       user_id=self.base_admin_id)
        self.assertEqual(response.status_code, 202)
        self.assertEqual(self.client.get(response.get_json()["status_url"]).status_code, 200)
        self.assertEqual(self.client.get(f"{self._url(self.OTHER)}-jobs/{job_id}").status_code, 404)
