import logging
import os
from logging.handlers import TimedRotatingFileHandler

from celery.signals import after_setup_logger, after_setup_task_logger

from app import create_app
from app.logging.va_logger import (
    build_rotating_handler,
    setup_slow_query_logging,
    va_detailed_formatter,
)

# The worker only: beat starts from make_beat.py and never builds the app.
# The worker keeps the routes for the email templates it renders, and seeds
# the beat schedule below on every start.
flask_app = create_app()

# Silence noisy SQLAlchemy INFO logging in Celery worker/beat output
logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)

# Slow-query logging for Celery — all statement types at a 1s threshold,
# covering REFRESH MATERIALIZED VIEW and heavy SELECT aggregations that
# the Flask write-only filter would miss.
_log_dir = os.path.join(os.path.dirname(__file__), "logs")
setup_slow_query_logging(
    log_file=os.path.join(_log_dir, "celery_slow_queries.log"),
    threshold_s=1.0,
    logger_name="celery_slow_sql",
    all_statements=True,
    stderr=True,
)


def _add_rotating_handler(logger, **kwargs):
    """Attach a 6-hour rotating file handler to Celery root/task loggers."""
    log_dir = os.path.join(os.path.dirname(__file__), "logs")
    os.makedirs(log_dir, exist_ok=True)
    log_path = os.path.join(log_dir, "celery_tasks.log")
    abs_log_path = os.path.abspath(log_path)

    already_present = any(
        isinstance(handler, TimedRotatingFileHandler)
        and getattr(handler, "baseFilename", "") == abs_log_path
        for handler in logger.handlers
    )
    if already_present:
        return

    logger.addHandler(build_rotating_handler(abs_log_path, va_detailed_formatter))

    # Mirror Celery ERROR logs into the shared application errors.log sink.
    error_log_path = os.path.abspath(os.path.join(log_dir, "errors.log"))
    has_error_handler = any(
        isinstance(handler, TimedRotatingFileHandler)
        and getattr(handler, "baseFilename", "") == error_log_path
        for handler in logger.handlers
    )
    if not has_error_handler:
        error_handler = build_rotating_handler(error_log_path, va_detailed_formatter)
        error_handler.setLevel(logging.ERROR)
        logger.addHandler(error_handler)


after_setup_logger.connect(_add_rotating_handler)
after_setup_task_logger.connect(_add_rotating_handler)

celery_app = flask_app.extensions["celery"]

# Register tasks with the worker
import app.tasks.background_job_tasks  # noqa: F401, E402
import app.tasks.backup_tasks  # noqa: F401, E402
import app.tasks.coding_search_telemetry_tasks  # noqa: F401, E402
import app.tasks.notification_tasks  # noqa: F401, E402
import app.tasks.organization_demo_tasks  # noqa: F401, E402
import app.tasks.security_event_tasks  # noqa: F401, E402
import app.tasks.sync_tasks  # noqa: F401, E402
import app.tasks.tls_health_tasks  # noqa: F401, E402
import app.tasks.web_intake_upload_tasks  # noqa: F401, E402

# Seed beat schedule and clean up orphaned run rows on startup
with flask_app.app_context():
    from app.services.background_job_service import fail_stale_jobs
    from app.tasks.backup_tasks import ensure_db_backup_scheduled
    from app.tasks.organization_demo_tasks import ensure_weekly_demo_reset_scheduled
    from app.tasks.sync_tasks import (
        cleanup_stale_runs,
        ensure_attachment_s3_upload_scheduled,
        ensure_coding_timeout_cleanup_scheduled,
        ensure_demo_cleanup_scheduled,
        ensure_smartva_run_archive_scheduled,
        ensure_smartva_sweep_scheduled,
        ensure_submission_analytics_mv_refresh_scheduled,
        ensure_sync_scheduled,
    )
    from app.tasks.tls_health_tasks import ensure_tls_health_scheduled

    cleanup_stale_runs()
    fail_stale_jobs()

    if flask_app.config.get("PUBLIC_DEMO_ENABLED"):
        # The demo schedules only the tasks it needs and disables the rest
        # (docs/policy/public-demo.md section 8a); everything else is main-only.
        from app.tasks.beat_schedule import seed_demo_beat_schedule

        seed_demo_beat_schedule()
    else:
        ensure_sync_scheduled()
        ensure_smartva_sweep_scheduled()
        ensure_coding_timeout_cleanup_scheduled()
        ensure_demo_cleanup_scheduled()
        ensure_submission_analytics_mv_refresh_scheduled()
        ensure_db_backup_scheduled()
        ensure_weekly_demo_reset_scheduled()
        ensure_tls_health_scheduled()
        ensure_attachment_s3_upload_scheduled()
        ensure_smartva_run_archive_scheduled()

        from app.tasks.coding_search_telemetry_tasks import (
            ensure_coding_search_telemetry_prune_scheduled,
        )

        ensure_coding_search_telemetry_prune_scheduled()

        from app.tasks.notification_tasks import ensure_notification_purge_scheduled

        ensure_notification_purge_scheduled()

        from app.tasks.security_event_tasks import ensure_sign_in_ip_wipe_scheduled

        ensure_sign_in_ip_wipe_scheduled()

        from app.tasks.web_intake_upload_tasks import ensure_web_intake_upload_purge_scheduled

        ensure_web_intake_upload_purge_scheduled()
