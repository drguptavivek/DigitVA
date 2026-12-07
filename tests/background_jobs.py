"""Run a background job (docs/policy/background-jobs.md) inside a test.

The request queues ``run_background_job.delay(job_id)``; these helpers patch
that call, run the task body in-process as the worker would, and read the
job's status back. Celery is never made eager globally.
"""
from unittest.mock import patch

from app.tasks.background_job_tasks import run_background_job

DELAY = "app.tasks.background_job_tasks.run_background_job.delay"

# The status the synchronous members import answered for each job failure.
_IMPORT_FAILURE_STATUS = {"refused_rows": 400, "invalid": 400, "conflict": 409, "forbidden": 403}


def start_job(send):
    """``send()`` the start request with the queue patched; return the
    response and the queued job id (None when nothing was queued)."""
    with patch(DELAY) as delay:
        response = send()
    return response, (delay.call_args.args[0] if delay.called else None)


def run_job(job_id):
    """The task body, exactly as the worker runs it."""
    return run_background_job.run(job_id)


class ImportOutcome:
    """A finished members import job as the synchronous route answered it:
    ``status_code`` and ``get_json()`` of its done result or its failure."""

    def __init__(self, job):
        self.job = job
        if job["status"] == "done":
            self.status_code, self._body = 200, job["result"]
        else:
            self.status_code = _IMPORT_FAILURE_STATUS.get(job.get("error_code"), 500)
            self._body = {key: job[key] for key in ("error", "rows", "counts") if key in job}

    def get_json(self):
        return self._body


def run_members_import(client, url, **post_kwargs):
    """POST a members import, run its job and return the outcome in the
    synchronous route's shape; a refusal before queueing is returned as is."""
    response, job_id = start_job(lambda: client.post(url, **post_kwargs))
    if response.status_code != 202:
        return response
    run_job(job_id)
    return ImportOutcome(client.get(response.get_json()["status_url"]).get_json())
