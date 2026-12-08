---
title: Asynchronous Background Tasks
doc_type: current-state
status: active
owner: maintainers
last_updated: 2026-12-08
---

# Asynchronous Background Tasks

DigitVA uses **Celery** with **Redis** for background task execution and **Celery Beat** backed by PostgreSQL for periodic scheduling.

## Architecture

| Component | Container | Role |
|-----------|-----------|------|
| Redis | `minerva_redis_service` | Broker and result backend |
| Celery worker | `minerva_celery_worker` | Executes tasks from the default queue (`celery`) |
| Jobs worker | `minerva_jobs_worker` | Executes the export and import jobs from queue `jobs` only |
| Celery Beat | `minerva_celery_beat` | Enqueues periodic tasks on schedule |

Beat uses `sqlalchemy_celery_beat.schedulers:DatabaseScheduler`. The schedule is stored in the `minerva` PostgreSQL database, so interval changes take effect without restarting Beat.

## Flask App Context

`celery_init_app()` in `app/__init__.py` wraps every task in `flask_app.app_context()` via a custom `FlaskTask` class. Tasks have full access to `db.session`, Flask config, and all app utilities.

## Configuration (`config.py`)

```python
CELERY = {
    "broker_url":      "redis://minerva_redis_service:6379/0",
    "result_backend":  "redis://minerva_redis_service:6379/0",
    "beat_dburi":      "postgresql://minerva:minerva@minerva_db_service:5432/minerva",
    "task_ignore_result": True,
    "timezone": "UTC",
    "enable_utc": True,
    "task_routes": {"app.tasks.background_job_tasks.*": {"queue": "jobs"}},
}
```

`task_routes` sends `run_background_job` to queue `jobs` (`config.JOBS_QUEUE`);
every other task goes to the default queue. `minerva_celery_worker` runs
without `-Q`, so it consumes the default queue only; `minerva_jobs_worker`
runs `-Q jobs`. `demo_celery_settings` drops the route, so the demo's one
worker runs its jobs on queue `demo`.

## Startup Sequence (`make_celery.py`)

Beat does not run this: it starts from `make_beat.py`, a bare Celery app that only sends due tasks by name (runtime-and-operations.md, "Process Memory").

On worker startup `make_celery.py`:

1. Creates the Flask app via `create_app()`
2. Retrieves `celery_app` from `flask_app.extensions["celery"]`
3. Imports `app.tasks.sync_tasks` to register tasks with the worker
4. Calls `cleanup_stale_runs()` — marks orphaned `running` sync rows (older than 45 minutes) as `error`
   and `fail_stale_jobs()` — marks `va_background_jobs` rows `running` for more than 30 minutes, or `pending` for more than 30 minutes, `failed` (`stale`) and clears their payload (both workers run this startup)
5. Calls `ensure_sync_scheduled()` — idempotently seeds the ODK sync beat entry
6. Calls `ensure_coding_timeout_cleanup_scheduled()` — seeds stale allocation cleanup
7. Calls `ensure_submission_analytics_mv_refresh_scheduled()` — seeds hourly analytics MV refresh
8. Calls `ensure_smartva_run_archive_scheduled()` — seeds the beat row "SmartVA run archive sweep"
   (every `SMARTVA_RUN_ARCHIVE_SWEEP_MINUTES`, default 60; repointed, not duplicated,
   when the value changes). It runs `run_smartva_run_archive` with `scheduled=True`,
   at most `SMARTVA_ARCHIVE_TASK_LIMIT` runs per tick, under the Redis lock
   `digitva:lock:smartva-run-archive` (shared with the admin button). A tick on the
   local store, with no candidates, or that finds the lock held writes no
   `va_sync_runs` row and does not raise into beat (a DB error opening or closing its
   row is logged and returned); the admin button always gets a row, and a press that
   finds a sweep holding the lock archives nothing and records `partial` with "another
   sweep is running; nothing archived". A failure records the exception class only.
   Candidates run never-archived first, archived-awaiting-disk-removal next,
   `failed` retries last (oldest attempt first), so permanent failures cannot starve
   the backlog. A `failed` run, or an archived run carrying an error code (a failed local
   delete, or a refused re-archive that left its archive record intact), cools
   off for `SMARTVA_RUN_ARCHIVE_RETRY_HOURS` (default 24) after its
   `archive_attempted_at`, so a backlog of only cooling-off failures is idle and the
   hourly tick writes no row.

With `PUBLIC_DEMO_ENABLED` (the demo deployment, docs/policy/public-demo.md
section 8a) step 5 onward is replaced by `app/tasks/beat_schedule.py`
(`seed_demo_beat_schedule`): it seeds only the SmartVA pending sweep (not the
bundle applier), the coding allocation and reviewer-eligible sweep, the web
intake upload purge, the notification purge, the sign-in IP wipe and the
coding search telemetry prune, the nightly database backup (the demo
database is backed up, owner 2026-10-22) and the daily public demo purge, then disables every other enabled
`celery_periodictask` row (`disable_off_allowlist`, matched by task path;
rows are kept). ODK sync, KPI and analytics refreshes, TLS checks,
the organization demo reset, the training demo cleanup and the S3 upload
sweep are not scheduled. The demo also runs Celery on queue `demo` with
`global_keyprefix` `demo:` on the broker and result backend. Flag off:
unchanged. `seed_demo_beat_schedule` and `disable_off_allowlist` do nothing
(one logged error) when `va_project_master` holds a project other than the
demo's, so a demo pointed at the main database cannot disable its beat rows.

## Registered Tasks

### `app.tasks.public_demo_tasks.purge_public_demo_task`

Defined in [`app/tasks/public_demo_tasks.py`](../../app/tasks/public_demo_tasks.py);
beat row "Public demo purge — daily" (86 400 seconds, seeded by
`ensure_public_demo_purge_scheduled`, on the demo allowlist only). Calls
`public_demo_purge_service.purge_run(apply=True)`: deletes public-demo
accounts idle `PUBLIC_DEMO_PURGE_IDLE_DAYS` (30) and everything they created,
one account per transaction, at most `PUBLIC_DEMO_PURGE_BATCH` per run
(docs/current-state/authentication-and-onboarding.md section 2.5), then the
demo project's SmartVA run folders older than that (disk and object store;
rows deleted unless a `va_smartva_runs` row references them). Returns
`{status, accounts, failed}`; `status` is `ok`, or `not_enabled` /
`purge_disabled` / `main_database` when a guard refused and nothing was
touched (`PUBLIC_DEMO_PURGE_ENABLED` is off by default). Never raises. Logs
and the `public_demo_purge` security event carry counts only. The worker
registers the task because `app/tasks/beat_schedule.py` imports the module at
demo startup.

### `app.tasks.background_job_tasks.run_background_job`

Defined in [`app/tasks/background_job_tasks.py`](../../app/tasks/background_job_tasks.py);
the work is `run_job` in
[`app/services/background_job_service.py`](../../app/services/background_job_service.py).
Queued, never scheduled: the data-management CSV export jobs and the project
members import (docs/policy/background-jobs.md, digitva-q9kt). The message
carries only the `va_background_jobs.job_id`. The task claims the row with one
conditional update (`pending` -> `running`); a redelivered message finds it
claimed and returns `None`. No automatic retry; `soft_time_limit` 900 s,
`time_limit` 1200 s. Queue `jobs`, run by `minerva_jobs_worker` (concurrency
1, prefork, `--max-memory-per-child=300000`, memory limit 768 MiB, bead
digitva-wa14), so a sync or SmartVA backlog never delays it.

**Deploy order:** nothing is lost. A job queued by the old app just before
the deploy sits on the default queue, and the new `minerva_celery_worker`
still registers the task and runs it there. A job queued by the new app
before `minerva_jobs_worker` is up waits on queue `jobs` until it starts.
`scripts/deploy-server.sh` removes the jobs worker with the app, worker and
beat before dropping the `minerva_venv` volume they share, by container name
(`docker rm -f minerva_jobs_worker`) rather than through compose, so a
rollback to a commit whose compose file predates the service still removes
it; `make prod-pull` then starts it again when the checked-out compose file
has it.

The work runs inside `test_request_context` with the starting user signed in
(`login_user`; a deleted or inactive account fails the job `forbidden`), so
`current_user`, the user's timezone and the training scope (`exclude`) are
what the synchronous route had:

- `dm_export`: replays `@export_required` (`begin_export`), builds the CSV
  under the user's access and timezone at run time (a grant change between
  start and run does not fail the job) and stores it under that cache
  identity; the row gets `export_key` and the build-time scope, which the
  download checks. A store failure is `store_failed`.
- `members_import`: re-runs the roster guard (`forbidden`), then previews or
  applies the parsed rows held in `payload`
  (`project_user_import_service.run_members_import`); `result` is the body the
  synchronous route answered. Refused rows are `refused_rows` (rows and counts
  kept in `result`), a bad project or row set `invalid`, a concurrent account
  change `conflict`.

Any other exception (the soft time limit included) is `failed` with a generic
message. Every outcome clears `payload`. Logs carry the job id, kind and an
exception class name only. Job rows older than `EXPORT_RETENTION_HOURS` are
deleted by `run_db_backup` beside the export prune.

### `app.tasks.sync_tasks.run_odk_sync`

Defined in [`app/tasks/sync_tasks.py`](../../app/tasks/sync_tasks.py).

**Purpose:** Run the full ODK data sync and record the outcome in `va_sync_runs`.

**Signature:**
```python
run_odk_sync(triggered_by="scheduled", user_id=None)
```

**Behavior:**
1. Writes a `VaSyncRun` row with `status="running"` and commits immediately (dashboard sees it)
2. Calls `cleanup_stale_runs()` — expires orphaned "running" rows before starting
3. Calls `va_data_sync_odkcentral()` — incremental per-form pipeline (delta check → gap sync → OData fetch → upsert → language normalization → canonical repair-task enqueue → per-form commit)
4. On success: updates with `status="success"` and metric counts
5. On partial success (some forms failed): updates with `status="partial"` and lists failed form IDs in `error_message`
6. On error: updates with `status="error"` and `error_message`, then re-raises so Celery marks the task failed

**Limits:** `soft_time_limit=1800s`, `time_limit=3600s`

**Default schedule:** every 6 hours via Celery Beat (seeded by `ensure_sync_scheduled()`)

Admin dashboard behavior:

- the sync dashboard can revoke a running sync task from the UI
- revoked runs are recorded in `va_sync_runs` with status `cancelled`
- ODK coverage checks from the dashboard are loaded on demand, not automatically on panel render
- sync status now includes shared ODK connection alerts so operators can see
  active cooldowns and recent retryable connection failures without triggering
  more live ODK calls

ODK connection protection during task execution:

- DB-managed ODK connections now use a shared guard backed by
  `mas_odk_connections`
- each outbound ODK request reserves a paced per-connection request slot
- retryable connectivity/auth failures increment a shared failure counter
- repeated retryable failures activate a shared cooldown, after which later
  requests fail fast until the cooldown expires
- successful requests clear cooldown and reset the shared failure count

**Manual dispatch:**
```python
from app.tasks.sync_tasks import run_odk_sync
run_odk_sync.delay(triggered_by="manual", user_id=str(user_id))
```

---

### `app.tasks.sync_tasks.run_single_form_sync`

Defined in [`app/tasks/sync_tasks.py`](../../app/tasks/sync_tasks.py).

**Purpose:** Force-resync a single form, bypassing the delta check entirely.

**Signature:**
```python
run_single_form_sync(form_id: str, triggered_by: str = "manual")
```

**Behavior:**
1. Looks up the `va_forms` row for `form_id`
2. Revalidates request-time access in the worker for non-admin user-triggered runs
3. Fetches all submissions via OData JSON (no `since` filter — downloads everything)
4. Upserts submissions, then enqueues the canonical repair task for the changed submission set
5. Updates `mapping.last_synced_at`

**When to use:** A form failed during a full sync run (status `partial`), or attachments are suspected to be out of sync. Triggered from the per-form sync button in the admin coverage table via `POST /admin/api/sync/form/<form_id>`.

Operational note:

- if the underlying ODK connection is in cooldown, the task fails fast rather
  than continuing to burst requests at Central

**Manual dispatch:**
```python
from app.tasks.sync_tasks import run_single_form_sync
run_single_form_sync.delay(form_id="UNSW01KA0101", triggered_by="manual")
```

---

### `app.tasks.sync_tasks.run_single_form_backfill`

Defined in [`app/tasks/sync_tasks.py`](../../app/tasks/sync_tasks.py).

**Purpose:** Backfill a single form by repairing local gaps without doing a full
Force-resync.

**Limits:** `soft_time_limit=1800s`, `time_limit=3600s`

**Signature:**
```python
run_single_form_backfill(form_id: str, triggered_by: str = "backfill")
```

**Behavior:**
1. Looks up the `va_forms` row for `form_id`
2. Revalidates request-time access in the worker for non-admin user-triggered runs
3. Fetches ODK instance IDs for the form and thin-fetches only missing local submissions
4. Queues each fetched missing-data batch into the canonical repair task immediately
5. Queues any already-local repair candidates through the same canonical repair task
6. Hands run completion to a finalizer task once all queued repair batches finish
7. Leaves already complete rows alone

**When to use:** The admin sync dashboard shows local completeness gaps for a
form and the operator wants targeted repair rather than a full Force-resync.
Triggered from `POST /admin/api/sync/backfill/form/<form_id>`.

---

### `app.tasks.sync_tasks.run_single_submission_sync`

Defined in [`app/tasks/sync_tasks.py`](../../app/tasks/sync_tasks.py).

**Purpose:** Refresh one existing local submission from ODK, sync its
attachments, and rerun SmartVA for that submission through the canonical repair engine.

**Signature:**
```python
run_single_submission_sync(va_sid: str, triggered_by: str = "manual")
```

**Behavior:**
1. Looks up the local `va_submissions` row and resolves its ODK instance ID
2. Revalidates request-time access in the worker for non-admin user-triggered runs
3. Fetches the latest ODK payload for that instance
4. Marks `missing_in_odk` if the submission is no longer present in active ODK
5. Upserts the local submission when found
6. Enqueues the canonical repair task for that submission when local gaps remain
7. Rebuilds the form CSV

---

### `app.tasks.sync_tasks.run_canonical_repair_batches_task`

Defined in [`app/tasks/sync_tasks.py`](../../app/tasks/sync_tasks.py).

**Purpose:** Run the canonical per-submission current-payload repair engine across
a bounded set of submission IDs for one form.

**Signature:**
```python
run_canonical_repair_batches_task(
    run_id: str,
    form_id: str,
    candidate_sids: list[str],
    trigger_source: str,
    force_attachment_redownload: bool = False,
    revalidate_sids: list[str] | None = None,
)
```

**Behavior:**
1. Chunks `candidate_sids` into bounded batches of 5
2. Runs `repair_submission_current_payload(...)` for each submission, with
   `revalidate=True` for sids in `revalidate_sids` (the sync's amended sids), so
   a protected case with no local gaps is still re-fetched and an upstream edit
   is held as `finalized_upstream_changed`
3. Aggregates attachment/audit download counts, SmartVA generation, and errors into `va_sync_runs`
4. Finalizes the run status when the last queued repair batch for that sync run finishes

**When to use:** This is the async wrapper used by global sync, per-form force-resync,
project/site sync, and single-submission refresh whenever they need current-payload-aware
repair follow-through after ODK upsert.

**When to use:** A data manager wants to refresh one submission without waiting
for a full-form or full-system sync.

**Manual dispatch:**
```python
from app.tasks.sync_tasks import run_single_submission_sync
run_single_submission_sync.delay(
    va_sid="uuid:example-unsw01ka0101",
    triggered_by="manual",
)
```

---

### `app.tasks.sync_tasks.run_single_form_sync`

**Purpose:** Download and upsert one mapped form, sync attachments, and rebuild
SmartVA for that local compatibility form.

**Signature:**
```python
run_single_form_sync(form_id: str, triggered_by: str = "manual")
```

**Behavior:**
1. Looks up the local `va_forms` row
2. Revalidates request-time data-manager access in the worker for non-admin user-triggered runs
3. Fetches all submissions for that mapped ODK form
4. Upserts local submissions, then enqueues the canonical repair task for the changed submission set
5. Updates `map_project_site_odk.last_synced_at`
6. Regenerates SmartVA only through the canonical repair follow-through when needed

**When to use:** A form needs a targeted resync without running a full-system sync.

**Admin dashboard coverage behavior:**
- if a coverage row already has a local `va_forms` row, the per-form sync action
  dispatches this task directly
- if a coverage row has an active project/site ODK mapping but `0` local forms,
  the dashboard first materializes the compatibility `va_forms` row from
  `map_project_site_odk`, then dispatches this same task

---

### `app.tasks.sync_tasks.refresh_submission_analytics_mv_task`

**Purpose:** Refresh the submission analytics materialized view on an hourly cadence.

**Behavior:**
1. Creates a `va_sync_runs` row with `triggered_by="analytics_mv"`
2. Refreshes `va_submission_analytics_mv` using `REFRESH MATERIALIZED VIEW CONCURRENTLY`
3. Records the refreshed row count in `records_updated`
4. Marks the run `success` or `error`

Before step 2 it compares the write counters of the tables the views read with
those stored at the last successful refresh; unchanged means no refresh: the run
is recorded `success` with a "Skipped" progress message and no row count
(see `submission-analytics.md`).

### `app.tasks.sync_tasks.refresh_dm_dashboard_analytics_task`

**Purpose:** After a data-manager upstream-change or revision-request action,
refresh the analytics views concurrently, then bump the dashboard cache
generation. Queued by `queue_dm_dashboard_refresh()` after the action's commit,
deduped by a short Redis key cleared when the task starts. Not recorded in
`va_sync_runs`.

**Schedule:** none; queued only by `queue_dm_dashboard_refresh()`. The hourly
`refresh_submission_analytics_mv_task` refresh still covers the views.

**Deploy order:** a task queued while the worker still runs the old code is
dropped as unregistered, and the 120 s dedupe key blocks re-queueing until it
expires; the hourly refresh catches up (dashboard figures lag up to an hour, no
data lost). The compose change and `scripts/wait-for-celery-beat-db.sh` ship
together with `make_beat.py`: beat no longer seeds the schedules, the worker does.

---

## Beat Schedule Tables

The `sqlalchemy_celery_beat` scheduler creates these tables in the `public` schema:

| Table | Purpose |
|-------|---------|
| `celery_periodictask` | One row per scheduled task |
| `celery_intervalschedule` | Interval definitions (every N hours/minutes/etc.) |
| `celery_crontabschedule` | Cron-style definitions |
| `celery_periodictaskchanged` | Signals Beat to reload after a schedule change |

The `discriminator` column on `celery_periodictask` identifies the schedule type (`intervalschedule`, `crontabschedule`, etc.).

Schedule changes made via the admin sync dashboard update `celery_periodictask.schedule_id` and insert a row into `celery_periodictaskchanged` to trigger an immediate Beat reload.

## Defining New Tasks

Use `@shared_task` (requires `celery_app.set_default()` to have been called, which `celery_init_app` does):

```python
from celery import shared_task
from app import db

@shared_task(name="app.tasks.my_module.my_task", bind=True)
def my_task(self, some_arg):
    # db.session and Flask config available here
    ...
```

Register the task with the worker by importing the module in `make_celery.py`:

```python
import app.tasks.my_module  # noqa: F401
```

## Troubleshooting

- **Task not found by worker:** Ensure the task module is imported in `make_celery.py`.
- **Beat not running scheduled tasks:** Check `celery_periodictask.enabled = true` and `celery_periodictaskchanged` has a recent row. Restart `minerva_celery_beat` if needed.
- **Beat DB table errors on cold start:** Beat waits 10 s at startup to allow `flask db upgrade` to complete first. If tables are still missing, run `flask db upgrade` manually and restart Beat.
- **Orphaned `running` sync rows:** Cleaned automatically on next worker startup and before each new sync run by `cleanup_stale_runs()` (45-minute threshold).
- **Repeated ODK connectivity failures:** Check `mas_odk_connections`
  cooldown/failure state through the ODK Connections panel or the Sync
  Dashboard status alerts before retrying live ODK actions.
