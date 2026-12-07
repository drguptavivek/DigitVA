---
title: Background Jobs for Long Exports and Imports
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-07
---

# Background Jobs for Long Exports and Imports

Owner decision 2026-12-07 (`digitva-q9kt`): a long export or import runs on
the Celery worker, not inside a gunicorn web request. Gunicorn workers
recycle on memory (300 MB idle, 450 MB always, 120 s graceful timeout), and
a big request both grows a web worker and holds one of its threads. The
staging slow-request log showed the members import at 4.6-10.1 s with up to
446 SQL statements (2026-12-03 to 12-05).

## Scope

- The data-management CSV exports (`submissions`, `smartva_input`,
  `smartva_input_raw`, `smartva_results`, `smartva_likelihoods`,
  `coded_cod_snapshot`).
- The project members import (`users-grid/members/import`), dry run and
  apply.

Other CSV downloads (project members export, COD buckets, case list,
telemetry, ICD vocabulary) stay synchronous until the slow-request log
shows them slow.

## Contract

1. **Start.** A state-changing `POST` (CSRF via `X-CSRFToken`) with the same
   role, export and project checks as the synchronous route. It answers
   `202 {"job_id", "status", "status_url"}`. An export that a still-fresh
   cached object already satisfies answers `200` with `status: "done"` and
   its `download_url`, without queuing.
2. **Status.** `GET <status_url>` answers `{"job_id", "kind", "status",
   ...}` with `status` one of `pending`, `running`, `done`, `failed`. A done
   export carries `download_url`; a done import carries the same summary the
   synchronous route returned (`rows`, `counts`, and after an apply `added`,
   `invitations_queued`, `invite_warnings`). A failed job carries
   `error_code` and a user-facing `error`; a refused import also carries
   `rows` and `counts`.
3. **Owner only.** A job is visible only to the user who started it. Any
   other caller, admins included, gets 404, so job ids cannot be probed.
4. **Download re-checks.** The download route applies the role and export
   decorators again, requires the owner, and requires the caller's own
   access (grants, PII reach, training scope) to equal what the export was
   built under. That comparison leaves out the global grant version, so
   another user's grant change does not refuse a download. A changed access
   answers 409 `scope_changed`, an expired file 410 `expired`, and the
   client starts a new export. The status route runs the same checks for a
   done export and reports a refusal as `failed` with that `error_code` and
   no `download_url`, so a page shows a readable, translated message
   instead of navigating to a JSON error; the download keeps its 409/410
   for the instant between the last poll and the navigation. Delivery is
   unchanged and stays a browser navigation, never a fetch into memory: a
   `302` to a presigned S3 `attachment` GET, or the stored file on the
   local store, `private, no-store`.
5. **Fair use.** One user may have three exports pending or running. Starting
   the same export again joins the job already building it; a fourth
   different one answers 429.
6. **Same results.** The worker builds the export or the import preview as
   the starting user, under the request scope the synchronous route used
   (training project excluded, the user's timezone), so a job produces the
   same CSV and the same import outcome as the synchronous route. The
   export cache keeps its key (kind, user, scope, filters, timezone, BOM).
7. **Import authorization runs twice.** The roster guard runs at start and
   again in the worker before anything is written; an apply writes every
   row or none, as before.
8. **At most once.** The worker claims a job with one conditional update
   from `pending` to `running`; a redelivered message finds it claimed and
   does nothing. Jobs are never retried automatically. A job left `running`
   or `pending` past the 30-minute stale window is marked `failed` (`stale`),
   payload cleared, by the worker's startup cleanup. The worker builds an
   export under the user's access at run time, so a grant change between
   start and run does not fail it.
9. **PII.** The Celery message carries only the job id. An import's parsed
   rows sit in the job row until the job ends and are cleared then; the
   result keeps the preview the uploader already sees. Logs carry ids and
   counts only. Job rows older than the export retention window are deleted.
10. **Own worker.** Jobs run on their own Celery queue, `jobs`, consumed
    only by a dedicated worker (`minerva_jobs_worker`, concurrency 1), so an
    ODK sync or SmartVA backlog on the main worker never delays an export
    or an import (owner decision 2026-12-07, `digitva-wa14`, option b over
    sharing the main worker, which would only reorder its queue: with
    concurrency 1 a job would still wait for the running sync or SmartVA
    task, and an export on top of SmartVA's cached models would push that
    child past its 300 MB recycle). It costs about 160 MiB idle and about
    290 MiB while an export builds (dev, 1,081 forms); its memory limit is
    768 MiB. The public demo has one worker and keeps its jobs on its
    `demo` queue.

## Compatibility

- No APK calls these routes (the `/data` Expo route redirects native
  clients to the worklist). The synchronous `GET .../export*.csv` routes
  stay for web bundles pinned before this change; nothing shipped after it
  links to them. Removing them is a later step once no older web bundle is
  served.
- The Expo web client and the Flask dashboard start a job and poll; a `404`
  or `405` from the start route (a server older than the web bundle) falls
  back to the direct download link.
- The members import has one client, the server-rendered project setup
  page, which ships with the server, so its synchronous path is replaced.
