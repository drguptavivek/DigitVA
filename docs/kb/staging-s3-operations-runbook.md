---
title: Staging S3 operations runbook (owner-gated)
doc_type: kb
status: draft
owner: engineering
last_updated: 2026-12-08
---

# Staging S3 operations runbook

Three operations need the owner's go. They run only after `daffe6f44` is deployed to staging, which brings in digitva-9ai6, digitva-j68i and digitva-fvf6. Staging currently runs `0a457becf`. Each operation is independent, and the order below is the suggested order.

Shell access for every command: `LT_TARGET=<staging instance> AWS_PROFILE=<profile> AWS_REGION=<region> scripts/ssm.sh '<cmd>'` (values in the local-only `private/staging-ssm.md`), or an interactive SSM session. App commands run as:

```bash
docker exec -w /app minerva_app uv run --no-sync flask <command>
```

Reports carry counts only: never a submission id, path or key.

Figures marked **(2026-12-08)** were measured read-only on staging that day. Re-run each dry run on the day itself, because the numbers move as new data arrives.

---

## (a) SmartVA run scrub: `flask smartva scrub-runs`, local then `--s3`

**Why.** Run directories written before PII policy OD7 still hold sealed fields: the WHO input columns, SmartVA's renamed intermediates, and name, national id and geography in the per-death outputs. The archive sweep (j68i) refuses to upload such a run (`archive_error_code='unscrubbed'`, retried every `SMARTVA_RUN_ARCHIVE_RETRY_HOURS`, default 24). Those runs stay on the VM until this scrub has run.

**Order is fixed: local first, then S3.** `--s3 --apply` refuses while any local run file still has a cell to blank (`ScrubRefused`). Doing local first also stops the archive from re-uploading an unscrubbed local copy over a scrubbed object.

### Expected dry-run numbers

Local, **(2026-12-08)**: `errors=0`.

| File kind | Files | Files with cells | Cells |
| --- | --- | --- | --- |
| smartva_input.csv | 753 | 711 | 95961 |
| individual-cause-of-death.csv | 615 | 615 | 20183 |
| cleanheaders.csv | 96 | 96 | 1127 |
| neonate-predictions.csv | 98 | 98 | 303 |
| neonate-raw-data.csv | 98 | 98 | 303 |
| neonate-prepped.csv | 2 | 2 | 2 |
| Every other kind | | 0 | 0 |

S3 (`smartva_runs/`): there is no dry-run figure yet. The dry run downloads every CSV object, and the prefix held 53792 objects (all kinds) **(2026-12-08)**. Expect it to be slow. Run it on the day, after the local apply.

### Preconditions

1. **Recorded database dump, under 24 hours old.** `--apply` refuses without one.

   ```bash
   docker exec -w /app minerva_app uv run --no-sync flask backups db-dump --no-prune
   ```

   Note the object key or sha256 it prints.

2. **Copy of the local run directories.** The scrub rewrites files in place, and the database dump does not contain them. On the host the folder is `/data/DigitVA/smartva_runs` (`/app/smartva_runs` in the container). Free disk space was 8.4 GB of 29 GB **(2026-12-08)**. About 251 MB of run directories are still local.

   ```bash
   sudo tar -C /data/DigitVA -czf /data/smartva_runs-prescrub-$(date -u +%Y%m%dT%H%MZ).tgz smartva_runs
   sudo tar -tzf /data/smartva_runs-prescrub-*.tgz | wc -l
   ```

   Keep the archive until the scrub is verified. It holds personal data: delete it afterwards, by hand, on the owner's say.

3. **Bucket versioning, checked in the AWS console.** The app's IAM user cannot read it (`s3:GetBucketVersioning` returns AccessDenied, **(2026-12-08)**).
   - If versioning is on: the earlier, unscrubbed object versions stay in the bucket until a lifecycle rule expires them. The command never deletes them. `--versioning-noted` records that the owner knows this.
   - If versioning is off: an S3 overwrite cannot be undone.

4. **Nothing else writing run directories.** The SmartVA sweep may run alongside: new runs are already scrubbed at prep, and the scrub skips files it cannot read. Avoid starting a large SmartVA regeneration during the scrub.

### Commands

```bash
# 1. Local: dry run, then apply
docker exec -w /app minerva_app uv run --no-sync flask smartva scrub-runs
docker exec -w /app minerva_app uv run --no-sync flask smartva scrub-runs --apply --confirm-backup <dump key or sha256>

# 2. Local re-check: must report cells=0 for every kind, errors=0
docker exec -w /app minerva_app uv run --no-sync flask smartva scrub-runs

# 3. S3: dry run, then apply
docker exec -w /app minerva_app uv run --no-sync flask smartva scrub-runs --s3
docker exec -w /app minerva_app uv run --no-sync flask smartva scrub-runs --s3 --apply --versioning-noted --confirm-backup <dump key or sha256>

# 4. S3 re-check: cells=0, errors=0
docker exec -w /app minerva_app uv run --no-sync flask smartva scrub-runs --s3
```

If the dump is more than 24 hours old by step 3, either take a fresh dump or add `--allow-old-backup`, which is logged.

### Verify

- Both re-checks report `files_with_cells=0`, `cells=0` and `errors=0` for every kind.
- The archive sweep picks up the formerly refused runs once their cool-off has passed. Check this in the Attachment Management panel, under SmartVA run archive: `local` falls toward 0, `archived` rises, and the VM byte figure falls. To skip the 24-hour wait, set `SMARTVA_RUN_ARCHIVE_RETRY_HOURS=0` for one sweep, or press *Archive pending runs*. Note that the button also respects the cool-off.
- No scrub ever changes a SmartVA result: results live in `va_smartva_run_outputs`, not in the run files.

### Rollback limits

- **Local:** restore from the tar archive (`tar -xzf ... -C /data/DigitVA`). That puts the personal data back, so do it only if a scrub broke a file.
- **S3, versioning on:** restore the earlier object versions from the console or the CLI, until a lifecycle rule expires them.
- **S3, versioning off:** an overwrite cannot be undone. Only the local tar, for runs still local at the time, and a re-archive can recreate those objects.
- Blanking is idempotent. A partial run can simply be re-run.

---

## (b) Legacy audit.csv re-fetch: digitva-cwff

**Why.** 1440 `audit.csv` rows have `storage_name` NULL and `local_path` pointing at only 9 files, one shared file per form **(2026-12-08)**. The disk copy belongs to one submission, not each, so the only correct source is ODK.

The existing legacy-attachment repair re-fetches each submission's own file. Before fvf6, an S3-mode re-fetch never recorded the new `storage_name`. It must not run before fvf6 is deployed.

**Proven on dev (2026-12-08, local store).** 5 UNSW01KA0101 submissions each got their own `storage_name` and file. All 5 MD5s were distinct and all differed from the shared file. Workflow state (`coder_finalized`) and the active payload version were unchanged. The shared file was kept for the remaining rows.

### Rows per form (2026-12-08)

| Form | Rows | Active mapping |
| --- | --- | --- |
| UNSW01KA0101 | 256 | yes |
| ICMR01ML0101 | 254 | yes |
| UNSW01KL0101 | 254 | **no** |
| UNSW01NC0101 | 227 | yes |
| UNSW01TR0101 | 227 | yes |
| ICMR01NC0201 | 116 | **no** |
| ICMR01MP0101 | 84 | yes |
| ICMR01RJ0101 | 20 | yes |
| SADEMODEMO01 | 2 | yes |

The repair needs an active runtime mapping to build its ODK client (`_get_single_form_odk_client`). Expect the 370 rows of UNSW01KL0101 and ICMR01NC0201 to fail and remain legacy until a mapping is activated. That is a separate owner decision. The run then ends `partial`.

### What it does per submission

The run uses the canonical repair engine (`_run_canonical_repair_batches`, `trigger_source="legacy_attachment_repair"`). For each submission:

- **ODK reads.** About 6 GETs: the submission record, its XML, extended metadata, the attachment list, and a conditional GET per attachment. Comments are fetched only when the review state is `hasIssues`. Nothing is written to ODK.
- **audit.csv.** The 304 with a NULL `storage_name` falls through to an unconditional re-download. The new file is stored in S3 under its own `storage_name`, and `local_path` is cleared (fvf6).
- **Shared local file.** Sync never deletes it in S3 mode. It stays on disk for the manual quarantine (`scripts/check_attachment_integrity.py` reports it as an orphan once nothing references it).
- **Payload.** The answers are compared against the active payload version.
  - Unchanged: projection fields are refreshed and there is no new version.
  - Changed on a protected case (`coder_finalized`, `reviewer_eligible`, `reviewer_finalized`): the case moves to **`finalized_upstream_changed`**, a pending upstream version is kept, and coding is preserved. This is normal sync behaviour, triggered only if ODK answers really changed.
  - Changed on a non-protected case: the case moves to the new version, and SmartVA is regenerated for it.

### Batching and limits

- 5 submissions per batch, sequential, so about 290 batches for 1440 submissions.
- One `va_sync_runs` row (`triggered_by='legacy-repair'`), with a progress log and attachment counters.
- Soft limit 30 minutes, hard limit 60. At about 6 ODK round trips per submission, a run can stop at the soft limit with status `error` ("exceeded soft time limit"). Finished batches are committed, and the selection only takes rows that are still legacy. **Re-run until the legacy count stops falling.**
- The admin route refuses with 409 while any `va_sync_runs` row is `running`. The task itself has no lock, so do not start it during the six-hourly ODK sync. That sync ran at 01:05 UTC **(2026-12-08)**: check the sync dashboard first.

### Commands

**Trigger.** Use the admin Sync dashboard's legacy-attachment repair action (`POST /admin/api/sync/legacy-attachment-repair`). Or run it from the container:

```bash
docker exec -w /app -e PYTHONPATH=/app minerva_app uv run --no-sync python -c "from app import create_app; app=create_app(); ctx=app.app_context(); ctx.push(); from app.tasks.sync_tasks import run_legacy_attachment_repair as t; print(t.delay(triggered_by='legacy-repair').id)"
```

**Before the run, record:**

```sql
-- legacy rows (expect 1440)
select count(*) from va_submission_attachments where exists_on_odk and storage_name is null;

-- finalized_upstream_changed baseline
select count(*) from va_submission_workflow where workflow_state = 'finalized_upstream_changed';
```

### Monitor

- Watch the sync dashboard run row: status, progress log, `attachment_downloaded` and `attachment_errors`.
- Re-check the `finalized_upstream_changed` count after the run. Any rise is a case whose ODK answers really changed. List those counts per form for the owner; do not revert them.

### Verify

- The legacy count falls to 370 (the two unmapped forms) or lower.
- The Attachment Management panel's "awaiting S3 upload" falls by the same amount.
- **Sample check, read-only.** Take 20 random migrated rows from different submissions of one form and confirm:
  - each has a non-NULL `storage_name`, `store_state='s3'` and `local_path` NULL;
  - each object exists (`head_key`);
  - the MD5s (S3 ETags) are all distinct.

  Report counts only.
- Re-run `scripts/check_attachment_integrity.py --store s3 --max-report 0`: expect `Rows recorded as s3 with no object: 0`.

### Rollback limits

- There is nothing to restore for attachments. The old shared files are not deleted, and the rows are corrected, not removed.
- Payload refreshes follow normal sync rules. A `finalized_upstream_changed` case is resolved through the normal upstream-change workflow, not by rollback.

---

## (c) Releasing the 33 stuck KEM001MH0101 cases (digitva-9ai6)

**State (2026-12-08).** KEM001MH0101 has 33 cases in `attachment_sync_pending`. They are ODK cases (none from web intake), with no sync issue code, and all their attachments are stored in S3.

The form's other cases:

| State | Sync issue | Count |
| --- | --- | --- |
| ready_for_coding | none | 174 |
| ready_for_coding | missing_in_odk | 60 |
| reviewer_eligible | missing_in_odk | 2 |
| consent_refused | missing_in_odk | 1 |

**The scheduled sync does NOT release them.** The six-hourly `run_odk_sync` queues only submissions that changed in ODK. 9ai6 added `include_workflow_pending=True` to the selection in `run_single_form_sync` and `run_single_form_backfill` only. Unchanged cases therefore stay stuck until one of those two runs for the form.

**Release, after the deploy (owner go).** Run either:

- **Single-form sync** (`POST /admin/api/sync/form/KEM001MH0101`, the per-form Sync action). It fetches every ODK submission of the form, so all 33 are in scope.
- **Single-form backfill** (`POST /admin/api/sync/backfill/form/KEM001MH0101`). It selects from all local cases.

Either one routes the 33 through the repair engine. With no gap, the engine only advances the workflow (`attachment_sync_pending` → `smartva_pending` → `ready_for_coding` once SmartVA is present), with no ODK attachment calls.

Both routes refuse with 409 while another sync is running.

### Verify

```sql
select w.workflow_state, count(*)
from va_submissions s join va_submission_workflow w on w.va_sid = s.va_sid
where s.va_form_id = 'KEM001MH0101'
group by 1 order by 1;
```

- Expect `attachment_sync_pending = 0`, and `ready_for_coding` up by 33, to 207 non-issue cases if nothing else changed.
- Cases may pause in `smartva_pending` until the SmartVA sweep (every 30 seconds) generates their results. Re-check after a few minutes.
- If any stay in `smartva_pending`, check the SmartVA run log for that form before re-running.

### Rollback

None needed. The step only advances complete cases along their normal path. A case later found wrong is handled through the normal coding workflow.
