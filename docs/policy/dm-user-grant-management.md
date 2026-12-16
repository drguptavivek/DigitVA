---
title: Data-Manager User and Grant Management Policy
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-16
---

# Data-Manager User and Grant Management Policy

## Purpose

Data-managers may create users and manage grants within their own scope,
without requiring admin or project-PI intervention. What they may grant
depends on the project's kind:

- **Site projects** (today's rule, unchanged): `coder`, `coding_tester` and
  `data_manager` grants at their own project or project-site scope.
- **District (organizational) projects** (decision 2026-10-02): other data
  managers strictly below their own level, and interviewer, interview
  supervisor, coder, reviewer, coding-tester and viewer grants at any level of
  their subtree (supervisor since 2026-11-16, digitva-dcdb).

This policy governs the `/data-management/users` page and its supporting API
endpoints. The rule for who creates which grants is in
[Access Control Model](access-control-model.md), "Who creates which grants".
Every write on this page asks `authz.can_grant` (digitva-0wc stage 6); the
page offers only the roles below, so `site_pi`,
`project_pi` and `admin` grants stay on the admin panel for everyone.

## Route Family

All routes live under the existing `data_management` blueprint:

| Route | Method | Purpose |
|-------|--------|---------|
| `/data-management/users` | GET | User + grant management page |
| `/data-management/api/bootstrap` | GET | CSRF token and scope context |
| `/data-management/api/projects` | GET | Accessible projects |
| `/data-management/api/project-sites` | GET | Accessible project-sites |
| `/data-management/api/organization` | GET | Unit and cadre pickers for a district project: the units the caller may grant on, the project's cadres and level-cadre grid |
| `/data-management/api/users` | GET | User search |
| `/data-management/api/users` | POST | Create user |
| `/data-management/api/access-grants` | GET | List the grants the data-manager may manage (see "Visibility") |
| `/data-management/api/access-grants` | POST | Create or reactivate a grant the data-manager may create |
| `/data-management/api/access-grants/<id>/toggle` | POST | Activate/deactivate a grant the data-manager may manage |

## Eligible Roles

These routes accept:

- `data_manager` — scoped by their own grant
- in a district project, the In-charge (`site_pi` at a unit) and the
  `project_pi`, who pass the data-manager role gate there
  (`authz.effective_roles`) and write grants under their own rules in
  [Access Control Model](access-control-model.md), "Who creates which grants"
- `admin` — any scope, within the roles this page writes

## Scope Rules

A data-manager's own grants determine what they can assign.

### Site projects

Today's rule, unchanged.

#### Project-scoped data-manager

May assign grants at:

- **project level** — for any project where they hold a project-scoped
  data-manager grant
- **project-site level** — for any site within those projects

#### Site-scoped data-manager

May assign grants at:

- **project-site level only** — and only for the specific project-site pairs
  where they hold a site-scoped data-manager grant

A site-scoped data-manager **may not** assign project-level grants, even for
the project that contains their site.

#### Assignable roles (site projects)

Data-managers may only assign:

- `coder`
- `coding_tester`
- `data_manager`

Data-managers may **not** assign `admin`, `project_pi`, `site_pi`,
`reviewer`, `collaborator`, `collaborator_pii` or `interviewer`.

### District (organizational) projects

Decision 2026-10-02, implemented in digitva-0wc stage 6.

Each grant has a **subtree**: a `project` grant covers the whole project, a
`project_site` grant its (project, site) pair, an `org_unit` grant its unit
and every unit beneath it. One rule applies to every data manager of a
district project, whatever the scope of their grant:

- `data_manager` grants only **strictly below** their own grant, inside their
  subtree;
- `interviewer`, `interview_supervisor`, `death_reporter`, `coder`,
  `reviewer`, `coding_tester`, `collaborator` and `collaborator_pii` grants at
  **any level** inside their
  subtree, their own level included (`death_reporter` at unit scope only).

So a project-scoped data-manager assigns `data_manager` at project-site or
any unit level but never at project level; a unit-scoped data-manager assigns
`data_manager` only on units beneath their own unit; a site-scoped
data-manager assigns no `data_manager` grant, since nothing lies below a
project-site grant. Never on a unit above or outside their own.

Data-managers may **not** assign `admin`, `project_pi`, `site_pi`, In-charge
or mentor grants.

Cadre validation applies to every unit grant, and the mentor guard applies
when the grantee is a mentoring institute member (see
[Organization Model Policy](organization-model.md), "Unit-scoped grants" and
"Mentoring institutes").

### Admin

Admins bypass all scope restrictions. They can assign the roles this page
writes at any project, site or unit through this interface; other roles go
through the admin panel.

## Grant Lifecycle

### Creation

When a data-manager creates a grant:

1. The target user must be active.
2. The role must be assignable for the project's kind (see "Scope Rules").
3. The scope must fall within the data-manager's own scope; in a district
   project, for `data_manager`, strictly below their own grant.
4. If an inactive grant with the same user + role + scope already exists, it
   must be reactivated rather than creating a duplicate.
5. The grant status must be set to `active`.

### Toggle (activate / deactivate)

A data-manager may toggle grants that:

- they could create under "Scope Rules" (role and scope both)
- are not the current user's own `data_manager` grant

A data-manager may **not** toggle grants with other roles or grants outside
their scope. They also may not revoke their own `data_manager` grant through
this interface.

### Bulk assign adds, it never replaces (owner 2026-12-16, digitva-1bfhj)

A bulk assign (the users-grid Bulk Apply bar) creates or reactivates the chosen
role at the chosen scope and never removes that role from the person's other
units, so a person may hold one role on several units. Removing a role is a
separate action: `revoke_coder`, `revoke_all`, or Remove in the
row drawer. A request's `sync_scope` key is ignored. The existing role pairing
(a coder, reviewer or collaborator assign revokes `collaborator_pii` at the
same scope) is unchanged (owner 2026-12-16: kept) and is the only revoke an assign may cause. Moving a
role between units is an assign followed by a separate revoke; no bulk move
exists. Why: on 2026-12-16 a bulk Interviewer assign of JDR01 silently
deactivated the CHC05 interviewer grants of 71 users.

### Placement changes replace unit roles (owner 2026-11-17)

Editing a person's worker placement (`PATCH
/admin/api/organization/<project_id>/workers/<worker_id>`, the roster's
Move and Remove placement, the Organization panel's worker edit and
deactivate) changes their grants:

- Moving an active placement to another unit or cadre revokes (sets
  inactive) every active unit-scope grant the linked person holds in the
  project at the OLD unit, then grants the new level x cadre default roles
  at the NEW unit (the roster's "cadre defaults" operation).
- Deactivating a placement revokes their active unit-scope grants at its
  unit. Reactivating restores nothing; apply cadre defaults explicitly.
- Project-scope, site-scope and other-unit grants (cross-unit coding or
  supervision scope included) are untouched.
- All or nothing: if the actor may not revoke one of those grants or grant
  one default role, the whole edit is refused and nothing changes.
- Each revoke and grant is audited like any grant write; the response
  carries `grants: {revoked, granted}` for the UI.

### Account status (owner 2026-11-17)

A project's managers (data-manager, project PI, institute admin) set only
their own project's access to a person: grants and membership there. Only a
global admin switches a whole account (`va_users.user_status`) on or off.

- Project users grid bulk `activate_users` / `deactivate_users`: admin only,
  for every account (a single-project account included).
- Users grid row `active`, admin Users panel status and toggle: admin only.
- Roster import reactivates an inactive account only for an admin.
- Removing institute staff deactivates the account only when the institute
  created it, the person is staff of no other institute, and, unless a
  platform admin removes them, holds no active grant and no project
  membership.
- Revoking one's own project's grant (`/api/access-grants/<id>/toggle`)
  never changes the account's status.

## User Creation

A data-manager may create new users. Created users:

- receive status `active`
- provide `email` and matching `email_confirm`, or a unique 10-digit mobile
  number and no email (mobile-sign-in.md)
- never get an operator-entered password: every password is generated
  ([account-onboarding-and-passwords.md](account-onboarding-and-passwords.md))
- with an email, receive a verification email only; pressing "Verify my
  email" on its link emails them a generated password
- without an email, get a one-time sign-in code shown to the creator once
- first login shows a terms-and-conditions-only gate
- start with `pw_reset_t_and_c=False` so onboarding gate remains in effect
- must have at least one VA language selected
- receive `landing_page="coder"` by default

Creating a user through this interface also requires an initial grant payload:

- project selection first (project must be in DM-manageable scope)
- role and scope: any the DM may assign under "Scope Rules" (site projects:
  `project_site` for site-scoped DMs, `project_site` or `project` for
  project-scoped DMs)
- target project, site or unit must be inside the DM's own scope

## Visibility

### Grant listing

A data-manager lists the grants they may manage under "Scope Rules", within
their own scope:

- site projects: `coder`, `coding_tester` and `data_manager` grants
- district projects: grants of `interviewer`, `death_reporter`, `coder`, `reviewer`,
  `coding_tester`, `collaborator` and `collaborator_pii` anywhere inside their
  subtree, and `data_manager` grants strictly below their own (for an
  In-charge, at their own level too)
- never their own `data_manager` grant, which they may not revoke

They do not see `admin`, `project_pi`, `site_pi` or In-charge grants, nor any grant outside their scope.

From the user-details modal, a `Manage Grants` action navigates to the grants
tab and pre-applies the selected user's email as the grants-table text filter.
It also preselects that user in the new-grant form.

### User listing

Data-managers may search users (up to 25 results) and open per-user details.
Who they find depends on their grants:

- a project or project-site writer (`data_manager` at project or site scope,
  `project_pi`) and an admin search the whole platform by partial email or
  phone, so they can find an existing account and avoid creating a duplicate
  (owner, 2026-11-12, `digitva-9xn9.22`). Users within the caller's own
  project, site or unit scope come back with full email and phone. Users
  outside it come back with name, user id and masked email and phone (for
  example `vi***@gmail.com`, `******4321`), enough to spot a duplicate and
  grant access, and with no landing page, job title or account flags.
  Accepted risk (owner, 2026-11-12): because the search matches partial
  email and phone across the platform, a determined PI or DM can recover a
  masked address or number by repeated narrowing searches; the masking stops
  casual exposure only. No minimum query length or extra rate limit applies;

- a unit writer (a `data_manager` at a unit, an In-charge) finds and opens
  only the holders of grants it may manage and the staff of mentoring
  institutes attached to districts it covers. Holders of grants within the
  caller's own units come back with full email and phone, which the caller
  needs to manage them (owner, 2026-11-12, `digitva-9xn9.22`). Mentoring-
  institute staff outside that reach come back with no phone. Anyone outside that
  reach is found only through the exact email or mobile lookup below.

**Find by exact email or mobile, then add (digitva-i0zb).** A unit writer who needs
to grant someone with an existing account outside its area types that
person's full email address or full mobile number (field staff such as
ANM and ASHA often have no email of their own). The lookup matches the
whole value (email case-insensitive; mobile compared on digits only), no
partial match, no wildcard, among active accounts. An email returns at
most one person; a mobile number can return a few, since numbers are not
unique. Each match shows the person's name, email, status, job title
(digitva-04u4, once it exists) and their current posts: each unit where
they hold an active grant with the cadre held there (for example "ANM,
Sub-centre Rampur"), so the writer can confirm it has the right person.
It shows no phone, no roles and no site-project grants. A miss says "No account found; create one" and offers the
create-user form with the typed value filled in. A match offers
"Add grant", which opens the new-grant form with that person preselected;
the grant itself is decided by the normal rules (`can_grant`, cadre,
mentor guard). Finding a person by exact email does not let the writer
open their details panel or see their grants until it has given them a
grant it may manage. The lookup is rate-limited, since it says whether an
address has an account.

The details panel includes:

- account status (`active` / `deactive`)
- email verification status
- user VA language list
- in-scope active grant breakdown by:
  - project-level grants
  - project-site-level grants
  - unit-level grants (organizational projects)
- resend verification action (for unverified users)
- email update action only for users created by the same data-manager
- language update action for data-managers/admins; a change is audited as
  `coding_languages_changed` (actor, old and new list) as from Profile
  (owner 2026-11-17, `digitva-l9dp.5`: the account is shared, so the change
  reaches every project)
- a `Manage Grants` action that opens the grants tab focused on that user

## Roster User Panel (owner 2026-11-16, digitva-eyp3)

On the Project roster (`/admin/project-roster`) and Project Setup "All
Users", clicking a person opens one page for that person in that project
(`/admin/project-roster/<project_id>/people/<user_id>`, with a "Back to
roster" link).

**Who.** The roster gate (`_guard(project_id, roster=True)`: admin, the
project's PI, a project-scope data manager of it) answers 403 to anyone
else. A person not on that project's roster
(`organization_service.on_project_roster`) is 404, so the page cannot probe
for accounts.

**Shown.**

- Profile: name, age (from `year_of_birth`), sex, languages
  (`vacode_language`); contacts as the roster grid already shows them.
- Effective grants: the person's active grants in this project only, for an
  admin too (owner 2026-11-29, replacing "every project the viewer
  manages"). Grants in other projects are neither listed nor counted.
- Phones: `device_auth_service.list_account_devices` (label, model, last
  seen, signed in or not). No tokens, keys or device secrets.
- Activity: the person's submission actions in this project
  (`_build_activity_rows(project_id=…, user_id=…)`, reduced to time, action
  and form id), and their account security events of these types only:
  `web_sign_in`, `web_sign_in_failed`, `device_enrolled`, `device_revoked`,
  `device_session_opened`, `device_session_revoked`, `mobile_code_issued`,
  `mobile_code_redeemed`, `mobile_code_voided`, `sign_in_qr_issued`,
  `sign_in_qr_redeemed`, `password_generated`, `factor_reset`,
  `email_verified`, `verification_email_sent`, `account_created`,
  `account_reactivated`, `project_member_added`, `coding_languages_changed`,
  and the new `account_profile_changed`, `password_reset_sent`,
  `removed_from_project`. Type, time and actor name only; event detail is
  not shown.

**Who may change the account.** Name, age, sex, languages and the reset
email change the person's account everywhere, so a non-admin (PI or data
manager) may do them only when all of these hold. It is the sign-in-code
roster rule (`mobile_sign_in_service.issuable_user_ids`) without its
verified-email and live-phone clauses:

- the person is on this project's roster, active, and not an admin;
- they are a member (`map_project_members`) of no project outside the
  viewer's managed projects, except a bare membership (no grant there) added
  after they held an active grant in one of the viewer's projects (dated by
  its later of creation and last update, so reactivation re-dates it)
  (mobile-sign-in.md section 3, `digitva-l9dp.3`);
- they are not an active mentoring-institute member or administrator
  (`digitva-l9dp.2`);
- the viewer manages every active grant the person holds anywhere, or the
  person holds no grants at all.

Otherwise the page shows these fields read-only and says the account is
shared with other projects.

**Edits.**

- Name, year of birth (entered as year or age, stored as year, validated by
  `VaUsers.set_interviewer_profile`), sex and languages. Name rules as the
  admin grid (1–128 characters, no leading `= + - @`). Each save is one
  `account_profile_changed` security event naming the fields changed, never
  their values. The phone reads these from the server; a person may still
  change their own year of birth and sex from the phone
  (`PATCH /api/v1/profile/interviewer`), and the later write wins.
- Reset password: a verified email gets the standard single-use reset link
  at its own address (`password_reset_sent`, rate limited), the same send as
  the admin action; nobody sets a password for someone else. An unverified
  email gets "resend verification" instead; a mobile-only account gets
  Generate code under the existing roster rule
  (`may_issue_code_in_project`).
- Resend verification email (digitva-rneg): for a person on this project's
  roster whose email is not yet verified, so a manager can re-invite someone
  whose first link expired. Who may: the same roster guard as the rest of
  this panel (`_guard(roster=True)` and `_roster_person`), so admin and
  whoever may manage this roster; a view-only mentor data manager is
  refused. It sends a fresh single-use link to the address on file only, so
  unlike reset password it skips the shared-account gate on purpose,
  because the link goes only to the address on file. Each send is one
  `verification_sent` security event. Rate limited
  (20 per hour), CSRF-protected (`X-CSRFToken`); logs carry neither the
  address nor the token. Available in the person page Actions and the
  project People table. The admin Users panel keeps its own admin-only
  action; both share `send_verification_link`.
- Remove from this project: set every active grant the person holds in this
  project (project, site and unit scope) inactive, mark their workers in it
  inactive, and delete their membership row (it has no status column; the
  audit event keeps who added them and when). All or nothing: if any of those
  grants is one the viewer may not revoke (`authz.can_grant`, e.g. a PI or
  mentor grant for a data manager), nothing changes and the page names the
  roles. Not offered for oneself or, to a non-admin, for an admin account.
  The account, its password, phones and other projects are untouched.
  Submissions and death reports the person made stay; nothing is reassigned
  or deleted. The revoke reaches the phone through `access_changed`, and
  unsent work on the phone is not deleted. Audited as `removed_from_project`
  with the project id and counts.

**Drawer (owner 2026-11-29).** Project Setup "All Users" opens the same
panel as a side drawer from each row's Edit, shows the project code and
name, and shows email and mobile read-only. On top of the page it offers,
all through endpoints that already enforce their own rules:

- Placement: the grid's Place / Edit / Remove editor (cadres offered are the
  ones defined at the unit's level; a move replaces unit roles as in
  "Placement changes replace unit roles"). Placing a person again at a unit
  and cadre they already hold returns that placement unchanged (201), so a
  repeated submit adds no second worker.
- Grants: Remove on each active grant, and a folded "Past grants" list (this
  project's inactive grants, newest change first, at most 100) with
  Reactivate. Both use the grant toggle (admin or data-management route, as
  the grid) with `expected_status`, so a stale drawer's click is refused
  (409) instead of the opposite change. The standalone page stays read-only.
- Phones: Sign out (only this person's sessions on that phone end; its data
  stays: `DELETE /api/v1/users/<id>/devices/<device>`) or Revoke (Retired /
  Lost or stolen: the Users page's per-person revoke and its shared-phone
  rule).

Data managers get no account-level power here: no deactivation, no email
change beyond the existing creator rule, no admin flag.

## Roster Members Export

`GET /admin/api/projects/<project_id>/users-grid/members/export.csv` downloads
the project's roster people as `name,email,phone`, the columns of the members
import, so the file uploads unchanged to another project. Allowed to whoever
passes the roster guard: admin, the project's PI, a project-scope data
manager. Rows are the users grid's rows (`get_project_users_grid`) minus
deactivated accounts and accounts with neither email nor a valid mobile; the
phone is the canonical ten digits (`canonical_mobile`, starting 6-9) or blank.
Cells that a spreadsheet would run as a formula get a leading apostrophe.
The import takes at most 150 rows per upload, so a larger export is split.
Audited as `project_members_exported` (actor, project id, row count; no
person data). 30 requests an hour per caller.

**Export MIS** (`.../users-grid/members/mis.csv`, same guard, export
permission and rate limit) is a report, not an import file. The button
opens a dialog: "Include deactivated users" and "Include users removed from
the project" (both off by default; `include_deactivated=1`,
`include_removed=1`), and accounts created All, Today, Last 3 days or Last 7
days (`added=all|1|3|7`, counting today, in the downloader's timezone). Columns: Name, Email, Phone,
Status, Date created, Email verified, Date email verified (the last
`email_verified` security event; blank for accounts verified before that
event was recorded), Mobile onboarded and Date onboarded (the person's first
device session, ever; both email and onboarding columns are account-wide, so
they can reflect activity in other projects, which the owner accepted on
2026-12-11), Date deactivated (`va_users.user_deactivated_at`,
stamped by a model hook on every status change; blank for deactivations
before 2026-12-11), Date removed from project (the last
`removed_from_project` event here, for a person with no active grant or
membership left; such people are listed even though the users grid drops
them, with Email and Phone left blank: owner decision 2026-12-11, since
their current contact details are not the project's to hand on), and Units and roles (`[Place: Role, Role]; ...`,
project and site grants first, a PII coder or reviewer marked `(PII)`).
Dates are in the downloader's timezone. Audited as
`project_members_mis_exported` with the row count and the options chosen.

## CSRF

All mutating endpoints require a valid CSRF token in the `X-CSRFToken` header,
consistent with the application-wide CSRF policy.

## Audit Expectations

Grant creation and toggle operations should be auditable through the existing
grant record timestamps (`grant_created_at`, `grant_updated_at`) and the
`notes` field.

## Separation from Admin Panel

This interface is intentionally separate from the `/admin/` panel:

- Data-managers access it through their own dashboard at
  `/data-management/users`
- The "Manage Users" button on the data-manager dashboard links to this page
- Admins may also access this interface, but they already have the full admin
  panel available

The admin panel retains its own user and grant management with full
role-assignment capabilities.
