"""Named workflow-transition execution for submissions.

This is the process-execution layer over the declarative workflow definition.
Callers should use these transition functions instead of writing workflow state
directly.
"""

from __future__ import annotations

from dataclasses import dataclass
import logging
from typing import Iterable
from uuid import UUID

from app import db
from app.models import VaCodingEpisode
from app.services.workflow import definition as wd
from app.services.workflow.events import record_workflow_event
from app.services.workflow.state_store import (
    infer_workflow_state_after_coding_release,
    get_submission_workflow_record,
    set_submission_workflow_state,
)

log = logging.getLogger(__name__)


class WorkflowTransitionError(ValueError):
    """Raised when a requested workflow transition is not allowed."""


ACTOR_SYSTEM = "system"
ACTOR_ADMIN = "admin"
ACTOR_CODER = "coder"
ACTOR_DATA_MANAGER = "data_manager"
ACTOR_REVIEWER = "reviewer"
ACTOR_INTERVIEW_SUPERVISOR = "interview_supervisor"

SYSTEM_ACTOR_KINDS = frozenset({ACTOR_SYSTEM, ACTOR_ADMIN})
CODING_ACTOR_KINDS = frozenset({ACTOR_CODER, ACTOR_ADMIN})
# Who may release a coding allocation: the system on timeout, the coder by choice.
RELEASE_ACTOR_KINDS = SYSTEM_ACTOR_KINDS | {ACTOR_CODER}
# The same for a reviewing allocation: the system on timeout, the reviewer by choice.
REVIEWER_RELEASE_ACTOR_KINDS = SYSTEM_ACTOR_KINDS | {ACTOR_REVIEWER}
DATA_MANAGER_ACTOR_KINDS = frozenset({ACTOR_DATA_MANAGER, ACTOR_ADMIN})
REVIEWER_ACTOR_KINDS = frozenset({ACTOR_REVIEWER})
ADMIN_ACTOR_KINDS = frozenset({ACTOR_ADMIN})
#: A coder or reviewer sends an interview back for revision, a supervisor, data
#: manager or admin reopens it after final COD (docs/policy/interview-revisions.md).
#: Only ``mark_upstream_change_detected`` with one of these two reasons admits
#: them; the ODK upstream-change reason stays system/admin only.
REVISION_REQUEST_REASONS = frozenset({"sent_back_for_revision", "reopened_for_revision"})
REVISION_REQUEST_ACTOR_KINDS = frozenset({
    ACTOR_CODER, ACTOR_REVIEWER, ACTOR_DATA_MANAGER, ACTOR_INTERVIEW_SUPERVISOR, ACTOR_ADMIN,
})
#: A supervisor, data manager or admin choosing the other interviewer's
#: complete interview of a protected case (docs/policy/web-intake.md "Parallel
#: interviews"): ``mark_upstream_change_detected`` with this reason admits them.
#: Not a revision request: ``get_open_revision_request`` never reads it, since
#: the case restarts coding in the same transaction.
INTERVIEW_CHOSEN_REASON = "interview_chosen"
INTERVIEW_CHOSEN_ACTOR_KINDS = frozenset({ACTOR_DATA_MANAGER, ACTOR_INTERVIEW_SUPERVISOR, ACTOR_ADMIN})
#: The interviewer's revision of a sent-back case, or a supervisor's choice
#: of the other interview, restarts coding with a system actor;
#: ``accept_upstream_change`` admits it for these two reasons only.
REVISION_RESTART_REASON = "interviewer_revision"
#: The same restart when a supervisor whose cadre may edit interviews
#: corrects the case (docs/policy/interview-revisions.md "Supervisor
#: correction"); kept apart so the KPIs tell the two loops apart.
SUPERVISOR_REVISION_RESTART_REASON = "supervisor_revision"
SYNC_SOURCE_STATES = (
    None,
    wd.WORKFLOW_CONSENT_REFUSED,
    wd.WORKFLOW_SCREENING_PENDING,
    wd.WORKFLOW_ATTACHMENT_SYNC_PENDING,
    wd.WORKFLOW_SMARTVA_PENDING,
    wd.WORKFLOW_READY_FOR_CODING,
    wd.WORKFLOW_CODING_IN_PROGRESS,
    wd.WORKFLOW_CODER_STEP1_SAVED,
    wd.WORKFLOW_NOT_CODEABLE_BY_CODER,
    wd.WORKFLOW_NOT_CODEABLE_BY_DATA_MANAGER,
)


@dataclass(frozen=True)
class TransitionResult:
    va_sid: str
    transition_id: str
    previous_state: str | None
    current_state: str


@dataclass(frozen=True)
class WorkflowActor:
    kind: str
    audit_role: str
    user_id: UUID | None = None


def system_actor() -> WorkflowActor:
    return WorkflowActor(kind=ACTOR_SYSTEM, audit_role="vasystem")


def admin_actor(user_id: UUID | None) -> WorkflowActor:
    return WorkflowActor(kind=ACTOR_ADMIN, audit_role="vaadmin", user_id=user_id)


def coder_actor(user_id: UUID | None) -> WorkflowActor:
    return WorkflowActor(kind=ACTOR_CODER, audit_role="vacoder", user_id=user_id)


def data_manager_actor(user_id: UUID | None) -> WorkflowActor:
    return WorkflowActor(
        kind=ACTOR_DATA_MANAGER,
        audit_role="data_manager",
        user_id=user_id,
    )


def reviewer_actor(user_id: UUID | None) -> WorkflowActor:
    return WorkflowActor(kind=ACTOR_REVIEWER, audit_role="reviewer", user_id=user_id)


def interview_supervisor_actor(user_id: UUID | None) -> WorkflowActor:
    return WorkflowActor(
        kind=ACTOR_INTERVIEW_SUPERVISOR, audit_role="interview_supervisor", user_id=user_id
    )


def _apply_transition(
    va_sid: str,
    *,
    transition_id: str,
    target_state: str,
    allowed_from: Iterable[str] | None = None,
    allowed_actor_kinds: Iterable[str] | None = None,
    reason: str,
    actor: WorkflowActor | None = None,
) -> TransitionResult:
    workflow_record = get_submission_workflow_record(va_sid, for_update=True)
    previous_state = workflow_record.workflow_state if workflow_record else None
    normalized_actor = actor or system_actor()
    if allowed_from is not None and previous_state not in set(allowed_from):
        log.warning(
            "WorkflowTransitionError | transition=%s | sid=%s | from=%r | target=%s"
            " | actor_kind=%s | actor_user=%s | allowed_from=%s",
            transition_id,
            va_sid,
            previous_state,
            target_state,
            normalized_actor.kind,
            normalized_actor.user_id,
            list(allowed_from),
        )
        raise WorkflowTransitionError(
            f"Transition {transition_id} not allowed from state {previous_state!r}."
        )
    if (
        allowed_actor_kinds is not None
        and normalized_actor.kind not in set(allowed_actor_kinds)
    ):
        log.warning(
            "WorkflowTransitionError | transition=%s | sid=%s | from=%r | target=%s"
            " | actor_kind=%s | actor_user=%s | allowed_actor_kinds=%s",
            transition_id,
            va_sid,
            previous_state,
            target_state,
            normalized_actor.kind,
            normalized_actor.user_id,
            list(allowed_actor_kinds),
        )
        raise WorkflowTransitionError(
            f"Transition {transition_id} not allowed for actor kind "
            f"{normalized_actor.kind!r}."
        )

    set_submission_workflow_state(
        va_sid,
        target_state,
        reason=reason,
        by_user_id=normalized_actor.user_id,
        by_role=normalized_actor.audit_role,
        record=workflow_record,
        emit_event=False,
    )
    record_workflow_event(
        va_sid,
        transition_id=transition_id,
        previous_state=previous_state,
        current_state=target_state,
        actor_kind=normalized_actor.kind,
        actor_role=normalized_actor.audit_role,
        actor_user_id=normalized_actor.user_id,
        reason=reason,
    )
    log.info(
        "workflow transition=%s va_sid=%s previous_state=%s current_state=%s by_role=%s by_user=%s reason=%s",
        transition_id,
        va_sid,
        previous_state,
        target_state,
        normalized_actor.audit_role,
        normalized_actor.user_id,
        reason,
    )
    return TransitionResult(
        va_sid=va_sid,
        transition_id=transition_id,
        previous_state=previous_state,
        current_state=target_state,
    )


def _has_active_recode_episode(va_sid: str) -> bool:
    return bool(
        db.session.scalar(
            db.select(VaCodingEpisode.episode_id).where(
                VaCodingEpisode.va_sid == va_sid,
                VaCodingEpisode.episode_type == "recode",
                VaCodingEpisode.episode_status == "active",
            )
        )
    )


def _apply_release_reset_transition(
    va_sid: str,
    *,
    transition_id: str,
    allowed_from: Iterable[str] | None,
    allowed_actor_kinds: Iterable[str] | None,
    reason: str,
    actor: WorkflowActor | None,
) -> TransitionResult:
    workflow_record = get_submission_workflow_record(va_sid, for_update=True)
    previous_state = workflow_record.workflow_state if workflow_record else None
    normalized_actor = actor or system_actor()
    target_state = infer_workflow_state_after_coding_release(va_sid)
    disallowed_but_idempotent_noop = False
    if allowed_from is not None and previous_state not in set(allowed_from):
        if previous_state == target_state:
            disallowed_but_idempotent_noop = True
        else:
            log.warning(
                "WorkflowTransitionError | transition=%s | sid=%s | from=%r"
                " | actor_kind=%s | actor_user=%s | allowed_from=%s | target=%s",
                transition_id,
                va_sid,
                previous_state,
                normalized_actor.kind,
                normalized_actor.user_id,
                list(allowed_from),
                target_state,
            )
            raise WorkflowTransitionError(
                f"Transition {transition_id} not allowed from state {previous_state!r}."
            )
    if (
        allowed_actor_kinds is not None
        and normalized_actor.kind not in set(allowed_actor_kinds)
    ):
        log.warning(
            "WorkflowTransitionError | transition=%s | sid=%s | from=%r"
            " | actor_kind=%s | actor_user=%s | allowed_actor_kinds=%s",
            transition_id,
            va_sid,
            previous_state,
            normalized_actor.kind,
            normalized_actor.user_id,
            list(allowed_actor_kinds),
        )
        raise WorkflowTransitionError(
            f"Transition {transition_id} not allowed for actor kind "
            f"{normalized_actor.kind!r}."
        )
    if disallowed_but_idempotent_noop:
        log.info(
            "workflow release-reset no-op transition=%s sid=%s from=%r target=%s"
            " actor_kind=%s actor_user=%s",
            transition_id,
            va_sid,
            previous_state,
            target_state,
            normalized_actor.kind,
            normalized_actor.user_id,
        )
        return TransitionResult(
            va_sid=va_sid,
            transition_id=transition_id,
            previous_state=previous_state,
            current_state=target_state,
        )

    set_submission_workflow_state(
        va_sid,
        target_state,
        reason=reason,
        by_user_id=normalized_actor.user_id,
        by_role=normalized_actor.audit_role,
        record=workflow_record,
        emit_event=False,
    )
    record_workflow_event(
        va_sid,
        transition_id=transition_id,
        previous_state=previous_state,
        current_state=target_state,
        actor_kind=normalized_actor.kind,
        actor_role=normalized_actor.audit_role,
        actor_user_id=normalized_actor.user_id,
        reason=reason,
    )
    log.info(
        "workflow transition=%s va_sid=%s previous_state=%s current_state=%s by_role=%s by_user=%s reason=%s",
        transition_id,
        va_sid,
        previous_state,
        target_state,
        normalized_actor.audit_role,
        normalized_actor.user_id,
        reason,
    )
    return TransitionResult(
        va_sid=va_sid,
        transition_id=transition_id,
        previous_state=previous_state,
        current_state=target_state,
    )


def route_synced_submission(
    va_sid: str,
    *,
    consent_valid: bool,
    reason: str = "submission_synced",
    actor: WorkflowActor | None = None,
) -> TransitionResult:
    target_state = (
        wd.WORKFLOW_ATTACHMENT_SYNC_PENDING
        if consent_valid
        else wd.WORKFLOW_CONSENT_REFUSED
    )
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_SYNC_NEW_PAYLOAD,
        target_state=target_state,
        allowed_from=SYNC_SOURCE_STATES,
        allowed_actor_kinds=SYSTEM_ACTOR_KINDS,
        reason=reason,
        actor=actor or system_actor(),
    )


def mark_attachment_sync_completed(
    va_sid: str,
    *,
    reason: str = "attachments_synced_for_current_payload",
    actor: WorkflowActor | None = None,
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_ATTACHMENTS_SYNCED,
        target_state=wd.WORKFLOW_SMARTVA_PENDING,
        allowed_from=(wd.WORKFLOW_ATTACHMENT_SYNC_PENDING,),
        allowed_actor_kinds=SYSTEM_ACTOR_KINDS,
        reason=reason,
        actor=actor or system_actor(),
    )


def mark_upstream_change_detected(
    va_sid: str,
    *,
    reason: str = "upstream_odk_data_changed",
    actor: WorkflowActor | None = None,
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_UPSTREAM_CHANGE_DETECTED,
        target_state=wd.WORKFLOW_FINALIZED_UPSTREAM_CHANGED,
        allowed_from=(
            wd.WORKFLOW_CODER_FINALIZED,
            wd.WORKFLOW_REVIEWER_ELIGIBLE,
            wd.WORKFLOW_REVIEWER_FINALIZED,
            wd.WORKFLOW_FINALIZED_UPSTREAM_CHANGED,
        ),
        allowed_actor_kinds=(
            SYSTEM_ACTOR_KINDS | REVISION_REQUEST_ACTOR_KINDS
            if reason in REVISION_REQUEST_REASONS
            else SYSTEM_ACTOR_KINDS | INTERVIEW_CHOSEN_ACTOR_KINDS
            if reason == INTERVIEW_CHOSEN_REASON
            else SYSTEM_ACTOR_KINDS
        ),
        reason=reason,
        actor=actor or system_actor(),
    )


def mark_smartva_completed(
    va_sid: str,
    *,
    reason: str = "smartva_completed_for_current_payload",
    actor: WorkflowActor | None = None,
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_SMARTVA_COMPLETED,
        target_state=wd.WORKFLOW_READY_FOR_CODING,
        allowed_from=(wd.WORKFLOW_SMARTVA_PENDING,),
        allowed_actor_kinds=SYSTEM_ACTOR_KINDS,
        reason=reason,
        actor=actor or system_actor(),
    )


def mark_smartva_failed_recorded(
    va_sid: str,
    *,
    reason: str = "smartva_failed_for_current_payload",
    actor: WorkflowActor | None = None,
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_SMARTVA_FAILED_RECORDED,
        target_state=wd.WORKFLOW_READY_FOR_CODING,
        allowed_from=(wd.WORKFLOW_SMARTVA_PENDING,),
        allowed_actor_kinds=SYSTEM_ACTOR_KINDS,
        reason=reason,
        actor=actor or system_actor(),
    )


def mark_screening_passed(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "screening_passed",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_SCREENING_PASSED,
        target_state=wd.WORKFLOW_SMARTVA_PENDING,
        allowed_from=(wd.WORKFLOW_SCREENING_PENDING,),
        allowed_actor_kinds=DATA_MANAGER_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def mark_screening_rejected(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "screening_rejected",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_SCREENING_REJECTED,
        target_state=wd.WORKFLOW_NOT_CODEABLE_BY_DATA_MANAGER,
        allowed_from=(wd.WORKFLOW_SCREENING_PENDING,),
        allowed_actor_kinds=DATA_MANAGER_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def mark_coding_started(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "coding_started",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_CODING_STARTED,
        target_state=wd.WORKFLOW_CODING_IN_PROGRESS,
        allowed_from=(wd.WORKFLOW_READY_FOR_CODING,),
        allowed_actor_kinds=CODING_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def mark_recode_started(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "recode_started",
) -> TransitionResult:
    if not _has_active_recode_episode(va_sid):
        raise WorkflowTransitionError(
            "Transition recode_started requires an active recode episode."
        )
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_RECODE_STARTED,
        target_state=wd.WORKFLOW_CODING_IN_PROGRESS,
        allowed_from=(
            wd.WORKFLOW_CODER_FINALIZED,
            wd.WORKFLOW_READY_FOR_CODING,
            # The coder's own Not Codeable (digitva-p0qar).
            wd.WORKFLOW_NOT_CODEABLE_BY_CODER,
        ),
        allowed_actor_kinds=CODING_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def mark_coder_step1_saved(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "initial_cod_submitted",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_CODER_STEP1_SAVED,
        target_state=wd.WORKFLOW_CODER_STEP1_SAVED,
        allowed_from=(
            wd.WORKFLOW_CODING_IN_PROGRESS,
            wd.WORKFLOW_CODER_STEP1_SAVED,     # re-save / back-navigation
        ),
        allowed_actor_kinds=CODING_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def mark_coder_finalized(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "final_cod_submitted",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_CODER_FINALIZED,
        target_state=wd.WORKFLOW_CODER_FINALIZED,
        allowed_from=(
            wd.WORKFLOW_CODER_STEP1_SAVED,
            wd.WORKFLOW_CODING_IN_PROGRESS,
        ),
        allowed_actor_kinds=CODING_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def mark_recode_finalized(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "recode_finalized",
) -> TransitionResult:
    if not _has_active_recode_episode(va_sid):
        raise WorkflowTransitionError(
            "Transition recode_finalized requires an active recode episode."
        )
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_RECODE_FINALIZED,
        target_state=wd.WORKFLOW_CODER_FINALIZED,
        allowed_from=(
            wd.WORKFLOW_CODER_STEP1_SAVED,
            wd.WORKFLOW_CODING_IN_PROGRESS,
        ),
        allowed_actor_kinds=CODING_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def mark_coder_not_codeable(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "coder_marked_not_codeable",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_CODER_NOT_CODEABLE,
        target_state=wd.WORKFLOW_NOT_CODEABLE_BY_CODER,
        allowed_from=(
            wd.WORKFLOW_CODING_IN_PROGRESS,
            wd.WORKFLOW_CODER_STEP1_SAVED,
        ),
        allowed_actor_kinds=CODING_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def mark_data_manager_not_codeable(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "data_manager_marked_not_codeable",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_DM_NOT_CODEABLE,
        target_state=wd.WORKFLOW_NOT_CODEABLE_BY_DATA_MANAGER,
        allowed_from=(
            wd.WORKFLOW_SCREENING_PENDING,
            wd.WORKFLOW_SMARTVA_PENDING,
            wd.WORKFLOW_READY_FOR_CODING,
            wd.WORKFLOW_NOT_CODEABLE_BY_DATA_MANAGER,
        ),
        allowed_actor_kinds=DATA_MANAGER_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def mark_admin_override_to_recode(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "admin_override_to_recode",
) -> TransitionResult:
    # Admin may reset from coder_finalized or reviewer_eligible. Both are
    # post-finalization protected states where no active session exists and
    # the submission can safely be returned to the coder pool.
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_ADMIN_OVERRIDE_TO_RECODE,
        target_state=wd.WORKFLOW_READY_FOR_CODING,
        allowed_from=(
            wd.WORKFLOW_CODER_FINALIZED,
            wd.WORKFLOW_REVIEWER_ELIGIBLE,
        ),
        allowed_actor_kinds=ADMIN_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def accept_upstream_change(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "upstream_change_accepted",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_UPSTREAM_CHANGE_ACCEPTED,
        target_state=wd.WORKFLOW_SMARTVA_PENDING,
        allowed_from=(wd.WORKFLOW_FINALIZED_UPSTREAM_CHANGED,),
        allowed_actor_kinds=(
            DATA_MANAGER_ACTOR_KINDS | {ACTOR_SYSTEM}
            if reason in (REVISION_RESTART_REASON, SUPERVISOR_REVISION_RESTART_REASON, INTERVIEW_CHOSEN_REASON)
            else DATA_MANAGER_ACTOR_KINDS
        ),
        reason=reason,
        actor=actor,
    )


def reject_upstream_change(
    va_sid: str,
    *,
    actor: WorkflowActor,
    target_state: str = wd.WORKFLOW_CODER_FINALIZED,
    reason: str = "upstream_change_rejected",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_UPSTREAM_CHANGE_REJECTED,
        target_state=target_state,
        allowed_from=(wd.WORKFLOW_FINALIZED_UPSTREAM_CHANGED,),
        allowed_actor_kinds=DATA_MANAGER_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def keep_current_icd_on_upstream_change(
    va_sid: str,
    *,
    actor: WorkflowActor,
    target_state: str = wd.WORKFLOW_CODER_FINALIZED,
    reason: str = "upstream_change_kept_current_icd",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_UPSTREAM_CHANGE_KEPT_CURRENT_ICD,
        target_state=target_state,
        allowed_from=(wd.WORKFLOW_FINALIZED_UPSTREAM_CHANGED,),
        allowed_actor_kinds=DATA_MANAGER_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def mark_not_codeable_sent_back(va_sid: str, *, actor: WorkflowActor, state: str) -> TransitionResult:
    """A data manager or admin sends the Not Codeable *va_sid* back to its
    interviewer; the state stays *state* (digitva-wc76f). The event's reason
    is what ``get_open_revision_request`` reads."""
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_NOT_CODEABLE_SENT_BACK,
        target_state=state,
        allowed_from=(state,) if state in wd.NOT_CODEABLE_STATES else (),
        allowed_actor_kinds=DATA_MANAGER_ACTOR_KINDS,
        reason="sent_back_for_revision",
        actor=actor,
    )


def cancel_not_codeable_send_back(va_sid: str, *, actor: WorkflowActor, state: str) -> TransitionResult:
    """Close a Not Codeable send-back: the case returns to the data manager,
    still in *state* (digitva-wc76f)."""
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_NOT_CODEABLE_SEND_BACK_CANCELLED,
        target_state=state,
        allowed_from=(state,) if state in wd.NOT_CODEABLE_STATES else (),
        allowed_actor_kinds=DATA_MANAGER_ACTOR_KINDS,
        reason="data_manager_cancelled_revision_request",
        actor=actor,
    )


def mark_demo_started(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "demo_coder_allocation_created",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_DEMO_STARTED,
        target_state=wd.WORKFLOW_CODING_IN_PROGRESS,
        allowed_from=(wd.WORKFLOW_READY_FOR_CODING,),
        allowed_actor_kinds=CODING_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def reset_incomplete_first_pass(
    va_sid: str,
    *,
    actor: WorkflowActor | None = None,
    reason: str = "allocation_timeout_release",
) -> TransitionResult:
    return _apply_release_reset_transition(
        va_sid,
        transition_id=wd.TRANSITION_INCOMPLETE_FIRST_PASS_RESET,
        allowed_from=(
            None,
            wd.WORKFLOW_CODING_IN_PROGRESS,
            wd.WORKFLOW_CODER_STEP1_SAVED,
            wd.WORKFLOW_READY_FOR_CODING,  # allocation deactivated before reset; state already correct
        ),
        allowed_actor_kinds=RELEASE_ACTOR_KINDS,
        reason=reason,
        actor=actor or system_actor(),
    )


def reset_incomplete_not_codeable_recode(
    va_sid: str,
    *,
    actor: WorkflowActor | None = None,
    reason: str = "allocation_timeout_release",
) -> TransitionResult:
    """An abandoned recode of the coder's own Not Codeable returns to it (digitva-p0qar)."""
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_INCOMPLETE_NOT_CODEABLE_RECODE_RESET,
        target_state=wd.WORKFLOW_NOT_CODEABLE_BY_CODER,
        allowed_from=(
            None,
            wd.WORKFLOW_CODING_IN_PROGRESS,
            wd.WORKFLOW_CODER_STEP1_SAVED,
            wd.WORKFLOW_READY_FOR_CODING,
        ),
        allowed_actor_kinds=RELEASE_ACTOR_KINDS,
        reason=reason,
        actor=actor or system_actor(),
    )


def reset_incomplete_recode(
    va_sid: str,
    *,
    actor: WorkflowActor | None = None,
    reason: str = "allocation_timeout_release",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_INCOMPLETE_RECODE_RESET,
        target_state=wd.WORKFLOW_CODER_FINALIZED,
        allowed_from=(
            None,
            wd.WORKFLOW_CODING_IN_PROGRESS,
            wd.WORKFLOW_CODER_STEP1_SAVED,
            # Timeout cleanup can observe a stale ready_for_coding state if
            # another maintenance path already released the allocation while
            # the active recode episode still needs to be closed out.
            wd.WORKFLOW_READY_FOR_CODING,
        ),
        allowed_actor_kinds=RELEASE_ACTOR_KINDS,
        reason=reason,
        actor=actor or system_actor(),
    )


def mark_reviewer_eligible_after_recode_window(
    va_sid: str,
    *,
    actor: WorkflowActor | None = None,
    reason: str = "reviewer_eligible_after_recode_window",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_REVIEWER_ELIGIBLE_AFTER_RECODE_WINDOW,
        target_state=wd.WORKFLOW_REVIEWER_ELIGIBLE,
        allowed_from=(wd.WORKFLOW_CODER_FINALIZED,),
        allowed_actor_kinds=SYSTEM_ACTOR_KINDS,
        reason=reason,
        actor=actor or system_actor(),
    )


def mark_reviewer_coding_started(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "reviewer_allocation_created",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_REVIEWER_CODING_STARTED,
        target_state=wd.WORKFLOW_REVIEWER_CODING_IN_PROGRESS,
        allowed_from=(wd.WORKFLOW_REVIEWER_ELIGIBLE,),
        allowed_actor_kinds=REVIEWER_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def reset_incomplete_reviewer_session(
    va_sid: str,
    *,
    actor: WorkflowActor | None = None,
    reason: str = "reviewer_allocation_timeout_release",
) -> TransitionResult:
    """Revert a timed-out or released reviewer session to reviewer_eligible.

    Reviewer sessions follow first-pass coder behaviour: the final COD
    submission is the only terminal action. If the session ends before that,
    the session artifacts (VaReviewerReview, VaNarrativeAssessment,
    VaSocialAutopsyAnalysis filled by the reviewer) must be deactivated by the
    caller before invoking this transition; the reviewer's Step 1 is kept. The
    case returns to reviewer_eligible so a reviewer may start a fresh session.
    The actor is the system (timeout) or the reviewer (their own release).
    """
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_INCOMPLETE_REVIEWER_RESET,
        target_state=wd.WORKFLOW_REVIEWER_ELIGIBLE,
        allowed_from=(wd.WORKFLOW_REVIEWER_CODING_IN_PROGRESS,),
        allowed_actor_kinds=REVIEWER_RELEASE_ACTOR_KINDS,
        reason=reason,
        actor=actor or system_actor(),
    )


def mark_reviewer_finalized(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "reviewer_final_cod_submitted",
) -> TransitionResult:
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_REVIEWER_FINALIZED,
        target_state=wd.WORKFLOW_REVIEWER_FINALIZED,
        allowed_from=(wd.WORKFLOW_REVIEWER_CODING_IN_PROGRESS,),
        allowed_actor_kinds=REVIEWER_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )


def reset_demo_state(
    va_sid: str,
    *,
    actor: WorkflowActor | None = None,
    reason: str = "demo_retention_cleanup",
) -> TransitionResult:
    return _apply_release_reset_transition(
        va_sid,
        transition_id=wd.TRANSITION_DEMO_RESET,
        allowed_from=(
            wd.WORKFLOW_CODING_IN_PROGRESS,
            wd.WORKFLOW_CODER_STEP1_SAVED,
            wd.WORKFLOW_CODER_FINALIZED,
            wd.WORKFLOW_NOT_CODEABLE_BY_CODER,
            # Demo reviews expire with the coder's demo final COD.
            wd.WORKFLOW_REVIEWER_ELIGIBLE,
            wd.WORKFLOW_REVIEWER_CODING_IN_PROGRESS,
            wd.WORKFLOW_REVIEWER_FINALIZED,
        ),
        allowed_actor_kinds=SYSTEM_ACTOR_KINDS,
        reason=reason,
        actor=actor or system_actor(),
    )


def mark_tester_coding_returned(
    va_sid: str,
    *,
    actor: WorkflowActor,
    reason: str = "tester_coding_finished",
) -> TransitionResult:
    """Return a submission a coding_tester finished to the coding pool.

    Tester output never becomes the case's result (digitva-ggc3), so the
    case goes back to ``ready_for_coding`` for a real coder instead of to
    ``coder_finalized`` or ``not_codeable_by_coder``. A recode episode an
    admin override opened stays open, as before the tester took the case.
    """
    return _apply_transition(
        va_sid,
        transition_id=wd.TRANSITION_TESTER_CODING_RETURNED,
        target_state=wd.WORKFLOW_READY_FOR_CODING,
        allowed_from=(
            wd.WORKFLOW_CODING_IN_PROGRESS,
            wd.WORKFLOW_CODER_STEP1_SAVED,
        ),
        allowed_actor_kinds=CODING_ACTOR_KINDS,
        reason=reason,
        actor=actor,
    )
