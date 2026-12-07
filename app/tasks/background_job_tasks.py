"""Celery entry point for the data-management export and members import jobs.

The message carries only the job id; the work and the at-most-once claim live
in ``app/services/background_job_service.py`` (docs/policy/background-jobs.md).
No automatic retry: a failed job is ``failed`` and its user starts again.
"""

from celery import shared_task


@shared_task(
    name="app.tasks.background_job_tasks.run_background_job",
    soft_time_limit=900,
    time_limit=1200,
)
def run_background_job(job_id: str):
    """Claim and run one ``va_background_jobs`` row; return its final status."""
    from app.services import background_job_service

    return background_job_service.run_job(job_id)
