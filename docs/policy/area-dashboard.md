---
title: Area Dashboard Policy
doc_type: policy
status: draft
owner: engineering
last_updated: 2026-11-30
---

# Area Dashboard Policy

## Purpose

Every person working on a project (interviewer, coder, reviewer, site PI,
data manager, project PI, collaborator) sees how collection and coding are
going in the part of the project they hold a grant for: a district user
their district, a PHC user their PHC, a project-level user the whole
project. The same page opened at the project root is the project's
operational dashboard for project PIs and data managers; there is no
separate project dashboard build. Bead `digitva-stc`.

## Who sees it

- **Menu and Home entry: oversight roles only** (owner, 2026-11-04,
  `.tasks/statistics-operational-dashboards.md`): `data_manager`, `site_pi`,
  `project_pi`, `interview_supervisor`, `collaborator`, `collaborator_pii`
  and `admin`. Interviewers, coders and reviewers follow their own work in
  Collection (`/collection?tab=deaths`), Coding (`/coding?tab=history`) and
  Reviewing, not here.
- **The API still admits any grant**: any user with at least one active
  grant, of any role, on an active project gets their area's counts. A user
  with no grant sees an empty page, not an error. The page and API require
  only a signed-in session, not a role: a role list would refuse users with
  no grant instead of showing them an empty page.
- District offices through their usual roles at the district unit (data
  manager, collaborator with or without personal data, site PI); mentoring
  institute staff through their mentor-role unit grants, `collaborator`
  included for a mentor who should see counts without names
  ([Organization Model](organization-model.md), "Mentoring institutes").
- `admin` sees every project whole.

## Scope

Resolved per project, as a union over all of the user's roles. A project
"has a tree" when it has an active organization level
(`org_grant_service.projects_with_org_tree`), the same test authorization
uses; the reach is `authz.reachable_unit_ids`:

- A project-scoped or project-site-scoped grant on an **organization** project
  gives the whole tree. The automatic `O###` site is the project
  (`organization-model.md`), so a site grant there is project-wide
  (a project or pair grant in `authz.ResolvedGrants`).
- Otherwise the subtrees of the user's org-unit grants
  (`authz.reachable_unit_ids`), the same viewing scope `authz.can(VIEW)`
  gives each role.
- A **sites-mode** project (no tree) is shown per site: every site for a
  project grant, the granted sites for site grants.

Viewing scope, never coding scope: an area count never implies the right to
code or open a case there.

## What it shows

Counts, plus read-only case tables (owner, 2026-11-04). The tables are
`GET /api/v1/cases` ([Case List Views](case-list-views.md)) with its presets
`deaths`, `interview` and `coding`; the area API itself carries no case rows
and no subject data.

- **Deceased name** only where `should_redact_pii` does not redact the
  viewer, per the case list's existing `can_name` rules; otherwise the field
  is absent (not blank, not pseudonymised).
- **Staff names** (reported by, interviewer, coder) only under the case
  list's staff-identity gate (`can_staff`: personal-data access plus admin,
  a supervising role or the data-manager lens).
- **Collaborators** (`collaborator`, `collaborator_pii`, mentors) reach the
  register rows in their grant area read-only, pending deaths included, so
  they can see how many interviews are pending. This reach gives no
  interview, edit or registration-number rights; names only for
  `collaborator_pii`.
- **Overdue** (thresholds fixed in code, `OVERDUE_INTERVIEW_DAYS = 60`,
  `OVERDUE_CODING_DAYS = 15`, sent to the client as `thresholds`): a death
  not yet interviewed (reported, interview pending or in progress) more than
  60 days after its date of death, or after the date reported when the date
  of death is missing; an interview not yet coded (awaiting coding or in
  coding) more than 15 days after its submission date. "Today" and the days
  counted are on the project clock (owner, 2026-11-08, `digitva-at68`; see
  "Project clock" below). Shown as a fill plus text, never colour alone.
- **Deaths statuses**: Pending, Interviewed, Coded, Refused, Not codeable,
  each its own chip; duplicates and cancelled cases are hidden.
- Rows open the existing case page only where the viewer's role already
  admits them; viewing scope never implies coding scope. The CSV stays
  aggregates only: no case-level export from this page.
- **Filters (2026-11-04)**: Project is the shared Project control top right
  (several projects allowed). A Filters button on the tab line opens Period,
  Area (one project only; every unit in the user's area, leaf units included)
  and the tab's filters (Deaths: Source, Overdue; Interviews and Codings:
  Overdue). Project is not part of that flyout, its count or its chips, and
  Clear all does not reset it. A case row shows View when it carries
  `can_open` and `va_sid` and the user has the Data screen's access (data
  manager or admin: the data management view; a viewer: the area case view).

Staff names otherwise only in the per-staff view below, to viewers allowed
staff identity.
A count links to the screen the user's role already has for that work, only
when the user holds that role on the project and that screen admits them
(`digitva-stc.3`):

- data manager (and admin): the data manager dashboard, filtered to the
  project, and to the site, unit or period start where the count is exactly
  that filter;
- coder: the coding dashboard, from the awaiting-coding count;
- interviewer: web intake, from the submitted count.

No link otherwise. Links carry project, site and unit codes and a date
only, never
subject or staff data. Collaborators also reach the data manager dashboard
and get the data manager's links (owner, 2026-10-09). The link test is the role on the
project, not that role's reach: a data manager on one site of a project the
user sees whole through another role gets a link whose landing page shows
only their site. The target screen enforces its own scope, so this can
show a smaller number, never more data.

Retired submissions, confirmed duplicates and inactive project-sites are
left out of every count, as on the data manager dashboard.

**Simplified for district offices and mentoring institutions** (owner,
2026-10-22, `digitva-qfh8`). The page is one card for the selected area, one
table of that area's child units, the drill-down and the links. Cut, as not
decision-useful to a district officer or a mentor: the coding-progress tiles
and the Site PI KPI tiles (open to review, reviewer finalized, final COD by
coder and by reviewer, changed in ODK after coding: these stay on the data
manager dashboard and the Site PI page), the submitted last 7 and 30 days
columns (the period filter replaces them), web interviews in progress
(replaced by interviews pending), the in coding, in review, coded (coder
finalized) and other columns, and the per-coder throughput table of the
staff view (the data manager's coder statistics keep it). SmartVA run
counts, data-quality flags and sync-run status were never on this page and
are not added.

The page opens at the user's grant roots and drills down one level at a time
(the selected unit's direct children, with a breadcrumb back up). Each row
is the unit's whole subtree, counted once. A user whose scope is a single unit
with children (a district data manager on the district unit) opens that unit at
once, so the first level shows the units below it; the breadcrumb then starts
at that unit, with no "All areas" step that would only reopen it
(`digitva-7amd.17`, owner acceptance 2026-10-29).

### Project clock

Owner, 2026-11-08 (`digitva-at68`), as for every other dashboard
([Project Clock and Gates](project-clock-and-gates.md)): the last 7 and 30
days (today included, by the case's registration day), the interviews waiting
over 7 and 30 days, and the overdue interview and coding rules take their days
on the case's project clock, not the server's UTC date. The same rules serve
the case list's overdue filter and the data manager outcome KPIs, so they
agree. The submission day in the analytics snapshot, and so the COD snapshot's
`submission_date`, has been on the project clock since `d8a4c6e2f1b3`.

### Period

One filter, *Last 30 days*, *Last 90 days*, *Last 12 months* or *All time*
(the default, which keeps the page's earlier meaning). It applies to deaths
reported (by registration date, `created_at`), submitted (by submission
date) and causes of death (by date of death: the case register's date of
death when the submission has a case, else the submission date, since ODK
submissions synced before cases existed have no register row). The backlog
columns are current state and never filtered: interviews pending, awaiting
coding, not codeable, SmartVA failed, final COD and visit notes.

### Table columns

- **Deaths reported**: death-register cases (`VaDeathRegister`, every
  source) registered in the period, live, and also those of the last 7 days
  (the API and CSV carry the last 30 days too, `digitva-yeg3.27`). Confirmed
  duplicates and cancelled cases are left out. An unrouted case counts in
  the Unrouted row. No link: no data manager filter selects death-register
  cases.
- **Interviews pending**: open cases (registered, scheduled, in progress,
  paused, not reachable), live, with how many have waited **over 7 days**
  and **over 30 days** since registration.
- **Overdue interview** and **overdue coding** (`overdue_interview`,
  `overdue_coding`): the overdue definitions above, live and never
  period-filtered, on the card and every row, in the JSON and the CSV.
  Overdue coding also counts the submissions with no register row
  (2026-11-04; retired submissions and inactive project-sites out), as the
  case list's `unregistered=1` rows. The Statistics page no longer reads
  these numbers: its Overview and Projects stage and overdue numbers come
  from `GET /api/v1/cases/stage-counts` (case-list-views.md, "Stage
  counts"), so they equal its tables; the Flask dashboards keep these.
- **Inactive project-sites (one rule, owner 2026-11-04):** every Statistics
  number and table leaves out a project-site that is not active in
  `va_project_sites`, register rows and submissions alike (the case list's
  `unregistered=1` rule). Supervision and the phones still list such a
  site's cases, so they can be resolved.
- **Submitted**: submissions received in the period (web and ODK alike,
  from the hourly snapshot).
- **Awaiting coding**: screening, attachment sync, SmartVA pending or ready
  (the `awaiting_coding` bucket of `coding_bucket`, snapshot).
- **Final COD**: submissions whose final cause of death holds authority
  ([Final COD Authority](final-cod-authority.md)), live.
- **Not codeable**: marked not codeable by a coder or data manager, or
  consent refused (the `not_codeable` bucket, snapshot).
- **SmartVA failed**: submissions whose active SmartVA result has outcome
  `failed`, live. These need a data manager to rerun or code without SmartVA.
- **Visit notes** (owner, 2026-10-09; built `digitva-96a7`): the nameless
  refusals that carry a visit note ([Web Intake Policy](web-intake.md),
  "Visit note"), live. For a viewer with the data manager's link the count
  links to the record list filtered to them (`visit_note=1` with `org_unit`,
  the subtree, or `site`; the list still applies the viewer's own scope),
  where each record shows its note, minus address and remarks for a viewer
  `should_redact_pii` redacts. The Unrouted row is a count without a link.

**One coded definition.** The table and card show only *Final COD* (the
authority definition). The two-definition layout of 2026-10-09 (a
"Coded (coder finalized)" column beside "Final COD") is superseded by the
2026-10-22 simplification: one number for "coded", so the two can no longer
disagree on the page.

**Unrouted submissions** (no org unit) fall outside every subtree, so child
rows do not sum to the project total. Users with a project-wide scope see an
"Unrouted" row at the project root so the totals reconcile. The row is left out
when every count in it is zero.

### Area card

Above the table, for the selected area: the selected unit's subtree; at the
root the union of the user's grant roots (the whole project, unrouted
included, for a project-wide scope); in sites mode the in-scope sites or the
selected site. It shows the table's numbers for that whole area (not the sum
of the child rows, which leaves out cases on the selected unit itself), and:

- **Median days from death to interview**: the case register's date of
  death to the submission date, over submissions that have a case with a
  date of death; all time.
- **Median days from interview to final COD**: submission time to the time
  the final COD took authority (`effective_at`, else when the authority row
  was written); all time.
- **Top causes of death** (lifts the 2026-09-30 exclusion; owner,
  2026-10-22): coded submissions (a human final COD with an ICD code, the
  base of the COD bucket report) in the area and period, grouped by the
  default reporting scheme's cause groups (`WHO_2022_VA_2026`). Small-cell
  suppression: the table is **hidden when fewer than 20** submissions are
  coded in the area and period (`PERCENT_MIN_WHOLE`), and any cause with
  **fewer than 5** deaths is folded into one *Other (suppressed)* row with
  the causes beyond the top ten and codes the scheme does not map. Shares
  are of the coded total. Suppression is applied in the service, so the
  JSON and CSV never carry a small cell. Every cause row carries
  `suppressed`: `true` only on the folded row, `false` on named ones. Clients
  key on the flag, never on the English label; the Expo screen names the row
  "Other causes" itself and its caption says what the row holds (causes with
  fewer than 5 deaths, causes beyond the top ten, codes the scheme does not map).
  When the table is hidden the card says how many deaths are coded in the
  period so far; that count is the period's, by date of death, so it can
  differ from the live all-time *Final COD* tile, and the text says so.

### Expo Statistics screen

`/app/statistics` is the dashboard for signed-in users. The menu entry and the
Home "Statistics" button show for any user with at least one active grant (and
admin), the rule under "Who sees it"; `/data-management/` stays data-manager
only. The view is the URL, with the API's names: `project`, `unit` (organization
projects), `site` (sites projects), `period`. Each choice or drill pushes a
history entry, so reload and Back restore it. An unknown project or period
falls back to the first project or all time; a unit or site the server answers
404 returns to the project's top level. Sites-mode site rows open to that
site's card, causes and staff. A project whose deaths reported is 0 everywhere
(no death register) hides the "reported" stage and scales the bars on
interviews. A row's server `links` show only where the row displays that
count: the interviews link beside the row; `visit_notes` has no count on the
row and is left out. The old `GET /area/` redirects to `/app/statistics`
carrying `project`, `unit`, `site` and `period` when the export is deployed
(`export_ready`), and serves the Flask page otherwise.

### Project card

At the project root, a user whose scope is project-wide also sees the
project's offline stations. A station is an active (not revoked) enrolled
device that has been issued a station config; handsets are not stations.
The card shows how many there are, how many have never sent a bundle, the
latest bundle of the station that has waited longest, and the newest bundle
of any station. A station does not call home, so its bundles, not
`last_seen_at`, are its last contact. Counts and times only. Stations per
unit needs a unit on the device and is
deferred. The card keeps the data manager and coding links.

### CSV export

`/api/v1/area/summary?format=csv` returns the same level, scope and period
as aggregates only: one line per (section, area, measure) with the table
rows, the card and the suppressed cause rows. No person names, no
submission or case ids, no case-level rows. A cell that starts with `=`,
`+`, `-` or `@` is prefixed with `'` so a spreadsheet does not run it.

**Freshness.** Snapshot counts carry the finish time of the last recorded
snapshot refresh (hourly; an ad-hoc refresh records no run, so the time is a
lower bound); live counts say so. The two are labelled separately.

## Staff identity

An optional "By interviewer" view under the table breaks the same area down
per interviewer (`digitva-stc.2`). It is offered at a selected unit or site, and at
the project root for a project-wide scope; a unit-scoped user's root is
several areas, so it has none. The area is exactly the rows': the selected
subtree counted once, or the whole project including unrouted cases.
Confirmed duplicate cases count nowhere.

- **Interviewers**: cases registered (register-first cases, by who
  registered them), interviews started (by who opened the first interview
  on the case), interviews submitted and in progress (by the draft's
  owner), and contact attempts logged in the last 30 days.

The per-coder throughput table was removed on 2026-10-22 (see "What it
shows"); the data manager's coder daily statistics keep it.

Who sees names is decided only by `should_redact_pii`, never a per-screen
role test (`access-control-model.md`). A viewer it redacts, such as a plain
`collaborator`, gets no per-staff rows and a line saying so: not
pseudonyms. "Coder 1" with its own throughput still singles out one person
to anyone who knows the team, which is why the data manager's coder daily
statistics also drop the rows rather than rename them. The decision is the
helper's, per user: a user whose other active grant (on any active project)
unlocks personal data sees names here too, as on every other screen.

Counts are live and capped at 500 people per list; a longer list says it is
cut. No per-person case lists.

## Home KPIs

The strip at the top of the home page (owner, 2026-10-12), one row per
project in the user's area, over the same scope `/area/` uses (any grant,
viewing scope):

- **Deaths reported**: cases in the death register, every source, minus
  confirmed duplicates and cancelled cases. An interview started directly
  (no death registered first) still makes a register case and counts here
  (owner 2026-11-19, `digitva-7amd.17`).
- **Interviews done**: total VA submissions in scope, as `/area/` shows them.
- **Coded**: submissions with a final COD.
- **Interviews %** and **Coded %**: each as a percentage of deaths reported,
  integers rounded half up. Null when deaths reported is under 20 or smaller
  than the count (a share of a small or non-covering denominator misleads).
  Clients print the value as sent and never sum projects into a percentage.

Totals only, no unit or site rows, and no names. Each grant's root units
(or, in sites mode, the active sites in scope) are summed; the unrouted
bucket counts for a project-wide scope. Cached per user for 60 seconds. A grant added or revoked shows in the strip within that minute; the strip carries counts and project names only, so this window is accepted rather than clearing the cache on every grant write.

## Area summary cache

`area_summary` is cached per user, project, unit, site and period for 60
seconds, as Home KPIs are. A grant added or revoked, or a count that moves,
shows within that minute. AreaNotFound and ValueError are never cached. The
CSV download of a mentoring-institute member is computed under the export
projection (only their placement-backed grants) and cached under its own key
(the projected grants' digest), so it never reuses, or replaces, the wider
on-screen summary (`digitva-yg9j`).

## Performance

One query per section for the selected level: children are joined to
submissions on ltree containment, as `get_dm_org_unit_stats_from_mv` does.
No query per unit, no scan outside the user's scope. Home KPIs run one
grouped query per measure per project, whatever the unit count.

## Not in scope yet

Data-quality measures (owner, 2026-09-30). Offline stations per unit
(needs `auth_devices.org_unit_id`). The cause-of-death distribution, out of
scope on 2026-09-30, is in the area card since 2026-10-22, suppressed as
above.
