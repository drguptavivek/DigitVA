---
title: SmartVA Generation Policy
doc_type: policy
status: draft
owner: engineering
last_updated: 2026-12-08
---

# SmartVA Generation Policy

## Purpose

This policy defines when SmartVA cause-of-death analysis should run, how it interacts with the workflow state machine, and what protections exist for finalized submissions.

## Collect Plus on-device SmartVA (owner decision 2026-10-28)

The owner now requires SmartVA in the same installed package as the offline
coding tools (`digitva-hs7e.13`), superseding the earlier standalone exclusion.
Use the existing MIT Rust engine (algorithm 3.0.1, Rust wrapper 3.0.2), with
its embedded reference data and no runtime code/data downloads or Python.
Run it in a separate native process so the UI remains responsive. After a valid,
consented local interview is durably completed, start SmartVA automatically without
making interview saving depend on engine success. On opening local coding, generate
a missing, failed or stale result once for that entry. Keep manual Run/Regenerate
available. This matches the web completion and coding-reference behavior.

All automatic and manual runs require the device coding preference and the same
project's local coding authorization, valid completion, no interview/DP refusal,
and a valid frozen options snapshot. Do not silently repair missing old settings.
Reuse a successful result only while answers, options and engine version match.
Coalesce concurrent attempts and use the upload/editor lease before starting
background work. A failed/interrupted automatic attempt leaves the interview saved
and can be retried on coding entry or manually. Never start models at app startup,
on enabling the setting, for refused/incomplete interviews, or by a background
download. No new schema or server-side trust in phone-generated results is implied.
The device coding opt-in and existing account/project permissions still apply.

The initial local workflow covers completed interviews whose encrypted answer
envelope is already on the phone. Online server cases keep their existing
server SmartVA workflow. Do not approximate missing inputs from a display-only
case cache. Local output is advisory and never silently replaces server output.
After upload, the server generates its own payload-version-linked result.

Snapshot exact effective options with each draft. Enrolled/Demo options are
access-scoped, selected by the precise site/form and authorized organization
unit, with the server's country precedence and inherited HIV/malaria presets.
Missing or ambiguous configuration disables local SmartVA without blocking
collection. A resumed draft retains its original options. Standalone uses the
local profile's country and explicit mortality values, with HCE and free-text
enabled explicitly, matching the existing form defaults. A standalone
interview cannot start without them (`docs/policy/field-data-collection.md`,
interview start gate); a standalone interview whose frozen settings are still
empty (started before that gate) takes them from its own Id10002/Id10003
answers at completion, marked `source: "interview"`, and stays empty when an
answer or the country is missing.

Cache only the sanitized result and provenance in SQLCipher, keyed by draft,
answer hash, options digest and engine version. Changes make the result stale;
acknowledged draft deletion removes its cached result. Preserve interview and
physician coding work through SmartVA failure. Validate input cleaning and
adult/child/neonate output against the server, then measure Android cold/warm
latency, memory, process recovery and airplane-mode operation.

## Server generation

SmartVA is an **advisory tool** that provides automated COD suggestions to coders. It must respect the workflow state machine and **not regenerate results for finalized submissions** unless explicitly authorized.

Desired gating rule:

- a submission must not enter `ready_for_coding` until SmartVA has either:
  - been generated for the current payload, or
  - been regenerated for the current payload, or
  - failed for the current payload and that failure has been explicitly
    recorded
- in the target workflow model, SmartVA is therefore a pre-coding gate, not a
  purely downstream side effect of sync
- this gate applies to new payloads and changed payloads
- same-payload workflow returns do not require a fresh SmartVA rerun

Current implementation note:

- current sync now places consent-valid new/changed submissions into
  `smartva_pending`
- successful SmartVA generation transitions `smartva_pending` submissions to
  `ready_for_coding`
- handled SmartVA failure now also transitions `smartva_pending` submissions to
  `ready_for_coding`, but only after a durable failure record is stored for the
  current payload
- SmartVA rows are now linked to `payload_version_id`, and readiness is checked
  against the current active payload version rather than any active result for
  the `va_sid`
- the current storage model is:
  - `va_smartva_form_runs` for form-level execution metadata
  - `va_smartva_runs` for per-submission attempt history
  - `va_smartva_run_outputs` for likelihood-row storage
  - `va_smartva_results` for the active projection row used by the UI
- raw SmartVA-generated files may also be retained under the configured
  `APP_SMARTVA_RUNS` base directory as an operational/debug artifact layer,
  not in DB — see **Run Directory Archival** below for where they end up

### Whole-number input values (owner decision 2026-11-16)

The server writes a whole-number float in `smartva_input.csv` as an integer
(`5.0` becomes `5`), as the Collect Plus phone already does; other values are
unchanged (`_stringify`, `va_smartva_02_prepdata.py`). With `5.0` the engine can
miss symptoms in some duration and age fields: on the 8,399-case parity run,
37 of 193 affected cases scored differently with `5`, 36 with more symptoms
endorsed. New and rerun analyses use the new spelling. Existing stored results
are not re-scored; a case gets the new reading only when it is rerun through
the usual paths. Details: `docs/current-state/smartva-analysis.md`.

## Run Directory Archival

A SmartVA run directory is a *working* area, not a read path. The SmartVA CLI
is a binary that needs real files on real disk while it runs, so
`smartva_service` copies the finished workspace to
`APP_SMARTVA_RUNS/{project_id}/{form_id}/{form_run_id}/`. Nothing in the app
opens it again: every figure DigitVA shows comes from `va_smartva_run_outputs`
and `va_smartva_results`.

Baseline rules:

1. **Where the files live after a run.** With `ATTACHMENT_STORE=s3` the whole
   run directory is uploaded to the same private DigitVA bucket the attachments
   use, under the key prefix
   `smartva_runs/{project_id}/{form_id}/{form_run_id}/{relative path}`. With
   the local store nothing changes: run directories stay on disk exactly as
   before.
2. **Never served, never presigned.** These files contain full VA payloads and
   are PHI. Unlike attachments, a SmartVA run object is never presigned and
   never returned to a browser. The only way back to one is an operator with
   bucket credentials.
3. **Delete only after a verified archive.** The local directory is removed
   only once every file in it is confirmed present in the bucket at its full
   size with a single-part ETag equal to the local file's MD5 (a multipart
   ETag never counts as verified; the file is re-uploaded). Any failure — a
   write error, an unverifiable file, an unreadable directory — leaves the
   directory untouched and records the failure category on the run row.
   Deletion is never a fallback and never a cleanup step of its own, and only
   ever acts on a non-symlinked directory whose real path sits under
   `APP_SMARTVA_RUNS` or `APP_DATA/smartva_runs`; anything else is refused as
   `path_outside_root` and left alone.
4. **Retention.** `SMARTVA_RUNS_KEEP_LOCAL_DAYS` (default `0`) is how long a
   verified run directory stays on the VM, measured from the run's completion.
   `0` means it goes as soon as the archive is verified. Raise it only to keep
   a debugging window; it does not change what is archived.
5. **State is on the run row.** `va_smartva_form_runs.archive_state` is one of
   `local`, `archived`, `failed` or `absent`, alongside
   `archive_key_prefix`, `archived_at`, `archive_error_code`,
   `archive_file_count`, `archive_bytes` and `archive_attempted_at` (the last
   attempt, whatever its outcome). `disk_path` keeps its meaning and
   becomes NULL only when a verified archive lets the local copy go.
6. **Failures are visible, not silent.** Archival never turns a completed
   SmartVA run into a failed one — a failing archive is recorded and logged,
   and the results stand. The backlog is cleared with
   `flask smartva archive-runs`, the admin panel's *Archive pending runs*
   action, or the scheduled sweep that runs every
   `SMARTVA_RUN_ARCHIVE_SWEEP_MINUTES` (default 60), all of which retry a
   `failed` run once it has cooled off: a `failed` run, and an archived run
   carrying an error code (a failed local delete, or a refused re-archive), is
   not retried until
   `SMARTVA_RUN_ARCHIVE_RETRY_HOURS` (default 24; `0` disables the cool-off)
   have passed since `archive_attempted_at`, so a permanent failure does not
   open a `partial` sync row every hour. The cool-off binds the button and the
   CLI too: after fixing the cause, wait it out or set the value to `0`.
   **Never archive unscrubbed files.** Before any upload, every CSV in the run
   is checked as `flask smartva scrub-runs` (without `--apply`) would; a run
   with a cell to blank, or a CSV that cannot be read, is recorded `failed` /
   `unscrubbed`, nothing is uploaded and the directory stays. A deployment
   holding run directories from before the scrub (pre-OD7) therefore archives
   nothing of them until `flask smartva scrub-runs --apply` (local) has run.
   The check uses the sealed set of the run's own form type (the set its input
   prep dropped), not the union across form types. Any failure on a run that
   is already `archived` records only the error code and the attempt: its
   state, key prefix, counts and `archived_at` stay, since its objects are
   still in the store and the demo purge finds them through that record.
7. **No paths or PII in the record.** `archive_error_code` is a short category
   (`upload_failed`, `verify_mismatch`, `store_unavailable`, `walk_failed`,
   `local_delete_failed`, `unscrubbed`, `path_outside_root`). The sweep's
   `va_sync_runs` row records an exception's class name, never its message. Logs, the CLI and the admin panel carry counts and
   categories, never a path, a key or a submission identifier.

Implementation: `app/services/smartva_run_archive_service.py` (the only module
that decides any of this), `app/commands/smartva.py`, the
`run_smartva_run_archive` Celery task, and the SmartVA run archive block of the
admin Attachment Management panel. The object store itself is
`app/services/attachment_store.py` — there is no second S3 client.

## Workflow State Guards

### Protected States

SmartVA generation is **blocked** for these states (unless forced):

- `coder_finalized` — Final COD is authoritative, SmartVA should not change
- `reviewer_eligible` — Post-24-hour resting state, no automatic SmartVA rerun
- `reviewer_finalized` — Reviewer final COD is authoritative
- `finalized_upstream_changed` — Pending review, no new SmartVA until resolved
- `closed` — Legacy compatibility state only; if such rows exist they remain protected

Current implementation note:

- runtime now writes `reviewer_eligible` rather than `closed` after coder
  recode-window expiry
- `closed` is still defined as a compatibility constant and SmartVA treats it
  as protected if such legacy rows exist

### Automatic Pre-Coding Gate

Automatic SmartVA gating for the current payload belongs on:

- `smartva_pending`

`screening_pending` is an optional project-configured step before
`smartva_pending`. Automatic SmartVA should not run until the submission
actually enters `smartva_pending`.

### Allowed Manual/Admin Regeneration States

Manual or explicitly triggered regeneration may run for eligible non-protected
states such as:

- `coding_in_progress`
- `partial_coding_saved`
- `coder_step1_saved`
- `not_codeable_by_coder`
- `not_codeable_by_data_manager`

Target workflow meaning:

- `smartva_pending` = synced and workflow-eligible, but not yet cleared for
  coding because SmartVA has not yet been generated, regenerated, or explicitly
  failed-and-recorded for the current payload
- `ready_for_coding` = coding queue eligible only after the current payload has
  undergone a SmartVA attempt and the outcome is recorded

## Generation Operations

### Single Submission (`generate_single`)

```
generate_single(va_sid, force=False)
```

| Workflow State | Has Active Result | force=False | force=True |
|---|---|---|---|
| Allowed | No | Run SmartVA | Run SmartVA |
| Allowed | Yes | Skip (result exists) | Regenerate |
| Protected | * | **SKIP** — return reason | Run SmartVA |

**Authorization for `force=True`:** Admin only

### Form-Level Pending (`generate_pending`)

```
generate_pending(form_id)
```

Finds submissions for the form that:
1. Have NO active SmartVA result for the current active payload version
2. Are in an **allowed** workflow state

Protected submissions are excluded from the pending set.

### Bulk Pending (`generate_all_pending`)

Same behavior as form-level, applied across all active forms.

## Trigger Sources

SmartVA can be triggered from:

| Source | Behavior |
|---|---|
| Full sync (Phase 2) | Runs for `pending_sids ∪ amended_sids`, excludes protected |
| Single form sync | Runs for `pending_sids ∪ amended_sids`, excludes protected |
| Single submission refresh | Runs only if state is allowed, otherwise skip |
| Repair / sync pathways | Normal current-payload repair and sync flows should cover SmartVA follow-through; no separate admin SmartVA-only trigger is required. |
| Manual API call | Respects `force` parameter |

## Result Lifecycle

## Storage Baseline

SmartVA storage must be payload-version aware.

Required target behavior:

- every SmartVA attempt must be tied to a specific `payload_version_id`
- every SmartVA attempt must be durably stored, including failures
- SmartVA history must preserve multiple runs for the same `va_sid` across
  payload changes and manual reruns
- SmartVA output storage must not be limited to the flattened top-3 summary row

Required target storage layers:

1. Form run history
   - one row per SmartVA execution batch for a form
   - execution metadata, disk path, and timestamps
2. Submission run history
   - one row per submission attempt for a `payload_version_id`
   - success/failure outcome
   - linked back to the form run
3. SmartVA per-run outputs
   - normalized storage for emitted likelihood outputs only
   - enough detail to reconstruct or analyse the SmartVA result later
4. Active projection
   - one current active result per active payload version used by the app UI
   - this is a projection concern, not the whole SmartVA history
5. Raw SmartVA files on disk
   - optional operational/debug artifacts retained under the configured
     `APP_SMARTVA_RUNS` base directory, then archived to the object store and
     removed from the VM (see **Run Directory Archival**)
   - not required for normal regeneration because SmartVA reruns derive from
     versioned submission payloads
   - not stored as DB artifact blobs

Current implementation note:

- `va_smartva_form_runs` captures batch-level SmartVA execution metadata
- `va_smartva_runs` links each submission attempt to a `form_run_id`
- `va_smartva_run_outputs` keeps likelihood rows only
- `va_smartva_results` remains the active/inactive projection used by the app
- `va_smartva_run_artifacts` has been retired from the active design

## Per-Form Execution Options

SmartVA's `hiv` and `malaria` options are resolved **per submission**; the
other options are configured per materialized `va_forms` row, not per run.

Per-form options (`va_forms`):

- `form_smartvahce`
- `form_smartvafreetext`
- `form_smartvacountry`
- `form_smartvahiv` and `form_smartvamalaria`: now only the **fallback** for
  the per-submission resolution below

SmartVA's HIV and malaria status comes from the district setting, the area
presets on the organization tree ([Web Intake Policy](web-intake.md), "Area VA
presets") that also prefill and lock `Id10002`/`Id10003` for the interviewer.
Owner decision (2026-09-29, implemented by `digitva-cts`): SmartVA's run
behaviour does not change (it still runs after collection, in batches, with
no re-runs); only the source of the two options moves. For each submission,
each option resolves independently, in this order:

1. the area preset of the submission's organization unit (nearest ancestor
   with a value, as `org_grant_service.resolve_va_presets`): `high` -> on,
   `low` / `veryl` -> off;
2. otherwise the per-form `form_smartvahiv` / `form_smartvamalaria` flag
   (projects without an organization tree, unplaced submissions);
3. otherwise off.

The submission's own Id10002/Id10003 answers are not used by SmartVA: web
cases carry the district value anyway (prefilled and locked), and ODK
answers stay in the record and may be flagged when they disagree with the
district setting. A batch is split into one SmartVA run per distinct option
set; a failure in one group does not stop the others. Each run row
(`va_smartva_runs.run_metadata.smartva_options`, success or failure) records
the options it ran with and their source: the unit id of the preset that
applied, `form flag`, or `default`. A changed district setting affects later
runs only. The offline runner (`scripts/run_smartva_offline_by_project.py`)
resolves options the same way.

Operational baseline:

- these settings are edited from `/admin/?panel=%2Fadmin%2Fpanels%2Fproject-forms`
  under the site-level `Configure` action
- saving the project-site ODK mapping must also persist these SmartVA settings
  onto the compatibility `va_forms` row used by the runner
- the SmartVA runner must pass these values directly to the SmartVA module for
  every run of that form

### Active vs Inactive Results

- **Active**: `va_smartva_status = 'active'` — current result shown to coders
- **Inactive**: `va_smartva_status = 'deactive'` — superseded by newer result
- each SmartVA row should be tied to the payload version it applies to via
  `payload_version_id`

Required invariant:

- there must be at most one active SmartVA projection row per `va_sid`
- the active SmartVA row must match the submission's current
  `active_payload_version_id`
- any older SmartVA projection rows for the same `va_sid` must be deactivated
  rather than left active beside the current row

Target refinement:

- active/inactive status should describe the current projection row only
- SmartVA run history must remain durable even when a run is no longer the
  active projection

### Success vs Failure Outcome

- **Success**: `va_smartva_outcome = 'success'`
- **Failure**: `va_smartva_outcome = 'failed'`
- failure rows also store:
  - `va_smartva_failure_stage`
  - `va_smartva_failure_detail`

Failure rows are durable SmartVA attempt records for the current payload. They
use the same active/inactive lifecycle as successful SmartVA rows so that a
later payload change or successful rerun can supersede them cleanly.

Target refinement:

- failures must also be preserved in SmartVA run history, not only in the
  current projection layer

### When Results Are Regenerated

| Condition | Action |
|---|---|
| New submission (no result) | Create new active result |
| ODK data changed + allowed state | Deactivate old current-payload result if any, create new active result for the new payload version |
| ODK data changed + protected state | **DO NOT regenerate** |
| Manual force regenerate | Deactivate old, create new active |
| Requested regenerate (coding page) succeeds | Deactivate old, create new active; audit rows name the requesting user |
| Requested regenerate fails | Old successful result stays active; failure recorded on the run record only (no failed result row) |

Protected upstream review refinement:

- `Accept And Recode`
  - promote the new payload to active
  - deactivate coder final COD and reviewer final COD if present
  - deactivate the prior active SmartVA projection
  - rerun SmartVA for the new payload
- `Keep Current ICD Decision`
  - promote the new payload to active
  - preserve coder final COD and reviewer final COD if present
  - do not regenerate SmartVA
  - rebind the preserved active SmartVA projection from the prior payload to
    the newly active payload so that SmartVA remains aligned with the current

## Simple Scenario Examples

### Example: brand-new synced submission

1. ODK sync creates current payload `P1`
2. Workflow enters `smartva_pending`
3. SmartVA runs for `P1`
4. DigitVA writes one active SmartVA projection row for `P1`
5. Submission may move to `ready_for_coding`

### Example: normal payload change before finalization

1. Submission is not finalized
2. ODK sync detects changed payload `P2`
3. DigitVA promotes `P2`
4. Old active SmartVA projection is deactivated
5. SmartVA reruns for `P2`

### Example: finalized case, accept and recode

1. `SID-1` is finalized on payload `P1`
2. A reviewer final COD may or may not also exist for `P1`
3. ODK sync detects pending payload `P2`
4. Data manager chooses `Accept And Recode`
5. DigitVA promotes `P2`
6. Coder final COD, reviewer final COD if present, and active SmartVA are all
   deactivated as current authoritative artifacts
7. SmartVA reruns for `P2` before coding reopens

### Example: finalized case, keep current ICD decision

1. `SID-1` is finalized on payload `P1`
2. A reviewer final COD may or may not also exist for `P1`
3. ODK sync detects pending payload `P2`
4. Data manager chooses `Keep Current ICD Decision`
5. DigitVA promotes `P2`
6. Coder final COD remains authoritative
7. Reviewer final COD also remains authoritative if it already existed
8. SmartVA is rebound to `P2` instead of being regenerated

1. Finalized submission currently uses payload `P1`
2. ODK sync creates pending payload `P2`
3. Data manager chooses `Accept And Recode`
4. DigitVA promotes `P2`, clears old assigned ICD codes, deactivates old
   current SmartVA, and returns the case to `smartva_pending`
5. SmartVA reruns for `P2`

### Example: finalized case, keep current ICD decision

1. Finalized submission currently uses payload `P1`
2. ODK sync creates pending payload `P2`
3. Data manager chooses `Keep Current ICD Decision`
4. DigitVA promotes `P2`
5. Existing SmartVA is preserved and rebound from `P1` to `P2`
6. No SmartVA rerun happens on this branch

## ICD10 Interaction

SmartVA is advisory. It is not itself the authoritative ICD10 decision.

Current baseline:

- coder or reviewer final COD remains the authoritative ICD10/COD artifact
- `Accept And Recode` clears the old assigned ICD/COD artifacts because the
  case returns to coding against new data
- `Keep Current ICD Decision` keeps the old finalized ICD/COD artifacts active
  while the new ODK payload becomes current
- when ICD10 is kept, SmartVA is preserved and rebound rather than rerun so the
  preserved interpretation stays aligned with the promoted payload
    stored payload

Admin repair refinement:

- SmartVA-only reprocessing should automatically repair protected finalized submissions
  whose current payload has no matching active SmartVA projection but does have
  historical SmartVA
- in those cases, it must rebind the latest preserved historical SmartVA
  projection to the current active payload instead of rerunning SmartVA against
  the protected finalized case

Target refinement:

- regeneration creates a new SmartVA run for the same or new
  `payload_version_id`
- regeneration must not erase prior SmartVA run history

### Audit Trail

Every SmartVA result change creates `VaSubmissionsAuditlog` entries:

- `va_smartva_creation_during_datasync` — new result created
- `va_smartva_deletion_during_datasync` — old result deactivated
- `va_smartva_failure_recorded` — failure recorded for the current payload

## Service Architecture

```
SmartVAService
├── generate_single(va_sid, force=False) -> SmartVAResult
├── generate_pending(form_id) -> FormSmartVAResult
├── generate_all_pending() -> BulkSmartVAResult
├── get_active_result(va_sid) -> VaSmartvaResults | None
└── has_active_result(va_sid) -> bool

SmartVAResult:
├── status: "generated" | "skipped_protected" | "skipped_exists" | "error"
├── reason: str (when skipped)
├── result: VaSmartvaResults (when generated)
└── audit_entries: list[VaSubmissionsAuditlog]
```

## Integration with ODK Sync

SmartVA runs **after** ODK sync (Phase 2), but only for submissions that:

1. Were added or updated in Phase 1, AND
2. Are in an allowed workflow state

Desired target sequencing:

1. ODK sync stores or updates the submission
2. consent-valid coding candidates enter `smartva_pending`
3. SmartVA runs
4. on SmartVA generate/regenerate, or on durable failure recording, the
   submission may transition to `ready_for_coding`

```
Phase 1: ODK Sync
├── fetch_submissions()
├── upsert_submissions()
│   ├── Non-protected: normal upsert
│   └── Protected + changed: mark finalized_upstream_changed
└── sync_attachments()

Phase 2: SmartVA
├── get_pending_sids() — excludes protected
├── prep_input_csv()
├── run_smartva_module()
└── save_results() / record explicit failure

Phase 3: Coding readiness
└── transition eligible submissions to ready_for_coding
```

## Protected Submission Handling

When a submission is in `coder_finalized` or `finalized_upstream_changed`:

1. **Do NOT regenerate SmartVA** during sync
2. **Do NOT modify existing SmartVA result**
3. **Log skip reason** in sync progress
4. **Return skip status** to caller

If an admin forces regeneration:
1. Deactivate existing result (audit logged)
2. Run SmartVA
3. Create new active result (audit logged)
4. Do NOT change workflow state

Operational note:

- SmartVA regeneration and repair should derive from the current or historical
  `va_submission_payload_versions` rows plus the stored SmartVA run/output
  records rather than depending on preserved raw filesystem workspaces

## Authorization Matrix

| Operation | Coder | Data Manager | Admin |
|---|---|---|---|
| View SmartVA results | Yes (assigned) | Yes (scoped) | Yes |
| Generate pending (form) | No | Yes | Yes |
| Generate pending (all) | No | No | Yes |
| Force regenerate (protected) | No | No | Yes |

## Performance Considerations

- SmartVA is CPU-intensive and runs in the Celery worker container
- Form-level runs process submissions in batches
- Large forms may take several minutes
- Progress is logged to `va_sync_runs.progress_log`

## Related Documents

- [Coding Workflow State Machine Policy](coding-workflow-state-machine.md)
- [ODK Sync Policy](odk-sync-policy.md)
- [SmartVA Analysis Current State](../current-state/smartva-analysis.md)
