---
title: Case List Views Policy
doc_type: policy
status: proposed
owner: Vivek Gupta
last_updated: 2026-12-16
---

# Case List Views Policy

Bead `digitva-yeg3.24` (epic `digitva-yeg3`, workflow UX audit 2026-10-20);
Supervision preset `digitva-a5jf`.

## Purpose

No screen today follows one death from report to coded. Register states
(`VaDeathRegister.status`) show only in Supervision; workflow states show only
in the data manager dashboard (ODK submissions). This policy defines one case
list, one row per death, that spans both, and the navigation that reaches it.
It adds no new right: every row and field is gated by the existing grants
(`access-control-model.md`).

## Decisions

Owner decisions, 2026-10-20.

1. **Navigation** is Home, Deaths, VA Interview, VA Code, VA Review,
   Statistics, More (Organization, Settings, Website). Wide screens show only
   a left menu; mobile shows only a bottom bar. Items a user has no role for
   are left out (see `expo-client.md`, "Role home").
2. **Deaths, VA Interview, VA Code and Supervision are presets of one shared
   case list**: one row per death, one API, one Expo component. They share
   columns and filters and differ only in default filter, sort and primary
   action:

   | Preset | Default filter and sort | Primary action |
   | --- | --- | --- |
   | Deaths | all reported deaths in scope | Add a death |
   | VA Interview | adds interview status; defaults to cases needing an interview | Start / resume interview |
   | VA Code | adds coding status; defaults to cases awaiting or in coding | Open for coding |
   | Supervision (the Deaths tab's supervisor preset, decision 7) | "Needs my decision", oldest first; includes duplicate and cancelled cases | by reason (see "Supervision preset") |

   A preset only pre-fills filters and the action; the user may change any
   filter. Statistics is the area dashboard (`area-dashboard.md`), unchanged.
3. **Server-side scope.** Project, site and unit scope are enforced from the
   authz services. Form-, site- and project-level access are not
   interchangeable. A client filter never widens scope.
4. **Mobile filter UI follows iOS HIG**: a filter button opens a bottom sheet
   with grouped options; applied filters show as chips; "Clear all" resets.
5. The data manager CSV export uses the same scope and filters as the list.
6. **Field roles see location** (revised 2026-10-20). In **organization**
   projects interviewers and death reporters have PII access and need the
   GPS fix to reach the household. The case GPS (`latitude`, `longitude`)
   may therefore be carried **in the case rows** (`GET /intake/cases`) and
   shown as a **map-pin button on the card** (and as the "Open in maps" link
   on the detail), **only for callers whose role or project has PII access
   for that case**, decided by the same authorization and redaction
   predicates (`should_redact_pii`) as the contact details on the case
   detail. Never for supervisors without PII access, coders, reviewers or
   data managers without PII access: those rows omit the fields (not blanked).
   In **non-organization (sites-mode)** projects the rows never carry
   coordinates, even for interviewers. The **case detail** and the
   register lists (`GET /intake/cases/<id>`, `GET /intake/deaths`) follow
   the same rule (owner, 2026-10-20), with one addition: the caller's
   **own registration** always keeps its fix, in any project, because the
   registration edit form reads it from there and its reporter captured it.
   Where the rule withholds the fix, `latitude`, `longitude`, `accuracy_m`
   and `captured_at` are omitted (not null); a correction that omits them
   keeps the stored fix, so nothing is lost.
   "Organization project" is a project with an active organization level
   (`projects_with_org_tree`), the notion intake scope checks use.
   Coordinates are personal data: never logged, never in exports, and never
   in the supervision rows (the Deaths supervisor preset keeps them out
   unless the same predicate grants PII). The map link is **built on the
   client** from the two numbers; the server sends no URL. Accuracy and
   capture time stay on the detail only.
7. **Supervisors work in the Deaths tab only** (owner answer, 2026-10-20).
   There is no separate Supervision screen or menu item: `/supervision`
   becomes a redirect to the Deaths tab with the supervisor preset applied.
   The supervisor tiles and segments (see "Supervision preset") appear in the
   Deaths tab **only for users with supervision scope**
   (`supervised_case_condition`). Data managers keep their Data management
   screen.

## Deaths list, first step (owner, 2026-10-20)

Implemented before the API above: the Deaths screen
(`/death-registration?view=mine`) and VA Interview's Reported deaths tab show
one shared list over the existing `GET /intake/cases`.

- Scope: the interviewer worklist plus, for a `death_reporter`, the deaths it
  registered that its reporter grant still reaches (what `GET /intake/deaths`
  already lists it). No role sees more than before. A row reached only as
  reporter carries `can_interview: false`, no other-draft warning, and offers
  Edit only (prefill from the reporter's own list, never the case detail).
- Filter bar: search; then status chips left (All, To visit, In progress,
  Submitted) and toggles right: Mine | All (`registered_by_me`, default Mine
  only for a user whose one death role is `death_reporter`) and Last 30 days |
  All (date reported, client side, default All). Area moves into Advanced
  filters, first; applied ones stay removable chips with the count. Project is
  the shared Project control top right on Collection (both tabs), Coding,
  Reviewing and Statistics, not an Advanced filter (2026-11-04); Clear all
  does not reset it. The Deaths panel on the death registration and training
  screens keeps Project in its Advanced filters.
- Cards: name as title (else ID), the ID once, a status badge, one primary
  action (Code now, Resume, Start interview, Edit, View).

## Supervision preset (owner, 2026-10-20, `digitva-a5jf`)

The supervisor is the male or female health supervisor at a PHC who
supervises the ANM/MPW workers, clears queries with them about reported
deaths and eliminates duplicates. Supervision powers and their audit are
unchanged (web-intake.md, "Supervisors"); this preset only changes how the
supervisor's cases are listed. Per decision 7 it lives in the Deaths tab, not
on its own screen.

- **Default view:** "Needs my decision", oldest first.
- **Header count tiles**, each also a filter (tap to apply):
  - **Needs my decision**: a flag waiting for a supervisor
    (`pending_flag` set) or a second complete interview to choose
    (`_has_candidate`).
  - **Overdue revisits**: `next_visit_at` in the past on a case still open.
  - **Stuck**: an open case with no update for 30 days (`updated_at`).
  - **Total in scope**.
  - There is **no "Awaiting QA" tile**.
- **Segments:** the tiles above are the segments; the state chips (Not
  reachable, Refused, ...) and the visit-note chip are extra filters. A
  By-interviewer cut is not built.
- **Row:** id, age/sex, date of death, unit, state, reason badge,
  interviewer name, waiting time, registration numbers
  (`death-registration-identifiers.md`; values for roles allowed to see
  them, otherwise a has-number / missing badge). An **Add registration
  number** row action, which on cancelled and confirmed-duplicate cases is
  offered only to supervisors and the In-charge.
- **Actions:** one primary action chosen by the reason: **Resolve flag**,
  **Choose interview**, **Reopen**. An overflow menu holds **Cancel**,
  **Mark duplicate** and **Reopen for revision**. Each calls the existing
  supervision endpoint with its `X-CSRFToken` and reason; the list itself
  mutates nothing.
- **Includes duplicate and cancelled cases** by default, so a supervisor can
  find and reopen them; the other presets leave them out unless filtered for.
- **Privacy** as in web-intake.md "Privacy rule (item 14)": supervisors see
  identifiers in case-administration views; coding screens keep their
  redaction. The list carries no phone digits (a `has_informant_phone` flag only).
- **Entry:** the Deaths tab shows these tiles and segments only to a user
  with supervision scope; `/supervision` redirects to the Deaths tab with this
  preset applied; there is no Supervision menu item. A data manager keeps
  Data management.
- **Phones (2026-11-23, `digitva-hftq`):** under device (bearer)
  credentials `supervised_case_condition` counts only explicit
  `interview_supervisor` grants; In-charge, project PI and data manager
  supervision stays browser-only.

## Row contract

One row per `VaDeathRegister` case, built as `VaDeathRegister` LEFT JOIN
the case's submission/workflow state. Confirmed duplicates and cancelled
cases are left out unless the status filter asks for them or the preset is
Supervision (as in `area-dashboard.md`).

| Field | Notes |
| --- | --- |
| `death_id` | row key |
| name | `deceased_name`; per-row visibility, below |
| ID | `unique_id` |
| age / sex | `age_years` (or derived age), `deceased_sex` |
| date of death | `date_of_death` |
| date reported | `created_at` is when the case row was created, and the report time only for `source = 'register'`. For `direct` and `odk` cases it is when the interview started or the sync created the case. Every row carries `source`; the row field `reported_at` is `created_at` and is present only when `source = 'register'`, so the UI shows "Reported" from `reported_at` and labels `created_at` "Started" (`direct`) or "Received" (`odk`). Sorting and the `reported_*` filters stay on `created_at` |
| unit | org unit name (`MasOrgUnit.unit_name`); site name for site-mode projects; omitted on coder-only rows until open question 2 is answered |
| status | one combined code, below |
| registration numbers | per `death-registration-identifiers.md`: `[{code, label, value}]` for roles with PII access in the case's project and `collaborator_pii`; `[{code, label, present}]` (has number / missing badge, no value) for everyone else, including coders, reviewers and coding testers. Values are stored encrypted and decrypted only for the rows on the page and only for viewers allowed to see them |
| `latitude`, `longitude` | decision 6: only where the caller has PII access for the case; omitted otherwise; never in supervision rows or exports |

Combined status, derived on the server from the register status and the
workflow state, in this order of precedence (first match wins):

`reported` (registered, no interview started) -> `interview_pending`
(scheduled, not reached, paused counted separately only if the owner wants it;
see Open questions) -> `interview_in_progress` -> `submitted_awaiting_coding`
(`ready_for_coding` and earlier pre-coding states) -> `in_coding`
(`coding_in_progress`, `coder_step1_saved`) -> `coded` (finalized) -> terminal
(`refused`, `not_codeable`, `duplicate`, `cancelled`).

The mapping is **one SQL `CASE` expression** built by one server function and
reused for the row, the status filter and the counts, so the three never
disagree. `Pending Coding` keeps the data manager meaning
(`data-manager-workflow.md`): coder-actionable states only.

## Filters and controls

**One button label (owner, 2026-11-30).** Every case list and queue opens its
filter panel from one button labelled "Filters" with the applied-count badge,
on the web and the phone. The case lists' former "Advanced filters" label
is retired (the panels keep their contents).

Project, site/unit (subtree), status, date-of-death range, reported range,
reporter / interviewer / coder, has / missing registration number (any type
or one type).

- **Has / missing registration number** is served from the existence of a
  `map_death_identifier` row (`EXISTS`), never by decrypting; counts use the
  same predicate. Available to every role that sees the badge.
- **Search by registration number** is exact match only, through the blind
  index (`death-registration-identifiers.md`, "Blind index"), and only for
  users allowed to see values.
- **As built (digitva-kzyp stage 3 backend).** `identifier=has|missing` with
  optional `identifier_type=<code>` (the existence rule above, counts included;
  tiles ignore every filter, as for the other filters) and
  `identifier_number=<text>` (normalised as on a write, at most 256
  characters, matched by blind index per active type, only on rows whose values
  the caller sees; anything else matches nothing without saying why; counted
  against its own per-user `IDENTIFIER_SEARCH_RATE_LIMIT`, default 120 an hour,
  apart from the 30 an hour of the register / correct / write requests that
  carry numbers; the search reads every active type, none is left out). Each row carries
  `can_edit_identifiers`, which drives the **Add registration number** action.

- Every option list (projects, sites, units) is limited to the user's
  granted scope, resolved server-side. An id outside scope narrows the list
  to no rows; it is never echoed.
- Dates are ISO dates, validated at the boundary; range end is inclusive.
- **"Last 30 days" is a client preset** that sets `reported_from` to today
  minus 30 days (local date, today included); the server has no `last_days`
  parameter.
- Person filters take user ids from the scoped option list; a user sees
  another person's name there only where the role may see staff identity.
- Mobile: filter button -> bottom sheet with grouped options (Status,
  Dates, Place, People), applied-filter chips under the header, "Clear all".
  Wide screens may show the same controls inline.

**Already built** (`src/web/caseFilters.tsx`; `docs/current-state/expo-client.md`)
and reused by the shared list: tabs; search; status chips; Mine | All and
Last 30 days | All toggles; Area inside Advanced filters (Project is the
shared Project control, top right);
advanced filters for date of death, date reported, sex and age band; applied
filters as removable chips with Clear all. Today only Project runs on the
server and the rest filter loaded pages; the shared list moves them into the
server query.

## Scope and field visibility

**Rows** are the OR of the existing per-role predicates, evaluated in one
query; no new scope rule:

- `_worklist_scope(user, roles=DEATH_REGISTERING_ROLES)`
  (`app/services/web_intake_service.py`): an interviewer's or death
  reporter's reach. It already decides interviewer visibility: the **whole
  unit subtree** of their unit grants (the project-site for a wider grant),
  not only cases they started.
- `supervised_case_condition(user)` (`app/services/authz/supervision.py`):
  cases the user supervises.
- the submissions `scope_filter(user, action)`
  (`app/services/authz/predicates.py`), through the case's `va_sid`: coding,
  data manager and collaborator reach.
- **Collaborator register reach** (owner, 2026-11-04,
  `.tasks/statistics-operational-dashboards.md`): a `collaborator` or
  `collaborator_pii` grant also reaches the register rows in its grant area,
  with or without an interview: a project grant the project, a site grant
  that project-site, an org-unit grant the unit's subtree; on an active
  project-site only, inside the training separation like every reach. Read-only:
  it gives no interview, edit or registration-number rights (registration
  numbers stay badges on a row reached this way alone), names only through
  a `collaborator_pii` grant, the unit name to both, staff names unchanged
  (`can_staff`). It applies to `GET /api/v1/cases`, its counts and
  `/filter-options`; the CSV export (data managers only) shares the scope.

Not `authz.reachable_unit_ids`: it answers "which units", not "which cases
this role may see", and would merge reaches that are not interchangeable.

**Empty scope returns `[]`** with zero counts and 200, never 403.

**Field visibility is decided per row**, in the same SELECT, by labelled
boolean columns (for example `via_field`, `via_supervision`, `via_coding`),
one per predicate above. A user who reaches a row through several predicates
gets the widest fields any of them allows. Hidden fields are omitted from the
payload, not blanked in the client. Cells marked **Q** are open questions.

| Reach | Tier (Inside vs Outside Health System) | Name & Registration Numbers | ID, age/sex, dates, unit | Status | Reporter / interviewer / coder |
| --- | --- | --- | --- | --- | --- |
| admin | Global | yes | yes | yes | yes |
| in-charge (`in_charge` / unit leader) | Tier 3 (Inside health system) | **yes (PII)** | yes | yes | yes |
| unit `data_manager` (`org_unit` scope) | Tier 3 (Inside health system) | **yes (PII)** | yes | yes | yes |
| `interview_supervisor` | Tier 3 (Inside health system) | **yes (PII)** (supervises cases) | yes | yes | yes |
| `interviewer` (unit subtree) | Tier 3 (Inside health system) | **yes (PII)** | yes | yes | self only |
| `death_reporter` (cases it registered) | Tier 3 (Inside health system) | **yes (PII)** | yes | yes | self only |
| in-system `coder` / `reviewer` (within-tree or cross-tree health unit, or self-coding) | Tier 3 (Inside health system) | **yes (PII)** | yes | coding status | self / unit |
| `project_pi` | Tier 1 (Outside — Project level) | **no (Non-PII)** | yes | yes | no |
| project `data_manager` (`project` scope) | Tier 1 (Outside — Project level) | **no (Non-PII)** | yes | yes | no |
| `site_pi` at a project site (site-based projects; at a unit it is the In-charge row above) | Outside (site level) | **no (Non-PII)** | yes | yes | no |
| mentoring / external `coder` / `reviewer` / `coding_tester` | Tier 2 (Outside — Mentoring Inst) | **no (masked coding, Non-PII)** | `unit_name` omitted | coding status | no |
| `collaborator` (Project or Mentoring Inst viewer) | Tier 1 / Tier 2 (Outside) | **no (Non-PII)** | yes | yes | no |

Rules that are decided:

- Coders and reviewers code masked; the shared list must not leak identity
  to them. Until the owner answers, a coder-only row returns no name and no
  unit name.
- Location follows decision 6: `latitude` and `longitude` are in the rows
  and on the card's map-pin button, and on the detail, only where the
  caller's role or project has PII access for the case (interviewers and
  death reporters in organization projects); omitted for every other
  reach, and in sites-mode projects for everyone. The detail and the
  register lists apply the same rule but keep the caller's own
  registration's fix in any project (its edit form). Supervision rows stay without coordinates.
- Informant name, address and phones are never in the list (as in
  `serialize_worklist_row`).
- The CSV export carries the same columns the viewer sees, minus anything
  `data-manager-workflow.md` forbids in bulk extracts (PII payload fields,
  direct local identifiers), and the same filters.
- **Exception, registration numbers** (owner, 2026-10-20,
  `death-registration-identifiers.md` decision 9 and "CSV export"): the
  export includes one column per active identifier type **only when the
  exporter has PII access in that project**; the columns are omitted, not
  blanked, for any other exporter. Values are decrypted in memory per
  streamed batch, after a validation pass over the same batches: an unreadable
  number refuses the export (500 `export_unreadable`, no audit row, no body;
  owner, 2026-10-21). Each export that includes them writes one audit row
  (`map_identifier_audit`, `export_with_identifiers`: exporter, role, filter
  set, row count, type codes; never a value).

## API and service outline

Proposed; names follow `api-v1.md` conventions.

- **New service `list_cases`**, modelled on `_worklist_select`
  (`app/services/web_intake_service.py`): one SELECT carrying the case, unit
  name, workflow state, the per-row visibility labels and the combined
  status `CASE`. Not built on `list_supervised_cases`, whose scope is
  supervision only.
- **`GET /api/v1/intake/deaths` stays untouched**: the registration edit
  form's prefill reads it (`expo-client.md`: Edit opens
  `/death-registration?deathId=` and reads `GET /intake/deaths`).
- `GET /api/v1/cases` with query: `preset`
  (`deaths|interview|coding|supervision`), `project_id`, `site_id`,
  `org_unit_id`, `status` (repeatable), `dod_from`, `dod_to`,
  `reported_from`, `reported_to`, `identifier` (`has`|`missing`),
  `identifier_type`, `identifier_number`, `cursor`, `limit`; and, for the
  Statistics tables (2026-11-04): `project_id` repeatable or a comma list
  (one value behaves as before), `submitted_from` / `submitted_to` (the
  submission date, UTC days, end inclusive; rows without a submission are
  left out when either is given), `overdue=interview|coding`,
  `source=register|direct|odk` (repeatable or a comma list; counts follow
  it). Rows add `submitted_at`, `coded_at`, `overdue`, `days_waiting`
  (never negative) and `can_open` (true only when the case has a
  submission the caller may view: its `Action.VIEW` scope, or admin;
  pending deaths false), with `va_sid` only where `can_open` is true. Returns
  `{cases, counts, next_cursor}` with `counts` per combined status (and the
  Supervision tiles) ignoring the status filter, as `list_supervised_cases`
  does, computed with the same `CASE` in one aggregate query.
- `GET /api/v1/cases/filter-options`: scoped projects, sites, units.
- `GET /api/v1/cases/export.csv`: same query, same scope; data managers
  only (`data_manager`, `admin`). Registration number columns and their
  audit as under "Scope and field visibility".
- Read-only GETs; the list triggers no mutation. State changes keep their
  existing endpoints and `X-CSRFToken`.
- Keyset paging on `(created_at, death_id)` when sorted by reported date
  (index `ix_va_death_register_created`), on `(updated_at, death_id)`
  otherwise (`ix_va_death_register_updated`); with `unregistered=1` on
  `(sort time, row_key)` (below). Limit is clamped server-side
  (`WORKLIST_PAGE_MAX`). Cursors are opaque and validated.
- One query for the page: joins for unit, reporter and workflow state in the
  same statement, aggregate counts in the database, no per-row lookups.
- **Merge gate:** `EXPLAIN (ANALYZE, BUFFERS)` of the page query and the
  counts query on the staging dataset, with index use or scans recorded. The
  counts query (OR of three scopes, no `LIMIT`) is the expensive one.
- The Expo component is a rework of `SupervisionScreen.tsx` into a shared
  `CaseListScreen`; the Supervision preset keeps its flags and visit-note
  filters as extra chips.

## Submissions with no register row (owner, 2026-11-04)

A project without an organisation tree or death register (ICMR01, UNSW01)
has submissions that no `va_death_register` row names, so the
one-row-per-death list left them out while the Statistics Overview counted
them. On request the list also holds them:

- **Opt-in:** `unregistered=1` (a boolean like `visit_note`). Honoured by
  the `deaths`, `interview` and `coding` presets only; `supervision` stays
  one row per death and ignores it. Without it every statement is the
  register-only one (phones and `GET /intake/cases` are untouched). The
  Statistics tables send it on all three tabs.
- **Which rows:** submissions in the caller's `Action.VIEW` scope
  (`scope_filter`, admin through its bypass) with no register row, not
  retired from ODK and on an active project-site (as the analytics counts
  of the Statistics Overview, admin included), training scope as for the
  rest of the list. No field, supervision or collaborator-area reach
  applies to them.
- **Row fields:** `death_id` null; `va_sid` always and `can_open` true
  (in scope by VIEW); `unique_id` is the masked ODK unique id; project and
  site from the form; `org_unit_id`/`unit_name` from the submission, shown
  as `can_unit` would (not to a row reached by non-PII coding alone);
  `deceased_sex` the form's gender lowercased; `age_years` the normalised
  age in whole years, else the form's age; `source` `odk`; `created_at` /
  `updated_at` the submission row's (UTC); `status` from the workflow alone,
  as a register row in state `submitted` (so never awaiting an interview);
  `register_state`, `date_of_death`, `reported_at` absent or null; no
  `deceased_name` (there is no name column on a submission, as
  `coding_names`), no location, no reporter; `interviewer_name` is the
  ODK data collector and `coder_name` the latest coding allocation, both
  under the staff rule (`can_staff`: personal-data access and admin or the
  data manager lens); `identifiers` `[]`, `can_edit_identifiers` false.
- **Filters:** `project_id`, `site_id`, `org_unit_id`, `submitted_*`,
  `overdue`, `sex`, `age_*` apply as to any row; `reported_*` bounds the
  submission day (the interview is the first the system knows of such a
  death); a `source` filter without `odk`, or any register-only filter
  (`state`, `dod_*`, `identifier`, `identifier_number`, `visit_note`),
  leaves them out. The `interview` preset's default statuses (awaiting an
  interview) never hold them: send `status=` (the Statistics tab does).
- **Counts** add theirs per status (a second aggregate, first page only).
- **Paging:** keyset on `(sort time, row_key)`, `row_key` the death id as
  text or `s:` + the submission id, compared in "C" collation (a uuid sorts
  before `s:`, and as text exactly as a uuid). Each branch is ordered and
  limited on its own index, then the union. A death-id cursor from the
  register-only list still pages.
- **Inactive project-sites (one rule):** with the flag, the `deaths`,
  `interview` and `coding` presets also leave out the register rows whose
  `(project_id, site_id)` pair is not active in `va_project_sites`, exactly
  as the unregistered rows, whatever other filter is set (a `source` or
  register-only filter included), counts too. Supervision, the phones
  (`GET /intake/cases`) and every flag-off caller still list them: a
  supervisor must still resolve a case at a deactivated site.
- **Interviewed** (`interviewed=1`): only cases with a submission (a
  register row whose `va_sid` names a submission row; every unregistered
  row). Status `refused` mixes register-refused deaths (never interviewed)
  and consent-refused submissions; the Statistics Interviews and Codings
  tabs send it so they only ever show cases that have a submission.
- **Names** (`name_recorded`): a row carries `name_recorded: false` where
  the caller may see the name (`can_name`) and none is recorded (a direct
  interview before its identity step), and, to a caller with personal-data
  access (`should_redact_pii` false), on every unregistered row (no name
  exists for it anywhere). Where the name is hidden nothing is said: the
  field is absent, as `deceased_name`.
- **Export** (`export.csv`) stays register-only: the flag is ignored there,
  so the export lists as a flag-off caller (inactive project-sites
  included).
- **Area dashboard:** `overdue_coding` adds the unregistered submissions
  overdue for coding (same definition); the Flask dashboards read it. The
  Statistics page reads `stage-counts` instead (below).

## Stage counts: the Statistics Overview and Projects numbers (owner, 2026-11-04)

`GET /api/v1/cases/stage-counts` returns, per project and in total, five
numbers over the caller's listing with `unregistered=1`, each the total of
a Statistics tab, so the numbers agree everywhere for every role:

| Stage | Equals | Period |
| --- | --- | --- |
| `reported` (shown as "Deaths") | Deaths "All": every status but duplicate and cancelled | `reported_*` (an unregistered row: its submission day) |
| `interviewed` | Interviews "All" with `interviewed=1`: awaiting coding, in coding, coded, not codeable, refused | `submitted_*` |
| `coded` | Codings' "Coded" chip with `interviewed=1` | `submitted_*` |
| `overdue_interview` | Deaths with `overdue=interview` | none (live) |
| `overdue_coding` | Codings "All" with `interviewed=1` and `overdue=coding` | none (live) |

One grouped statement per branch (register rows, unregistered rows): the
WHERE is the listing's scope and area filters (`project_id`, `site_id`,
`org_unit_id`, the inactive project-site rule), each stage a `count(*)
FILTER` built from the list's own filter and status functions, so the two
cannot drift. A project with nothing in reach is absent. The reply also
carries the overdue thresholds. The area summary keeps its own counts
(register rows, analytics snapshot) for the Flask dashboards.
- `filter-options` stays register-only: a project with no register rows is
  not offered there (the Statistics page takes its projects from the area
  API).

## Code and Review queue cards: place only with personal-data access (owner, 2026-11-27)

The Code and Review queues' case cards follow the same rule as `can_unit`
above (no unit to a row reached by non-PII coding alone), per project:

- A caller without personal-data access in the case's project (`pii_scope`)
  gets no place on the card: the queue items carry no `unit_name`,
  `site_name` or `project_nickname` (`queue_card_service.add_card_keys`), so
  the card shows the case id title, dates, pills and buttons only.
- The queues' "Site and unit" filter is hidden for such a project:
  `/me/access` sends `pii_visible` per project, and a project with
  `pii_visible` false offers no place choice. The server enforces the same
  rule: a `site_id` or `org_unit_id` filter on the queue lists and stats
  (`request_helpers.place_filter_arg`) also limits the rows to projects where
  the caller sees personal data, so such a caller gets no rows and zero
  counts for a place, and cannot learn which unit a case is in by narrowing.
  Both filters are new with these cards, so no older client sends them.
- The deceased's name stays on its own gate (`coding_names`).

## Code and Review queue sort and filter (owner, 2026-11-27)

**No separate Sort button (owner, 2026-11-30).** The queues have one
"Filters" button. Sort by stays the first section of the Sort and filter
panel, and an applied sort counts in the button's badge (as one) like any
filter; the summary line still names the order. The web's earlier "Sort ▾"
button is removed.

The owner approved one "Sort and filter" panel for the Code and Review
queues (a right flyout on the web, a bottom sheet on the phone; design canvas
boards Filters, PhoneFilters, PhoneSheet). Every choice runs on the server,
so a filtered list never shows "0 of 14" because the matching cases are on a
page not yet loaded. All parameters are optional and new; a request without
them answers exactly as before, so older clients are unchanged. A malformed
value is 400 `invalid_request`, as for the place filter.

Lists: `GET /coding/available`, `GET /coding/history`, the reviewer's
available and history lists. Panel order: Sort by, Project (the same setting
as the global project picker), Site and unit, Workflow state, Sex, Age group,
Language, Interviewed between, Interviewer.

| Parameter | Values | Meaning |
| --- | --- | --- |
| `sort` | `interviewed_asc`, `interviewed_desc`, `age_asc`, `age_desc` | interview date (`va_submission_date`), or age by `va_deceased_age_normalized_days` (unknown age last); ties by `va_sid`. Absent, each list keeps its own order (as built: no list was in interview order; Available is project, site, interview date, case id; My coded cases is demo rows, then newest coding; Reviewed by me newest review) |
| `state` | repeatable; per list, below | the card's own state pill words |
| `recodeable` | `1` (My coded cases only; 400 elsewhere) | "Recodeable only": a server filter that uses the same rule as the Recode button and the row's `recodeable` flag (`recodeable_sids_select`). It ANDs with `state`, keeps the caller's own Not codeable rows still inside the recode window (owner 2026-12-16, `digitva-p0qar`; [Coding Workflow State Machine](coding-workflow-state-machine.md), "Coder recodes their own Not Codeable"), and drops other Not codeable rows and demo rows. Absent: no filter |
| `sex` | `female`, `male` | `va_deceased_gender` |
| `age_group` | repeatable: `neonate` (under 28 days), `child` (28 days to 11 years), `adult` (12 years and over) | from the normalized age; unknown age matches none |
| `language` | up to 50 repeated language codes | narration language, intersected with the caller's coding languages; one outside them matches nothing. “Any language” removes this filter and shows the languages already allowed by the list's own rules |
| `interviewed_from`, `interviewed_to` | ISO dates, inclusive | interview date, in the caller's time zone |
| `interviewer` | text | part of the interviewer name, case-insensitive, **only in projects where the caller sees personal data** |
| `q` | text | search: part of the case id for everyone; the interviewer only where visible (below). Not the deceased's name (owner decision, below) |

Workflow state options per list (owner decision 2026-11-27, superseding the
earlier list that also named In progress, Reviewed and In review): only the
pills a card shows; a list whose rows are all one state has no option, and
any `state` on it is 400:

| List | `state` values |
| --- | --- |
| Coding, Available | none (every row is ready for coding) |
| Coding, My coded cases | `coded`, `recoded`, `not_codeable` (marked by this coder) |
| Review, Available to review | `coded`, `recoded` |
| Review, Reviewed by me | none (every row is Reviewed) |

The server maps each value with the same rule that picks the card's pill
(`queue_card_service`: the row's source for Not codeable, the `recoded` card
key for Coded and Recoded), so a filter always matches what the cards say.

The old client-side search by form, project and site is retired: project and
site are in the panel, and search matches the case ID, plus the interviewer
where personal data is visible.

Personal-data rules (same class as the place filter above):

- **`interviewer` and `q` on an interviewer** match only rows in projects
  where the caller sees that field, through `pii_scope` (the card already
  hides `va_data_collector` elsewhere). Elsewhere such a term matches
  nothing, without saying why, so narrowing cannot reveal a hidden
  interviewer. The case id part of `q` matches everywhere.
- **The deceased's name is not searched** (owner decision 2026-11-27): the
  name can be sealed at rest (`REGISTER_PII_SPLIT_ENABLED`), so SQL cannot
  match it. The search box reads "Search case ID or interviewer".
- Filters other than the place apply on My coded cases only to a page (with
  `limit`), as the place does: the unpaged list is the cached whole history.
- The Interviewer section is offered only for a project with `pii_visible`.

Counts: the tiles (Ready to pick, Random pool, Coded, Available to review,
Pending coding, Reviewed by me) keep their current scope, project and place
only, and ignore the other filters. Each list answers the filtered `total`,
so the client can say "3 of 14 cases".

Confirmed duplicates (owner decision 2026-11-27): a case confirmed as a
duplicate (and, through the same predicate, a consent-withdrawn or held
case) leaves all four lists, not only the Available ones: My coded cases
(`coder_dashboard_service._history_selects`, its demo rows and the unpaged
cached history) and Reviewed by me (`reviewer_dashboard_service._history_stmt`,
so `list_history` and `count_history`), through
`not_confirmed_duplicate_condition`. The tiles that count those lists follow:
the coder's Coded and Not codeable (`get_coder_output_summary`) and the
reviewer's Reviewed by me (`count_completed`, which the web reviewer
dashboard's count also reads). A reopen brings the rows back. The unpaged
history and the coder tiles are cached per coder for up to five minutes
(`CODER_DASHBOARD_CACHE_TTL`), which a confirmation does not clear, so they
can lag a confirmation by that long; pages and the reviewer counts are not
cached.

Interviews (phone) filters its own local rows, which the phone already holds
in full; its state options are To do, Scheduled, Not reachable, Paused,
Draft, Ready to send, Revision, Sent (Refused is not offered; the owner's list
leaves it out). The quick chips are shortcuts: To do covers To do, Scheduled,
Not reachable and Paused; Drafts, Revisions and Sent one state each.

## Reported deaths (phone) search and chips (owner, 2026-11-27)

The phone's Reported deaths screen (a death reporter's own registrations, paged, `GET /intake/deaths`) gets a search box and three chips with counts: All, Waiting for interview, Interviewed. The list is paged, so both run on the server, only on the reporter's own list (the interviewer's register list is unchanged).

- `stage=waiting|interviewed` (absent: all; anything else is 400 `invalid_request`). Three groups of register statuses: Interviewed is `submitted` only (`REPORTED_INTERVIEWED_STATUSES`); Closed is `cancelled` and `duplicate` (`REPORTED_CLOSED_STATUSES`; never interviewed, so badge Closed, shown under All only, no Closed chip); Refused is `refused` (the informant declined at consent; owner answer, 2026-11-27: neither waiting nor interviewed; `REPORTED_REFUSED_STATUSES`, badge Refused, under All only, no chip). Waiting is every other status. `stage=waiting` and `stage=interviewed` return neither closed nor refused rows. The card badge uses the same sets, so a chip and its cards agree.
- `q`: case id only (`unique_id`), case-insensitive substring, `%` and `_` literal, at most 128 characters (longer is 400 `invalid_request`, as the queue `q`, not truncated). Names are not searched: the name can be sealed at rest (as for the queues above).
- The reply gains `counts` `{all, waiting, interviewed}` over the caller's own list in scope, ignoring `stage` and `q` (stable chip numbers), from one grouped query; `all` also counts the closed and refused rows. Keyset paging is unchanged and applies within the filtered set.

## Non-goals


- No change to who may start an interview, code, review or supervise; the
  list only shows, links and calls existing endpoints.
- No case editing in the list; row tap opens the existing detail.
- No new roles, grants or scope kinds.
- No cross-project merged statistics (that is Statistics).
- No free-form export of PII. Registration numbers are the one exception,
  limited and audited as above.

## Open questions

1. Name visibility per role (table cells marked Q): may project_pi, site_pi,
   data_manager, collaborator see the deceased name in the list, or only
   `collaborator_pii` and field roles?
2. Do coders and reviewers see ID, age/sex, dates and unit, or only an
   opaque id plus coding status?
3. Are "scheduled", "not reachable" and "paused" shown as `interview_pending`
   or kept as separate statuses?
4. Where does "VA Review" fit: another preset of the same list, or its own
   screen?
5. Free-text search (name, ID) and its index cost, if wanted.
6. Is the reporter / interviewer / coder filter shown to roles that may not
   see staff identity? Deferred: the person filters (`reporter_id`,
   `interviewer_id`, `coder_id`) are not built.
7. How are sites-mode projects (no org tree) labelled in the unit column?
   The people options of `filter-options` are deferred with Q6.

## Backend implemented (digitva-pt0s, 2026-10-20)

Status stays `proposed` until the owner answers the open questions. The shared
service (`app/services/case_list_service.py`) and `GET /api/v1/cases` and
`/cases/filter-options` exist (`docs/current-state/api-v1.md`, "Case list").
Not built: the Expo `CaseListScreen` (digitva-kzyp stage 4). **Stage 5 implemented:** `GET /api/v1/cases/export.csv` (`docs/current-state/api-v1.md`, "Case list"), with the registration-number exception above.
The registration-number row fields and filters are built (stages 2 and 3 backend):
`identifiers` on every row, values per the per-row `can_identifiers` test, `can_edit_identifiers`,
the has / missing filter and the exact number search. Defaults applied, **owner-pending unless marked decided**:

1. Names and PII (**updated by owner decision 2026-10-26, `digitva-ewa5`**; see
   [Access Control Model](access-control-model.md), "The Three-Tier Mental
   Model & PII Boundary"):
   - **Inside the health system (Tier 3 — All PII):** **In-charge**, unit-scoped
     `data_manager`, `interview_supervisor`, `interviewer`, `death_reporter`
     (own registrations), and **in-system `coder` / `reviewer`** (whether
     coding within-tree on their home unit or cross-tree on sibling health
     units, or in a self-coding project) see PII (deceased name, unit, and
     registration numbers per role rules) across their granted scope.
   - **Outside the health system (Tier 1 Project level & Tier 2 Mentoring
     Institution — All Non-PII):** `project_pi`, project-scoped `data_manager`,
     `site_pi` (Site PI, site-based projects only), mentoring/external `coder`,
     `reviewer`, `coding_tester`, and `collaborator` **do not see PII** (names,
     staff identity, GPS and registration number values are omitted). If an
     external person exceptionally requires PII access, they are placed in
     Tier 3 and granted `data_manager` at the District (`org_unit`) level.
   - Admin remains a PII holder (owner, 2026-10-21) with no scope bypass.
2. Coders and reviewers see `unique_id`, age/sex, dates and status; no name,
   no `org_unit_id`/`unit_name`. Collaborators, PIs and data managers see the unit.
3. `scheduled`, `not_reachable` and `paused` all map to `interview_pending`;
   the register state stays in `register_state` and the `state` filter.
4. No separate VA Review preset; presets are `deaths`, `interview`, `coding`,
   `supervision`.
5. No free-text search (no `q` parameter).
6. Person filters (and the `people` part of `filter-options`) are deferred and
   not built (Q6, Q7). Reporter, interviewer and coder names in rows follow
   staff-identity visibility.
7. A sites-mode project's unit column carries the site name (`unit_name`).
8. Also decided here: `draft_identity` counts as `interview_in_progress`; a
   `submitted` case with no workflow row is `submitted_awaiting_coding`;
   `consent_refused` is `refused`; `reviewer_coding_in_progress` is
   `in_coding`; `counts` include duplicate and cancelled in every preset;
   date filters are UTC days (the client's "last 30 days" is a local date);
   admin reaches only cases with a submission (no admin bypass in the interviewer
   and supervision rules).
9. `created_at` is the report time only for `source = 'register'`; rows carry
   `source` and `reported_at` (register cases only). See "Row contract".
10. `counts` and `tiles` are computed on the first page only (no `cursor`);
   a reply to a request with a `cursor` omits both keys, because they are
   sequential scans (`docs/kb/case-list-query-plans.md`).
11. Two different metrics: Home "Deaths I registered" counts
   `registered_by = me` and `source = 'register'`; this list's Deaths preset
   counts the caller's whole scope across every source. Home's query is
   untouched; the two numbers are not expected to match.
12. Native-token rule (2026-11-23, `digitva-hftq`): under bearer (device)
   credentials `supervised_case_condition` counts only explicit
   `interview_supervisor` grants. A client must not show the supervisor view
   from browser roles (In-charge, PI, data manager) when the token is native.

## Rollout

- No schema change expected for the list. Existing indexes on
  `va_death_register` (`date_of_death`, `created_at`, `updated_at`,
  `next_visit_at`, `org_unit_id`, `registered_by`, `project_status`) cover
  the filters and tiles.
- Possible additions, only if the plan shows scans: an index for the
  workflow join (`va_sid`) and for coder/interviewer filters. Any such index
  ships with an additive migration; check `flask db heads` before and after.
- Order: this baseline, then `list_cases` and the API with scope tests, then
  the Expo `CaseListScreen` and navigation, then the CSV export. Update
  `docs/current-state/api-v1.md` and `expo-client.md` with the
  implementation, and `docs/policy/expo-client.md` "Role home" for the new
  navigation.
- Tests: scope per role (assert the subject is present, then that the
  out-of-scope row is absent); a user reaching one row through two
  predicates gets the wider fields; empty scope returns `[]` with 200; field
  omission per role; each filter; combined status equal in rows and counts;
  Supervision tiles and default sort; duplicates and cancelled present in
  Supervision and absent elsewhere; cursor continuity; export parity with
  the list; query count constant in page size; `GET /intake/deaths`
  unchanged.
