"""Celery task: machine-draft the missing questionnaire translations (digitva-m2ve)."""

import logging

from celery import shared_task

log = logging.getLogger(__name__)


@shared_task(
    name="app.tasks.instrument_translation_tasks.machine_translate_instrument",
    bind=True,
    soft_time_limit=14400,
    time_limit=14700,
)
def machine_translate_instrument(self, locales=None, model=None, location=None, provider=None, overrides=None):
    """Never raises: the outcome is the returned state and the admin-page status."""
    from app.services import instrument_translation_machine_job as job

    try:
        # Old queued calls pass model/location/provider; new ones pass ``overrides``.
        overrides = overrides or {"model": model, "location": location, "provider": provider}
        return job.run(locales, overrides=overrides)
    except Exception as exc:  # noqa: BLE001 - a failed run is a log line and a status
        log.error("instrument machine translation failed: %s", type(exc).__name__, exc_info=True)
        return {"state": "failed", "error": str(exc)}


@shared_task(
    name="app.tasks.instrument_translation_tasks.generate_translation_proposals",
    bind=True,
    soft_time_limit=240,
    time_limit=300,
)
def generate_translation_proposals(
    self,
    scope_type: str,
    scope_code: str,
    locale_code: str,
    item_key: str,
    model_keys=None,
    actor_id=None,
    job_id=None,
    track=None,
):
    """Generate multi-model proposals for one question or UI screen on a worker."""
    from uuid import UUID

    from app.services import translation_proposal_service as svc

    actor_uuid = UUID(actor_id) if isinstance(actor_id, str) and actor_id else actor_id
    try:
        return svc.generate_item_proposals(
            scope_type,
            scope_code,
            locale_code,
            item_key,
            model_keys=model_keys,
            actor_id=actor_uuid,
            job_id=job_id,
            track=track,
        )
    except Exception as exc:  # noqa: BLE001 - worker status records safe summary
        log.error(
            "single-item proposal generation failed | scope=%s/%s | locale=%s | err=%s",
            scope_type,
            item_key,
            locale_code,
            type(exc).__name__,
            exc_info=True,
        )
        if job_id:
            svc.write_job_state(
                job_id,
                {
                    "job_id": job_id,
                    "scope_type": scope_type,
                    "scope_code": scope_code,
                    "locale_code": locale_code,
                    "item_key": item_key,
                    "state": "failed",
                    "error": "Proposal generation failed.",
                    "models": {},
                },
            )
        return {"state": "failed", "error": type(exc).__name__}
