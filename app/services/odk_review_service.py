"""Helpers for writing submission review state back to ODK Central."""

from dataclasses import dataclass
import logging
import re

from app import db
from app.models import VaForms, VaSubmissions
from app.services.odk_connection_guard_service import guarded_odk_call
from app.utils import va_odk_clientsetup

log = logging.getLogger(__name__)

#: A coder's request never waits out the Central pacing queue: a busy slot is
#: an audited failure (OdkRequestSlotBusyError), never a blocked save.
REQUEST_PATH_MAX_WAIT_SECONDS = 5


def _odk_failure(action: str, va_sid: str, exc: Exception) -> "OdkReviewSyncResult":
    """A failed Central write: logged by error class only (pyodk messages can
    carry URLs), returned for the caller's audit row."""
    log.warning("ODK review write failed | action=%s | va_sid=%s | error=%s",
                action, va_sid, type(exc).__name__)
    return OdkReviewSyncResult(success=False, error_message=str(exc))


ODK_REVIEW_STATE_HAS_ISSUES = "hasIssues"
#: Central cannot return a submission to "received"; a coded case is cleared
#: to "approved" (owner 2026-12-16, docs/policy/not-codeable-odk-central-sync.md).
ODK_REVIEW_STATE_APPROVED = "approved"
_UUID_INSTANCE_ID_PATTERN = re.compile(
    r"^(uuid:[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})"
)

_CODER_REASON_LABELS = {
    "narration_language": "Narrative language is not readable by the coder.",
    "narration_doesnt_match": (
        "Narrative content does not match the deceased whose VA form was filled."
    ),
    "no_info": "There is no useful information available in questions or narration.",
    "form_is_empty": "The VA form is empty.",
    "others": "Other issue reported by coder.",
}

_DATA_MANAGER_REASON_LABELS = {
    "submission_incomplete": "Submission information is incomplete or unusable.",
    "source_data_mismatch": (
        "Submission content does not match the expected deceased or source data."
    ),
    "duplicate_submission": "This appears to be a duplicate submission.",
    "language_unreadable": (
        "Narrative or key data cannot be understood for coding preparation."
    ),
    "others": "Other issue reported by data manager.",
}


def not_codeable_reason_label(reason_code: str | None, actor_role: str = "coder") -> str | None:
    """The human label of a coder's or data manager's Not Codeable reason
    code; the code itself when unknown, None for none."""
    if not reason_code:
        return None
    labels = _DATA_MANAGER_REASON_LABELS if actor_role == "data_manager" else _CODER_REASON_LABELS
    return labels.get(reason_code, reason_code)


@dataclass(slots=True)
class OdkReviewSyncResult:
    success: bool
    review_state: str | None = None
    comment: str | None = None
    error_message: str | None = None
    #: Nothing to do in ODK Central: a DigitVA Collect or web intake form.
    skipped: bool = False


def _is_odk_form(va_form) -> bool:
    """Only forms synced from ODK Central have a Central submission."""
    return (va_form.form_source or "odk") == "odk"


def resolve_odk_instance_id(local_sid: str) -> str:
    """Return the raw ODK Central instance ID from a local DigitVA SID."""
    match = _UUID_INSTANCE_ID_PATTERN.match(local_sid or "")
    if match:
        return match.group(1)
    return local_sid


def build_not_codeable_review_comment(
    reason_code: str,
    other_text: str | None = None,
    *,
    actor_role: str = "coder",
) -> str:
    """Return the comment sent to ODK Central for a not-codeable decision."""
    if actor_role == "data_manager":
        label_map = _DATA_MANAGER_REASON_LABELS
        actor_label = "data manager"
    else:
        label_map = _CODER_REASON_LABELS
        actor_label = "coder"
    reason_label = label_map.get(reason_code, reason_code)
    if other_text:
        return (
            "DigitVA "
            f"{actor_label} marked this submission as not codeable. "
            f"Reason: {reason_label} Details: {other_text}"
        )
    return (
        "DigitVA "
        f"{actor_label} marked this submission as not codeable. "
        f"Reason: {reason_label}"
    )


def mark_submission_needs_revision(
    va_sid: str,
    reason_code: str,
    other_text: str | None = None,
    *,
    actor_role: str = "coder",
) -> tuple[str, str]:
    """Mark the ODK Central submission as needing revision.

    Returns the applied review state and comment on success.
    Raises ValueError for missing local submission/form context.
    Raises Exception for ODK Central client or API failures.
    """
    submission = db.session.get(VaSubmissions, va_sid)
    if submission is None:
        raise ValueError(f"Submission not found for SID '{va_sid}'.")

    va_form = db.session.get(VaForms, submission.va_form_id)
    if va_form is None:
        raise ValueError(f"Form not found for submission SID '{va_sid}'.")
    if not va_form.project_id or not va_form.odk_form_id or not va_form.odk_project_id:
        raise ValueError(
            f"ODK mapping is incomplete for form '{va_form.form_id}'."
        )

    comment = build_not_codeable_review_comment(
        reason_code,
        other_text,
        actor_role=actor_role,
    )
    instance_id = resolve_odk_instance_id(va_sid)
    client = va_odk_clientsetup(project_id=va_form.project_id)
    guarded_odk_call(
        lambda: client.submissions.review(
            instance_id=instance_id,
            review_state=ODK_REVIEW_STATE_HAS_ISSUES,
            form_id=va_form.odk_form_id,
            project_id=int(va_form.odk_project_id),
            comment=comment,
        ),
        client=client,
        max_wait_seconds=REQUEST_PATH_MAX_WAIT_SECONDS,
    )
    submission.va_odk_reviewstate = ODK_REVIEW_STATE_HAS_ISSUES
    return ODK_REVIEW_STATE_HAS_ISSUES, comment


def sync_not_codeable_review_state(
    va_sid: str,
    reason_code: str,
    other_text: str | None = None,
    *,
    actor_role: str = "coder",
) -> OdkReviewSyncResult:
    """Attempt to sync not-codeable review state to ODK Central.

    Local workflow completion must not depend on ODK Central availability, so
    this helper captures failures for audit/logging without raising them.
    A form not synced from ODK is skipped (``skipped``), with no Central call.
    """
    submission = db.session.get(VaSubmissions, va_sid)
    va_form = db.session.get(VaForms, submission.va_form_id) if submission else None
    if va_form is not None and not _is_odk_form(va_form):
        return OdkReviewSyncResult(success=False, skipped=True)
    try:
        review_state, comment = mark_submission_needs_revision(
            va_sid,
            reason_code,
            other_text,
            actor_role=actor_role,
        )
    except Exception as exc:  # pragma: no cover - exercised by tests via wrapper
        return _odk_failure("flag_not_codeable", va_sid, exc)
    return OdkReviewSyncResult(
        success=True,
        review_state=review_state,
        comment=comment,
    )


def post_dm_rejection_comment(va_sid: str) -> OdkReviewSyncResult:
    """Post a comment to ODK Central when DM rejects upstream data change.

    Keeps the submission in hasIssues state but adds a comment explaining
    that the data manager rejected the ODK data update.

    Local workflow completion must not depend on ODK Central availability.
    """
    submission = db.session.get(VaSubmissions, va_sid)
    if submission is None:
        return OdkReviewSyncResult(success=False, error_message=f"Submission not found for SID '{va_sid}'.")

    va_form = db.session.get(VaForms, submission.va_form_id)
    if va_form is None:
        return OdkReviewSyncResult(success=False, error_message=f"Form not found for submission SID '{va_sid}'.")
    if not va_form.project_id or not va_form.odk_form_id or not va_form.odk_project_id:
        return OdkReviewSyncResult(success=False, error_message=f"ODK mapping is incomplete for form '{va_form.form_id}'.")

    comment = "DigitVA data manager rejected the upstream data change. The original COD determination stands."
    instance_id = resolve_odk_instance_id(va_sid)

    try:
        client = va_odk_clientsetup(project_id=va_form.project_id)
        guarded_odk_call(
            lambda: client.submissions.review(
                instance_id=instance_id,
                review_state=ODK_REVIEW_STATE_HAS_ISSUES,
                form_id=va_form.odk_form_id,
                project_id=int(va_form.odk_project_id),
                comment=comment,
            ),
            client=client,
            max_wait_seconds=REQUEST_PATH_MAX_WAIT_SECONDS,
        )
    except Exception as exc:
        return _odk_failure("dm_rejection_comment", va_sid, exc)

    return OdkReviewSyncResult(
        success=True,
        review_state=ODK_REVIEW_STATE_HAS_ISSUES,
        comment=comment,
    )


def clear_has_issues_after_coding(va_sid: str, coded_on: str) -> OdkReviewSyncResult:
    """Clear the Central ``hasIssues`` flag once a coder has saved a final COD.

    Only for ODK-synced submissions whose cached review state is
    ``hasIssues``; anything else is ``skipped`` with no Central call. Sets
    ``approved`` with the comment "Coded in DigitVA on <coded_on>" and the
    local review-state cache. The next sync does not take this for an
    upstream change: it compares answers only, review state, comments and
    ``updatedAt`` are excluded (``VOLATILE_PAYLOAD_KEYS``, digitva-9xn9.2).
    Never raises; the caller audits the result. Does not commit.
    Policy: docs/policy/not-codeable-odk-central-sync.md.
    """
    try:
        submission = db.session.get(VaSubmissions, va_sid)
        va_form = db.session.get(VaForms, submission.va_form_id) if submission else None
        if (
            va_form is None
            or not _is_odk_form(va_form)
            or submission.va_odk_reviewstate != ODK_REVIEW_STATE_HAS_ISSUES
        ):
            return OdkReviewSyncResult(success=False, skipped=True)
        comment = f"Coded in DigitVA on {coded_on}."
        client = va_odk_clientsetup(project_id=va_form.project_id)
        guarded_odk_call(
            lambda: client.submissions.review(
                instance_id=resolve_odk_instance_id(va_sid),
                review_state=ODK_REVIEW_STATE_APPROVED,
                form_id=va_form.odk_form_id,
                project_id=int(va_form.odk_project_id),
                comment=comment,
            ),
            client=client,
            max_wait_seconds=REQUEST_PATH_MAX_WAIT_SECONDS,
        )
    except Exception as exc:
        return _odk_failure("clear_has_issues", va_sid, exc)
    submission.va_odk_reviewstate = ODK_REVIEW_STATE_APPROVED
    return OdkReviewSyncResult(
        success=True, review_state=ODK_REVIEW_STATE_APPROVED, comment=comment
    )
