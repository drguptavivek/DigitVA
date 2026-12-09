"""Attachment fan-out must not lazy-load ORM state from worker threads (digitva-x0eb).

The batch sync rolls back before fanning out, which expires every ORM object.
Workers (and caller client factories) that then touch expired attributes would
lazy-load concurrently on the main thread's session. Real concurrency is not
reproducible reliably, so this asserts the structural property: the client
factory runs in the calling thread before any worker starts.
"""

import threading
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import patch

import sqlalchemy as sa

from app import db
from app.models import VaForms, VaResearchProjects, VaSites, VaStatuses
from app.utils.va_odk.va_odk_07_syncattachments import (
    SubmissionAttachmentSyncResult,
    va_odk_sync_form_attachments,
)
from tests.base import BaseTestCase

_MOD = "app.utils.va_odk.va_odk_07_syncattachments"


def _empty_result(va_sid):
    return SubmissionAttachmentSyncResult(
        va_sid=va_sid, downloaded=0, non_audit_downloaded=0,
        audit_downloaded=0, skipped=0, errors=0, etag_not_modified=0,
        local_present_on_etag=0, local_missing_on_etag=0, changes=[],
    )


class AttachmentSyncExpiredOrmTests(BaseTestCase):
    def test_factory_runs_in_calling_thread_before_workers(self):
        main = threading.current_thread()
        factory_threads = []
        worker_threads = []
        worker_clients = []

        def factory():
            factory_threads.append(threading.current_thread())
            return object()

        def fake_sync(va_form, instance_id, va_sid, *args, **kwargs):
            worker_threads.append(threading.current_thread())
            worker_clients.append(args[3])
            return SubmissionAttachmentSyncResult(
                va_sid=va_sid, downloaded=0, non_audit_downloaded=0,
                audit_downloaded=0, skipped=0, errors=0, etag_not_modified=0,
                local_present_on_etag=0, local_missing_on_etag=0, changes=[],
            )

        va_form = SimpleNamespace(
            form_id="F1", odk_project_id="1", odk_form_id="F1", project_id="P"
        )
        upserted = {f"sid{i}": f"uuid:{i}" for i in range(6)}
        with patch(f"{_MOD}._sync_submission_attachments_no_db", fake_sync), \
                patch(f"{_MOD}._load_existing_attachment_state",
                      return_value=({}, {}, {}, {}, {})), \
                patch(f"{_MOD}._load_existing_attachment_records", return_value={}), \
                patch(f"{_MOD}._apply_submission_attachment_result", return_value=[]), \
                patch(f"{_MOD}.cleanup_superseded_after_commit"), \
                patch("app.db"):
            va_odk_sync_form_attachments(
                va_form, upserted, client_factory=factory, max_workers=3
            )

        self.assertEqual(len(worker_threads), 6)  # every submission processed
        self.assertIs(factory_threads[0], main)
        self.assertTrue(all(c is not None for c in worker_clients))

    def test_real_orm_va_form_is_loaded_before_workers_start(self):
        # The rollback in the sync expires va_form; a worker touching it would
        # lazy-load on the shared session. It must already be refreshed.
        now = datetime.now(timezone.utc)
        db.session.add_all([
            VaResearchProjects(
                project_id=self.BASE_PROJECT_ID,
                project_code=self.BASE_PROJECT_ID,
                project_name="x0eb",
                project_nickname="x0eb",
                project_status=VaStatuses.active,
                project_registered_at=now,
                project_updated_at=now,
            ),
            VaSites(
                site_id=self.BASE_SITE_ID,
                project_id=self.BASE_PROJECT_ID,
                site_name="x0eb",
                site_abbr=self.BASE_SITE_ID,
                site_status=VaStatuses.active,
                site_registered_at=now,
                site_updated_at=now,
            ),
        ])
        db.session.flush()
        va_form = VaForms(
            form_id=f"{self.BASE_PROJECT_ID}X0EB01",
            project_id=self.BASE_PROJECT_ID,
            site_id=self.BASE_SITE_ID,
            odk_form_id="X0EB_FORM",
            odk_project_id="91",
            form_type="WHO VA 2022",
            form_status=VaStatuses.active,
            form_registered_at=now,
            form_updated_at=now,
        )
        db.session.add(va_form)
        db.session.commit()
        unloaded_seen = []

        def fake_sync(va_form, instance_id, va_sid, *args, **kwargs):
            unloaded_seen.append(sa.inspect(va_form).unloaded)
            return _empty_result(va_sid)

        with patch(f"{_MOD}._sync_submission_attachments_no_db", fake_sync), \
                patch(f"{_MOD}._load_existing_attachment_records", return_value={}), \
                patch(f"{_MOD}._apply_submission_attachment_result", return_value=[]), \
                patch(f"{_MOD}.cleanup_superseded_after_commit"):
            totals = va_odk_sync_form_attachments(
                va_form,
                {f"sid{i}": f"uuid:{i}" for i in range(6)},
                client_factory=lambda: object(),
                max_workers=3,
            )

        self.assertEqual(totals["errors"], 0)
        self.assertEqual(len(unloaded_seen), 6)
        self.assertTrue(all(not e for e in unloaded_seen), unloaded_seen)

    def test_no_client_built_when_no_instance_ids(self):
        def factory():
            raise AssertionError("client built with nothing to do")

        result = va_odk_sync_form_attachments(
            SimpleNamespace(form_id="F"), {"sid": ""}, client_factory=factory
        )
        self.assertEqual(result, {"downloaded": 0, "skipped": 0, "errors": 0})
