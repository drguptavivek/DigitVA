---
title: Expo Client Hosting And Access
doc_type: current-state
status: active
owner: engineering
last_updated: 2026-12-16
---

# Expo Client Hosting And Access

The [2026-10-25 connectivity profile](expo-connectivity-profile.md) records
measured cold/warm performance, recovery checks and matched-build acceptance.

DigitVA serves the Expo web export under `/app/`. The export is read from
`mobile/digitva-collect/dist` by default; `EXPO_CLIENT_DIST` can point to the
deployment's dedicated export directory. The route serves regular files only
when they resolve inside that directory. It uses `index.html` for the known
Expo client routes and returns `404` for missing assets, unknown routes and
path traversal attempts.

The offline PHC desktop trial serves the same export from its own loopback
server. The macOS launcher opens the browser only after its server binds and
passes the launch credential in a URL fragment. The page removes the fragment
and keeps the credential in that tab's session storage for reloads. The API
checks the bearer and refuses case access while the station is locked. See
[the desktop policy](../policy/offline-phc-desktop-edition.md) for trial PIN
setup and recovery. For a direct developer launch, supply a fresh 64-digit
hex token through `DIGITVA_LAUNCH_TOKEN` and open `/app/` with that value in
the `#digitva-launch=` fragment.

## Local web HMR (opt-in, 2026-10-25)

`make dev-hmr` starts the Expo web client in a local Node 22 container with the
checkout bind-mounted for live edits. Metro listens only inside the Compose
network; `digitva_hmr_ingress` owns `http://localhost:8051` and proxies the
Expo shell, Metro assets and `/hot` websocket to it. Flask API, intake,
authentication, static and support paths remain behind that same origin, so
cookies, CSRF, passkeys and the ICD picker keep their local `localhost:8051`
origin. The existing ICD service remains available on `localhost:8382` and the
ordinary profile ingress on `localhost:8052`.

Dev passkeys need `WEBAUTHN_RP_ID=localhost` and
`WEBAUTHN_ORIGIN=http://localhost:8051`, set in `docker-compose.override.yml`:
the dev `.env` carries the production `MAIL_BASE_URL`, from which the relying
party is otherwise derived. An end-to-end passkey check drives Chromium through
Playwright with the CDP `WebAuthn.addVirtualAuthenticator` against
`localhost:8051`.

In Metro development, open the client at `/` or a route such as `/login`.
Expo Router 57 disables its configured `/app` base URL in development, so the
local ingress redirects `/app` and `/app/*` to their root-path equivalents;
production and the static export remain mounted at `/app/`.
The Expo `/admin` route stays on Metro; `/admin/` and its Flask admin console
remain on Flask. The `/api/v1/intake/` APIs and legacy `/intake/` pages also
stay on Flask, while the slashless `/intake` route stays on Metro. Flask's
public-site aliases `/vaindex` and `/index` remain on Flask; `/` is Metro's app
home.

The HMR overlay points Flask at the small
`deploy/expo-hmr/index.html` sentinel only to mark the Expo client as present;
the browser shell itself comes from Metro. `src/strings/*.json` is mounted as
`ui-strings` for the administrative bundle reader; Metro bundles client strings
from source. `GET /api/v1/ui-strings/<locale>` supplies the full pack of a
published language (bundled text with database corrections over it, plus the
WHO form labels) and retains its existing 60-second cache. Under HMR no
`form-*.json` is mounted, so the form-label namespace is empty there. A named Docker volume holds
`mobile/digitva-collect/node_modules`; the host's dependencies are not
overwritten. `make dev-hmr-stop` stops only the two HMR containers and restores
the ordinary Flask binding on port 8051. This path does not run an Expo export,
APK or Gradle build; release artifacts remain CI-built.

The owner authorized local Docker production web exports for diagnosis on
2026-10-25. Run the same cache builder and profiler against that export before
using it for network measurements; label a dirty working-tree build as local.
Published releases and APK builds still use GitHub Actions.

## Matched WHO and app builds

The web release workflow has two build jobs. `build-who` compiles the WHO package,
checks its types and entrypoint boundaries, and uploads a package archive plus
`who-build.json` and its verified compiled files. `build` downloads that exact
artifact, checks its source commit, package identity and complete file hashes,
installs it before locked `npm ci`, and verifies the installed copy again.

The app asset manifest records the WHO package version, source commit, package
archive SHA-256 and compiled-tree SHA-256 in `components.who`. CI requires this
metadata and the deferred WHO runtime group. Publish attaches both the WHO
package archive and the complete app archive under the same release tag.
The existing complete app archive remains compatible with Docker hosting; the
WHO archive is a verified build input, not an independently deployable browser
application. Its browser chunk is still emitted against the app's matched
React/Metro graph and downloaded separately on demand or in the background.

## Versioned production assets

`public/index.html` paints the saved UI theme (or system theme) before React
starts, with a static startup status. Web readiness and deferred-route loading
retain a themed canvas and visible loading status; deferred screens keep the
navigation shell. Runtime theme changes also update the document background.

The web release workflow runs `scripts/build-expo-web-cache.mjs` after the Expo
export. It generates `asset-manifest.json`, `asset-worker.js` and
`cache-register.js`, recording release, source commit, byte sizes and SHA-256
hashes. The worker verifies downloads and caches only listed `_expo`/`assets`
files whose names contain a content hash. Unversioned files remain inventory
entries but bypass the worker, so an older tab cannot serve stale bytes at a
reused URL. It never caches navigation, API responses or private form definitions.
Old exports without a manifest continue to work without this cache.

HTML and worker files revalidate; content-addressed assets receive immutable
cache headers. An update waits for old tabs to close rather than replacing a
running interview. Idle warming is sequential and requires a reported 4G
connection without a data-saving preference; unknown or slower links use only
on-demand caching. Web interview, registration and case-detail screens
use deferred imports and offer retry when a chunk download fails. Native route
imports are unchanged. CI export size and throttled-browser measurements remain
release acceptance gates; HMR timings are not production measurements.

`whoCoreRuntime.web.ts` and `web/whoRuntimeLoader.ts` resolve one asynchronous
`whoRuntimeModule` for both WHO core and web renderer. Definition compilation,
interview startup and revision reduction await it. Native keeps its existing
static runtime. Browser coding and registration use small app-owned controls;
clinical form definitions and engine behavior stay in the WHO package.

The module imports the additive WHO `/web/preloaded` entry once and aliases its
namespace as core and web. That entry reuses the canonical instrument and shared
browser renderer without the package's nested lazy instrument import. The
ordinary WHO root, `/web` and `/native` exports retain their loading behavior.
This packaging boundary prevents Metro from hoisting the otherwise shared
instrument into an initial common script; the CI marker gate verifies placement.

`web/interviewAssetCache.ts` starts optional warming only after authenticated
access includes an interview action. Registration alone does not warm assets.
The public manifest's `interviewRuntime` group lists the runtime chunk and hashed
JavaScript dependencies. The worker fetches and verifies these sequentially,
without importing or executing them. It cancels when the authenticated context
changes or the page is hidden/offline; completed chunks survive a retry. Anonymous
worker registration itself does not warm assets. Private forms and API responses
remain outside the public cache.

CI runs `scripts/profile-expo-web.mjs` against every initial HTML script (including
Metro common/runtime), reports deterministic gzip sizes and deferred chunks,
validates the manifest, and enforces the initial-byte budget. The JSON report is
included with the web artifact. A deferred filename alone does not prove the WHO
instrument stayed out of Metro's common chunk; inspect the emitted graph and
compare browser transfers before accepting a release.

The browser starts by calling `GET /api/v1/me/access`. A signed-in session
receives the user's whole access body (see [API v1](api-v1.md)) and a CSRF
token in the `X-CSRFToken` response header. An anonymous browser receives a
JSON `401` `unauthorized`, the cue to go to `/vaauth/valogin?next=/app/`
(sign out: `/vaauth/valogout`) instead of an HTML login redirect.
Access responses are never cached. Browser intake
answers remain server-side drafts, saved and submitted through the existing
`/api/v1/intake/` endpoints: death registration takes and returns
`date_of_birth_partial` (`YYYY-MM` or `YYYY`) beside `date_of_birth`, and the
server re-applies locked prefill answers on every draft save and submit,
whatever the client sends (docs/policy/web-intake.md); native offline collection continues to use
the encrypted bearer device sessions of `/api/v1/auth`.

The first UI locales are English and Hindi. Interview language drives app UI
language on start, resume and successful switches. The top-right language icon
opens project-configured questionnaire choices; unsupported UI languages fall
back to English. Login retains a language choice before an interview is opened.

The browser home (`/app/`, `src/web/WorkspaceScreen.tsx` with
`src/web/roleHome.ts` and `src/home/api.ts`) is the user's role-appropriate
Home / Dashboard (`digitva-dsj2`). Every signed-in user lands here after login
when the export is present (`VaUsers.landing_url()`, policy
`docs/policy/expo-client.md`); `landing_page` is only the fallback without it:
- For a user with no roles and no project grants yet, it renders a Welcome
  home card explaining that no project roles have been assigned yet, with
  actions for Settings / Profile, Help (`/help`), and Demo Coding when
  `demo_coding.available` is true.
- Home's role blocks (`roleBlocks`) appear in a fixed order, not by backlog:
  Interviews, Supervision, Coding, Review, Data management, then Death reporter
  (a phone shows the first as the card and the rest as one-line rows). The More
  menu holds no Website or Data management entry; Home's Open data management
  card and quick action are the ways in, and "Open web version" stays in the
  account menu.
- Single-choice pickers share `src/ui/Select.tsx` (field button, capped
  scrolling list, optional search). The menu opens at the field: below it, or
  above it when there is more room above, clamped to the screen. On the case
  filters the field scrolls up first (ec9503bd5). The bottom sheet was removed
  (c7cd883bb, digitva-329t). Select re-anchors an open menu to the space left
  above the keyboard (flipping above the field or shrinking), on native only;
  the menu stays hidden until its anchor is measured. Listeners live only while
  the menu is open.
- Standalone profile Country is a SmartVA country dropdown that saves the code
  and shows the name. Old profiles with a free-text country name are mapped to
  the SmartVA code (India → IND) on open and before SmartVA runs.
- Org units show on two lines, never with level names: the unit name, then
  its ancestors (nearest parent first, joined " < ") in smaller muted text;
  roots have no second line. `src/ui/orgUnitLabel.ts` (`orgUnitChains`)
  derives name and trail by path within one project, skipping placeholders and
  unknown ancestors. `Select` options take an optional `detail` line (searched
  too, so a district finds its units; the closed field shows "Name · detail").
  `src/ui/OrgUnitSelect.tsx` wraps `Select` with it (value an `org_unit_id`,
  or a caller's key via `choices`) for Add a death and the Direct interview
  place. Advanced filters (One unit) keep unit-name values and show the trail
  as the detail. On the phone the site/unit sheets (worklist, Register a
  death) keep `ChoiceSheet` (rows take a `detail`) and get the trail through
  `sitePicker`'s `chainLookup`; the Register field shows it muted after the name.
- The web Add a Death form (new death only) picks its place like the phone's
  Register: one "Site and unit" `Select` (`chooseSite`, placeholder "Choose a
  unit") built by `src/web/placeOptions.ts` from `registrationTargets`
  (`src/registrationTargets.ts`, shared with the phone: no tree gives one
  target per site, a tree one per active selectable unit). In a tree project a
  unit is required and none is preselected; only one choice is taken at once.
  A pick sets project, site and unit together; the detail adds the site when a
  unit sits under several sites and the project when choices span projects.
  The title-row Project still narrows the choices.
- The web Add a Death form (new death and edit) follows the phone's Register
  a death layout: section cards Deceased, Place, Identifiers (only with
  identifier types, a load failure or inactive stored numbers), Informant and
  Notes, in that order, with the phone's field order inside them. The text
  fields, their groups and the `ChoiceList` live in
  `src/registrationFormLayout.tsx` (web-safe, shared with the phone, which
  re-exports them); the web draws only its own six text fields from them. As
  on the phone, informant details (`INFORMANT_PII_FIELDS`, address included)
  sit in Informant, so Place holds Site and unit and Capture location. Sex
  and date-of-birth precision are stacked choice lists. Fields inside the
  white cards take the phone's hairline edge (`edge` on
  `RegistrationFieldControl`, passed to the web WHO Text and Integer controls,
  `MultilineInput` and `PhoneField`). The "Required" word
  hides once the field's error shows, except on Site and unit, which keeps
  it. The error Notice, the age-confirmation warning and Save, Save and start
  interview, Cancel follow the last card.
- For a user with roles or project grants, it fetches `GET /api/v1/me/activity`
  and displays:
  1. Overall personal activity counts (forms filled / submitted interviews,
     drafts in progress, deaths reported, forms coded, and forms reviewed).
  2. Role-appropriate quick action buttons for every capability the user holds
     (Fill VA `/collection`, Report a death `/death-registration`, Reported
     deaths `/death-registration?view=mine`, Code VA `/coding`, Review VA
     `/reviewing`, Organization `/organization`,
     People and roles `/people-roles`, Area `/area/`, Data management
     `/data-management/`, VA Dashboard `/sitepi/`, Admin `/admin/`).
  3. One card per project in `access.projects` listing the user's roles and
     unit/site scopes in that project, per-project personal activity counts,
     and direct per-project action buttons.
- Users also switch screens through the `WebShell` navigation, gated by role.
  More lists **Users** `/users` (digitva-75wn) for an admin, project PI or
  data manager (the In-charge included): the people in their scope with
  contacts, roles, account and app-enrolment status, an Activity panel loaded
  on open and an Issue enrolment code dialog (code and QR shown once, or
  emailed), over `GET /api/v1/users` (api-v1.md, "Users").
  An admin also gets two views there (digitva-cgmc, `src/web/UsersAdminTools.tsx`):
  **Grant access**, the grant grid (choose a project; created-date, name or
  email, role and status filters; a table at 768px and wider, cards below;
  per row the unit, six role boxes, status, app enrolment, enrolment code and
  Edit/Save, with the account's grants at other units shown read only), and
  **Upload accounts** (template download, choose a CSV or XLSX, preview every
  row, then create the new ones). The file is sent as base64 in JSON, since the
  shared requester sends JSON only.
  Coding and reviewing queues open on `last_project_id` from `/coding/projects`
  and `/reviewing/projects` unless a `?project=` query is passed. The queues
  take the project from the shared Project control (below) on their top line;
  `project=<id|all>` stays in the URL with its default chain, and a project
  change pushes a history entry (`queueUrlStep`, `src/workspace/viewState.ts`),
  so Back and Forward follow it.
  Both queues (`src/workspace/QueueScreen.tsx`, web and phone) offer one
  "Site and unit" `Select` (`chooseSite`, first choice "All
  areas") in the Sort and filter panel (below), built by `queuePlaceOptions` (`src/web/placeOptions.ts`) from the
  `accessProjects` prop: `/me/access` `actions.code` (Code) or
  `actions.review` (Review), limited to the queue's projects. Project-wide
  reach offers every listed site (no tree) or every active selectable unit
  (tree); site reach offers those sites, tree or not; unit reach the active
  selectable units under a reached unit (lineage as the detail). Never a place
  outside the reach. A malformed reach is dropped by `parseAccessSummary` (no
  field), never thrown. The web passes `bootstrap.access.projects`; the phone
  route (`src/nativeRoutes/plusWorkspace.tsx`) takes `accessSummaryForDisplay`
  (`src/auth.ts`): the summary this app run last published, else one read
  without publishing (no stored capability, digest or listener changes);
  offline with none held, no field. Training queues pass none. A choice sends
  `site_id` or `org_unit_id` (and, on All projects, the place's `project_id`)
  on the available and history pages and on the stats call (the tiles count the
  place; without one the stats call is unchanged), resets to page one, and is
  not kept in the URL; a project change drops it. No count-driven tab switch
  runs while a place is chosen. Random-only coding hides the field and sends
  neither, and the random allocation request never carries it. A place-filtered coder history load never reads, writes or
  clears the phone's history cache, and a network failure never clears it. The page-local area chips ("Within
  Area", "All", per-site) are gone.
  Sort and filter (owner 2026-11-27; docs/policy/case-list-views.md "Code and
  Review queue sort and filter"): under the tabs the web shows a search box
  ("Search case ID or interviewer") and one Filters button (icon and count;
  an applied sort counts as one; no separate Sort button, owner 2026-11-30), then the applied filters as removable
  chips with Clear all, and "3 of 14 cases"; the phone shows the search, a
  Filters icon with its count badge, quick chips Female, Male, Neonate, Child,
  Adult, and one summary line (place · result · sort). Both open one panel
  (`QueueFilterPanel`, `src/workspace/queueFilters.tsx`, on the shared
  `FilterPanel`: a right side panel from 768 px, a bottom sheet narrower):
  Sort by, Project (the global picker itself; a change clears Site and unit),
  Site and unit, Workflow state (only My coded cases and Available to review;
  a state the shown tab does not accept is dropped on a tab change), Sex, Age
  group, Language (the user's `languages.mine`, up to 50 selections; "Any
  language" clears the extra filter so the list uses its usual rules). A user with none sees "No
  languages configured" and "Choose languages", which opens
  `onEditLanguages`, as the languages line does, and `language` is never
  sent. The remaining sections are Interviewed between and Interviewer (web only, projects with
  `pii_visible`). Edits are a draft until "Show N cases" (N: the draft's
  `total` from a one-row request 300 ms after the last edit); chips and Clear
  all apply at once, and Clear all keeps the project. Every choice is a server
  parameter (`QueueFilterParams` in `src/workspace/api.ts`: `sort`, repeated
  `state`, `sex`, repeated `age_group` and `language`, `interviewed_from`,
  `interviewed_to`, `interviewer`, `q`; the search 300 ms after typing); none
  filters loaded rows, and any change returns to page one. With filters on, a
  one-row unfiltered request gives the "of 14". The badge counts the chips
  and an applied sort. The project does not count. The web screen cache's page key
  (`screenKey`, `src/web/screenCache.ts`) holds the place and the canonical
  filter string with every other part, so a revisit never seeds another
  filter's rows; a refused or failed refetch still drops its entry. A filtered
  coder history page is never written to, read from or cleared in the phone's
  history cache. The client-side sex chips are gone; "Recodeable only" is a
  server filter on My coded cases (`recodeable=1`, the Recode button's rule).
  A return to the app or the browser tab keeps the tab, page and filters and
  shows the last page from the screen cache while it reloads (digitva-1xof); a
  hidden browser tab keeps its rows, and the phone drops them on background so
  the app switcher shows none. A conflict or the Refresh icon still goes back to
  Available, page one.
  Queue layout (owner 2026-11-27, both queues, web and phone): no summary line
  beside the page title and no card title on Coding (the refresh icon keeps the
  card's top right). Count tiles: Coding "Random pool", "Ready to pick",
  "Coded" (and "Not codeable"); Review "Available to review", "Pending coding"
  (`pending_coding`; "In scope" from an older server), "Reviewed by me". "Ready
  to pick" / "Available to review" and "Coded" / "Reviewed by me" are buttons
  that do what the Available / history segment does (same handler, selected
  with it); the others are plain counts. Both queues show "Your languages ✎"
  (Review reads `languages.mine` from `/reviewing/stats`). The Previous / Page
  N / Next row shows only past page one or when a next page exists. Every case
  card is one component (`QueueCaseCard`, the same rows on web and phone):
  1. the title (the deceased's name when the item carries one, else the case
     case number label from `src/caseNumbers.ts`: `PROJECT-######`, then ` [CODE-NNN]` for a phone alias and `/n` from the second interview on, e.g. `XMP001-000123/2 [K4821-003]`; an ODK id as given) with the
     language pill (accent) and a grey last-action pill: Coding Available
     "Interviewed"; Review Available "Coded" / "Recoded"; Coding history
     "Coded" / "Recoded" / "Not codeable"; Review history "Reviewed";
  2. the place line: the case id (only under a name), the unit name (tree) or
     site name (no codes; a placeholder site hidden), and the project nickname
     on All projects; each part on one line, wrapping only between parts.
     Without personal-data access in the project the server sends none of the
     three and the project offers no "Site and unit" choice (`pii_visible`
     false on `/me/access`), so a non-PII card has no place line;
  3. the dates line, dd-mmm-yyyy (`formatCardDate`), each pair only where its
     value exists: Died, Interviewed, Coded (first final), Recoded (latest,
     when recoded), then Not codeable or Reviewed. A `death_date_year_only`
     item shows "Died: <year>"; no server sends that flag yet (no reliable
     marker of a year-only date is stored);
  4. pills: age with its unit (`cardAge`: days under a month, whole months
     under a year, else years), sex, interviewer (absent when the server nulls
     it), and on the phone's coding history "Sync: Pending / Failed / Done"
     from `server_status` (Failed is the dark neutral; the details chip and
     refusal text stay);
  5. one row of buttons: "Code case"; "View case", "Recode case" (only while
     recodeable) and the copy icon; "Review case"; "View case" and the copy
     icon (`reviewedCaseSupportText`).
  Owner 2026-11-27 follow-ups: the "Your languages" line shows the first three
  names, then "+N more" and the edit mark, which opens the full list; language
  filter chips wrap. The Filters button always carries the filter icon (icon
  and "Filters · N" on wide web, icon only on the phone). Sort labels name the
  field ("Age: youngest first", "Age: oldest first"). On wide screens the card
  buttons are right-aligned with a minimum width of 160 px (full width on the
  phone); the project picker has a fixed width and ellipsises a long name (full
  width on the phone). Every case card on every screen (Code, Review,
  Interviews, Reported deaths) carries the copy icon, so anyone can paste the
  case details to the central team. Reviewers have no Pending coding list (the
  tile is a count) and no re-review window; random-only coding has no Available
  tab.
  No Form chip, status or Recodeable pill, recode-deadline line, or separate
  date chips. Pills are grey or accent only. The web title row keeps the page
  title on one line (`Screen keepTitleWhole`): the project switcher shrinks first.

Interview supervisors (and data managers) work in the Deaths tab
(`/death-registration`, digitva-a5jf): with supervision scope
(`SUPERVISION_ROLES`) the screen shows `SupervisionPanel`
(`src/web/SupervisionPanel.tsx`) under `?view=mine&preset=supervision`, and a
"Needs my attention / All deaths" switch when they also have deaths of their
own (plain Deaths keeps its default; a supervisor with none gets the panel and
no switch). The panel has four tiles that are also filters (Needs my decision,
the default, Overdue revisits, Stuck (30 days), Total in scope; attention
tiles page oldest first), the state and visit-note chips, confirm or reject a
flag, mark duplicate, cancel, reopen, and a case detail with the visit note
(redacted per viewer), possible duplicates, Choose interview and Reopen for
revision (not for ODK cases). `/supervision` (`app/supervision.tsx`) only
redirects to that preset, and there is no Supervision menu entry; Home's
supervisor block opens it ("Needs my decision"). Server refusals are shown by
error code through `t()`. Browser session only: device tokens carry no
supervisory powers.

The VA interview screen `/collection` (`src/web/CollectionScreen.tsx`) has
two actions and an icon-only Refresh: Record death (`/death-registration`,
shown for `death_register` or `both` sites) and Direct VA interview (shown for
`direct` or `both` sites). Direct VA interview opens an inline panel
(`src/web/DirectInterviewPanel.tsx`) with one searchable "Site and unit" dropdown
(`chooseSite`). The title-row Project is the only project choice; under All projects the
options name their project, as on Add a Death. The places are `registrationTargets` of
the `direct`/`both` intake entries (a site without a unit tree, otherwise one per active
selectable unit, with its lineage) rendered by `placeOptions`. A single option is picked
automatically; Start interview opens
`/interview` with the project, site and, when known, unit.

An interview linked to a reported death shows a case strip
(`src/web/InterviewCaseStrip.tsx`): name, age, sex and date of death from the draft's
prefill, as plain text; no informant or address, and none for a direct interview.
On `/interview` the blue header bar, the help guide, the title row with the language
switch and Back to collection all scroll away with the form (the screen renders
`AppHeaderBar` non-sticky as the first row of its scroller via `WebShell` `lead`);
only the case strip stays pinned at the top of the viewport, with the form's sticky
section progress below it. Every other route keeps the sticky root header.
The form's Back, Save draft, Preview, Next are one row of four equal-width buttons (package testID `form-footer`), sticky above the phone bottom tabs below 768px and in flow at the card's end from 768px; the package's "More sections appear as you answer" note is blanked via `uiTranslations`.
While the open interview has changes not yet acknowledged by the server, one navigation guard (`src/web/navigationGuard.ts`) holds the left menu, phone bottom bar and More sheet, header logo, Profile, Sign out, Back to collection, router back and tab close/reload behind a "Leave this interview?" alertdialog (Stay, Save and leave, Leave without saving); new-tab links (Help) are not held. Answers are not saved on every change: the browser interview saves on section navigation (Next, Previous, a Sections jump), every 20 s, and when the page is hidden or closed (`visibilitychange` hidden, `pagehide`, `beforeunload`), and before submit, a language switch, leaving and sign-out (`digitva-jrm5`, docs/policy/web-intake.md "Browser autosave"). The dialog therefore opens while answers changed since the last acknowledged save, or after a save failed, and its body says which; a save of older answers settling late does not clear newer pending ones.

Saves are latest-wins at both ends. The WHO form's `saveDraft` keeps at most one save in flight and one waiting; every caller after the one in flight shares the waiting save, which reads the answers when it starts, so a burst of changes costs at most two store writes and navigation (Next and Previous alike) never waits for a save. `ServerDraftStore` is a single writer with no debounce: a save is sent at once (same-tick saves share one write), one made while a write is out waits in `pending` and goes when it ends, and its promise settles only when the server acknowledged a write that includes it, so "Draft saved" and the case strip's "Saved HH:MM" keep meaning the server has it. A write with no answer section and no metadata change (locale, translation version, definition pin, workflow timeline) is not sent: a section move alone sends nothing and `current_section` goes with the next real write. A language switch's two saves go through `flush` and wait on no timer (`digitva-t382`). The phone keeps `autoSaveDraftOnChange` (it saves to its local SQLite store).
A save the server refuses (any 4xx but 401, `csrf_failed`, 408 and 429; for example 400 `invalid_request`, 409 `draft_stale` or a closed draft, 422) holds autosave (`ServerDraftStore.isSaveHeld`): the form's 20 s interval stops, later changes are kept on the page and in this tab's sessionStorage and send nothing, and the screen shows the server's reason with a Try saving again button (`retrySave`, one request). Before this hold one refused save was resent every 20 s for as long as the tab stayed open. A held 409 `draft_stale` shows who changed the draft, where and when from the refusal's `last_change` (`draftChangeText`: "You changed this interview on your phone at …") with Keep the newer version (`keepNewerVersion`, then reload) and Use my answers (`useMyAnswers`, a `PATCH` with `overwrite: true` based on the refusal's `updated_at`); over a consent refusal only the first. On load, answers this tab kept on an older version are offered the same way before the form opens (`overtakenAnswers`, `useOvertakenAnswers`, `discardOvertakenAnswers`) instead of being dropped; a refusal, or a server reply without `last_change`, still drops them (docs/policy/web-intake.md, "Stale browser saves"). A refusal or sign-out also rejects every save waiting behind the refused write (`digitva-96wi`), so nothing hangs on a write that will not come. A 5xx, network failure or malformed reply is not held: every waiting save is rejected, only the latest answers are kept, and the store resends them after 2, 4, 8 s and so on (at most 60 s), or at once on the browser's `online` event; a save with new answers or a flush replaces the wait, a save of the same answers (the 20 s interval) does not, and a success resets it. The screen calls `dispose()` when it lets a store go, which stops retries but not a flush already asked for. The server logs each refused draft save or submit as `intake draft write refused` with the code and the check that refused it (`function:line`), never the message or answers.
The form's audio, image and file questions get their platform from
`src/web/interviewAttachments.ts`, which builds the Flask page's encrypted buffer,
uploader and platform (`app/static/js/intake/attachment_buffer.js`,
`attachment_platform.js`, imported as they are; `metro.config.js` adds that folder
to Metro's `watchFolders`) for the signed-in user and the server draft. Uploads go
through `requestJson` (current CSRF token, training scope, station launch token). The
shared client is `src/api.ts` (transport, CSRF, cookies, timeouts); its types and
parsers and the intake, station and mentor calls live in `src/api/` and are
re-exported by `src/api.ts`, the only module that may import them
(`__tests__/api-entry-point.test.ts`, digitva-r8nh.20).
Submit sends the buffer first and stops with a count while files of the draft wait;
`409 attachments_pending` gets the same message. Waiting, dropped, held (with
Delete from this device) and expiring files show above the form. Not for a
revision, and not when the browser lacks IndexedDB or WebCrypto (a note says so).
Sign out (`logout` in `src/AppState.web.tsx`) warns when the user's files are still
unsent, then deletes the whole buffer; each sign-in deletes other users' files
(`src/web/attachmentBufferSession.ts`, loaded on demand).
Policy: `docs/policy/web-intake.md`, "Attachments". The `/app/` pages allow `blob:`
in `img-src` and `media-src` (`app/routes/expo_client.py`).

Under the toolbar two tabs, My interviews and Reported deaths, carry their
counts (Reported deaths sums the worklist's per-state `counts`); the chosen tab
is kept in `?tab=interviews|deaths`, and without it the screen opens on My
interviews when the user has drafts in progress, else Reported deaths. My
interviews lists the caller's open drafts (Resume) and submitted interviews
(Revise) on the shared case card below.

Reported deaths is one shared list (`src/web/DeathsList.tsx`,
[Case List Views](../policy/case-list-views.md)), also shown by the Deaths
screen `/death-registration?view=mine` with a Register a death button above
it. It reads `GET /intake/cases` (the interviewer scope plus the deaths a
`death_reporter` registered in its reach; rows reached only as reporter have
`can_interview: false`). One primary action per card (Code now, else Resume,
Start interview, Edit, View); Start, Resume and View need `can_interview`.

Case cards. Both tabs render one card, `CaseCard` in `src/ui/CaseCard.tsx`
(re-exported by `src/web/DeathsList.tsx`; the phone Interviews list uses it with
`idBelowTitle`, the ID as a muted second line).
Line 1: the name (the ID when there is no name), age (`51 y`), sex and the
status badges (text, never colour alone). Line 2: `Died:` date and `Area:`.
Line 3: `Last contact:`, `Next visit:` and, on My
interviews, sections saved, updated time and project. Line 4: the actions,
the map pin when the row has a GPS fix, and the case ID right-aligned in
monospace (shown only when the title is the name). Empty items are omitted;
on a phone items wrap in the same order. Facts are plain text, not chips:
14 px in `foreground` (at least 7:1 on the card in both modes, the
`ui-token-contrast` test), no fixed heights. Each line is a `role="list"` of
`listitem`s; bare values carry an accessible name ("Age 51 years", "Sex
Male", "Date of death 2026-09-22", "Case ID ..."). Card
buttons are at least 44 px high (Code now keeps the shared 40 px desktop
height). The map pin (`MapsPinButton`, `src/web/LocationCapture.tsx`, 44 px,
"Open in Maps") opens Google Maps directions in a new tab on the web
(`rel="noopener noreferrer"`) and `maps://` (iOS) or `geo:` (Android) through
`Linking` on a phone; a row without coordinates shows no pin and nothing is
fetched per card. Edit opens `/death-registration?deathId=`; a
reporter-only row adds `registered=mine`, and the form then reads the
registration from `GET /intake/deaths` (walking at most 20 pages), never the
case detail.

Native (Collect and Collect Plus) edits a registered death in its own
register screen: Edit on a Reported deaths card (`src/nativeRoutes/RegisteredDeaths.tsx`)
opens `/register?deathId=` with `registrationSource=mine` and the card's page
cursor, prefilled from that page of `GET /intake/deaths` (or `GET /intake/cases/<id>`
for an interviewer's case). Save sends only changed fields through
`patchNativeDeathRegistration` (`PATCH /intake/deaths/<death_id>` with
`if_updated_at`); `death_stale` reloads the latest values, `case_completed` and
`details_pending` make the form read-only, as a pending-details or completed case
is from the start. The web `/death-registration` route still redirects a phone to
`/worklist`. Online only: a correction is never queued.

Native household GPS (`src/NativeLocationCapture.tsx`, bead digitva-b3hl, policy
[Native Location Capture](../policy/native-location-capture.md)): a "Capture
location" control under the place fields of the native register form, with the
web control's strings. `expo-location` asks for when-in-use permission only on
the tap (the config plugin in `app.config.js` sets the iOS when-in-use string,
drops the Always and motion strings, and blocks Android background location),
reads one position (20 s bound) and shows its accuracy. The fix is sent as
`latitude`, `longitude`, `accuracy_m`, the web's fields: spread into the queued
registration's fields (so the offline upload carries it) or the online POST, and on
an edit only when changed (`null` on all three clears it). It is withheld when the
address is (consent not granted). The in-progress copy keeps it. The control
is a secondary `Button` plus muted help text, the existing vocabulary; the frozen
Collect register design (docs/design/collect-petrol-theme/README.md) needs a refreeze.

The shared Project control (`src/ui/ProjectSelect.tsx`) sits top right on
Collection (both tabs), Coding, Reviewing and Statistics. It is a button
"Project: All projects / <name> / N projects" with a chevron. The menu opens
at the button on every width: below it, or above it when there is more room
above, clamped to the screen; on the case filters the button scrolls up first
(ec9503bd5). There is no bottom sheet (c7cd883bb, digitva-329t). Rows are radio
buttons (one project at a time) or, on Statistics, checkboxes. Escape or a
press outside closes it and focus returns to the button. With one project it
is plain text; with none it shows nothing. Collection carries the choice as
`project` in the URL (absent or unknown means All); the Deaths tab re-fetches
from the server, Interviews filters on the client.

Both tabs use one filter bar (`src/web/caseFilters.tsx`): row 1 search and
Filters (formerly "Advanced filters", relabelled 2026-11-30); row 2 status chips on the left (deaths: All, To visit, In
progress, Submitted, Ready to code when any; interviews: All, In progress,
Submitted) and, on Reported deaths, two toggles on the right: Mine | All
(`registered_by_me`; Mine is the default for a user whose only death role is
`death_reporter`, and Clear all returns to that default) and Last 30 days |
All (date reported, local dates, today included). On a phone the toggles wrap
under the chips. Advanced filters (bottom sheet under 768 px, side panel
wider) holds Area (the user's units,
Within area) first, then date of death, date reported/started, sex, age band
and min/max; applied ones show as removable chips with Clear all, and the
button shows their count. Project is not in Advanced filters here and Clear all
does not reset it (the Deaths panel on the death registration and training
screens keeps Project in its Advanced filters). Project is server-side on
Reported deaths (`GET /intake/cases?project_id=`, scope checked, re-fetches the
first page); every other filter runs on the loaded pages, and the list says "Filtering
loaded cases" while more pages exist. My interviews filters its whole lists
(at most 200 drafts each) on the client, project included.

`WebShell` shows a one-line KPI strip on the home and the five role screens
(coding, reviewing, collection, death registration, supervision):
per project, deaths reported, interviews done and coded with both
percentages of deaths reported, from `GET /api/v1/me/kpis` (cached 60 s per
user on the server). It renders nothing when the list is empty or the call
fails. The user menu links every signed-in user to `/organization`
(`src/web/OrganizationScreen.tsx`): where the user sits in each org-tree
project, the units above with their people, the people at the user's own
unit, and the units below, which open in place. People are shown by name and
cadre only.

Mentor view (`/mentor-view`, web only, `src/web/MentorViewScreen.tsx`) is the
per-coder table of one district over `GET /api/v1/mentor/*` (policy
`docs/policy/mentor-view.md`): a Project – District Office dropdown (`src/ui/Select.tsx`) and period chips, one card per coder,
and, when the server returns `names_visible`, a drill-down to the coder's
coded cases with the read-only case link (`/coding/area/<sid>`) and feedback
notes (add with the no-PII warning, retract when `can_retract`). More menu:
mentoring staff, data managers (In-charge included) and admin; the server
re-derives every district and refuses the rest. Coders see their notes on Home
in "Feedback from mentors" (`MentorFeedbackPanel`) and mark them read.

Statistics (`/statistics`, `src/web/StatisticsScreen.tsx`, pieces in
`src/web/stats/`, client `src/area/api.ts`) is the oversight dashboard over
`GET /api/v1/area/{projects,summary,staff}` and `GET /api/v1/cases` (policy
`docs/policy/area-dashboard.md`). Menu entry and Home button: admin and the
oversight roles data_manager, site_pi, project_pi, interview_supervisor,
collaborator, collaborator_pii (`statisticsAllowed`, `src/web/roleHome.ts`);
interviewers, coders and reviewers follow their own work in Collection, Coding
and Reviewing. A remembered `/area/` visit maps to `/statistics`. The view is
the URL (`tab`, `project` repeatable, `period`, `unit`/`site` with one project,
and the tab's `status`, `overdue`, `source`; `parseView` in
`src/web/stats/view.ts`), each choice pushes a history entry. The shared
Project control (multiple choice) sits top right. A Filters button on the tab
line opens the shared FilterPanel (right panel from 768 px, bottom sheet
below) with Period, Area (one project only; every unit in the user's area,
leaf units included) and the tab's filters (Deaths: Source, Overdue;
Interviews and Codings: Overdue). Project is not in the flyout, its count or
its chips, and Clear all does not reset it. Applied filters show as chips
below the tab line, above the tabs
Overview, Deaths, Interviews, Codings, Projects. Overview's Deaths →
Interviewed → Coded line and its overdue line (60 days from death, 15 from
interview, linking to the filtered tab), and each Projects card's numbers,
come from one `/api/v1/cases/stage-counts` request built from the same scope,
filters and statuses as the tables, so they equal the tabs' totals for every
role; with one project the Overview keeps the area detail below. The three
case tabs page `/api/v1/cases` with `unregistered=1` (submissions with no
register row too; Interviews and Codings add `interviewed=1`; Interviews has a
Refused chip) at 50 a page with Load more, as a table from a 1024 px window
and `CaseCard` below, with status chips, gated name and staff columns
("Not recorded" where the name may be seen but is empty), and overdue rows in
the warning fill plus "Overdue · N days". Tab and filter changes rewrite the
query in place (`router.setParams`; push stacked a mounted screen per change).
Responses go through an in-memory cache (`src/web/stats/cache.ts`: per user
and access, keyed by endpoint and query, 60 s, stale shown while it refreshes,
in-flight requests shared, cleared on a user or access change); once the
visible tab loads, the other tabs' first pages are prefetched one at a time. A row shows a View button when it
carries `can_open` and `va_sid` and the user has the Data screen's access
(`caseViewPath`, `src/web/roleHome.ts`: Flask `/data-management/view/<sid>` for
a data manager or admin, `/coding/area/<sid>` for a viewer). Projects shows one card per project.
With one project, the Overview area detail is: one proportional pipeline bar per child
unit or, in a sites project, per site (a site opens to its card, causes and
staff); deaths reported, interviews received, coded on one scale, with the
reported stage left out when the project has no death register. Then the area's
medians, suppressed top causes (the folded row is the server's `suppressed` flag,
shown as "Other causes"), stations and the by-interviewer list (loads only when
opened, closes on a project change). Card links open the Flask screen and sit on
one wrapped line with the CSV (hidden while loading); a row shows only its
interviews link. The CSV is the summary URL with `format=csv`. Flask `GET /area/`
redirects to `/app/statistics` with the same query when the export is deployed.
The UI has no plural mechanism (`t()` only substitutes), so counts read "1 reported".

Data (`/data`, `src/web/DataScreen.tsx`, pieces in `src/web/data/`, client
`src/data/api.ts`, URL and filter rules in `src/data/query.ts`) is the Overview of
the data manager dashboard over `/api/v1/data-management/*` and
`/api/v1/analytics/{demographics,mv/refresh}`; Pipeline is a later slice (Flask
`/data-management/` and `/data-management/cod-buckets` stay until it lands; Flask links from Statistics map to
`/data` through `dataRouteForLink`). Not under More; the entry is Home only: the Data management block (data manager)
and the quick action (either viewer role without data manager). Access is
`dataAccess` in `src/web/roleHome.ts` (data manager, either viewer role, admin; an admin
with none of those roles has no Home entry, only Statistics links and the URL; a
remembered `/data-management/` visit maps to `/data`). The URL is the whole view,
with the Flask names (`search`, `project`, `site`, `date_from`, `date_to`,
`odk_status`, `smartva`, `age_group`, `gender`, `odk_sync` default `in_sync`,
`workflow`, `visit_note`, `org_unit`, `page`, `size`, `sort_field`, `sort_dir`,
`selected_sid`), parsed by `parseDataQuery` and changed in place with
`router.setParams` (a push would keep every earlier view and its table rows
mounted); nothing but column visibility is kept in `localStorage`. The sort goes to
the API as `sort[0][field]` / `sort[0][dir]`. Counts, charts and exports take only
the filters those endpoints honour (not search, visit note or unit; exports add
search). A strip of eleven counts (a card with a filter is a button, a second press
lifts it; the Total card has none) with the not-analysable split, a note that the
counts come from a five-minute view and the time they loaded, and a data
manager's Refresh (`POST /analytics/mv/refresh`). The list is a real table with
sortable headers on wide screens and one card per submission below 768px; a plain
collaborator (`redacted`) has no collector or coded-by column, searches the masked
form ID only and cannot sort by coder. Row actions: View (Flask
`/data-management/view/<sid>` for a data manager or admin, `/coding/area/<sid>` for
a viewer; the row is put in `selected_sid` first so Back lands on it), Edit in ODK
(new tab), View changes (a dialog of `upstream-change-details`, then Accept and
recode or Keep current decision, each through `ConfirmDialog`) and Cancel request;
the list and counts reload after each. Data managers and admins also get the
summaries (submissions by site or, for a one-project tree, by unit; age and sex;
workflow distribution; coders' last seven days, each a filter or search), the
five CSV exports as plain links, and a link to the Flask sync page. The screen is
titled and menu-labelled "Data management" (as the Home button). A coder clicked in
the coders panel narrows the list and exports through component state only (a
removable chip; never the URL or history), and the coders panel itself is not narrowed
by it; counts ignore search on the server. When the current query's fetch fails the
previous rows stay but dimmed with "Showing previous results". ODK review comments
are visible text under the status in the table (as on the cards); the last (Actions)
column is sticky and the workflow state wraps, so the table scrolls inside its own
region and the page never scrolls sideways. The server's `gender` filter and
`/filter-options` compare lower-cased.

Causes (`tab=causes`, `src/web/data/CausesTab.tsx`, rules in `src/data/causes.ts`,
data manager and admin only; the tab list is hidden for viewers and `tab=causes` falls
back to Overview) reads `/api/v1/cod-buckets/{schemes,aggregates}` and links
`/api/v1/cod-buckets/export.csv` as an anchor. URL filters: `scheme_code` (default:
the server's), `project`, `site`, `form_id` (typed: there is no form list), `gender`,
`date_from`, `date_to` (sent as `project_id`/`site_id`) and `age` (a view of the
payload's `age_filters` for top causes and main groups, not an API filter). Order:
summary line, top ten bars, main cause groups, age and sex table, causes by
category > subcategory > disease per age scope (collapsed to categories, M/F/U/total
and share), dropped CODs behind a disclosure, export link (one row per death, no
staff names). 400 `invalid_date`, `unknown_scheme` and `no_active_scheme` read as
plain messages. Not drawn yet: heatmap, treemap, age pyramid and sex pie of the Flask
page.

Signed-in browser routes use `WebShell`, which supplies the shared left
sidebar or phone rail and the screen header. It forwards optional header actions
and a footer slot to `Screen`; page content does not construct its own main
navigation. Empty footer slots consume no screen space.

In the browser the root stack renders only the screens since the last section the
menu can open (`navTabs.SECTION_ROUTES`): a screen with a later section above it
leaves the page (`coveredBySection`, digitva-hre5), so moving between sections no
longer piles screens up. The stack keeps its routes, so Back still walks the
sections; a section reached by Back mounts afresh (the screen cache shows its last
answer at once) and has lost its in-screen state, such as filters and scroll. A
queue under the case it opened is not covered, so Back from the case finds it as
it was. A case screen (`/workspace`, `/case` and the training coding, review and
interview cases) is never covered: its unsaved input lives only in the screen and has no leave
guard, so a section opened from a case leaves it under the page for Back, as
before. Native builds keep the plain stack.

An open coding/review case uses its own HTMX-style browser workspace:
Hints and VA Form Details above category navigation and Query/Response
sections. The shared `CaseWorkspaceScreen` retains allocation-safe loading,
masking and save handling; platform-specific presentation supplies the
browser layout while native screens retain their existing presentation.
Notes are available across categories in coding/review mode and remain
private to the current author and case. See
[Coder Browser Presentation](../policy/coder-browser-presentation.md).

Access refresh: the phone re-reads `/me/access` on the first foreground poll
of a process, then at most every 15 minutes (`ACCESS_REFRESH_INTERVAL_MS`,
`src/nativeNotificationSync.ts`), and at once when a poll returns an
`access_changed` notification (`drainNotificationPages` reports
`accessChanged`, `src/notificationPoll.ts`), before the collection-access
check, so a new grant opens collection within a poll. The browser reloads its
session (`/me/access`) on the same notification (`src/AppState.web.tsx`).
Notification rows are never rendered: only the cursor and a pending-sync flag
are kept. Policy: `docs/policy/app-notifications.md`, "Access changed".

On browser reload, routes wait for `GET /api/v1/me/access` before rendering. Ordinary
sign-in recovery retains the current `/app/` route and query. Pending terms
(403 `terms_required`) go to the terms screen; there is no mandatory factor
setup redirect.

Login, onboarding and device sign-in endpoints: [Authentication, Login and Onboarding](authentication-and-onboarding.md).

## Collection gate on the phone (digitva-dj29)

Policy: [Project Clock and Gates](../policy/project-clock-and-gates.md),
"Data-collection gate"; payload: `device-collection-api.md`, "Collection gate".
Code: `src/collectionGate.ts`.

- Every validated `/me/access` answer (the `AppState` access listener) stores
  each project's `collection_gate`, `project_today`, `server_time` and
  `timezone` in the encrypted DB meta key `collection_gate`. A project with
  no gate, or a malformed one (older server), is not stored, so it is allowed.
- Checked before a new start only: Register Save and Save & start for a new
  registration (not an edit of one already on the phone, not a correction of
  a server registration), and New interview from the worklist site picker.
  Starting the interview of a registered death, drafts, finishing and uploads
  are never checked.
- The unit entry (`site_id` + `org_unit_id`) is used when present, else the
  site entry. Dates are inclusive; "today" is the phone's corrected clock
  (`correctedNow`) in the project timezone, never earlier than the answer's
  `project_today`. The daily limit is `today_count` (only while today is the
  answer's day) plus this phone's starts recorded after `server_time`; the
  next answer drops starts it already covers.
- A refusal shows `collectionPaused` / `collectionNotStarted` /
  `collectionEnded` / `collectionDailyLimit` (en, hi) with the site or unit
  name and the date or limit, from `reason`, not the server's English
  `message`.
- Home shows the same refusal as an amber banner while the site or unit is
  gated, and disables New interview and Register a death (drafts, Resume and
  finishing stay enabled). Refusal messages end "Contact your supervisor".
  Verified on the Android emulator 2026-11-08 (site paused:
  `frozen/dp-10-gate-closed-home.png` in the run folder); the not-started,
  ended and daily-limit wordings were checked in Jest only.

## Home labels, splash hold, details chip and form language (2026-11-08)

- Home rows are "To do" and "Drafts" (counts of the same lists the Interviews
  tab filters by). Tapping "To do" opens Interviews filtered to To do.
- Splash hold (`src/startupGate.ts`, `SplashHold` in `app/_layout.tsx`): the
  native splash stays up until the app state is ready, the stored display
  preferences are read and the stored UI language pack is applied (at most
  4 s). The
  splash is the light canvas (`#e8edf0`; `#0f1418` in dark, `app.json`
  `splash.dark`), and `with-android-theme.js` sets the window background to the
  same colour, so no white or black frame shows between the splash and the
  app. The window-background part needs a native rebuild: the debug APK
  installed before it showed about four seconds of black between splash and
  first frame on a cold start (2026-11-08).
- Details chip (`DetailsChip` in `src/ui.tsx`): messages that no longer print a
  raw refusal or unknown code (paused-project refusal, standalone held and
  coding notices, coder queue refusals) show a small "details: <code>" chip
  under them. Tap opens the system share sheet (it has Copy); long-press
  selects the text. There is no clipboard module in the app, so a one-tap copy
  needs a native rebuild with `expo-clipboard`.
- Form language and translations: translations are stored per locale and
  version in their own meta rows (`translations:<code>:<locale>:<version>`,
  scoped to the project), downloaded for every configured language so a
  language can be switched offline. The reference pack (`referenceData`) no
  longer carries them (`translationsStored: true`), so Home's read does not
  parse them; a pack written by an older build still carries them and
  `translationsFor` reads those when the row is missing. The interviewer's
  last-used form language is kept in the meta key `last-form-locale` (set when
  a form opens or switches, per interviewer database). After Home's first
  paint, `preloadLastFormLocale` (in `InteractionManager.runAfterInteractions`)
  reads only that locale's stored rows into memory, one locale at a time; any
  other language loads from storage (or the server when online) when the
  interviewer switches. The read is a deferred async storage read and one
  small JSON parse, not a worklet runtime, which would add a native dependency
  for a parse of tens of KB.

## Training menu (digitva-r2pf)

Policy: `docs/policy/training-demo-project.md`, `docs/policy/expo-client.md`.
Served at `/app/training` (the Flask welcome and sign-in `next` point there while
the export is present). Routes (`mobile/digitva-collect/app/training/`): `/training` (overview, Start),
`/training/interview`, `/training/coding`, `/training/reviewing`, and
`/training/reporting` (death registration in the training scope). Interview
details and forms live at `/training/interview/case` and
`/training/interview/form`; coding/review workspaces use
`/training/coding/case` and `/training/reviewing/case`. Legacy
`/training/register`, `/training/review` and ordinary detail links carrying
`training=1` redirect to their canonical training wrapper. Server API scope keys
remain `interview`, `coding`, and `review`. Screens:
`src/web/TrainingScreen.tsx` (overview, Interview area), `TrainingChecklist.tsx`
(participation hook, confidentiality notice, area checklists, queue shell);
helpers in `src/training.ts`.

- The menu (`navEntries`) shows Training from `access.training.areas`, with a
  child per area; the phone bottom bar shows the parent only.
- Coding and Review reuse `WorkspaceScreen` with a `training` prop:
  `createWorkspaceApi(request, { training: true })` adds `training=1` to the
  queue, count, allocation and release routes only; intake writes in `TrainingScope` also
  send it, and the server answers 409 `training_scope` for a record on the other side
  (api-v1.md, "Training scope"). The Interview area runs the
  ordinary registration, deaths list and supervision screens inside
  `TrainingScope` (`AppState.web.tsx`), whose bootstrap holds only the training
  project (`trainingBootstrap`, `scope: "training"`); lists ask for
  `training=1`. The menu keeps the user's own bootstrap (`unscopedBootstrap`).
- The Expo home sends a trainee with Start pending to `/training` once per
  browser session (`takeTrainingRedirect`); the Flask hook skips `/app/`.
- New UI strings are in `src/strings/en.json` and `hi.json`, or the theme
  screens' `theme-en.json` and `theme-hi.json`.

## Web export and UI string corrections

`npm run export:web` in `mobile/digitva-collect` runs `expo export --platform web`,
copies `src/strings/*.json` into `dist/ui-strings/` and runs
`scripts/export-form-ui-strings.mjs`, which writes the WHO form labels as
`dist/ui-strings/form-<locale>.json` (`form-en.json` is the reference, from the
vendor's English templates). The server reads those files for the UI string
editor and packs (digitva-fsjz, digitva-s028): the reference is `en.json` with
`theme-en.json` and `form-en.json`, and each other locale's files are the
bundled text a correction is checked against. Only the export is in the server image (see
`.dockerignore`), so rebuild the export after changing a bundled string.

The loader reads a file again only when its mtime changes, so a rebuilt export
is seen without a restart. `GET /api/v1/ui-strings` lists the published UI
languages and `GET /api/v1/ui-strings/<locale>` serves one's pack; the policy
and the admin page are in `docs/policy/ui-strings.md`.

## UI languages on the client (digitva-dt1e, digitva-s028)

- `src/i18n.ts` holds one language list: the bundled languages (English,
  Hindi) plus, on an enrolled phone or in a browser, the server's published
  ltr languages (right-to-left is not offered yet). Each entry has the code,
  the name in its own script, the BCP 47 tag, the direction and the review
  share. `normalizeLocale`, `uiLanguageTag()` (date and number formatting)
  and `translate(locale, key)` read it; `t()` is the server pack, then the
  bundled text, then English, per key.
- Android emulator debug builds also offer draft Kannada, Tamil, Malayalam,
  Odia and Bengali app, theme and questionnaire-control labels for native
  review (`digitva-0l6o.1`). Projects retain control of the WHO questions and
  available questionnaire translations.
- `src/uiPacks.ts` fetches the list and the current language's pack (start,
  language switch, after a phone sync), checks each key, stores the last copy
  (`src/uiPackStore.ts` / `.native.ts`) and exposes `useUiLanguages()` and
  `formUiTranslations(base)` for the WHO form's `uiTranslations` prop. Before
  enrolment and in standalone mode only the bundled languages are offered.
- `questionnaireLocales` no longer filters to UI languages: every
  questionnaire language the project enables is offered, and the app's own
  text stays English for one with no UI pack.
- `__tests__/ui-language-code-guard.test.ts` fails on a quoted UI language
  code (`"hi"`, `"hi-IN"`) in `src/` outside the strings and data files, with
  an allow-list naming the reason for each exception.

## Registration numbers (digitva-kzyp, stage 3)

Policy: [Death Registration Identifiers](../policy/death-registration-identifiers.md).

- `src/identifiers.ts`: types, the client pre-checks (`checkIdentifier`: length, character
  type, then pattern as `^(?:pattern)$` on the capitalised value; a pattern that does not compile
  is skipped; advice, the server decides), payload helpers (`identifiersToSend` for a
  registration, `identifierChanges` for a correction: changed codes only, `null` clears),
  `getIdentifierTypes` / `loadIdentifierTypes` (in-memory cache per project) and
  `putCaseIdentifiers`. Re-exported by `src/client/api.ts`.
- `src/IdentifierFields.tsx`: the shared entry component, one row per active type (label above,
  monospaced input, `autoCapitalize="characters"`, autocorrect and spellcheck off, example hint,
  required marker, rule or server message, duplicate warning with Continue and Edit). Typing
  upper-cases and strips leading space only (length preserving), trimming happens on send; the
  selection is controlled so the caret stays put.
- `src/web/CaseIdentifiers.tsx`: `IdentifierFacts` (cards: label first and the number in
  monospace, nothing when missing; detail: "Not yet issued"; badge-only viewers: "recorded" or
  "missing" per type) and `AddIdentifierAction` (shown only when the row or detail carries
  `can_edit_identifiers: true`; opens the fields in a panel and saves through
  `putCaseIdentifiers` with `if_updated_at`; `death_stale` reloads, `case_closed` explains,
  400 fields show under the field, warnings keep the panel open). Used by `CaseCard` lists
  (`DeathsList`), `CaseSummary` / the supervision detail and the case detail.
- Registration form (`DeathRegistrationScreen`): the section appears when the project has active
  types; a new registration sends `identifiers` only when any is set, an edit prefills from the
  case's `identifiers` values and sends only changed codes. A badge-only viewer gets no input
  unless the case says `can_edit_identifiers`. A saved registration that carries a duplicate
  warning pauses on it: Continue goes on as after any save, Edit reopens the new case in the edit
  form.
- Native (`src/nativeRoutes/register.tsx`): the same fields. Types are cached per project in the
  encrypted store under the meta key `identifierTypes` (`getMeta` / `setMeta`, project scoped),
  refreshed by `refreshCases` through `refreshIdentifierTypes` (best effort, a 403 keeps the old
  copy). `RegistrationFields.identifiers` is stored in the queued registration's JSON and
  spread into the `POST /intake/deaths` body, so `client_death_id` idempotency covers it; a 422
  reopens the item (`needs_edit`); a refused `identifiers.<code>` message is stored under the
  meta key `registrationRefusal:<client_death_id>` (`setRegistrationRefusal`, cleared on
  re-save or acknowledgement) and shown under the field when the item reopens. Native shows no duplicate warning (the offline POST is
  answered later); the any-time write and Add action are web only.
- Type configuration lives in the Flask admin Project Setup page (Data collection section,
  `app/templates/admin/panels/identifier_types.html`; also served alone at
  `/admin/panels/identifier-types?project_id=` for admin, project_pi and data_manager of that
  project, and as the page `/admin/registration-numbers` with a project chooser, linked from
  the Manage menu for admin, project_pi and data_manager), not in the Expo client.
- Web behaviours: `loadIdentifierTypes` rejects when the types cannot be loaded (nothing is
  cached); the registration form then shows `idTypesLoadFailed` and `AddIdentifierAction` loads
  the types up front and stays hidden (error text instead of the button) when they fail or the
  project has none. Edits send changes for active types only; a value of a deactivated type
  shows read-only. `isBadgeOnly` is true only when no entry has a `value` key, so one entry the
  server could not decrypt does not hide the others. `cleanIdentifier` applies NFKC first, as
  the server does; `typedCaret` places the caret from the pre-keystroke selection and the
  length change of the typing transform.

## Phone shell, Settings, Help and the error log (digitva-gmt7, digitva-j6cx)

Native only; the browser shell is unchanged. All of it is under
`mobile/digitva-collect/src/nativeShell/` and mounted by `app/_layout.tsx`
through `chrome.tsx` (`chrome.web.tsx` keeps the browser header and bottom bar).

- `shell.tsx` (`ShellProvider`) resolves the interviewer from the route's
  `userId`, holds the sync status (unsent count, last sync, busy, last result,
  offline flag from `AppState.offline`), runs Send now (`syncAccount`) and
  Refresh (reference data, forms, cases) from any screen, and tells mounted
  lists to reload (`AppState.dataChanged`). `Screen` leaves the status-bar and
  navigation-bar insets to the header and tabs while they show.
- `navAdapter.ts` feeds the account's access summary to `src/web/navTabs.ts`
  and keeps Home, Interviews, Register death and, for accounts with `coding_access`
  (both variants, enrolled and not blocked), Code (`/coding`, online coding, `digitva-toyw`) and, for accounts with `reviewing_access`
  (same gating), Review (`/reviewing`, online review, `digitva-toyw.1`);
  Sync opens a sheet. Home and
  Interviews share the `/worklist` route (`view=interviews` marks the second;
  `filter=todo|drafts|sent|revisions` opens it on a chip). Home is the
  dashboard (next step, unsent, cases needing a visit, Register a death);
  Interviews is a search box, filter chips with counts and a `FlatList` of
  cards, one primary action each, refreshed by pulling the list
  (`RefreshControl`); its Send and Refresh buttons moved to the Sync sheet.
  The coding case lists (`src/ui/CodingCaseChips.tsx`) are rows of one grouped
  card on the workspace shown while collection is unavailable to the account
  (`NativePendingWorkspace` in `src/NativeCollectionGate.native.tsx`, for an
  account with online coding), never on Home
  (`docs/policy/field-data-collection.md`). Interviews cards and the phone's
  Reported deaths cards (`src/nativeRoutes/RegisteredDeaths.tsx`, now the shared
  `CaseCard`, badge Waiting for interview or Interviewed, no Lock now or My
  interviews button: Lock now is in the account sheet; the screen has a case-id
  search box and three chips with counts, All, Waiting for interview and
  Interviewed (cancelled and duplicate cards read Closed and refused ones Refused, under All only), sent to the server as `q` and `stage`, digitva-aunm) carry a copy icon that
  shares the case's support text (`src/ui/caseSupport.ts`: full case id, place,
  age, sex, status, app version; never name, phone or location) and, when the
  row says the informant has a phone, a call icon (`src/nativeRoutes/callInformant.ts`:
  the downloaded case's number, else one case-detail fetch; the number is never
  shown or logged). The ID line reads "Case 000274 · SC-AAM 1". The Collect Plus "Local cases" row
  (`LocalCasesRow`) sits at the top of the Code tab (QueueScreen `topSlot`, coding mode, not the
  training or reviewing queue; `src/nativeRoutes/plusWorkspace.tsx`), gated
  `isPlusVariant() && canUseOfflineCoding(account)`. The mode banner
  (`ModeBanner.tsx`) treats the account list and the standalone setup routes
  as standalone only while the phone has no server enrolment (`device`); a
  standalone account's own screens keep it. Both are built from the same local rows
  (`src/ui/interviewRows.ts`, pure), views in `src/nativeRoutes/worklistParts.tsx`.
  The site/unit picker (`src/ui/ChoiceSheet.tsx`, model `src/ui/sitePicker.ts`)
  lists unit names only, groups by site only across several real sites, hides
  internal placeholder names, and keeps the last choice per project in the
  interviewer's encrypted `meta` (`src/recentTarget.ts`). `src/ui/StateView.tsx`
  holds the Empty, Loading (skeleton rows) and Offline states.
- `NativeChrome.tsx` draws the header bar (owner revision 2026-11-05, same on
  Android and iOS, since iOS has no system back button). Tab roots
  (`isNativeTabRoot` in `navAdapter.ts`) show the emblem; every other route
  with the header shows a back chevron in its place, then the screen's title
  (one line, ellipsized). The chevron goes
  `router.back()`, or with no history replaces to the account's home. Help and
  文A show in the bar only before sign-in; after sign-in they are in the
  Account sheet and Settings. `Screen` (`src/ui.tsx`) publishes its `title`
  through the shell (`publishTitle`; the newest mounted screen wins, so popping
  a pushed screen shows the one underneath again), and when `shell.titleInBar`
  (`showNativeBackTitle` in `navAdapter.ts`, the same rule as the arrow) it
  drops the on-page title, keeping any `headerAction` right-aligned on the
  page. Tab roots, pre-login and immersive screens and the browser keep the
  on-page title. No per-screen bar actions yet. Back-only
  text buttons are gone; Cancel and Save buttons stay. Register's site and unit
  is one field that opens the site picker sheet. Home starts with the logo,
  "DigitVA" and the project name (`Screen` `lead`). The launch screen is the
  logo on white (`expo-splash-screen` in `app.json`).
- Look of the bars (`digitva-22i1`, toward `docs/design/collect-petrol-theme`):
  header and tab bar are the canvas colour (`ui.page`) with a hairline
  separator, the title in ink, the chevron, Help and 文A in primary, the
  avatar on the primary tint. The active tab is primary with a semibold 12 pt
  label, the others muted; there is no indicator bar. The root `Stack`'s
  `contentStyle` is the canvas too, so a mounting screen never shows white.
- Tab switches never remount a screen that is already in the root `Stack`
  (`tabMove` in `navAdapter.ts`): Home and Interviews (one screen with
  `view`) and any tab already in the stack use `router.dismissTo`, which pops
  back to that screen and replaces its params under the same route key;
  Register first opened from a tab root is pushed (Home stays mounted beneath
  it), from a pushed screen such as a case it replaces that screen. A tab's
  first visit is still a fresh mount. Android Back on Interviews or Register
  with nothing beneath goes Home; on Home it leaves the app as before.
- Toasts (`src/toast.tsx`) have no outline: error is the error tint with error
  text, info the primary tint, success success text on the card. The tab bar
  reserves its height (`useToastClearance`), so toasts sit above it, else
  above the bottom inset.
- `sheets.tsx` holds the Account, Help and Sync sheets; Help text is
  `help_<screen>_what|do1..3` in `src/strings/*.json`, chosen by
  `helpContent.ts`, whose guide slugs a test keeps equal to
  `SCREEN_HELP_CONFIG`. The guide URL is the enrolled server plus the slug,
  opened with `Linking.openURL`.
- `src/nativeRoutes/settings.tsx` is the sectioned Settings page: an
  uppercase section label above each grouped card of rows (Account, Devices,
  Phone (mode and app language in one card), Display, Security, Coding,
  Permissions, Diagnostics, Help, About), with the explanation as the card's
  footer line. A card's refresh (Refresh devices, Refresh access) is its last
  action row; Camera and Microphone are value rows that ask again (or open the
  phone's settings) while not allowed. The app-language pickers (Settings, the
  Account sheet, the pre-login header) read `useUiLanguages()` through
  `src/ui/LanguagePicker.tsx`: a segmented control for two or three languages,
  a list sheet from four, "Machine-translated" under an unreviewed language.
- Auto-lock warning (WCAG 2.2.1): `src/autoLock.ts` calls `onWarn(true)` 30 s
  before the 5-minute idle lock (`LOCK_WARNING_MS`); `AppState.lockWarning`
  is true while an account is unlocked, and `nativeShell/LockWarning.tsx`
  (mounted in `app/_layout.tsx`) shows a warning `Notice` under the header,
  "This phone locks in 30 seconds", with Stay unlocked calling `activity()`.
  The warning Notice is an assertive live region and is announced on iOS.

### Display preferences

- Text size: Small 0.9, Medium 1.0, Large 1.2, stored on the device as
  `ui_text_size`. It multiplies the phone's own font scale, and the product
  is capped at 2.0 in `tokenTextScale`; screens read `useTheme().typography`.
- High contrast: stored as `ui_high_contrast`; unset follows the phone's
  increase-contrast setting. It swaps in the high-contrast palette and a
  3 pt focus ring.
- The WHO form gets both through `useWhoFormTheme` (`fontScale`).
- Both are device-local and never sent to the server.
- Screen readers: `announce(text)` (VoiceOver only; TalkBack reads the live
  region) and `focusForAccessibility(node)` (moves the reader to a new
  screen's title, only while a reader runs) are in `src/ui.tsx`. The 30 s
  auto-lock warning is described above.
- Error log: `src/errorLog.ts` (scrubbing, buffer, export text),
  `src/errorLogDb.ts` (table `error_log`, cap, install), `src/errorExport.ts`
  (a `.tar.gz` built by `src/tarGz.ts` with `fflate`, shared through
  `src/standalone/shareFile.ts`; only the newest `EXPORT_MAX_ENTRIES` =
  10,000 entries, so the rows, text and archive held in memory at once stay
  small on low-end phones; the header gives the total on the phone). Rules: [policy](../policy/expo-client.md).
  `installJsErrorHandler` (installed in `app/_layout.tsx`) files uncaught JS
  errors. Detailed logging: `src/debugLog.ts` (24 h device switch in
  SecureStore, `recordDebug`), lines from `src/api.ts` `send`, the draft
  store's `save` (`src/drafts.ts`), `uploadQueuedWork` (`src/sync.ts`),
  `src/attachmentUpload.ts` and `src/AppState.tsx`; switch row in Settings >
  Diagnostics.

### Shared UI rules (phone)

Reference screenshots of every frozen screen, in light, dark, high contrast
and large text, are in `docs/design/collect-petrol-theme/frozen/` (table in
its README). Screens use these components instead of their own styles.

- `src/ui.tsx`:
  - `Card` is borderless and never holds another `Card`. `grouped` runs rows
    edge to edge; `label` is the section caption above and `footer` the
    explanation below. `Separator` is the inset hairline between rows: it
    starts at the text (`icon`: after the 24 dp glyph; `choice`: after the
    radio ring of a `ChoiceRow`).
  - `ListRow`: label, optional second line and value, 48 dp (56 dp with a
    second line). A row that pushes a screen or opens a picker shows a
    chevron; an action row (`action`) draws its label in primary with no
    chevron.
  - `ThemedSwitch` is the one switch (primary track on, border track off).
  - `SegmentedControl` is 48 dp on its own and 36 dp (`compact`) inside a
    labelled row, with a 44 dp touch target. Inside a card, and always in dark
    mode, the selected segment takes the primary tint and primary text.
  - `TextField` (focus ring only while typing, error tint when invalid),
    `FieldLabel` (the optional `required` suffix is the words "Required" in
    secondary text, not an asterisk) and `ChoiceRow` groups (radio or
    checkbox rows in one card, selected = tint fill and semibold label).
- `src/nativeShell/BottomSheet.tsx`: `BottomSheet` has a grab handle and a
  20 dp semibold title; `SheetRow` is 48 dp with 12 dp vertical padding.
  `src/ConfirmDialog.tsx` draws no ring on the phone except in high contrast.
- `src/ui/LanguagePicker.tsx`: a segmented control for two or three
  languages, a list sheet from four, "Machine-translated" under an
  unreviewed language (also see Settings above).
- Dates on the phone: `dateOnly` ("3 Nov 2026", `src/ui/interviewRows.ts`)
  and `formatWhen` / `formatDisplayTimestamp` ("6 Nov 2026, 4:50 am",
  `src/ui/CaseCard.tsx`, phone branch) use the UI language's tag. The web
  keeps ISO.
- Coding screens: `QueueScreen`, `WorkflowHistory` and `SmartVaReference`
  (`src/workspace/`) switch to the phone presentation on `Platform.OS`;
  `WorkspaceLayout` and `CategoryPanel` have `.web` twins and the native
  files switch on the phone width. The web layout is unchanged.
  `humanizeKey` (`src/workspace/humanizeKey.ts`) turns a raw state, role or
  reason key ("risk_factors") into a label ("Risk factors"); any other
  string passes through.
- Android date picker (`plugins/with-android-theme.js`, a config plugin): a
  dialog theme overlay gives the system date picker the light primary as its
  accent; at night the body is the card colour with the light-primary header
  and ink text. `android:headerTextColor` is private, so the header text
  follows the framework's inverse text colours (`textColorSecondaryInverse`
  is set for the year).
- WHO form: `src/whoWebTheme.ts` maps the `ui` tokens onto the form theme,
  now including `canvas` (the page behind the cards), `shadow` (none in dark
  mode) and the disabled button tone. In `vendor/who-va-2022` the phone bar
  (`compactFooter`) draws the section card without a border, marks a question
  with issues by tint and message only (no edge bar), keeps the stepper caption
  on one line, and omits the Draft saved caption (the host's top bar shows
  the save state). Some vendor changes are visible on the web too: a
  read-only answer keeps full contrast (no opacity), a hint's span colour is
  ignored, the stepper's secondary control is tinted, the Sections drawer
  has a title and 48 dp rows, and the required asterisk follows a
  no-break space.
- Phone form saves (digitva-9xn9.8): the vendored form's `saveDraft` resolves
  even when the store refuses the save and reports it through `onDraftError`.
  `src/nativeRoutes/form.tsx` keeps a `saveFailedRef` (set there, cleared by
  `onDraftSaved`) and `flushDraft` throws after a save that set it, so Back
  asks "Not saved" before leaving, Save now does not say "saved", language
  switch and Change consent keep the questionnaire open, and Finish keeps
  the form open when the latest answers did not save. Once Finish commits the
  completion row, attachment and send-error cleanup failures are logged and
  the interview closes as completed.
- Phone draft start (digitva-tvvj) saves an encrypted interview shell before
  opening consent, welcome or the questionnaire. The shell preserves the form
  and case binding and holds draft content from sync until the first
  questionnaire save. It contains no answers or consent-covered prefill.
  Checking consent purposes saves the local selection and holds draft sync.
  A failed selection gets one retry before lock. Opening Report a death
  saves or resumes the phone's local registration form, including a blank
  form. Save queues the report.

## Document photos: scanner, blur check, photo viewer (digitva-lq5m)

Rules: [Phone Attachments](../policy/phone-attachments.md), decision 9. The
WHO form package stays free of native code: the phone supplies three more
platform services in `src/attachmentServices.native.ts`, and the package's
image and file controls use them when present.

- `scanDocument`: `react-native-document-scanner-plugin` (VisionKit on iOS,
  ML Kit on Android; an Expo config plugin in `app.json`), loaded lazily so a
  build without it falls back to the camera. One page, base64, written to
  `va-media` (`writeCaptureFile` in `src/mediaFiles.ts`), then `preScale` and
  `processImage` as for a photo. The control offers it first on `imagenarr`,
  `md_im*`, `ds_im*` and image-or-PDF uploads, and falls back to
  `captureImage` when it rejects.
- `checkSharpness`: a 512 px copy from `expo-image-manipulator`, decoded with
  `jpeg-js` (typed arrays, no `Buffer`), variance of the Laplacian
  (`src/sharpness.ts`, `BLUR_THRESHOLD` to be calibrated). The control calls
  it on the raw capture before `processImage`, saves regardless, then offers
  Retake / Keep.
- `ImageViewer`: `src/AttachmentImageViewer.tsx`, a `Modal` with
  `react-native-gesture-handler` and `react-native-reanimated` (pinch 1x-5x,
  pan, double-tap, rotate, close). `app/_layout.tsx` wraps the app in
  `GestureHandlerRootView`, and the viewer has its own inside the `Modal`
  (Android). Without the service (web) the package shows a plain enlarged
  view with rotate and close.
- The image, file and audio controls now share one action row of
  equal-height icon-and-label buttons (primary filled, Delete last); the
  recorder shows a dot, the time, a bar toward the limit, Pause beside
  "Stop and save recording", and "Cancel recording" as a text action.

## iOS

Rules: [iOS client policy](../policy/ios-client.md). The same Expo project
builds for iOS; Android and the web are unchanged. The native modules on iOS
(ICD-11, SmartVA, device info), their staging and the simulator checks are in
the iOS section of [the engine interface](icd11-android-engine-interface.md#ios).

- `app.config.js` varies `ios.bundleIdentifier` with the variant exactly as
  `android.package` (`.dev`, `.plus`), sets `ios.buildNumber` from
  `DIGITVA_IOS_BUILD_NUMBER` for a `DIGITVA_IOS_RELEASE_BUILD=1` build (else
  `"1"`), turns on `supportsTablet`, and exposes `extra.digitvaIosAppStoreId`
  from `DIGITVA_IOS_APP_STORE_ID`. `app.json` declares
  `ITSAppUsesNonExemptEncryption: false` and the camera, photo library and
  microphone reasons. Scripts: `npm run prebuild:ios`, `npm run ios`,
  `npm run ios:plus`.
- `src/platformFamily.ts`: `offlineEnginePlatform()` (Android or iOS) gates the
  Plus routes and services together with `isPlusVariant()`;
  `deviceFamilyLabel()` names this device "Android", "iPhone", "iPad" or "Web"
  for the default device name at enrolment and the error-log export.
  `src/platformLabel.ts` is separate: it renders another device's stored
  `platform` value in the device lists.
- Dates: `src/platform.ts` `pickDate` keeps `DateTimePickerAndroid.open` on
  Android. On iOS it parks a request in `src/iosDatePicker.ts`;
  `src/IosDatePickerHost.tsx`, mounted once by the native `ShellRoot`
  (`src/nativeShell/chrome.tsx`), shows an inline picker in a modal. Done
  resolves the ISO day, Cancel or dismissal resolves undefined, and a second
  request resolves the open one with undefined.
- Sharing: `src/standalone/shareFile.ts` uses the Android SEND intent on
  Android and `expo-sharing` `shareAsync` (with a UTI) elsewhere; the file is
  deleted afterwards on both. `expo-sharing` is excluded from Android
  autolinking (`package.json` `expo.autolinking.android.exclude`), and its
  config plugin (an iOS share extension) is not added.
- Certificate PDF (digitva-d819): `src/workspace/CertificateButton.tsx` on a
  coded organization case (`case.certificate_available`). Web opens the Flask
  page; native calls `WorkspaceApi.getCertificate`
  (`GET /api/v1/va/<sid>/certificate`), builds A4 HTML with
  `certificateHtml` (`src/workspace/certificate.ts`), prints it with
  `expo-print` (`certificatePdf.native.ts`; the plain `certificatePdf.ts` keeps
  expo-print out of the web bundle) and shares it through `shareAndDelete`.
  A non-HTTP failure shows `certificateConnect`; no offline build (offline
  cases never carry `certificate_available`). `expo-print` is a native module:
  it needs a new APK build.
- Updates: `checkForUpdate` returns `unknown` and `updateToPromptAfterUnlock`
  returns undefined on iOS without a network call (`src/updateCheck.ts`), so
  the unlock prompt offers nothing; Settings shows the App Store row only
  when the id is configured, and never the APK or Play row.
- The phone-clock settings button calls `Linking.openSettings()` on iOS.
- Still Android-only: background notification polling
  (`src/notificationTask.ts`, `app/_layout.tsx`). Performance telemetry also runs on iOS (`platform: "ios"`).
- Builds: `.github/workflows/ios-build.yml` compiles the plain app and, on
  demand, Collect Plus with SmartVA only (no iOS ICD-11 engine is published
  for CI); `scripts/ios-local-build.sh plain|plus-smartva|plus [--run]` builds
  any of the three on a Mac.
- The date picker, share sheet, clock button and App Store row are verified
  with Jest and `tsc` only, not yet on a simulator.

## Collect Plus (experimental, adb-only)

A second Android variant of this app, built with `APP_VARIANT=plus`; never
published (policy: [field data collection](../policy/field-data-collection.md)).

- `app.config.js` (`resolveVariant`): name "DigitVA Collect Plus", package
  `com.causeofdeathindia.digitvacollect.plus`, the plain version (no
  "-plus" suffix, which store checks reject; Plus is told apart by name, package and bundle id, and the update
  check asks the server for the variant by package, `isPlusVariant`; old Plus APKs that report `-plus` are still
  parsed by `versionCode` and stored as text by the server), scheme `digitvacollectplus`,
  `extra.appVariant = "plus"` (read by `src/appVariant.ts`). Unset, the config
  is unchanged.
- `plugins/with-android-collect-plus.js`: for plus, native libraries are
  extracted (`extractNativeLibs`, `useLegacyPackaging`, engine `.so` unstripped)
  and the engine is staged from `private/icd11-offline-spike` by
  `modules/digitva-icd11/scripts/stage-engine.js` (fails with a clear message
  if `private/` is missing). `plugins/with-android-abi-splits.js` ships arm64
  only; `with-android-release-signing.js` leaves plus on debug signing. For the
  plain build the plugin only adds `expoAutolinking.exclude` for the module to
  `settings.gradle`, so the plain APK has no module code.
- `modules/digitva-icd11` (Kotlin Expo module + JNI shim over the NativeAOT
  `libdigitva_icd11.so`): data ships as `.bin` assets (AAPT expands `.gz`),
  is copied once to `filesDir/icd11-<version>/`. The engine runs in a bound
  service in its own `:icd11` process (`Icd11Service`, one worker thread that
  serializes calls); init runs once per that process and a failed init is sticky
  until it restarts. Engine error payloads are never logged or returned.
- Engine network calls (found by running the host build with a logging proxy and
  an HTTP event trace): at start-up the WHO loaders try to download files that
  already ship in the app, over HTTPS: `icdcdn.who.int` `languageresources/codingtool/languageResources.txt`
  (twice), `icd11files.blob.core.windows.net` `doris/DORIS_v2.1_1.2.0.zip` and the
  index `released-index-files/...pbf.zip`. The engine has no setting that turns
  this off, and without OpenSSL its .NET runtime aborts the process. No telemetry
  or licence call was seen.
- **Packaged-only data (2026-10-28, `digitva-hs7e.5`).** Every init uses
  the dead local proxy before the WHO engine is loaded. First setup and repair
  use the APK assets; no runtime WHO-file download is allowed. Updating the app
  supplies a new data version. The old native update operation returns
  `bundled_only` without restarting the engine; its UI and deep-link action
  are removed. The v4 workspace replaces previous engine data only, never
  clinical stores, attachments, backups or upload queues.
- **OpenSSL.** `io.github.ronickg:openssl:3.3.2-1` (OpenSSL 3.3.2, Apache-2.0),
  a prefab AAR that expo-sqlite already pulls in transitively. `build.gradle`
  copies its arm64 `libssl.so` into the build; `libcrypto.so` is the copy
  expo-sqlite packages from the same artifact. Nothing is vendored; the AAR is
  fetched at build time. Google's NDK OpenSSL AAR was rejected: only 1.1.1q is
  published, and its libcrypto cannot sit beside expo-sqlite's 3.3.2 one.
- **WHO-supplied files.** The APK carries language resources, the compressed
  release and search index, and extracted DORIS rule files. Their staged sizes
  and SHA-256 values are listed in `digitva-icd11/who-files.json`. Engine-built
  indexes, annexes and logs remain in the disposable versioned engine workspace.
- **Setup record.** `filesDir/icd11-<DATA_VERSION>.setup.json` records an
  `attempt` or completed `shipped` setup. Interrupted setup restarts from APK
  copies. Missing or truncated packaged WHO files are repaired from assets.
  Ordinary starts check sizes; same-size corruption is not detected by that
  check. Build-input integrity remains a separate follow-up.
- **Worker priorities.** Interactive calls precede queued setup and
  housekeeping. Calls wait for initialization; every process serializes its
  engine calls. The compatibility update request refuses with `bundled_only`.
- Start-up (SM-E146B, warm data, from `init-timings.txt` written by the bridge):
  the work is CPU bound (about 21 s user, 1.4 s system) and is not an index
  rebuild: the unzipped index and `.annexu` already on disk are not rewritten on a
  warm start (only the `.pbf` and `.annex` are re-extracted from the shipped zip,
  about 0.8 s; the zip must stay, the engine refuses to start without it). A first
  start after install adds about 3 s (extract, build `.annexu`). Shipping a
  prebuilt index therefore saves only that one-off 3 s. Phases, serial:
  config 3.9 s, DORIS 7.4 s, index 10.9 s (22.3 s). DORIS and the index are
  independent, so the bridge loads them on two threads: about 18 to 20 s, same
  output on six certificates (DORIS and CoDEdit). GC settings changed nothing
  measurable.
- **Demand startup, plus one pre-start.** App launch does not schedule engine
  warm-up. Eligible local coding initializes after project access and the
  editor lease are checked, with a spinner and the init's progress until DORIS
  is ready. The standalone home's Pending coding tab, when it lists a record,
  schedules `scheduleEngineWarmUp` (after interactions, gated by the device
  ICD-11/DORIS preference); it calls `warm()`, which always asks the native
  side, so a live engine answers cached at once and a process Android ended
  is initialized again (`digitva-4j8h`). The explicit eligible-account
  diagnostic can also start it.
  The isolated service remains bound after use; Android may reclaim it and
  the next call reinitializes. No background cache-save hook is present.
- Measured on the phone (one run each, noise about 1 to 2 s): launch to engine
  ready 24.7 s before (init 23.6 s), 19.9 to 21.3 s after (init 19.1 to 20.3 s);
  launcher start with warm-up 20.3 to 22.3 s. Peak `:icd11` PSS 801 to 824 MB
  during init, then 548 MB; main process 130 MB. Per call: search 35 to 120 ms,
  codeinfo under 3 ms, DORIS 40 to 100 ms (7 ms repeat), CoDEdit 5 to 16 ms.
  Hosting the engine in the main process also works now (init 17.4 and 17.7 s in
  two runs; one run returned a native error that was not diagnosed): steady PSS
  666 MB, peak 948 MB in the UI process, so `:icd11` stays the default.
- `src/offlineEngine.ts` exposes availability, init, search, codeinfo, DORIS
  and CoDEdit. Concurrent init calls share one request. Legacy warm-up helpers
  remain unused; the retained update API receives `bundled_only` from native.
- Native Coding, Reviewing and Workspace routes use the shared server-backed
  queue/workspace in both APK variants, subject to current authorization.
- **Engine diagnostic:** an eligible, unlocked Plus account can open Settings
  > Collect Plus > Offline engine check. An explicit deep link must include
  `userId=<eligible-account-id>` as well as `run=1`; the route never bypasses
  account, capability or local unlock checks. The check uses a synthetic
  certificate and displays short results/timings, never patient data.
- **2026-10-28 phone baseline:** SM-E146B, Android 15, 5.3 GiB RAM; local
  release build with packaged-only data. First setup: 20.502 s total,
  134 ms copy, 20.263 s engine initialization. Subsequent cold engine start:
  17.812 s total, 17.702 s engine initialization. Sampled engine PSS peaked
  at 1191.0 MiB on fresh setup and 871.7 MiB on the subsequent start, settling
  around 528 MiB. These are sampled maxima, not allocation peaks. Both checks
  returned expected synthetic DORIS `BA41.Z`; this is not a new server parity
  study. Android Settings reported App 354 MB, Data 501 MB, Total 855 MB.
  Later mode/setup UI additions require their final artifact acceptance;
  raw numeric measurements and synthetic outputs stay in private local files.
- **Build:** GitHub Actions is the default release path. The owner explicitly
  permitted local builds and web-export checks for the 2026-10-28 measurement
  session; that exception does not authorize publication or deployment. `.github/workflows/collect-plus-release.yml`
  (`workflow_dispatch`: `publish`, `tag` such as `collect-plus-v0.3.10-plus.1`)
  runs the same steps the release does: vendor build, `npm ci`, typecheck, tests,
  `APP_VARIANT=plus npx expo prebuild`, `./gradlew assembleRelease` for arm64 only,
  `scripts/verify-android-release.sh` (with the Plus package id), then a sha256. The
  publish job creates a public prerelease with the APK and its `.sha256`, signed with
  the release key from the `android-release` environment (plus signs with the release
  key only in this workflow; a local plus build keeps debug signing).
- **Engine input.** The workflow does not read `private/`. It downloads the engine
  release asset `icd11-engine-<version>.tar.gz` (`scripts/package-icd11-engine.sh`
  packs it from the spike; `scripts/publish-icd11-engine.sh` publishes it, run by the
  owner only), checks `ICD11_ENGINE_SHA256` pinned in the workflow, extracts it and
  stages from that folder (`DIGITVA_ICD11_SPIKE_DIR`, same layout). The workflow stops
  at once while the sha256 pin is the placeholder. The engine tag must equal
  `scripts/icd11-engine.env`; a step checks it.
- Gradle heap for plus: `org.gradle.jvmargs=-Xmx6144m -XX:MaxMetaspaceSize=512m`
  (`plugins/with-android-collect-plus.js`); the plain build keeps the default.
- OpenSSL pairing: the module build fails when its `io.github.ronickg:openssl` version
  differs from the one in `expo-sqlite/android/build.gradle`. With SQLCipher off
  (`expo.sqlite.useSQLCipher`) expo-sqlite ships no `libcrypto.so`, so `loadOpenSsl()`
  fails and every init skips the WHO fetches.
- Local `npm run android:plus:*` scripts remain in `package.json` but are not run
  under the owner rule; the Expo web bundle comes from `expo-web-release.yml`.
- **Local Collect Plus build** (owner request 2026-10-31): `make collect-plus-local`
  (`scripts/collect-plus-local/`) runs every step to the arm64 release APK in a pinned
  linux/amd64 Docker container, so nothing runs on the Mac itself and the engine, WHO
  inputs and app come from code and WHO's public files only: the engine compile
  (`engine-src/build.sh`), WHO data checked by sha256, vendor build, `npm ci`, typecheck,
  Jest, SmartVA, `expo prebuild`, the engine export check, the module's JVM tests and
  `assembleRelease`, as `collect-plus-release.yml` and `icd11-engine-build.yml` do.
  Versions are read from those workflows and `engine-src/global.json`. The default source
  is the working tree (tracked and untracked-not-ignored files, never `private/`);
  `SRC=git REF=<branch|sha>` builds a clean clone. WHO's assemblies are copied out of the
  pinned image on the host, so the container has no `docker.sock`. Docker needs about
  12 GB of memory (the script refuses less). The first run builds the toolchain image and
  warms named volume caches (`digitva-cp-*`); output is `build/collect-plus-local/` (APK,
  `digitva_icd11.so`, `SHA256SUMS`, `SOURCE.txt` with the commit and dirty flag,
  `SIGNER.txt`). **It is a verification build, not for distribution:** without
  `DIGITVA_ANDROID_RELEASE_BUILD=1` the plus APK keeps the Expo template's debug signing
  (`with-android-release-signing.js`); the release key exists only in CI, and release
  APKs come only from CI.
  `NATIVE=1 make collect-plus-local` runs the same `build.sh` on the Mac with its own
  toolchains and caches instead of the emulated amd64 container (much faster on Apple
  Silicon); it checks them against the pins first and stops naming any that is missing
  (Docker is needed only to copy WHO's assemblies once). It is not pinned like the image,
  so its engine bytes differ from a Linux build, as the Mac and CI builds already do;
  `SOURCE.txt` records `build: native` and the tool versions.

### Pure offline mode (digitva-zjqq, 2026-10-26)

Plus-only, on-device only until QR enrolment (`digitva-tb0j` is the enrolled
sync). No masking offline: the same user collects and codes, data never leaves
the device while unenrolled.

- **Device identity** (`src/offlineIdentity.ts`): UUID v4 minted once per
  install, SecureStore (`offline_device_identity`), single-flight, regenerated
  when the stored JSON is corrupted; gated so web and the plain build never
  create one. Enrolment later binds it to the server device row.
- **Offline profile** (`src/offlineProfile.ts`, Settings > Collect Plus >
  "Offline profile"): coder name, age, sex, designation, facility/org, country,
  state, and the SmartVA HIV/malaria mortality levels; name and country are
  required; SecureStore `offline_profile`. A standalone account also needs
  age (18-89 or 99), sex and both mortality levels before any interview starts
  (`standaloneProfileMissing`): setup refuses without them, Home disables
  "New interview" with a "Complete profile" button, and the form route refuses
  a new draft before writing anything. A new standalone draft stores
  `standalonePrefill(profile)` in `drafts.prefill`, which fills and locks
  Id10010/Id10010a/Id10010b/Id10002/Id10003 (none -> `veryl`, other ->
  `undetermined`); drafts started earlier keep no locks. Completion freezes
  SmartVA settings from the interview's own Id10002/Id10003 when none are
  frozen (`source: "interview"`).
- **Standalone home and Settings** (`src/nativeRoutes/standalone.tsx`, `settings.tsx`, `digitva-axim`): the home
  keeps the account name, the clock notice, the backup reminder card (its "Open Settings to back up" button opens
  Settings), New interview, the interview list, Settings and Lock now. The list is split into three tabs with
  counts (digitva-31ci): In progress (drafts), Pending coding (completed, not coded; the default when it has
  records) and Coded. Each row is titled with the deceased's name, age and sex (read from the draft answers by
  `listStandaloneRecords` in one query; the UUID titles a nameless record and sits under the name otherwise). Coded
  rows offer View, which opens the case in view mode with the saved cause-of-death summary. Standalone coding is one
  step: the DORIS button reads "Save cause of death" (`DorisPanel` `direct` prop) with no propose/confirm, because no
  second reviewer exists on the phone. The summary's Revise reopens coding pre-filled from the saved certificate and
  engine results, and the case's workflow events are served from the local store. Enrol this phone sits in Settings > Account;
  an unlocked standalone account's Settings > "Export and backup" holds Export my records, Back up this phone and
  Restore from a backup (`src/standalone/DataActions.tsx`). The home re-reads the last backup time on every focus,
  so a backup made in Settings clears the reminder. Consent lives in the `meta` table (`consent:draft:<id>`,
  `standaloneConsent:<id>`), so backup and restore copy those rows plus `draft-config:<id>` for each restored draft
  (an enrolled backup keeps only the unsent drafts' rows), and the export reads consent from `meta`; the old
  `consent_records` table is no longer written or read (`digitva-9xn9.3`).
- **Offline coding** (route `/offline-coding`, `src/nativeRoutes/offlineCoding.native.tsx`;
  reached from the "Local cases" row (`LocalCasesRow`, `src/ui/CodingCaseChips.tsx`) at the top
  of the Collect Plus Code tab (QueueScreen `topSlot`, coding mode, not the training or reviewing
  queue; gated `isPlusVariant() && canUseOfflineCoding(account)`; never on Home, see
  `docs/policy/field-data-collection.md`), which also stays in NativeCollectionGate's coding
  fallback, or from a standalone record's "Code" or "View"
  button, `src/nativeRoutes/standalone.tsx`): lists completed-unsent
  interviews (metadata only, no PII in the list), opens a case in the shared
  `CaseWorkspaceScreen` (as online coding) over a local `WorkspaceApi`
  (`digitva-9cll.22.8`): categories, sub-categories, summary and counts come
  from `src/workspace/localCategories.ts` over the draft's answers (irrelevant
  answers stripped as the server does at submit, `src/coding/irrelevantAnswers.ts`)
  and the bundled display pack `assets/va-display-WHO_2022_VA.json`
  (`scripts/export_offline_va_display_pack.py`; drift and golden-render tests in
  `tests/services/test_export_offline_va_display_pack.py` and
  `__tests__/localCategories.test.ts`). Attachments open one at a time on tap
  from the encrypted store (`src/workspace/media/LocalAttachmentMedia.native.tsx`);
  the private note lives in the store's meta (`offlineNote:<id>`), never synced;
  where the account's cached `offline_coding_quality` (from `/me/access`
  `offline_coding.narrative_qa_enabled`) has the project's NQA on, enrolled
  only, the workspace API serves the online NQA panel (`src/offlineQuality.ts`
  holds the form, a copy of `NARRATIVE_QA_FIELDS`), blocks the narrative
  category and the final until it is saved, and keeps it in meta
  (`offlineNqa:<id>`, bound to the answers hash, deleted with the draft);
  `src/sync.ts` sends it as `offline_coding.narrative_qa`, and a 422
  `narrative_qa_required` / `social_autopsy_required` keeps the coding like
  `offline_coding_invalid` until an NQA save clears the hold (`digitva-p8uj`).
  The display pack's `social_autopsy` category shows the social autopsy
  answers read-only offline, but the coder's Social Autopsy analysis is still
  not asked offline;
  SmartVA shows the local result. Every server-only call refuses. The COD
  section holds the unmasked `DorisPanel` driven by the offline engine
  (`src/workspace/offlineDoris.ts`), which saves to the per-interviewer store's
  `offline_coding` table (certificate, engine results, local digests,
  `process_token` `local-<uuid>`, `device_uuid` +
  `coder_profile_updated_at` provenance, and `answers_sha256` of the answers
  coded, so later edits make it stale). The row is deleted with its draft when
  an upload is acknowledged with a coding receipt; an interview sent with no
  saved code, or with a stale coding (sent under its own coded answers hash,
  server reply `refused coded_version_superseded`), keeps draft and coding
  (`coding-left:<draft>` meta stops resends at the same answers) until the
  coder's recode is sent and taken (`digitva-9cll.14`); a standalone store pushes it with the interview
  after adoption (device-collection-api.md "Standalone push"). Engine error payloads never surface
  or log (status `unavailable`). Screens are platform-split (`​.native`/`.web`
  twins) so the web export never pulls expo-sqlite.
- **Native sign-in opens no server page (digitva-mb0d.3, 2026-11-19).** On `src/nativeRoutes/sign-in.tsx`, "I have a
  sign-in code" redeems in the app with the welcome screen's code form and Code accepted step
  (`src/SignInCodeSteps.tsx`), then signs in through the screen's own submit; "Forgot password" posts
  `POST /api/v1/auth/forgot-password` (`requestPasswordReset` in `src/auth.ts`) and shows the server's message.
  The browser build still signs in through the server's web pages; older APKs keep opening those pages.
- **PIN lockout and reset (digitva-kfi, 2026-11-06).** Native store keys
  (`src/vault.ts`, `src/interviewerDb.ts`): each store's SQLCipher passphrase
  is a data key kept as a PIN-wrapped copy (`store_key_pin_<hash>`, SHA-256
  counter-mode stream over store secret, salt and PIN) and a reset copy
  (`store_key_reset_<hash>`) in SecureStore. A pre-digitva-kfi store keeps
  `secret:PIN` as its data key; the first correct PIN writes both copies (no
  rekey). Wrong PINs never wipe: `pinLockMs` waits 1, 5, 15, 60 minutes from
  the fifth in a row, counted from `pin_failed_at_<hash>`; the unlock screen
  shows the wait and "Forgot PIN? Sign in with password" when a reset copy
  exists. `signIn` grants a one-use, 5-minute reset for the user id the
  server returns (`src/pinResetGrant.ts`); `/pin-setup?reset=1` calls
  `resetInterviewerPin`, which re-wraps the data key under the new PIN and
  drops the fingerprint and screen-lock entries. A standalone account has no
  reset: after five wrong PINs the unlock screen offers "Forgot PIN?", a typed
  confirmation that runs `wipeInterviewer` and returns to `/standalone-setup`.
  Policy:
  [field data collection](../policy/field-data-collection.md), "Wrong PINs and PIN reset".
- **Try DORIS demo (WP6, 2026-10-30).** Collect Plus on Android only
  (`canTryDorisDemo()` in `src/dorisDemoAccess.ts`; plain Collect and the web
  never show it): Help > "Try DORIS (offline demo)" opens route `/doris-demo`
  (`app/doris-demo.tsx`, screen `src/nativeRoutes/dorisDemo.native.tsx`, `.web`
  twin redirects home). It needs no account: the header keeps its Help button on
  the sign-in, lock, enrolment and PIN screens in Plus, and the accounts list has
  it already. Offline only: `src/workspace/dorisDemo.ts` builds a
  `WorkspaceApi` over the same `createOfflineDorisEditor` and
  `createGuidanceRequester` as offline coding, answering only terms, codeinfo,
  selection check and process; saves say the demo saves nothing and every
  case, queue or server call refuses, and the editor's store refuses, so no
  SQLite write, draft, queue entry or request exists. It loads WHO's six
  synthetic certificates (`assets/doris-help-examples.json`, a copy of
  `resource/doris_help_examples.json` kept equal by a test; Metro does not watch
  outside the app root) or a blank one and processes what is on screen; WHO's
  recorded `observed` results are dropped when the file is read. The
  device-wide ICD-11 / DORIS switch is respected (off: a message and a link to
  Settings; turned on from there: wait for Continue). Engine start shows the
  engine's progress. No "Try on web" button yet (comes with WP7).
  `src/icd11DorisPreference.ts` decides the default once: plain Collect reads a missing
  preference as enabled and answered (no first-launch gate; an explicit stored off wins),
  Collect Plus reads it as off and unanswered, so `NativeIcd11DorisFirstLaunchGate` asks, rendering only the prompt (children unmounted) until answered.
- **React ICD-11 picker (digitva-9cll.2, 2026-10-29).** In every variant
  (Collect, Collect Plus, browser build; 2026-11-19), `IcdPickerModal` renders
  `src/workspace/doris/picker/IcdPicker.tsx`; `IcdPickerFrame` and
  `react-native-webview` are gone. No WebView, iframe or Bootstrap; it uses the DORIS
  kit and `theme.ts` tokens (light/dark). It speaks the web page's message
  protocol to `pickerBridge.ts`, so `WorkspaceApi` and the guidance routes are
  the only data path and the verification rule is unchanged. The server's
  `doris_picker_host.html` remains only for older APKs. Only final codes can be used: a
  category opens its hierarchy and an extension code is marked, with no Use or
  Build (`digitva-9cll.12`). Details:
  [DORIS COD Workflow](doris-cod-workflow.md).
- Offline replies (digitva-9cll.3, 2026-10-30): terms, codeinfo, selection-check
  and process are the server's replies, built by TypeScript ports of the
  server's rules over the on-phone engine, including the final-code refusal of selection-check (`whoEngineApi.ts`,
  `dorisTerminology.ts`, `dorisCertificate.ts`, `dorisProcessing.ts`) and
  replayed against the recorded golden sets in jest; errors are `ApiError`s
  with the server's codes. Limits, accepted: `certificate_digest` is the
  server's but `result_digest` binds the engine release, not a WHO image digest;
  the process token is `local-<uuid>`; the certificate seed from the interview is
  minimum-viable (sex, death/birth dates, estimated age) with provenance
  badges. Details: [Android Engine Interface](icd11-android-engine-interface.md),
  layer 6.

### Profiling

- **Dev build**: a local plus debug build is not made on the developer Mac (owner
  rule, 2026-10-25). Metro over USB (`npx expo start`, `adb reverse tcp:8081
  tcp:8081`) needs an installed build, which comes from CI; use it with Hermes,
  React DevTools and Android Studio once one is installed.
- **Profileable release** (built by `collect-plus-release.yml`): the plus config
  plugin (`addProfileable` in `plugins/with-android-collect-plus.js`) adds
  `<profileable android:shell="true"/>` to the merged manifest. The plain build
  gets no such tag. Use this build for representative numbers.
- `scripts/android-profile.sh <package> <out_dir> [interval] [duration]`: samples
  App Summary memory per process and filtered logcat (LMK, trim, kill, ANR).
- `scripts/android-trace.sh <out_dir> [seconds=30]`: records a Perfetto trace
  with `adb shell perfetto -c -` (text config on stdin) for atrace categories
  `am wm view dalvik sched freq gfx` and app tracing in both
  `com.causeofdeathindia.digitvacollect.plus` and its `:icd11` process. Start the
  work during the recording (for example the engine check). Open the pulled
  `.perfetto-trace` at https://ui.perfetto.dev.
- Trace sections (`android.os.Trace`, fixed names, always ended in `finally`):
  `icd11.init` (whole init), `icd11.copy` (data copy into `filesDir`), and
  `icd11.call` for every engine call (one fixed name; the op is not in it).
  Names never carry user input or certificate text.


## Unified phone coding access (`digitva-6rxf`)

Owner 2026-10-28: onboarded, standalone and demo are contexts of the same
workflow, keeping their existing separate stores and identities. Both APK
variants use the existing native online coding queue/workspace for enrolled
users with coding access. Server authorization remains authoritative. Plus
local ICD-11/MMS/DORIS tools additionally require self-coding and coder access
in the same project (standalone keeps its local self-coding flow). The direct
interview setting is not a coding permission. Capability changes preserve
unsent work; the engine starts only on an eligible offline coding route.
Startup and later local profile editing share one form and storage schema.
The lighter package still excludes offline engine assets. Experimental Plus
ships the engines and their reference data together, with no runtime package
download. Public WHO software redistribution still needs written clearance.

The queue's ✎ after "Your languages" opens `src/workspace/CodingLanguagesModal.tsx`
(phone and browser build), not the web `/profile/` page (`digitva-mb0d.2`):
`GET /api/v1/profile/` `available_languages`, then `PATCH /api/v1/profile/languages`
(device bearer or cookie with CSRF), and a save reloads the queue.

## Bundled SmartVA reference (`digitva-hs7e.13`, `.13.1`)

Plus stages the MIT Rust engine through `scripts/build-smartva-android.sh` and
`modules/digitva-smartva`. Its non-exported `:smartva` service calls the existing
C ABI, using embedded data and the `mobile-core` Cargo feature. The default
desktop build still includes reports; the phone excludes chart/font/workbook
dependencies. Algorithm 3.0.1 and Rust wrapper 3.0.2 remain unchanged.
iOS Plus links the same crate as a static library from `scripts/build-smartva-ios.sh`
and the ICD-11 engine as a NativeAOT framework from `engine-src/build-ios.sh`, in
the app process; see the iOS section of `icd11-android-engine-interface.md`.

`smartva/ensureLocal.ts` reserves the per-draft upload/editor lease before its
first await and coalesces completion and coding-entry requests. A valid completed
interview starts scoring after its durable save; opening local coding fills a
missing, failed or stale result once. Manual Run/Regenerate remains available.
Default-off device preference, current same-project permissions, both consent
decisions, valid completion and the frozen options snapshot are rechecked.
Missing old settings require explicit repair. Engine failure does not undo the
interview or block leaving the form; interruption is retried on coding entry.

The SQLCipher cache stores projected causes, controlled symptom descriptions and
answer/options/engine provenance. A changed identity invalidates the result;
matched upload acknowledgement deletes the draft and cascades its cache. Phone
results remain advisory; the server generates its own version-linked result.

Private release APK checks on 2026-10-28 passed on Android 15 (SM-E146B) and an
Android 13 emulator with no active network. Phone SmartVA process setup was 93 ms,
and adult/child/neonate scoring 245/34/28 ms. Sampled steady engine PSS was about
60 MiB; co-resident WHO engine about 526 MiB. WHO initialization still takes about
18 seconds on this phone. All 33 native libraries meet 16 KB alignment. Synthetic
checks establish function/parity, not clinical accuracy; full field acceptance
and distribution clearance remain open.

- Selected ICD Codes (simple COD panel) is an in-app Table A1 list from the bundled CSV asset `assets/who-2022-va-cause-list.json` (generated by `scripts/export_who_va_cause_list.py`); it needs no network and no server PDF.

## SmartVA card before the result (web coding, `digitva-k0fty`)

On the browser coding page the "SmartVA Analysis" card above the DORIS editor
(or inside the simple COD panel) is there even before a result exists: with no
result it shows "No SmartVA result yet", the status and Run SmartVA
(`SmartvaStatusPanel` with `placeholder`). The screen's SmartVA lifecycle polls
while a run is queued or running and reloads the case when it ends, so the
result (`SmartVaReference`) replaces the card in place. Coding mode only, and
never in a masked project before the result is served (masked Step 1 stays
blind); reviewing, view and the phone are unchanged.

## App update prompt after unlock

- Android sideloaded builds only (owner, 2026-12-15; `docs/policy/expo-client.md`,
  "Update check"). `AppState.unlocked()` (PIN, biometric, screen lock, first
  PIN setup) tells `subscribeUnlocks` listeners. The shell
  (`src/nativeShell/shell.tsx`) handles each unlock once, when the screen's
  account is known and unlocked. It checks only for an account with a usable
  server (not standalone, signed out or on an unknown server), and never on the
  Google Play build. It never checks at app start.
- `updateToPromptAfterUnlock` (`src/updateCheck.ts`) keeps one device-wide
  record in the `update_prompt` UI preference (SecureStore, not per account):
  the local day, offers shown that day, and the day's last answer. It makes one
  `checkForUpdate` per unlock. When that call gets no answer, the day's last
  answer is used. A release is offered only while it is newer than the
  installed version. After 4 offers in a local day it neither checks nor offers
  until midnight.
- The offer is the app's `ConfirmDialog` (a modal over the screen the user
  lands on): title `updatePromptTitle`, the version in `updatePromptMessage`,
  Download (`updateDownload`, opens the URL with `Linking.openURL`, as the old
  toast did) and Later (`updatePromptLater`). The app never installs anything.
  The start-up toast and `checkForUpdateDaily` are gone. The old
  `update_check_at` preference is no longer read.

## Case numbers on the phone and the browser

Phase 3 of `digitva-awv5d` (`docs/policy/case-numbers.md`).

- **Format and search.** `src/caseNumbers.ts` is pure (no React, no I/O), so
  web and native share it.
  - `formatCaseNumber` gives `XMP001-000123`. A second or later interview adds
    `/n`, never `/1`. The phone alias goes in brackets: `XMP001-000123/2
    [K4821-003]`.
  - `phoneAlias` pads the counter to 3 digits (`K4821-003`).
  - `fullCaseNumber` strips the import stamp from a masked id.
  - `caseNumberKey` and `caseNumberKeys` are the search keys. They ignore case,
    spaces and leading zeros. They accept the bare number, `/1` for a first
    interview, the alias (`K4821-3`) and old ids. `matchesSearch`
    (`src/ui/caseSearch.ts`) matches on them as well as on words. So do the
    browser Deaths and Collection lists.
  - The server adds `old_ids` (a list, `[]` when none) to each case row of the
    worklist and the case detail. `interviewRows.ts` appends it to the search
    fields, so Interviews finds a renumbered case by its old id. It also holds
    earlier-project numbers (`moved_project`). Older servers omit it.
- **Where it shows.**
  - Phone Interviews cards (`src/ui/interviewRows.ts`, `caseLabel`).
  - Reported deaths and case details (`caseNumberLabel`,
    `src/ui/caseSupport.ts`). This now shows the full number, not
    `Case 000274`.
  - The coding and review queue title (`caseTitle`,
    `src/workspace/QueueScreen.tsx`). It uses the item's additive
    `case_number`, `interview_seq` and `phone_alias` when sent, else the masked
    id without its stamp.
  - The coding workspace (`caseLabel`, `src/caseNumbers.ts`): the header
    and case strip, the details item and the Notes panel, now labelled
    "Case number" instead of "VA Form ID", the categories drawer title, and
    the held-case line of the queue. `parseWorkspace` keeps the additive
    `case_number`, `interview_seq` and `phone_alias` of `workspace.case`. A
    case without a number (an older server, or a case from before the
    numbers) shows the masked `instance_name` as before.
  - The Code now release message (`case_number` of the held allocation,
    kept by `parseOptionalAllocation`, else the masked id without its stamp).
  - The Sync sheet's unsent list (`summariseWork(db, deviceCode)`).
  - The superseded and server-kept notices (built from the upload ack in
    `src/sync.ts`).
  - The browser Deaths list, Collection list and case detail.
- **Phone code.**
  - `Device.device_code` (`src/auth.ts`) is stored from the enrolment reply
    (`storeEnrolment`, every enrol path) and from the
    `POST /intake/outstanding` reply on every sync (`rememberDeviceCode`).
  - The code is replaced when it differs. A malformed or missing code changes
    nothing and never fails a sync.
- **Phone counter.**
  - `src/phoneCaseCounter.ts` keeps one counter per enrolment in SecureStore,
    keyed by device id, so it is shared by every account on the phone. A new
    enrolment starts at 1.
  - The increment is written before the value is used, so a crash leaves a gap.
  - A new registration (`saveRegistration`, refusal-only included) and a new
    draft with neither `death_id` nor `client_death_id` (first insert in
    `createDraftStore`) take a value once. It is stored in the additive
    nullable `phone_case_seq` column of `registrations` and `drafts`, added by
    the local `migrate`.
  - The value is sent as `phone_case_seq` on `POST /deaths`, `POST /refusals`
    and the interview upload of such a draft. A resend sends the same value.
  - Standalone sandboxes never take one.
- **Renumbering.**
  - Every stored case write (`upsertCaseInTransaction`) sets `drafts.unique_id`
    to the server's number for drafts bound to that `death_id`.
  - Draft sync also takes `unique_id` from the server draft, matched by draft
    id. Nothing is matched by the number itself.
  - Rows from before this build keep no counter and show no alias.
