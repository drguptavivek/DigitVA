"""Coding service — shared helpers for VA coding routes.

Used by:
  app/routes/coding.py          (HTMX rendering routes)
  app/routes/api/va.py          (JSON API routes)
"""

import logging

import sqlalchemy as sa

from app import cache as flask_cache
from app import db
from app.models import VaSubmissions
from app.models.va_forms import VaForms
from app.models.va_project_master import VaProjectMaster
from app.services import case_number_lookup

log = logging.getLogger(__name__)

OPEN_REPAIR_QUEUE_TTL_SECONDS = 120


def get_project_for_submission(va_sid: str):
    """Return the VaProjectMaster for a submission, or None."""
    form_id = db.session.scalar(
        sa.select(VaSubmissions.va_form_id).where(VaSubmissions.va_sid == va_sid)
    )
    if not form_id:
        return None
    project_id = db.session.scalar(
        sa.select(VaForms.project_id).where(VaForms.form_id == form_id)
    )
    if not project_id:
        return None
    return db.session.get(VaProjectMaster, project_id)


def _count_attachments_per_category(form_type_code: str, payload_data: dict, va_sid: str) -> dict[str, int]:
    """Count non-empty attachment fields per category for media_gallery subcategories.

    Returns {category_code: count} for categories whose render_mode is 'attachments',
    counting only fields that belong to subcategories with render_mode 'media_gallery'.

    Field mappings are cached by the mapping service; counts are derived from
    the supplied payload so edits are reflected immediately.
    """
    from app.services.field_mapping_service import get_mapping_service

    _mapping_svc = get_mapping_service()
    fieldsitepi = _mapping_svc.get_fieldsitepi(form_type_code)

    counts: dict[str, int] = {}
    for cat_code, subcats in fieldsitepi.items():
        render_modes = _mapping_svc.get_subcategory_render_modes(form_type_code, cat_code)
        attachment_fields = [
            field_id
            for sub_code, mode in render_modes.items()
            if mode == "media_gallery"
            for field_id in subcats.get(sub_code, {})
        ]
        if attachment_fields:
            count = sum(1 for field_id in attachment_fields if payload_data.get(field_id))
            if count >= 1:
                counts[cat_code] = count

    return counts


def render_va_coding_page(submission, va_action: str, va_actiontype: str, back_dashboard_role: str):
    """Render va_coding.html for a VA form session entry point."""
    from flask import render_template, url_for
    from flask_login import current_user

    from app.services.authz import Action, can
    from app.services.category_rendering_service import (
        get_category_rendering_service,
        get_visible_category_codes,
    )
    from app.services.coder_workflow_service import is_upstream_recode
    from app.services.demo_project_service import is_demo_training_submission
    from app.services.visit_note import note_from_payload, visit_note_for_viewer
    from app.services.viewer_pii_service import should_redact_pii
    from app.services.submission_payload_version_service import get_active_payload_version, joined_payload
    from app.services.workflow.upstream_changes import get_latest_pending_upstream_change
    from app.services.task_dispatch import enqueue_open_submission_repair, load_task_module
    from app.utils import va_get_form_type_code_for_form
    load_task_module()

    # A coding session repairs its payload before the coder works on it. A
    # read-only opening repairs only for someone who may sync the submission,
    # so a viewer never queues a repair job (digitva-0wc F3).
    if va_action == "vacode" or (
        va_action in {"vadata", "vaarea"}
        and can(current_user, Action.SYNC_SUBMISSION, submission.va_sid)
    ):
        try:
            cache_key = f"open-repair-queued:{submission.va_sid}:{va_action}"
            if not flask_cache.get(cache_key):
                enqueue_open_submission_repair(
                    va_sid=submission.va_sid,
                    trigger_source=f"{va_action}_open_repair",
                )
                flask_cache.set(
                    cache_key,
                    True,
                    timeout=OPEN_REPAIR_QUEUE_TTL_SECONDS,
                )
        except Exception:
            log.warning(
                "render_va_coding_page: failed to queue current-payload repair for %s",
                submission.va_sid,
                exc_info=True,
            )

    form_type_code = va_get_form_type_code_for_form(submission.va_form_id)
    category_service = get_category_rendering_service()
    active_version = get_active_payload_version(submission.va_sid)
    # The joined payload (sealed fields back in) drives visibility and the
    # visit note, which is redacted below for a viewer who may not see PII.
    payload_data = joined_payload(active_version) if active_version else {}
    # A nameless refusal has no category data to carry its visit note, so the
    # page header does.
    form = db.session.get(VaForms, submission.va_form_id) if submission.va_form_id else None
    visit_note = visit_note_for_viewer(
        note_from_payload(payload_data),
        redact_pii=should_redact_pii(current_user, project_id=form.project_id if form else None),
    )
    visible_codes = get_visible_category_codes(payload_data, submission.va_form_id)
    category_nav = category_service.get_category_nav(form_type_code, va_action, visible_codes)
    default_category_code = category_service.get_default_category_code(form_type_code, va_action, visible_codes)
    attachment_counts = _count_attachments_per_category(form_type_code, payload_data, submission.va_sid)
    project = db.session.get(VaProjectMaster, form.project_id) if form else None
    project_code = (
        (project.project_code if project and project.project_code else None)
        or (form.project_id if form else None)
    )
    site_code = form.site_id if form else None
    is_demo_project = is_demo_training_submission(submission.va_sid)
    has_pending_upstream_change = (
        back_dashboard_role == "data_manager"
        and get_latest_pending_upstream_change(submission.va_sid) is not None
    )
    return render_template(
        "va_frontpages/va_coding.html",
        va_sid=submission.va_sid,
        visit_note=visit_note,
        va_action=va_action,
        va_actiontype=va_actiontype,
        catlist=visible_codes,
        category_nav=category_nav,
        default_category_code=default_category_code,
        catcount=submission.va_catcount,
        attachment_counts=attachment_counts,
        form_type_code=form_type_code,
        # The case number (docs/policy/case-numbers.md); the masked id until it has one.
        va_uniqueid=case_number_lookup.case_label(**case_number_lookup.case_fields(submission.va_sid))
        or submission.va_uniqueid_masked,
        va_age=submission.va_deceased_age,
        va_gender=submission.va_deceased_gender,
        project_code=project_code,
        site_code=site_code,
        is_demo_project=is_demo_project,
        icd_classification=getattr(project, "icd_classification", None) or "icd10",
        back_dashboard_role=back_dashboard_role,
        is_upstream_recode=is_upstream_recode(submission.va_sid),
        has_pending_upstream_change=has_pending_upstream_change,
        upstream_change_details_url=(
            url_for(
                "api_v1.data_management_api.upstream_change_details",
                va_sid=submission.va_sid,
            )
            if has_pending_upstream_change
            else None
        ),
    )
