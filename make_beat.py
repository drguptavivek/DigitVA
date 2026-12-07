"""Celery beat's entry point (scripts/wait-for-celery-beat-db.sh).

Beat reads the schedule table and sends each due task to the broker by name;
it never runs task code. So it builds a bare Celery app from the same
settings instead of the Flask app and every task module (make_celery.py),
which held ~120 MB per beat for a timer loop. The worker seeds the schedule
rows on start; DatabaseScheduler picks up rows changed after beat started.
"""

from celery import Celery

from config import default_config_class, demo_celery_settings

_config = default_config_class()
_settings = _config.CELERY
if _config.PUBLIC_DEMO_ENABLED:
    _settings = demo_celery_settings(_settings)

celery_app = Celery("app")
celery_app.config_from_object(_settings)
