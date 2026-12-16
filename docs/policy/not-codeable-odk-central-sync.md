---
title: Not Codeable ODK Central Sync Policy
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-16
---

# Not Codeable ODK Central Sync Policy

## Baseline

When a coder or data manager marks a submission as Not Codeable in DigitVA:

- the local DigitVA workflow outcome must be saved first
- any active local allocation must be released locally if applicable
- the case must not be blocked by ODK Central availability or API failures

Updating ODK Central review state is a follow-up sync step, not the source of
truth for the local Not Codeable decision.

## Required Behavior

DigitVA must:

- save the local role-specific Not Codeable record:
  - `va_coder_review` for coder
  - `va_data_manager_review` for data manager
- write the local audit trail for the Not Codeable decision
- release the active coding allocation when the actor is coder
- then attempt to set ODK Central review state to `hasIssues`
- include a role-appropriate comment explaining the Not Codeable reason

If the ODK Central write-back succeeds:

- update local submission review-state cache as applicable
- write a success audit event

If the ODK Central write-back fails:

- do not roll back the local Not Codeable outcome
- write a failure audit event
- surface a warning to the user that local save succeeded but ODK Central
  update failed

## Never waiting on Central (owner 2026-12-16, `digitva-p0qar`)

The Central write for a coder's or data manager's Not Codeable, and the clear
after a final COD, allow at most 5 seconds for request-slot pacing. Bounded
callers fail immediately on contention for the connection table or row lock;
time spent acquiring locks is deducted from the pacing allowance. Database pool
checkout, the subsequent HTTP request and the cooldown-only check when pacing
is disabled are not bounded by this allowance. Unbounded sync callers retain
their existing wait behavior (`digitva-x5x4n`). A busy
slot, like any other Central failure, is recorded as
`odk review state update failed` and logged as a warning with the error class
only (Central messages can carry URLs); the local save is never held or
failed by it.

## Operational Intent

This split exists so that:

- coder workflow is not blocked by temporary ODK Central issues
- data-manager screening/triage is not blocked by temporary ODK Central issues
- DigitVA remains the local record of the coding action
- failures are diagnosable and repairable later through audit logs and admin
  review

## Audit Expectations

The audit trail should make these states visible:

- Not Codeable saved locally
- ODK revision flag applied
- ODK revision flag update failed

The failure path must remain discoverable in admin activity views and logs so
operators can diagnose and fix Central sync issues separately.

## Forms not synced from ODK (owner 2026-12-16, `digitva-p0qar`)

The Central steps in this policy (flag on Not Codeable, clear on a final COD)
apply only to submissions synced from ODK Central. DigitVA Collect and web
intake submissions follow the same coding state machine, but have no Central
submission: DigitVA makes no Central call for them and records no Central
failure or warning. Their own equivalent of `hasIssues` and its notes (what
the interviewer must fix, shown in DigitVA Collect and on the web) belong to
the send-back workflow (`digitva-wc76f`): the case stays with the data
manager and reaches its interviewer only through the data manager's send-back
([Interview Revisions Policy](interview-revisions.md), "Data manager sends a
Not codeable case back").

## A coded case clears `hasIssues` (owner 2026-12-16, `digitva-p0qar`)

A coder has two outcomes: Not Codeable, which flags `hasIssues` in ODK
Central (above), or a final COD. Owner direction 2026-12-16: once a case has a
code, the Central flag no longer holds, so it is cleared.

- **When:** for a submission synced from ODK, a coder saves a final COD (first coding or recode, including a recode
  of their own Not Codeable) and the submission's cached Central review
  state is `hasIssues`. A coding_tester's final and a demo practice final
  never touch Central. Cases not flagged make no Central call.
- **What:** set the Central review state to `approved` with the comment
  "Coded in DigitVA on <date>" (the date on the project clock). Central cannot
  return a submission to "received"; `approved` and `rejected` are its only
  states without issues, and DigitVA does not store the state from before
  the flag. Central comments cannot be deleted, so the earlier Not Codeable
  comment stays as history.
- **No sync back:** the ODK sync decides that a case changed upstream by
  comparing answers only; review state, comments and `updatedAt` are
  excluded from that comparison (`digitva-9xn9.2`), so DigitVA's own review
  change never reopens or re-routes the case. The local review-state cache is
  set to `approved`.
- **Best effort:** it runs after the final COD is committed, and a failure
  never rolls it back. It writes `odk review state update failed` to the
  audit trail (admin activity), with no change to the final COD response, so
  older apps see the same reply. Success writes `odk review state set to
  approved`.
- **Limit:** the decision reads the cached review state, so a flag set in
  Central after the last sync is not cleared until a later final.

## Recode of a Not Codeable (owner 2026-12-16, `digitva-p0qar`)

When a coder recodes their own Not Codeable inside the recode window
([Coding Workflow State Machine](coding-workflow-state-machine.md), "Coder
recodes their own Not Codeable"), starting the recode sends nothing to ODK
Central. A final COD clears `hasIssues` (above); a new Not Codeable flags it
again with the new reason, as for any mark; an abandoned recode leaves Central
as it was.

`approved` is the owner's choice (2026-12-16), knowing that Central reads it
as a data manager's approval and that it can feed approval-gated Central
features (for example Entities, if a form ever defines them). It also clears
a `hasIssues` set by the data manager's upstream-rejection comment when the
case is later recoded to a final.
