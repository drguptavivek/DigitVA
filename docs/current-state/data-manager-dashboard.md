---
title: Data Manager Dashboard
doc_type: current-state
status: active
owner: engineering
last_updated: 2026-12-16
---

# Data Manager Dashboard

## Purpose

The data-manager dashboard provides scope-based operational visibility into ODK
submissions before coder allocation.

Route:

- `/data-management`

## Access Model

Dashboard visibility is grant-scoped.

Supported scope behavior:

- project grants see all submissions/forms in the project
- project-site grants see only that project/site pair

The dashboard and sync actions both enforce scope derived from current user grants.

## What The Dashboard Shows

Current dashboard sections include:

- summary KPI cards
- project-site submission chart
- coder daily statistics table
- sync action modal and preview
- recent sync results
- browse/search filters
- submission table with ODK, workflow, SmartVA, and attachment visibility
- export dropdown for filtered CSV exports

The export dropdown now also includes a coded COD snapshot CSV:

- `/api/v1/data-management/submissions/export-coded-cod-snapshot.csv`

This export is one row per submission and is backed by
`va_submission_cod_snapshot_mv`.

The coded COD snapshot export currently includes:

- coder, reviewer, authoritative, and SmartVA COD fields, each with its
  `WHO_2022_VA_2026` bucket section, bucket and `*_who_bucket_provenance`
  (`icd10`, `icd11_native`, `unmapped`); ICD-11-coded deaths are bucketed
  through the scheme's ICD-11 rows
- active payload `survey_block` fields when present (no `unique_id` column since 2026-11-25)
- individual NQA question columns alongside score/rating
- Social Autopsy analysis summary fields
- raw Social Autopsy questionnaire payload fields (`sa*`) from the active
  submission payload

## Daily Operations Grid

C-01 is computed live for every day (owner decision 2026-10-27, `digitva-0hul`,
step 2): `va_daily_kpi_aggregates` is not read, written or refreshed, and the
`flask kpi` commands and the duplicate-change recount are gone.
`compute_c01` in `app/services/kpi/grid.py` (route in
`app/routes/api/dm_kpi/dm_kpi_grid.py`) runs three queries
whatever the window: created submissions (Total, New), workflow events
(Coded, Not analysable, Not Codeable) and `bucket_flow_by_day`
(`app/routes/api/dm_kpi/dm_kpi_scope.py`; `DmScope` and the clock SQL
helpers live in `app/services/kpi/scope.py`) for Pending. Every day of the window
has a row. Days follow the project clock (docs/policy/kpis.md, "Days follow
the project clock"): each submission and event falls on its own project's day
(`va_project_master.timezone`, default Asia/Kolkata), joined as `clock_pm`
(`CLOCK_JOIN_SQL`, `clock_day_sql`), so a day's figure across projects in
different zones is the sum of each project's local day. The newest row is
the latest project today in scope (`DmScope.today`); a project still on
yesterday has nothing on it. The viewer's timezone plays no part, and
`DmScope` loads the scope's project zones once per request when a figure
needs them (one query). Relative windows (C-08 today / 7 days, C-16, C-24,
the 7-day language rate, D-WT-01/02/04, D-WF-02/04, C-13, the critical path)
are each project's last N days, today included (`in_last_days_sql`, with a
raw-timestamp floor so the timestamp index still applies).

- **Total:** cumulative, the scope's count now minus the submissions created
  after the day.
- **New:** submissions created that day (ODK and web).
- **Updated in ODK:** 0 for now; its per-scope source is not defined.
- **Coded:** non-demo `coder_finalized` / `recode_finalized` events
  (`NOT_DEMO_OUTPUT_SQL`).
- **Pending:** the 6 pending states at the end of the day, the current count
  minus the net crossings of every later event (`previous_state` /
  `current_state`).
- **Not analysable / Not Codeable:** per-day event counts, shared as
  `EVENT_CONSENT_REFUSED_SQL` / `EVENT_NOT_CODEABLE_SQL` in
  `app/services/workflow/definition.py`.

`bucket_flow_by_day` also serves C-04 (`days_to_clear` = pending ÷ the 28-day
mean outflow, and the end-of-day series behind `pipeline/backlog-trend`) and
C-19 (inflow and outflow across the pending boundary, `net_28d`,
`does_not_clear`). See [Data Manager KPI Framework](../policy/kpis.md).

## Core Panels And Registered KPIs

Target state (owner decision 2026-10-27, `digitva-r5s0`; implemented in steps
2 to 6 of that bead, so the dashboard still shows the earlier card set until
then). The dashboard keeps **18 core panels** in fixed positions and makes the
other **35 KPIs** (registered) available by id, with no fixed panel. The
definitions and the classification of each are in
[Data Manager KPI Framework](../policy/kpis.md).

- **Grouping:** results-chain stage (input, process, output, outcome), then
  category.
- **Core panels:** coder availability (C-21), language gap (C-15), uncoded and
  its forecast (C-04), inflow against outflow (C-19), blockers (C-23), aging
  (C-07), time to code (C-08), the critical path (D-WF-02), ODK sync (C-03), the
  daily grid (C-01), final-cause coverage (AD-FCOD), reported-death coverage
  (AD-COV, death-register projects only), not-codeable (C-05), not-analysable
  (C-06), unknown-cause share (O-UNK), coder-reviewer agreement (D-QG-09) and
  the two equity panels (EQ-01, EQ-02).
- **Analytic views:** blockers (count, age and owner per reason), the critical
  path (dominant stage and bottleneck), a forecast (days to clear, range,
  "does not clear" flag, 12-week backtest) and a trend (period change,
  same period last year, rising, falling or flat).
- **Endpoints stay.** Trimming the panels does not delete any endpoint; every
  KPI endpoint keeps serving the registry and MCP.
- **Registry and MCP:** the machine-readable list is
  `app/data/kpi_registry.json`; the help page at `/help/kpis` renders from it;
  the `kpi` search kind finds a KPI by name; and DMs and admins can query
  aggregates over `POST /api/v1/mcp` with a personal token (see
  [Access Control Model](../policy/access-control-model.md)).

## Summary Cards

The former `Consent Refused` card is `Not analysable` (2026-10-01): refused,
respondent unavailable and partially completed interviews in the
`consent_refused` workflow state (ODK consent = no counts as refused), with a
per-reason count under the number, read from the active payload's
`interview_outcome` in `get_dm_kpi_from_mv`. See
[Data Manager KPI Framework](../policy/kpis.md), C-06.

Current cards include:

- `Submissions`
- `Pending Coding`
- `SmartVA Queue`
- `Coded`
- `Flagged Not Codeable`
- `ODK - Has Issues`
- `SmartVA Missing`
- `Missing in ODK`

`SmartVA Missing` semantics:

- counts submissions with no active SmartVA output
- includes `consent_refused` workflow rows when the dashboard is filtered to
  `smartva=missing`, so KPI cards stay aligned with the table filter results

`Missing in ODK` semantics:

- counts submissions retired from ODK, i.e. `va_sync_issue_code =
  'missing_in_odk'` ([ODK Retired Submissions
  Policy](../policy/odk-retired-submissions.md))
- it is the only card that counts them: every other card, the table, the charts
  and the exports exclude them by default
- clicking it filters the table to `odk_sync=missing_in_odk`

Some card counts apply filters directly to the table when clicked. `Coded` counts `DM_CODED_STATES` (not `finalized_upstream_changed`) and `Not Codeable (DM)` counts `not_codeable_by_data_manager` only, exactly what `workflow=coded` and `workflow=not_codeable_by_data_manager` list (`digitva-l945`).

Current `Pending Coding` semantics (owner decision 2026-10-27,
[Data Manager KPI Framework](../policy/kpis.md)):

- `Pending Coding` is the 6 `PENDING_STATES`: `screening_pending`,
  `attachment_sync_pending`, `smartva_pending`, `ready_for_coding`,
  `coding_in_progress`, `coder_step1_saved`
- the card and its list filter `workflow=pending_coding` (page, exports and
  `build_dm_mv_filter_conditions`) use the same constant, so the card equals
  the list total
- only `ready_for_coding` is handed to a coder now (`CODER_READY_POOL_STATES`);
  there is no separate list filter for it

## Submission Table

The dashboard shell does not preload the submission table server-side.

Current load path:

- the HTML route renders KPI cards, chart containers, filters, and grid shell
- the top-level dashboard template is now a thin shell that composes partials for the page header, KPI cards, charts, table shell, offcanvas panels, sync modal, and workflow guide
- dashboard-specific styles are served from a cacheable static CSS file instead of a large inline `<style>` block
- the main dashboard bootstrap code is served from `static/js/data_manager_dashboard.js` instead of a large inline `<script>` block
- the Mermaid workflow guide is served from `static/js/data_manager_workflow_guide.js` and only loads Mermaid when the guide is opened
- the table rows load lazily through the paginated API
- AG Grid uses the infinite row model and fetches rows from `/api/v1/data-management/submissions`
- the submissions API also takes `visit_note=1` (only cases whose active payload has a visit note) and `org_unit=<uuid>` (that unit's subtree, within the viewer's scope), both sent by the area dashboard's Visit notes link; each row carries `visit_note` (date, address, remarks; date only for a viewer `should_redact_pii` redacts), read in one query per page. the KPI cards, the coder daily statistics and every CSV export take both through the same builders as the list (`_dm_submission_query_parts` for the list and exports, `build_dm_mv_filter_conditions` for the cards, one `org_unit_subtree_condition`), and the filter drawer has an Org unit picker fed by `filter-options` `org_units` (only units the viewer's grants reach that hold or contain a listable case). The `date_from`/`date_to` filters are the submission date and are labelled so. `death_from`/`death_to` (Date of death from/to, inclusive ISO days) filter the list, the KPI cards and every CSV export through the same builders (`death_date_conditions`). The date of death is the case's `va_death_register.date_of_death` (confirmed duplicates and cancelled cases ignored). An ODK submission without a case, or whose case has no date, is not matched: while either bound is set only submissions with a known date of death are shown, and the filter tooltip says so. It uses `ix_va_death_register_va_sid`; no new index.
- the submissions API avoids a full `COUNT(*)` on each page request by over-fetching one row to detect the end of the result set
- the page opts out of the shared DataTables, jQuery, Select2, Cropper, and HTMX assets from the VA base template
- Chart.js is loaded only when deferred chart rendering begins
- KPI counts load immediately after the shell is ready
- filter option hydration runs separately and does not block the initial table shell
- non-critical charts are deferred until after the first paint / idle window

The table currently shows scoped submissions with:

- masked ID
- project/site
- submitted date (the calendar day in the viewer's own timezone, not UTC)
- workflow state
- coded-on / coded-by for coded submissions
- ODK review state
- ODK sync issue state
- SmartVA status (`Available`, `Failed`, `Missing`, `Ineligible`)
- attachment count
- optional columns such as project, collector, and flagged-at timestamp

The table also includes an `Edit` action that resolves a server-side ODK Central
submission redirect and sends the user to the returned ODK submission page URL.

For `finalized_upstream_changed` rows, the current actions also include:

- `View Changes`, which opens a modal backed by the normalized upstream-change
  details API

The modal now presents:

- `Data Changes`
- `Metadata Changes`
- `Formatting-Only Changes`

Current action placement:

- AG Grid shows `View` and `View Changes`
- `Accept And Recode` and `Keep Current ICD Decision` are modal-only actions
- the data-manager detail page also uses a modal-only `View Changes` flow

Current action semantics:

- `Accept And Recode` uses the new ODK data, clears old assigned ICD codes, and returns
  the form for recoding
- `Keep Current ICD Decision` adopts the latest ODK payload locally while
  preserving the current finalized ICD Code decision and finalized workflow
  state

Both actions now open a second confirmation modal before execution.

## Filters

Current filter behavior includes:

- project
- site
- submitted from/to
- ODK status
- SmartVA
- ODK sync
- workflow state
- free-text search
- optional column toggles

Case numbers (docs/policy/case-numbers.md, digitva-awv5d): the table's case
column shows `case_label` (`POD001-000697`, `/2` from the second interview,
` [K4821-003]` for a phone alias), else `va_uniqueid_masked` while the
submission has no number; it still sorts on the masked id. Each grid row
carries `case_number`, `interview_seq`, `phone_alias` and `case_label` (one
query a page, `case_number_lookup.submission_case_fields`). The free-text
search also matches a case number in any accepted form, a phone alias or an
old id (`case_number_lookup.submission_condition`, ORed into
`_dm_search_condition` beside the masked-id text, also for a redacted
viewer); the scoped list narrows it, so a number outside the viewer's scope
finds nothing, as a number that does not exist. The detail page (shared
coding page) shows the same label under "Case number".

SmartVA status semantics in the dashboard table:

- `Available`: an active SmartVA projection row exists and its outcome is not
  failed
- `Failed`: an active SmartVA projection row exists with
  `va_smartva_outcome = 'failed'`
- `Ineligible`: workflow state is `consent_refused` (SmartVA not required)
- `Missing`: no active SmartVA projection row exists for the submission

ODK sync filter semantics:

- `In sync (default)` — the default. Submissions retired from ODK are hidden
  from the table, the summary cards, the charts and the exports
- `Missing in ODK` — only the retired submissions
- `All` — both, with no condition on sync state

The default is part of the saved filter state and of the dashboard URL
(`odk_sync=in_sync`), and clearing the filters restores it rather than blanking
it. The read-only submission view stays reachable for retired submissions.

Filter state persists across page reloads in the browser.

## Coder Daily Statistics

The main `/data-management` dashboard now includes a coder-by-day output table.

Current semantics:

- rows are coder names derived from workflow events
- columns cover the last 7 days, inclusive of today; each finalization falls
  on its project's day and each project counts its own last 7 days; the
  columns end on the latest project today in the DM's scope, and `timezone`
  names that zone, or "project time zones" when the projects differ
- `Total` is the sum of those 7 daily columns
- `Cumulative` is the all-time first-pass coding total for the currently
  filtered submission scope
- only `coder_finalized` events are counted
- `recode_finalized` events are explicitly excluded

Current filter behavior:

- the same dashboard filters apply to this table as to the main grid and KPI
  cards
- this includes project, site, submitted from/to, ODK status, SmartVA status,
  age group, gender, ODK sync, workflow state, and text search
- day grouping uses each project's clock, not the viewer's timezone
- the table's submitted date, its date sort and the submitted from/to filters all
  use the viewer's local calendar day (`user.timezone`, default Asia/Kolkata);
  from/to are converted to UTC instants (`>= local start`, `< next local day`)
  so the plain column is compared (a per-row display, so it stays on the
  viewer's clock). The KPI cards and charts read the analytics materialized
  views, whose days are the project's, so a late-evening case can count on a
  different day there than in the table
- the full-submissions CSV writes `va_submission_date` as local wall time
  (`YYYY-MM-DD HH:MM:SS`); the timezone is part of the data-management cache key
  and of the export cache identity

## Exports

The dashboard header includes an `Export` dropdown.

Current export actions:

- `Export Data`
- `SmartVA Input Data`
- `Results`
- `Likelihoods`

Current export behavior:

- all exports reuse the current dashboard filters and sort order
- `Export Data` and the coded COD snapshot end with `case_number`,
  `interview_seq` and `phone_alias` (after every existing column, so the
  older columns keep their offsets); the SmartVA results and likelihoods
  exports carry them at the end too; only the SmartVA input export does not
- CSVs are written UTF-8 with BOM for Excel compatibility — the BOM is part of
  the stored object, so both stores deliver the same bytes
- the two SmartVA input exports are the exception: written UTF-8 without a BOM
  (SmartVA reads them directly); their cache key carries `bom=False`, so
  earlier BOM-framed cached files are never served
- `Export Data` includes current workflow/coding state and the filtered ODK
  payload data
- `SmartVA Input Data` exports the cleaned SmartVA preparation input shape for
  the active payload
- `SmartVA input for offline processing (no spreadsheet protection)` is the same
  export with `?for_processing=1`: identical rows and columns, but cells are
  raw (no leading apostrophe on text starting `=`, `+`, `-`, `@`). Same
  authorization, PII stripping and filters; cached under its own export kind.
  Not for Excel
- `Results` exports active SmartVA summary result fields only
- `Likelihoods` exports raw active SmartVA likelihood rows only

Current PII handling:

- exports omit payload fields marked `is_pii=true` in field mapping
- exports also omit selected local identifier columns such as
  `va_uniqueid_real`, `va_instance_name`, and `va_data_collector`
- the main data export retains non-PII narrative text such as `Id10476`
- SmartVA exports do not include the full raw `va_data` payload

### Where an export is stored

An export is *derived* data: a data manager can always ask for it again. So it
is not kept on the app server any longer than it has to be.
[`app/services/export_store_service.py`](../../app/services/export_store_service.py)
owns the whole lifecycle over the existing `attachment_store` — there is no
second S3 client:

| | `ATTACHMENT_STORE=s3` | `ATTACHMENT_STORE=local` |
|---|---|---|
| Written to | `exports/<kind>/<user_id>/<UTC ts>_<filter hash>.csv` in the DigitVA bucket, SSE-S3, `Cache-Control: private, no-store` | the same key layout under `APP_DATA/exports/` |
| Delivered as | `302` to a presigned `attachment` GET, lifetime `ATTACHMENT_PRESIGN_EXPIRY_SECONDS` | the stored file, served by the app |
| On the VM | nothing — the CSV goes out through one bounded temp file that is removed in a `finally` | the export file |

The response to the export endpoint carries `Cache-Control: private, no-store`
and `X-Export-Cache: HIT` / `MISS` / `BYPASS` on both stores.

### Export jobs

The dashboard and the Expo web Data screen build an export on the Celery
worker, not in the web request (docs/policy/background-jobs.md, digitva-q9kt):

- `POST /api/v1/data-management/submissions/export-jobs?kind=<kind>&<filters>`
  (`kind`: `data`, `smartva_input`, `smartva_input_raw`, `smartva_results`,
  `smartva_likelihoods`, `coded_cod_snapshot`; CSRF via `X-CSRFToken`, same
  role and export checks as the GET exports) answers `202` with a `pending`
  job, or `200` `done` when a still-fresh cached object already matches;
- `GET .../export-jobs/<job_id>` is the job's status, owner only (anyone
  else gets 404);
- `GET .../export-jobs/<job_id>/download` re-applies the export checks,
  requires the owner and that the caller's own access (grants, PII reach,
  training scope; unversioned, so another user's grant change does not
  count) is what the export was built under (409 `scope_changed` otherwise;
  410 once retention removed the object). One user may have three exports
  pending or running; a repeat start of the same export joins the running
  job, a fourth different one answers 429, then delivers exactly as the GET exports do (`X-Export-Cache: JOB`).

The worker builds the CSV as the user who asked, inside a replayed request
(their timezone, the training project excluded, a mentoring-institute member's
export projection), and stores it under the same cache identity as the GET
route, so either path reuses the other's object. A store failure fails the job
(`store_failed`): there is no request to send the CSV inline to. The
synchronous `GET .../export*.csv` routes stay for web bundles pinned before
this change.

`BYPASS` means the store could not be written: the CSV is already in hand, so
it is sent inline and only the caching is lost.

### Export memory

No export is ever one in-memory string. The route writes the CSV into a scratch
file under `DB_BACKUP_TMP_DIR` (else the system temp dir) and hands that file to
`write_export(csv_file=...)`, which copies it to the store in 64 KB chunks; the
`BYPASS` response streams the same file. The two payload-bearing exports (the
main data export and the SmartVA input export) are
`write_dm_submissions_export_csv` / `write_dm_smartva_input_export_csv`: one
query through a server-side cursor (`yield_per=500`, planned with
`SET LOCAL cursor_tuple_fraction = 1.0` so the unordered result keeps the order
the buffered query gave), each row's finished cells
and filtered payload pickled into a second scratch file, then replayed once the
payload column union and the org-unit labels are known. Memory is flat in the
row count; the `dm_*_export_csv` string functions are thin wrappers for tests.

### Dashboard response caches

`analytics._cached`, `data_management._cached` and `dm_kpi_scope.cached_kpi`
cache for five minutes per user. Keys carry the user, the grant fingerprint
or digest with the authz global version, and the dashboard generation
(`app/services/dm_dashboard_cache.py`, one Redis key). A DM action that changes
dashboard figures bumps the generation with `dm_dashboard_cache.bump()`: the collection-hold
decision calls it directly, and `_refresh_dm_dashboard_analytics` queues
`refresh_dm_dashboard_analytics_task`, which bumps it in the worker after the
view refresh. One write, no key scan, nothing
else in the cache is cleared. The coder dashboard, area summary
(`area_summary:`), Home KPI (`home_kpi_cache_key`) and public home figures
(`public-home-stats:v2:`) keys carry it too; the public-demo dashboard
(`public_demo:dashboard:v1`) does not and may lag one five-minute TTL. Policy:
`docs/policy/data-manager-workflow.md`, "Dashboard caches".

### The export cache

The stored object **is** the cache. Its name carries the sha256 of the export
kind, the user, current authorization scope and every filter value, so a repeat request for the same export
is answered by one bounded listing of `exports/<kind>/<user_id>/` rather than by
recomputing the query — exactly the `DM_EXPORT_CACHE_TTL_SECONDS` (900 s)
semantics the old `APP_DATA/exports/cache/` directory had, with no second store
to keep in step. The `user_id` is part of the key, so a lookup can only ever
reach the requesting user's own exports. The scope fingerprint includes resolved
grants, PII visibility, training scope and the global authorization version.
The data-management dashboard caches (`app/routes/api/data_management.py`) use the same fingerprint; the KPI-panel cache (`dm_kpi_scope.py`) keys on the scope digest plus the global grant version. If the
global version is unavailable, dashboard analytics are computed afresh and an
export is stored under a unique key without reusing an earlier object. Objects
created before authorization was included in the key are never reused.
The separate data-manager KPI panel cache also computes fresh results when
the global authorization version is unavailable.

The cache identity, the scratch file and the store write are
`export_cache_filters`, `build_export_file` and `store_export` in
`app/services/export_store_service.py`; the route only looks up, delivers and
builds the response.

The legacy `APP_DATA/exports/cache/` directory is no longer written or read. It
holds nothing but expired derived data and can be deleted on any deployment.

### Retention

`EXPORT_RETENTION_HOURS` (default 24) — an export older than that is deleted
from whichever store holds it. The prune runs nightly inside `run_db_backup`
(see [runtime-and-operations.md](runtime-and-operations.md)), which is the app's
one daily housekeeping slot; it runs whether or not the dump succeeded, because
exports must not pile up on a VM whose disk is the scarce resource. Deletion is
the point here: unlike attachments, backups and SmartVA runs, nothing under
`exports/` is an archive.
The same slot deletes `va_background_jobs` rows older than the window.

## Sync UX

The dashboard supports scoped sync initiation through a modal.

Current sync behavior:

- project/site scope selection inside the modal
- explicit matched-form confirmation
- live preview of local versus ODK counts
- warning that missing ODK records are flagged locally, not deleted
- browser-side queueing of one per-form sync task per matched form through Celery

Current sync modal wording reflects queueing rather than completion:

- the primary action queues the matched form sync tasks
- success feedback reports queued form sync tasks, not finished sync completion

Supported actions:

- per-form sync

The submission-refresh endpoint still exists for API/programmatic use, but the
AG Grid row-level `Refresh` action is no longer shown in `/data-management`.

## ODK Visibility

The dashboard mirrors key ODK metadata locally so data managers do not need to
use ODK Central for routine triage.

Current locally exposed items include:

- ODK review state
- ODK review comments
- local sync-issue markers such as `missing_in_odk`

Current triage rendering also heals one stale workflow edge case:

- if a submission is still recorded as `smartva_pending` but an active SmartVA
  result already exists, the route reconciles the canonical workflow row before
  rendering and treats the submission as ready for coding
- locally tracked attachment counts
- SmartVA summary details inside the Data Triage panel on
  `/data-management/view/<va_sid>`
  - includes outcome, result-for, age/gender, causes 1-3 with ICD/likelihood,
    key symptoms, all-symptoms text, generated-at timestamp, run-id, and
    failure stage/detail when outcome is failed
- normalized changed-field details for pending protected upstream updates via:
  - `/api/v1/data-management/submissions/<va_sid>/upstream-change-details`
  - data-manager detail-page modal `View Changes`
  - dashboard modal `View Changes`

## Charts

The dashboard includes a compact project-site submissions chart rendered with a
local vendored copy of Chart.js.

Current chart API:

- `/api/v1/data-management/project-site-submissions`

This chart currently uses a route-level scoped query. It has not yet been
migrated to the submission analytics materialized view.

The workflow distribution donut and workflow guide both show actual local
workflow states, including pre-coding pipeline states such as:

- `screening_pending`
- `attachment_sync_pending`
- `smartva_pending`
- `ready_for_coding`

Clicking a segment filters the dashboard table to that exact workflow state.

## Recent Sync Results

The dashboard includes a collapsed-by-default recent sync results panel.

It shows recent data-manager initiated sync runs with:

- a resolved form target label even when the underlying run was a
  single-submission refresh
- start time in the user timezone
- run status
- records added/updated
- latest progress/error entries

## User and Grant Management

The data-manager dashboard includes a "Manage Users" button in the page header
that links to `/data-management/users`.

This page provides a separate interface (outside the admin panel) where
data-managers and admins can:

- **Users tab**: search users, create new users (email + confirm email, name,
  phone, VA language selection, and immediate initial grant selection with
  project-first scope), and open per-user details with:
  - status and email-verification visibility
  - user language visibility and update
  - in-scope active grant breakdown (project and project-site)
  - verification resend
  - creator-scoped email update
- **Grants tab**: view, create, and toggle coder, coding-tester, and
  data-manager grants
  scoped to the data-manager's own grant scope. When a user is selected in the
  new-grant section, the grants table is filtered to that selected user's
  current grants; clearing the selected user restores the broader filtered
  table.
  The user-details modal also includes a `Manage Grants` shortcut that switches
  to the grants tab with that user's email prefilled in the grants search
  filter and the same user preselected in the new-grant form.

Scope rules:

- project-scoped data-managers can assign grants at project or project-site
  level within their project
- site-scoped data-managers can only assign grants at project-site level for
  their specific sites
- admins bypass all scope restrictions through this interface

Assignable roles are limited to `coder`, `coding_tester`, and `data_manager`.
The interface does not expose admin, project-PI, site-PI, reviewer, or
collaborator grants.

See [dm-user-grant-management.md](../../docs/policy/dm-user-grant-management.md)
for the full policy baseline.

## Unrouted Submissions Queue

For projects with an organization tree, submissions are attributed to a unit at
sync time from the payload's `org_<level_code>_code` fields. Ones that did not
resolve to their own unit are listed here so a data manager can assign them.

- `GET /api/v1/data-management/submissions/unrouted` — submissions in the
  manager's granted scope that are unrouted or sitting on their ODK mapping's
  fallback unit. `include=unrouted` narrows it to the ones with no unit at all;
  `project=<id>` filters by project. Capped at 200 rows, with `truncated` set
  when more exist. Projects without a tree never appear.
- `POST /api/v1/data-management/submissions/<va_sid>/org-unit` with
  `{"org_unit_id": "<uuid>"}` pins the submission to that unit; the pin sets
  `org_unit_resolution = 'manual'` and later syncs will not move it. Posting
  `{"org_unit_id": null}` clears the pin and hands the submission back to
  routing.
- Both require a `data_manager` grant covering the submission's project-site,
  and the unit must belong to that submission's project and be active. Pins
  are written to the submission audit log.

The queue query (with per-project masking of `data_collector`) and the pin or
clear are `dm_unrouted_submissions` and `dm_set_submission_org_unit` in
`app/services/data_management_service.py`; the route keeps the authorization
checks, the audit row and the commit.

Policy: `docs/policy/organization-model.md`.

## Outcome and critical-path KPIs

The `/api/v1/analytics/dm-kpi/outcomes/*` endpoints (O-UNK, D-QG-09, EQ-01, EQ-02, AD-FCOD, AD-COV) and `/critical-path/` (D-WF-02) are API-only so far; the dashboard does not render them. `coders/disagreement` now returns the D-QG-09 bucket comparison. Routes are listed in `api-v1.md`.

## Related Files

Main route and query logic:

- [data_management.py](../../app/routes/data_management.py)

Template and client-side behavior:

- [va_data_manager.html](../../app/templates/va_frontpages/va_data_manager.html)
- [data_manager_partials](../../app/templates/va_frontpages/data_manager_partials)
- [_user_management.html](../../app/templates/va_frontpages/data_manager_partials/_user_management.html)
- [data_manager_dashboard.js](../../app/static/js/data_manager_dashboard.js)
- [data_manager_workflow_guide.js](../../app/static/js/data_manager_workflow_guide.js)
- [data_manager_dashboard.css](../../app/static/css/data_manager_dashboard.css)

Background sync tasks:

- [sync_tasks.py](../../app/tasks/sync_tasks.py)

## Mentor view (per-coder progress)

A district data manager or In-charge (org_unit-scope grant at or above the
district) also has the Mentor view: per-coder counts for one district, a
read-only drill-down to one coder's coded cases and feedback notes. It is a
separate surface with its own gate and audit, not a panel of this dashboard:
`docs/policy/mentor-view.md`, API `docs/current-state/api-v1.md` "Mentor view",
screen `/mentor-view` (`docs/current-state/expo-client.md`).
