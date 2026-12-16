---
title: Organization Model Policy
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-16
---

# Organization Model Policy

## Purpose

Health-system deployments organize VA work along the public health hierarchy
(State / Province > District > Block / Taluka / SDH (optional) > CHC >
PHC / UPHC (PHC-AAM) > Sub-centre > Village, where a State / Province can
contain multiple Districts), not along research sites. This policy defines how
a project describes that hierarchy, who sits where in it, and what the codes
mean for ODK forms, coding scope and reporting.

- How it is implemented, what the work turned up and what is still open:
  [Health-System Organization Model — Implementation Report](../current-state/health-system-organization-model.md)
- Roles and scopes generally: [Access Control Model](access-control-model.md)
- Planning context:
  [the plan](../planning/health-system-organization-model-plan.md)

## In plain terms

This section orients a reader who is not implementing the code. The rules that
govern behaviour are the ones below it; where the two ever disagree, the rules
below win.

Nobody in DigitVA simply *has* permissions. Permission is handed out one record
at a time, and each record says three things: **who** (a person with a login),
**what job** (the role: interviewer, coder, reviewer, coding tester, data
manager, viewer, viewer with names, in-charge, site PI, project PI, admin),
and **where** (the scope — the boundary that job applies inside).

The system never infers. If no record says a person may do something, they may
not. Access is not inherited from a job title, from seniority, from being
someone's supervisor, or from a field being left blank. A data manager who
should also code needs a second record saying so.

The "where" used to be a research shape — Project > Site > Form — which suits a
study with a handful of field sites. A health system is a tree instead, where a
State / Province can contain multiple Districts:

```
State / Province (optional)
 └─ District
     └─ Block / Taluka / SDH (optional)
         └─ CHC                community health centre
             └─ PHC / UPHC     primary / urban primary health centre (PHC-AAM)
                 └─ Sub-centre (SC-AAM)
                     └─ Village (optional)
```

A project now describes its own tree, and a permission record may point at any
node of it. **Pointing at a node means that node and everything beneath it.**
Point at the CHC and the person covers that CHC, its PHCs, their sub-centres
and villages. Point at one PHC and they cover that branch only — not the CHC
above, not the neighbouring PHC.

A **cadre** is the health-system job title: SMO, MO, CHO, ANM, ASHA. Each
project fills in a grid saying which cadres exist at each level of its tree and
what they may do there — at a PHC an MO may code a death while a CHO may fill
the form but not code it.

The cadre is **not itself a permission**. It is a check made when the
permission record is written. Think of a keycard: the role is what kind of card
it is, the scope is which doors it opens, and the cadre is the job title
printed on the front. Whoever issues the card refuses to print "coder" for
someone whose title may not code at that location — but once the card exists,
the door reads the card, never the printed title. So a coder record at a PHC is
refused for a CHO and accepted for an MO; afterwards the cadre stands as a
record of who the person is.

Incoming submissions are attributed to a unit automatically: the form carries
the unit codes, and DigitVA reads the most specific one the interviewer
answered. Where that fails, the submission waits in a data manager's queue to
be assigned by hand.

The two halves then meet: a coder sees the deaths of their own units and no
others. A project may also fix the level within which coding happens — only
the PHC's own deaths, or anything within the CHC — and say whether people
above that level may code at all or only look.

Projects that do not use an organization tree are untouched by all of this
and keep working exactly as they did.

## Baseline

- Every project may define its **own** organization tree. Projects without a
  tree keep today's Project > Site > Form behaviour unchanged.
- A tree has ordered **levels** (`mas_org_level`), each with a `level_code`, a
  `depth` (1 = top) and an `is_optional` flag. Depth is the only hierarchy
  rule.
- A tree has **units** (`mas_org_unit`). A unit belongs to one level and to
  at most one parent unit at a shallower level. Levels strictly between the
  parent's level and the unit's level must all be optional; otherwise the
  parent must be at the next level up.
- A unit carries: code, name, address, phone, latitude/longitude, Google Maps
  URL, remarks, active flag. Address, phone, coordinates, map URL and remarks
  are optional.
- **Cadres** (`mas_cadre`) are defined per project. The level × cadre grid
  (`map_org_level_cadre`) records which cadres exist at a level, the
  unit-scope roles each may hold there (`allowed_roles`) and the roles
  pre-ticked at enrolment (`default_roles`); see "Allowed and default roles
  per level × cadre" below. The five permission flags (`can_fill_va_form`,
  `can_code_va_form`, `can_supervise_interviews`, `can_edit_interviews`,
  `can_report_deaths`) and `CADRE_FLAG_BY_ROLE` were retired by
  `digitva-4650`: their columns stay in the database, unread, until a later
  migration drops them.
- **Workers** (`mas_org_unit_worker`) are people attached to a unit with a
  cadre; they may or may not have a DigitVA login. A worker's cadre must be
  defined at the unit's level.
- Creating a worker in the Organization panel also provisions the selected
  level × cadre's configured default roles at that worker's unit. When defaults
  exist, an email or valid sign-in mobile number is required. The worker,
  linked account and authorized grants are saved together; no separate grant
  creation is needed. Empty defaults keep a roster-only worker. Allowed
  roles alone do not invent grants.
- Existing accounts keep their profile and password. Administrators may create
  a new account through this flow; project PIs may link existing active
  accounts only, as in the project-users import. New email accounts receive
  the verification invitation; new mobile-only accounts receive a one-time
  sign-in code shown to the creator. The account holder obtains the generated
  password through the existing onboarding flow, never through the creator.
  Missing email delivery is reported explicitly. Editing an existing roster
  entry does not silently change its grants or reset its password.
- A cadre cannot be removed from a level (its grid row deactivated) while
  active workers of that cadre sit at units of that level; deactivate or move
  them first. The import applies grid deactivations after workers, so one
  file may do both. A deactivated cadre takes no new worker and no worker
  moved onto it; workers already holding it keep it and stay editable
  (`digitva-zu3`, 2026-09-27).

### Allowed and default roles per level × cadre (owner 2026-11-25, `digitva-4650`, built)

Cadres are the project's own; the code does not decide which roles need
permission. For each cadre placed at a level the project sets two lists:

- **Allowed roles**: the unit-scope roles (`ROLES_ALLOWING_ORG_UNIT`) a person
  of this cadre may hold at a unit of this level. Every role is gated this
  way, not only coder, interview supervisor and death reporter.
- **Default roles**: a subset of the allowed roles, pre-ticked when a worker
  of this cadre is enrolled at this level. Allowing a role adds it to the
  defaults; the operator may then untick it. Disallowing a role removes it
  from the defaults. Defaults apply to enrolments from then on; existing
  workers' grants are not touched.

Rules:

1. **Every health-system (Tier 3) unit grant names a cadre**, and that
   cadre's allowed roles at the unit's level include the grant's role.
   Checked when a grant is created, changed or reactivated
   (`validate_org_unit_grant`), as today.
   **Mentoring-institute members (Tier 2) hold mentor grants, which carry
   no cadre and are always Non-PII** (owner 2026-11-25). Their active
   institute membership plays the part a cadre plays for health-system staff:
   they may hold coder, reviewer, coding tester, Viewer (Non-PII) and data
   manager, at any unit inside a district their institute is attached to
   (`check_mentor_grant`). A mentor data manager is Non-PII, like every other
   mentor grant; mentor grants lapse with the membership, data manager
   included. Their coder grants no longer borrow the first coding cadre at
   the level (the mentoring presets write them without a cadre).
   **The only way to give a mentor PII** is to make them part of the health
   system as well: enrol them as a worker with a cadre at a unit of the
   attached district. Grants carrying that cadre are health-system (Tier 3)
   grants under the cadre's allowed roles, and see PII by the Tier 3 rule,
   alongside their unchanged mentor grants. What marks a member's grant as
   health-system is an active worker record for them at that unit with the
   grant's cadre; a cadre without one is refused. No other exception grants a
   member PII.
   Tier 1 users (project PI, project-level data manager and viewers) hold
   project-scope grants, which never carry a cadre. Sites-only projects (no
   tree, no cadres) keep their present rule.
2. **Interview supervisors always may correct submitted interviews** in
   their reach. The "Can edit interviews" tick goes. In-charge and data
   manager keep their present powers, which do not include interview
   correction ([Interview Revisions](interview-revisions.md), "Supervisor
   correction").
3. **No new roles.** A cadre (MO, CS, SMO) is not a role; which roles it may
   hold is the allowed list.
4. The level × cadre grid shows one row per cadre at a level with its allowed
   roles and its default roles. The "Who can do what?" cards edit the same
   allowed roles, one role across all cadres, and name the role each card
   sets. The grid's header stays visible while the grid scrolls.

Data change (two migrations, each additive or reversible; the second runs
only after staging has run the first; access-changing data steps run apart):

- `map_org_level_cadre.allowed_roles` (unit-scope role array) is filled from
  what is true today, so nobody loses a role they hold: the ticked flags
  (`can_code_va_form` → coder, `can_supervise_interviews` →
  interview_supervisor, `can_report_deaths` → death_reporter,
  `can_fill_va_form` → interviewer), the row's `default_roles`, and every
  role held by an active unit grant of that cadre at a unit of that level.
- The code switches to `allowed_roles` with the first migration
  (`c3a7e1f9d4b2`, built); the five flag columns are no longer read or
  written. The second migration drops them; its
  downgrade rebuilds them from `allowed_roles`, with `can_edit_interviews`
  set wherever interview_supervisor is allowed, matching rule 2.
- Supervisors whose cadre was not ticked "Can edit interviews" gain
  correction. Before deploying, the owner gets that list for the
  environment (12 in dev on 2026-11-25).
- Mentor members' unit grants that carry a borrowed cadre with no worker
  record behind it stay Non-PII. Clearing that cadre is a separate,
  per-environment step the owner approves, like the revoke below: listed
  first, with the old cadre id kept in a dated note on the grant and a
  `grants.log` line. The
  migration itself is additive only. Mentor members who are also enrolled as
  workers (8 grants in dev on 2026-11-25, seeded MO mentors) gain PII on
  those grants; the owner gets that list per environment before deploying.
  Grants held by mentor members feed the `allowed_roles` backfill only when
  backed by a worker record, so a health-system cadre is not widened by
  mentor grants.
- Mentor members' data manager unit grants lose PII (none in dev on
  2026-11-25). Before deploying, the owner gets that list for the
  environment; anyone who still needs PII is enrolled as a worker with a
  cadre first.
- Active health-system unit grants with no cadre are revoked, with a revoke reason in the
  grant record and `grants.log`, in a separate step after a verified backup.
  The owner approves the list per environment first (12 in dev on
  2026-11-25, all test accounts); the account is then re-enrolled through
  Workers with a cadre. Seed and demo commands enrol with a cadre.
- Mentor members' unit grants whose role is outside the mentor roles
  (coder, reviewer, coding tester, Viewer, data manager) and that no worker
  record of theirs backs are revoked the same way: left active, a legacy
  interview supervisor grant would let a mentor correct interviews (rule 2).
- All three steps are `flask org cadreless-grants`: without flags it lists
  the cadre-less health-system unit grants, the mentor grants outside the
  mentor roles and the borrowed mentor cadres, and changes nothing;
  `--apply --actor <admin email>` revokes the first two sets and clears the
  third (a dated note on each grant and a `grants.log` line).
- The organization workbook stays. Its `level_cadres` sheet replaces the
  five flag columns with `allowed_roles` (role names separated by `|`, like
  `default_roles`). A workbook that still carries the old flag columns is
  refused with the unknown headers named; export a fresh one.
- The mobile app is unaffected: it reads the user's grants, never the grid.

## Project structure mode

### Spreadsheet setup

- The project-users XLSX template contains a blank, import-compatible first
  worksheet and dropdowns sourced from the project's active units and cadres.
  Cadre choices match the selected unit's level. Roles remain explicit or may
  be left blank to use the configured defaults; language codes support the
  existing semicolon-separated format. Instructions and an example live on a
  separate sheet so they cannot become accidental user rows. Dropdowns help
  entry; the server still validates all uploaded rows and authorization.

- An organization-mode project offers blank CSV and XLSX units templates with
  the existing unit import columns. Administrators and that project's PI may
  dry run and apply either format through the organization importer. A blank
  `parent_code` creates an unplaced **new** unit for later mapping; for an
  existing unit it preserves the parent. Missing units are not deactivated
  unless the operator explicitly selects that option.
- Separate CSV and XLSX project-users templates have
  `email,name,role,org_unit_code,cadre_code,language_codes,phone` columns.
  `org_unit_code` blank explicitly grants the whole project; a populated code
  grants that unit and its descendants. `cadre_code` is permitted only with a
  unit grant and is checked against that level's permissions. A blank cadre
  preserves an existing active grant's cadre. `language_codes` is a
  semicolon-separated list of active language codes, required with `name` for
  a new account. A blank `role` on a row that names both a unit and a cadre
  stands for one grant per default role of that cadre at that unit's level
  (see "Default roles per level x cadre" under Unit-scoped grants); each is
  checked like a named role, and a row that names a role gets only that role.
- Both imports read the first XLSX worksheet. CSV accepts UTF-8 with optional
  BOM or Windows-1252, comma or semicolon separators (including Excel's
  `sep=` preamble), spaces and case differences in headers, and trailing
  empty columns only if every corresponding cell is empty. Unexpected
  populated columns, malformed quoting, repeated normalized unit codes,
  invalid active flags, control characters and formula-shaped stored text
  are rejected during preview and apply. The same validation rules apply to
  both formats. File streams are capped at 1 MB for users and 5 MB for
  organization data; multipart requests have a further 64 KB allowance.
  XLSX files are also checked for at most 100 ZIP entries, 50 MB total
  uncompressed content, and bounded worksheet dimensions before parsing.
- An admin may create invite-only accounts and grants. A project PI may grant
  roles to existing active users in their own project only, excluding
  `project_pi` and `admin`. Existing account profiles are never changed.
  Imports validate every row and authorization before writing, reject duplicate
  grants in the file, apply in one transaction, and are safe to rerun: existing
  grants are retained or reactivated without removing other grants. Invitations
  are queued only after the transaction commits. The result distinguishes
  queued invitations from known skips and queue failures; asynchronous email
  delivery is not confirmed by the import response.

Every project states how it is structured, in
`va_project_master.project_structure_mode`:

- **`sites`** (default) — the older Project > Site > Form shape.
- **`organization`** — the newer health-system unit tree this policy governs.

Rules:

- Only an `organization` project may have its tree written: levels, units,
  cadres, the level × cadre grid, workers, per-unit coding gates, workbook
  import (dry run included) and the seed template. Writes to a `sites`
  project are refused (HTTP 409; the `flask org` seed/import commands exit
  with an error). Reads and exports stay open.
- The admin Organization panel lists only `organization` projects and selects
  none until the admin picks one.
- The mode is set explicitly in the Projects panel ("Structure"). A project
  moves to `organization` freely. It may not move back to `sites` while it has
  any active unit; the admin deactivates the units first. Nothing is deleted.
- Every `organization` project has one automatic site, created and mapped by
  the app, because web forms are materialized per project-site and a project
  with no site can collect nothing. Its `site_name` is
  `Sites_in_project_<project_id>` (that name, mapped to the project, is how
  the app finds it again), its `site_abbr` is the project id, and its
  `site_id` is the first unused `O` + three digits (`O001`, `O002`, ...):
  `site_id` is four characters, and a form id is project id + site id + two
  digits. It is ensured when a project is created as `organization` and on
  every save of an `organization` project (the switch from `sites` included);
  a deactivated auto site or mapping is reactivated, and when web intake is on
  its web form is materialized. Switching back to `sites` leaves the site and
  its mapping as they are. Projects that became `organization` before this
  rule get theirs from `flask org ensure-site [--project ID]`.
- Existing projects were backfilled: any project that already had a level or
  unit row became `organization`; every other project is `sites`.
- The mode gates editing only. Coding scope, submission routing and grants
  still key off the tree itself, exactly as described below.

## Codes

- Unit, cadre and worker codes are unique **within one project only**. The
  same code may exist in another project with a different meaning.
- Codes are stored upper-case and may contain letters, digits and underscore
  (1 to 32 characters). Level codes are lower-case.
- A unit's `path` is the chain of unit codes from the top of the tree
  (`D01.C01.P01`). Renaming or moving a unit rewrites the paths of its whole
  subtree.
- ODK forms carry one field per level, named `org_<level_code>_code`
  (`org_district_code`, `org_chc_code`, `org_phc_code`, ...). The value is the
  unit code. DigitVA exports the matching XLSForm `choices` rows
  (`list_name = org_<level_code>`, `name` = unit code, `label` = unit name,
  `parent_code` = filter column) so form authors never type codes by hand.

### Using official geography codes as unit codes

Where an official code already exists for a unit — an Indian census state code
(`06` Haryana), a district code (`088` Faridabad), an LGD code — **use it as
the unit code**. Do not hold a separate code and map between the two. The unit
code is read by three things at once: submission routing (`org_<level>_code`),
the XLSForm and web-form choice lists, and reporting. One value serves all
three; a mapping table would be a second source of truth for the thing that
must not drift.

One constraint decides how far down the tree that can go: **unit codes are
unique per project, not per level.** Official codes are not. Census state and
district codes happen not to collide with each other, so `06` and `088` coexist
safely in one project. Below district they repeat across parents — two blocks
in different districts may both be `0123` — and the second insert is rejected.

The rule:

- where the official code is unique within the whole project, use it bare
- below that, prefix with the parent using an underscore (`088_0123`), and do
  not put the bare official code in the unit code at all

Two consequences of that rule, both easy to assume wrongly later:

- **The value in `org_<level_code>_code` is not always the bare official
  code.** State and district stay bare (`06`, `088`) and so line up with the
  legacy `survey_state` / `survey_district` those forms already carry. Block
  and village do not. Anything reporting by census geography must therefore
  read the **state and district levels by name**, never "the deepest code on
  the submission".
- **Prefix with the parent, not with the full path.** `unit_code` is
  `String(32)`, and `CODE_RE` (`app/services/organization_service.py`) allows
  only `[A-Z0-9_]` — **no hyphens**, even though Postgres 17's ltree would
  accept them. So the separator is an underscore. `088_0123` fits comfortably;
  a four- or five-level prefix chain would not. Full-path codes are the one variant the column cannot
  hold — if anyone proposes them, the column is the constraint to raise.

State this when a project is seeded. It is cheaper than discovering it as a
failed import halfway through loading a state's villages.

### Official geography codes, facility ids and boundary maps (owner decisions 2026-10-27)

That point has come. Health-system projects name units after facilities
(`DH01` District Hospital, a CHC, an SDH). Areas and facilities have their
own official ids, and DigitVA runs in other countries too. So the unit code
stays as it is, and every unit gets optional, country-neutral official ids
alongside it.

- **Geography code: `geo_scheme`, `geo_level`, `geo_code`.** The official
  code of the administrative area the unit belongs to. Each facility carries
  the code of the area it sits in.
  - `geo_scheme` names the coding system: `lgd` (India's Local Government
    Directory), `pcode` (OCHA P-codes), `geoboundaries` (shape ids),
    `iso3166_2`, or a national scheme such as `inegi` (Mexico).
  - `geo_level` is `adm1` to `adm4`, labelled per project. India: state,
    district, sub-district or block, village.
  - India's usual pairings: a district or district hospital takes the
    district LGD; an SDH or taluka takes the sub-district LGD; a CHC takes
    the block or sub-district LGD; a PHC or sub-centre takes its block or
    village LGD; a village takes the village LGD.
  - Codes are not unique: several facilities share an area. They are
    indexed for lookup.
- **Area type: `area_type`.** `rural`, `urban` or blank, for the area the
  unit serves. DigitVA captures rural/urban nowhere else: the WHO VA form
  does not ask it.
  - **Proposed from the geography code:** an LGD village is rural; an LGD
    urban local body is urban.
  - **Proposed from facility type:** UPHC and urban AAM are urban.
  - An editor confirms or sets it. A case inherits its unit's area type for
    reports. Blank means "not captured", never a guess.
- **Facility id: `facility_scheme`, `facility_id`.** For example `hfr` (ABDM
  Health Facility Registry) or `nin` in India, or a national master facility
  list or DHIS2 org-unit id elsewhere. Unique within a project when set.
- **Boundary packs per project.**
  - **Who uploads:** admins and Project Setup editors.
  - **What a pack is:** one GeoJSON file per level, plus the scheme, the
    level, the property holding the code and the one holding the name. A
    licence and attribution are required.
  - **Before activation:** DigitVA previews which units matched a shape by
    code and which did not, and shows the map. Nothing goes live before
    then.
  - **Versions:** each upload is a new version; the old one is kept for
    rollback.
  - **Sources:** India uses the Survey-of-India-derived files
    (`drguptavivek/soi-geojson`). Elsewhere, geoBoundaries (CC BY 4.0) or
    OCHA COD-AB with P-codes.
- **Upload checks, since the files come from outside.**
  - Size caps per file and on shape count.
  - Polygon and multipolygon shapes only.
  - WGS84 latitude and longitude only. Projected files are refused with a
    clear message.
  - Every property except the chosen code and name is dropped. Names are
    escaped wherever shown.
  - Stored privately and served only to signed-in users of that project.
  - Audited.
- **Simplification on upload.** Port `build_web_data.py` from
  `drguptavivek/soi-geojson`, using shapely only (no geopandas):
  - Douglas-Peucker with topology preserved, with tolerances per level
    (about 0.010 degrees for states, 0.002 for districts, 0.0005 for
    sub-districts);
  - 5-decimal coordinates;
  - a label point per shape.
  
  Each shape is simplified on its own, so shared borders may show hairline
  gaps at close zoom. That is acceptable for display.
- **India's depiction.** An India project uses only the
  Survey-of-India-derived pack. No uploaded or international dataset draws
  India's national outline. Per-state district maps avoid the national
  outline altogether.
- **Facility points.** Units already store latitude and longitude, so maps
  can show facilities as points on the boundaries, in any country, with no
  codes needed.

**What maps and codes are for:** maps match units by (scheme, code) against
the active pack. A unit with no code shows as "not on map", never matched by
name. Reports by official geography read these codes, since the deepest code
on a submission stays unreliable for that (see above).

**What they are not:** routing, form choice lists and grants keep using the
unit code alone. Geography and facility ids never drive submission routing,
so a missing or wrong code cannot misroute a case.

**Entry:** on the org unit form, and as optional `geo_scheme`, `geo_level`,
`geo_code`, `area_type`, `facility_scheme` and `facility_id` columns in the unit import
and export (blank leaves the stored value unchanged). Admin and
project-setup editors only; changes are audited like other unit edits.

## Lifecycle

- Nothing in the organization model is deleted through the application.
  Deactivation is the only removal.
- **Deactivating a parent unit with active child units (owner decision
  2026-10-26, `digitva-ewa5`):** Deactivating (removing) a parent unit that has
  active child units must **never** silently deactivate its child units or leave
  them orphaned. Instead, the UI and API require the operator to explicitly
  choose one of two actions:
  1. **Move child units to another parent unit (`reparent_children_to_org_unit_id`):**
     the operator selects a valid active replacement parent unit (at a shallower
     level than the child units, respecting the project's required/optional
     level rules), and all direct active child units (and their subtrees) are
     re-parented and their `path` values rewritten before the parent unit is
     deactivated.
  2. **Deactivate the parent unit and all child units (`cascade_deactivate_children = true`):**
     the operator explicitly confirms deactivating the entire subtree.
  If a unit has active child units and neither option is specified, the API
  refuses the deactivation until the operator chooses. Reactivating a unit
  requires an active parent.
- A level cannot be deactivated, nor its depth changed, while units exist at
  that level.
- Seeding the template (*Populate district defaults*; levels `state` optional,
  `district`, `taluka` optional (`Block / Taluka / SDH`), `chc`, `phc`
  (`PHC / UPHC (PHC-AAM)`), `subcentre`, `village` optional, the default
  cadres and their level x cadre grid, see
  [District Reference Model](district-reference-model.md)) is additive: it
  only creates what is missing and never changes an existing level, cadre or
  grid row, so flags an administrator set are kept.
- A submission already attributed to a unit **keeps that attribution** when
  the unit is deactivated (decision 2026-09-18), so counts over a closed unit
  stay correct. Deactivation removes the unit from routing and from every
  grant's resolved scope; it does not rewrite history.

### Tree integrity & re-parenting safeguards (owner decision 2026-10-26, `digitva-ewa5`)

1. **Optional top levels (`State / Province`) and valid root units:** A unit with
   `parent_org_unit_id = NULL` is a valid root unit (and **never** marked
   unplaced) whenever every active level shallower than its level is marked
   `is_optional = true`. Thus a single-district project where `state` (`depth 1`)
   is optional and has no State units treats `district` (`depth 2`) units with
   no parent as placed roots.
2. **Mentoring institute attachment by `district` level:** Mentoring institutes
   attach to District units identified by `level_code = 'district'` (falling
   back to the project's top active level only when a custom tree defines no
   `district` level), so adding a `State / Province` level above `District`
   never breaks district mentoring links.
3. **Cycle & mixed-depth validation on child re-parenting:** When deactivating a
   parent unit `U` and moving its active children to replacement parent `P`,
   `P` must be active, belong to the same project, not be `U` or any descendant
   of `U` (`P.path <@ U.path`), and sit at a shallower level than every active
   child of `U` without skipping any required intermediate level. All moved
   child subtrees have their `ltree` `path` rewritten atomically in the same
   transaction and the `authz` grant cache invalidated.
4. **Downward level-gap check & required-level flip guard:** Changing a unit's
   own level validates that no required level is skipped between the unit's new
   level and any of its existing children. Flipping an existing level from
   `is_optional = true` to `is_optional = false` is refused if any active unit
   below it currently skips that level.
5. **Reactivating a unit under a new active parent:** Updating an inactive unit
   with both a new active `parent_org_unit_id` and `is_active = true` validates
   and applies the parent move before reactivating the unit in one step.

## Import and export

- Export produces one workbook with sheets `levels`, `units`, `cadres`,
  `level_cadres`, `workers`, or one CSV per sheet, plus the ODK choices CSV.
  Formula-leading text is escaped in both spreadsheet formats at export time;
  stored organization values remain unchanged. Escaped exported text is for
  viewing and is not a lossless import round trip for those cells.
- Import reads the same layout, matches rows by code, creates or updates,
  and never deletes. Rows absent from a supplied sheet are deactivated only
  when the operator sets `deactivate_missing`.
- Every import runs as a dry run first. A single invalid row aborts the
  whole import; nothing is written.
- On an existing unit or worker, a blank or absent cell in an optional
  column means "leave as is": unit `address`, `phone`, `latitude`,
  `longitude`, `google_maps_url`, `remarks`; worker `phone`, `user_email`,
  `remarks`. This keeps an export, edit, re-upload round trip from unlinking
  workers whose account has no email (mobile-only sign-in). Clearing a link
  or field is an explicit edit in the UI or API, not a workbook cell. New
  rows are created as supplied; required fields are still validated.
- Boolean import columns accept true/false, 1/0, yes/no, y/n and t/f
  (case insensitive). Blank `is_active` keeps an existing row's state;
  explicit false also deactivates newly created levels, cadres and workers.
  Other values fail with the sheet row and column name.
- Worker names and phone numbers are personal data: export and import are
  restricted to admins and project PIs of that project and are logged.

### Unplaced units

Health facilities usually arrive as one workbook or CSV with no hierarchy
(decision 2026-09-21). They are imported first and their parents mapped
afterwards.

- An **unplaced unit** is an active or inactive unit with no parent whose
  level is not the project's top active level. It is derived, not stored:
  there is no flag column. Its `path` is just its own code, like a root's.
- **Only the import creates them.** A `units` row with a blank `parent_code`
  below the top level creates the unit unplaced instead of failing. A
  non-blank `parent_code` that names no unit still fails the import.
- **A blank `parent_code` never detaches.** Re-importing an existing unit with
  a blank `parent_code` keeps its current parent; blank means "no change".
- The import plan lists the project's active unplaced unit codes
  (`plan.unplaced`), in the dry run too.
- The admin Units form stays strict: below the top level a parent is
  required. Editing an unplaced unit may set its parent.
- **Placing** goes through the normal parent rules (the parent is at a
  shallower level and only optional levels are skipped) and rewrites the
  moved subtree's paths. `POST /admin/api/organization/<project_id>/units/place`
  takes `{"placements": [{"org_unit_id", "parent_org_unit_id"}]}` (at most
  500), all or nothing, through the same guard, structure-mode check and
  audit log as every other organization write. The panel's *Map parents*
  modal and the Units tree's drag-and-drop both use it. A blank parent is
  refused: moving a unit to the top level is not a placement.
- **Exclusions**, so a half-mapped import is safe:
  - the unit picker API (`/api/v1/organization/<project_id>/units`, used by
    web intake) never returns an unplaced unit or anything below it;
  - web intake readiness warns (`org_unplaced`) while any exist;
  - web intake refuses to submit a draft whose unit is unplaced or below one
    (409, `digitva-8ii`), by the same predicate as the picker.
- **Not excluded:** routing and grants. Routing resolves a unit by code and
  level, so a synced submission naming an unplaced facility's code routes to
  it. Grant scope is by `path`, so an unplaced unit is reached only by
  project- or site-wide grants and grants on itself, not by a grant on the
  district it will later sit under, until it is placed. Nothing widens.

### Unit columns in submission exports

The data-manager submissions CSV carries `org_unit_code`, `org_unit_name` and
`org_unit_level_path` for the unit a submission routed to, appended after the
existing columns. Unrouted submissions, and projects with no tree, get blanks.
Inactive units still resolve, because a closed unit's name must stay readable
on the cases it collected.

**These are base headers, and base headers bypass PII redaction.**
`_filter_export_payload` in `app/services/data_management_service.py` filters
the payload dict only — the hardcoded omit list unioned with the
`mas_field_display_config.is_pii` set. Nothing added as a base column passes
through it.

A facility's code, name and level path are not personal data, so the three
columns above are safe. But `mas_org_unit` also carries `address`, `phone`,
`latitude`, `longitude`, `google_maps_url` and free-text `remarks`, and
`mas_org_unit_worker` carries worker names and phone numbers. **Do not add any
of those to an export as a base column** expecting the PII filter to catch
them; it will not. If a unit contact or a worker ever has to appear in an
export, restrict it at the point it is added, the way the organization
import/export is already restricted to admins and project PIs.

## Access

- The Organization panel and its API are available to `admin` and to
  `project_pi` for their own projects.
- Cadre permissions are **metadata that gate grant creation**; they are not
  a runtime authorization path. Runtime access comes from explicit
  user × role × scope grants (see
  [Access Control Model](access-control-model.md)).

### Who sees worker names (digitva-e7sz)

This is an explicit exception to the personal-data rule for worker names
(see "Import and export" and "Unit columns in submission exports" above).

- Any user holding an active grant in an organization-tree project may see
  the **names, cadres and roles** of that project's active unit workers, through
  the "My organization" endpoints (`GET /api/v1/organization/me` and
  `GET /api/v1/organization/units/<org_unit_id>/people`). Owner decision,
  2026-10-12: people in an organization tree know each other, so name and
  cadre disclose nothing new to them.
- The exception covers **name, cadre and roles only**. Phone, email, address,
  `worker_code` and user id are never returned by these endpoints.
- Roles (owner decision, 2026-10-13, Vivek Gupta): the page shows each
  member's **roles** next to the name; the UI no longer shows cadres, though
  the API keeps returning `cadre` for backward compatibility. `roles` is a
  sorted list of human labels (Coder, Reviewer, Interview Supervisor, ...) of
  the worker's linked user's **active grants in that project only**, with the
  closed-project rule applied (a closed project resolves no grant). A worker
  with no linked user account, or no active grant, has `roles: []`. Only the
  labels are returned, never the user id or grant detail. Roles are no more
  personal than the name: people in the same tree already know who codes,
  reviews or supervises, which is why they work together (same reasoning as
  the 2026-10-12 decision).
- It is read-only and has no export. The worker export in "Import and
  export" stays restricted to admins and project PIs.
- Staff who never log in are included: the roster is the unit's worker
  list, not the set of users.
- Capped at 500 people per unit per response.

### Users page: contacts shown (owner, 2026-10-22, digitva-75wn)

The web app's **Users** page (`/users`, `GET /api/v1/users`) is an explicit
exception to the name, cadre and roles-only rule above, for that page only.
Owner decision 2026-10-22 (Vivek Gupta): a district data manager needs to
phone and email the people they manage, so the page shows each listed
user's **name, email and phone** with the roles they hold in the viewer's
scope, account status, mobile enrolment status and activity counts.

- Who sees whom is the access rule in
  [Access Control Model](access-control-model.md), "Users page": an admin
  every account, a project PI the holders of grants in their projects, a data
  manager (the In-charge included) the holders of grants in their own
  subtree. The My organization endpoints keep the names-only rule.
- Only the grants inside the viewer's scope are listed for a user; grants
  elsewhere are not named.
- Never returned: password hash, TOTP or recovery material, device or
  session tokens, enrolment code hashes, year of birth, sex, `worker_code`.

### My positions (owner, 2026-10-20)

- The My organization page lists **every project** the user holds a live
  grant in, sites-mode projects included, one card each. The card shows the
  user's **own** roles: project-scope grants ("whole project"), project_site
  grants (per site) and org_unit grants (on the unit, with the grant's cadre
  where one is set). Roles are the grant's own role; derived roles
  (data_manager from an In-charge) are not added.
- A unit grant covers its subtree, so units below an own unit show that role
  as inherited ("via <unit>"); project-scope roles show as "via project".
  Units where the user holds no role are muted.
- This discloses only the caller's own grants. Browsing the rest of the tree
  is unchanged: any grant holder in the project may open any unit
  ("Who sees worker names"); sites are listed only where the user holds a
  site grant.

## Unit-scoped grants

A unit-scoped grant on a project whose `project_status` is not `active`
resolves to nothing, like every other grant scope on a closed project. The
grant row is left untouched and resolves again when the project is reopened.
The rule and the shared predicate that implements it live in
[Access Control Model](access-control-model.md), "Closed Projects".

- A grant may carry `scope_type = 'org_unit'` with an `org_unit_id`. The grant
  covers that unit **and its whole subtree**, resolved through the unit's
  ltree path.
- A grant expands **downwards only**. It never confers access to anything
  above the granted unit.
- **Ancestors are visible, deliberately.** The units API
  (`GET /api/v1/organization/<project_id>/units`) returns, alongside the units
  a caller's grants reach, the units **above** them on the path to the root,
  each flagged `selectable: false`. A unit-scoped interviewer therefore learns
  the names and codes of every level above their grant — their own reporting
  line. This is deliberate: a cascading picker cannot show the levels above a
  grant as fixed context without their names, and the same chain is printed on
  any paper form. It is strictly more than a unit-scoped user could see before
  2026-09-19, so a deployment that treats the tree above a site as sensitive
  must know it. An `selectable: false` unit is context only — it is never a
  grantable choice, and submitting one as `org_unit_id` is refused by
  `web_intake_service._require_scope`, which validates against the grant-derived
  reachable set and ignores the flag entirely.
- **Three-tier PII boundary (owner decision 2026-10-26, `digitva-ewa5`):**
  - **Tier 3 — Inside the health system (`org_unit` staff not in a mentoring institute):** every person placed inside the health-system tree (**In-charge**, unit **Data Manager**, **Interview Supervisor**, **Interviewer**, **Death Reporter**, and in-system doctors holding **Coder** or **Reviewer**) sees **PII** across all units their grants reach, whether **within-tree** (their home unit subtree) or **cross-tree** (other health-system units assigned for coding or supervision). In-system unit leaders are always called **In-charge** (never `Site PI`).
  - **Tier 1 (Project level) & Tier 2 (Mentoring institutes) — Outside the health system:** `project_pi`, project-level `data_manager`, project-level scientists/viewers, and Mentoring Institution members (`coder`, `reviewer`, `coding_tester`, `collaborator`, `data_manager`, each without a cadre; no `site_pi`, owner 2026-11-30) sit outside the health system and **do not see PII (Non-PII / Blinded)**.
  - **Exceptional PII access:** when someone from outside the system exceptionally needs PII access, they are made part of the health system (Tier 3) and granted `data_manager` at the District (`org_unit`) level. *From `digitva-4650` (owner 2026-11-25):* for a mentoring-institute member this is the only route to PII, and it means enrolling them as a worker with a cadre; a mentor's own data manager grant, with no cadre, is Non-PII. See "Allowed and default roles per level × cadre".
- Roles accepted at unit scope: `collaborator`, `coder`, `coding_tester`,
  `reviewer`, `data_manager`, `interviewer`, `interview_supervisor`,
  **In-charge** (`in_charge` for health-system unit leaders; *transition note:
  stored as `site_pi` at `org_unit` scope prior to enum split*). A
  mentoring institute has no Site PI: `site_pi` as Site PI belongs to
  site-based (legacy) projects (owner 2026-11-30). Each health-system unit level has an In-charge (District,
  Block or PHC in-charge; decisions 2026-10-02 and 2026-10-26, see
  [Access Control Model](access-control-model.md), "In-charge"): every data
  manager power in its subtree, intake supervision and unit reporting for its
  units. `admin` stays global and `project_pi` stays project-scoped.
- A unit grant carries no `project_id` or `project_site_id`. The grant's
  project is the unit's project, and every project filter resolves it that way.
- One cadre per person per unit (decision 2026-09-18): a grant carries a single
  `cadre_id`, and there is one grant per user × role × unit.
- The `cadre_id` on a grant is **descriptive**: it records which cadre the
  person holds at that unit, and nothing at runtime consults it. It is
  validated when the grant is written (`validate_org_unit_grant`, every
  write path, `digitva-4650`):
  - every unit grant of someone outside a mentoring institute **must** name a
    cadre;
  - the cadre must belong to the unit's project and be active;
  - the cadre must be placed at the unit's level in the level × cadre grid,
    and the grant's role must be in that row's allowed roles;
  - a mentoring-institute member's grant carries no cadre, unless the member
    has an active worker record at that unit with that cadre; it then follows
    the same allowed roles (see "Allowed and default roles per level ×
    cadre").
- A cadre may only be set on a unit-scoped grant (database constraint).
- **Default roles per level x cadre** (owner decision 2026-10-06,
  `digitva-vjt`). A grid row stores `default_roles`, unit-scope roles only.
  The admin grant form and the data manager grant form pre-tick them once a
  unit and a cadre are chosen, and the project user import expands a row
  with a blank `role` (and a unit and cadre) into one grant per default role.
  The operator may untick any in the forms, and a row that names a role in
  the import gets that role only. They are saved as ordinary grants: nothing
  changes access merely because a default is configured. Interactive worker
  creation explicitly writes all configured defaults in the same transaction
  as the worker and account, as described in Baseline. Editing a default later
  leaves existing grants unchanged. A default may only name a role in the row's allowed roles
  (checked when the grid row is saved; disallowing a role drops it from the
  defaults); see
  [District Reference Model](district-reference-model.md), "Default roles by
  cadre". The `level_cadres` sheet carries them as `default_roles`, role
  names separated by `|`; blank keeps the row's current defaults.
- One active grant per user × role × unit (partial unique index).
- Deactivating a unit removes it, and everything beneath it, from every
  grant's resolved scope without touching the grant rows. Reactivating the
  unit restores them.
- Unit-scoped grants are created from the **admin user panel**, which carries
  the unit and cadre pickers, and by the project PI, in-charges and data
  managers within the limits below.
- **Who creates which grants** (decision 2026-10-02; replaces the
  data-manager role list recorded earlier the same day). The rule lives in
  [Access Control Model](access-control-model.md), "Who creates which
  grants". In a tree project:
  - the project PI creates `data_manager` grants at any level of the project;
  - an In-charge creates `data_manager` grants on their own unit and on
    units beneath it (the District in-charge creates the District Programme
    Manager);
  - a `data_manager` creates `data_manager` grants only on units strictly
    below their own unit, inside their own subtree, and creates
    `interviewer`, `death_reporter`, `coder`, `reviewer`, `coding_tester`,
    `collaborator` and `collaborator_pii` grants at any level inside their own
    subtree, their own unit included. A project-scope `data_manager` grant's subtree is the
    whole project. The same powers cover reactivating and revoking;
  - no data manager creates In-charge, `interview_supervisor`, `site_pi`,
    `project_pi` or `admin` grants, or grants on a unit above or
    outside their own.
  The cadre validation above applies, and so does the mentor guard when the
  grantee is a mentoring institute member (see "Mentoring institutes"). A
  data manager sees every grant they may manage in the grant list.
  Site projects keep today's rule (see the Access Control Model).
  Implemented in digitva-0wc stage 6 (`authz.can_grant`); the data-manager
  users page carries the unit and cadre pickers for tree projects.
- `flask users grant` does not create unit grants; use the admin panel or the
  `/admin/api/access-grants` endpoint.
- Every unit grant mutation is written to `grants.log` with the unit and cadre.

## Mentoring institutes

A medical college or similar body that gives technical support (assesses
progress, codes and reviews VA forms blinded) sits **outside the health-service
tree (Tier 2 — Non-PII)** (owner decision 2026-10-26, `digitva-ewa5`). It is
**not an org unit**; it belongs to no project's tree, and its members' mentor
grants never show personal data (PII). A member who is also placed in a unit
as a health worker holds that placement's PII grants (Tier 3), as any worker
does (`digitva-4650`).

- `mas_mentor_institute`: a standalone, cross-project master (code, name,
  `is_active`). Created, renamed and deactivated by a platform admin only.
- Platform administrators configure institutes, their district attachments
  and their staff from a Mentoring institutes panel in the Admin console,
  linked from organization setup. This screen reuses the existing institute
  and membership rules; it does not expand who may enter the Admin console
  or give institute staff automatic project access. It lists each
  institute's district and staff counts, attaches districts from a project
  then district picker (active organization projects, first 200), and shows
  staff name, email, mobile and coding languages (admin only).
- `map_mentor_institute_org_unit`: institute to **district-level unit**
  (`level_code = 'district'`, or the top-level unit when a project has no
  `district` level), many to many: one State / Province can have multiple
  Districts, one institute may support districts in several projects, and one
  district may have several institutes. Attached and detached by a platform
  admin only.
- `map_mentor_institute_user`: institute to staff user, many to many, with an
  `is_admin` flag (the institute admin). Staff are added and removed by a
  platform admin or by that institute's admin (below); the flag is set by a
  platform admin only.
- Detaching, removing or deactivating never deletes grants. Detaching a
  district only changes what the guard allows on the next grant write; grants
  already written stay (an admin revokes them in the grants panel). Removing
  a person (institute staff API `remove_staff`, or the platform admin's
  `flask mentor-institute remove-user`) or deactivating an institute
  deactivates (never deletes) the person's (for deactivation: every active
  member's) active `org_unit` grants inside that institute's district
  subtrees for `coder`, `reviewer`, `coding_tester`, `collaborator`,
  `data_manager`, `site_pi`, `interviewer` and `interview_supervisor`: once
  the membership lapses those would become Tier 3 PII (or a full In-charge).
  A unit still covered by another active institute the person remains active
  staff of keeps its grant (they stay Tier 2 there). A grant backed by the
  person's active worker record at that unit with the grant's cadre (their
  health-system enrolment, `digitva-4650`) is never touched. The count is returned and audited
  in `grants.log` (`grants_deactivated=`). Reactivating an institute or
  re-adding a member restores no grant (digitva-ssg7.1).

Mentor access is through **ordinary unit grants**, which flow down the subtree
like any unit grant; the maps are only a **guard** on writing a grant. When the
grantee is an active member of any active mentoring institute, the grant must
be all of:

1. at `org_unit` scope (never `project`, `project_site` or `global`);
2. on a unit inside the subtree (the district itself included) of a district
   unit attached to one of that person's institutes, in the same project;
3. with no cadre, one of `coder`, `reviewer`, `coding_tester`,
   `collaborator` (`MENTOR_ROLES`; owner decision 2026-10-26,
   `digitva-ewa5`) or `data_manager` (`MENTOR_UNIT_ROLES`, owner 2026-11-25,
   `digitva-4650`). A mentor's own `data_manager` is **view-only** (owner 2026-11-30,
   `digitva-yg9j`; see [Access Control Model](access-control-model.md)): it
   sees what a data manager sees, names hidden, and takes no data-manager
   action and writes no grant. All mentor grants are **Non-PII (blinded)**, the data
   manager included. Never `site_pi` (`in_charge`), `interviewer`,
   `death_reporter`, `interview_supervisor`, `project_pi` or `admin`
   without a cadre. A grant **with** a cadre is allowed only when the
   member's active worker record at that unit has that cadre; it is then a
   health-system (Tier 3, PII) grant under the cadre's allowed roles. That
   enrolment is the only route to PII for a member.

A `site_pi` unit grant the person already held when they became a member stays
on the row but confers **no In-charge power** while the membership is active
(`ResolvedGrants.oversees`): no data-manager or supervisor gate, no grant
writing or Users page, no intake supervision, no In-charge report, and no PII
(digitva-ssg7.2). When the membership lapses, the grant is deactivated if it
lies inside that institute's districts (above); one outside them works again.

Otherwise the write is refused with an operator message. The guard runs on
grant create, on reactivating a grant, and in the project user import.
Non-members are unaffected. It is checked on **write only**: adding a person
to an institute does not alter grants they already hold, so an admin should
review a new member's existing grants.

**Who gives mentor staff their grants.** Not the institute: an institute
cannot widen its own access. A platform admin or the project's PI (admin grant
interface) or a **data manager** may write the grants, always inside the guard
above. Any data manager of the project qualifies, at any level of the tree (a
CHC or PHC data manager included; owner decision 2026-10-03, security review
10 #11), on a unit their own grant covers. For an institute member, the guard narrows what
a data manager may otherwise grant at unit scope (see "Unit-scoped grants"):
only a mentor role or data manager without a cadre (or a worker-backed
cadre's allowed role), on a unit their grant covers inside an attached district. The data-manager
grant list shows those mentor grants. A
data manager who holds only unit-scope grants finds people through the
user search, which returns only active staff of active institutes attached to
a district they cover, with id, name, email, status and institute code (no
phone or landing page), plus holders of grants within their own units with
full email and phone (owner, 2026-11-12, `digitva-9xn9.22`); platform and project-level data managers keep the
full search (out-of-scope users appear with masked email and phone; see
[Data-Manager User and Grant Management Policy](dm-user-grant-management.md),
"User listing"), and may open only the accounts their search returns. Both
searches return at most 25 people, report `truncated: true` when more matched
(the page says so), and match the query as a literal substring.

**Institute admin (`mentor_institute_admin`).** A member flagged `is_admin`
on one institute. It is not a grant and not a `VaAccessRoles` value: it is
held per institute and confers no access to any submission. An institute
admin may, for **their own institute only**, create staff accounts (invite-only,
same validation and onboarding as other user creation) and remove staff
(membership is deactivated; the account is deactivated too when the institute
created it and the person belongs to no other active institute). They may not
give, toggle or see grants, may not see other institutes, may not set the
admin flag, and may not remove themselves. Only a platform admin may remove
an institute admin; an institute admin removes non-admin staff only. Account creation by an institute admin never confirms whether an
address is already registered (one generic refusal), is capped at **20
creations per institute per day** (Flask-Limiter; platform admins exempt), and
a platform admin cannot create staff in an inactive institute. A platform admin creates
institutes, attaches districts and sets institute admins
(`flask mentor-institute set-admin`). API: `/admin/api/mentor-institutes/...`.

Mentor coding and review count toward the district's results like any
coder's. Members are excluded from the district's staff headcount and shown
separately (see [People and Roles Page](people-and-roles-page.md)).
Management: `flask mentor-institute ...` (each command takes `--actor`, the
platform admin's email, recorded in the audit line) and
`app/services/mentor_institute_service.py`; every change is written to
`grants.log`.

## ODK form contract

The names a project's ODK form must use are **generated from its level codes**,
never chosen by the form developer. One helper in
`app/services/organization_service.py` is the single source of truth, and the
levels API, the exports, the panel and routing all read from it:

| Sheet | Value | Shape | Example |
|---|---|---|---|
| `survey` | field name | `org_<level_code>_code` | `org_phc_code` |
| `choices` | `list_name` | `org_<level_code>` | `org_phc` |
| `choices` | `name` | the unit code | `P01` |
| `choices` | `parent_code` | the parent unit's code | `C01` |

- Level codes are constrained to `^[a-z][a-z0-9_]{0,31}$`, so every derived
  name is a valid XLSForm name.
- The Organization panel's **ODK form fields** tab shows the exact `survey`
  and `choices` rows for the project, ready to copy into the XLSForm. A
  cascading level filters on `parent_code=${<parent level's field>}`; where the
  levels above it are optional, the filter coalesces down to the nearest level
  that must be answered. An optional level is `required = no`.
- **The generated XLSForm never filters on an optional level.** Every level
  it emits, required or optional, filters on
  `parent_code=${org_<nearest required level above>_code}` (no required level
  above: no filter), and in its `choices` rows each unit's `parent_code` is
  its nearest active ancestor at a required level. So a CHC under an optional
  SDH and a CHC placed directly under the DH both appear once the district is
  answered. Routing is unchanged (the deepest code present wins), so an
  optional answer that does not match the deeper one is harmless. The
  panel's copy rows and `odk-choices.csv` keep the direct parent and the
  coalescing filter above, for forms authored outside DigitVA.
- **The generated XLSForm leaves out an optional level with no active units**
  (a select with no choices is a form ODK rejects). A required level with no
  active units blocks the download; the error names every such level, by
  level name and field, in survey order, in one message.
- Village is optional in the default template: villages often have no code.
  Where a project records villages, ASHAs sit at their village (with the
  `death_reporter` role, so their scope is their own village) and report from
  it; a project without village units leaves the level empty and it drops out
  of the generated form. A submission without a village code routes to its
  sub-centre (routing takes the deepest code present).
- The field check and the sync check report an optional level absent from the
  form as "optional, not in form", not as missing; only required levels count
  toward the missing total.
- `GET /admin/api/organization/<project_id>/levels` returns the applicable
  levels for a project, each with its `odk_field_name` and
  `odk_choice_list_name`; `odk-choices.csv` exports the choices rows.
- A **misnamed field is silent**: nothing errors, every submission simply falls
  back. So the panel also checks a mapped form against the expected names,
  reading the field list live from ODK Central
  (`GET .../odk-field-check?site_id=...`). The ODK project and form come from
  the project-site's mapping, never from the request, so the form checked is
  always the one submissions will arrive from. Check before data collection
  starts.
- **Sync checks too.** Each mapped form is checked once per sync run and any
  missing field is logged and written to the run's progress log, so a form
  edited in Central after setup surfaces as a warning rather than as a growing
  unrouted queue. The check is advisory: it never blocks a sync, and a Central
  failure on the field list is ignored.

## Submission routing

- A project's ODK form carries one field per level, named
  `org_<level_code>_code`, filled from the unit codes DigitVA exports. Routing
  reads those fields and takes the **deepest** one that names a live unit of
  that project at that level.
- A code that names no live unit, or that names a unit at a different level
  than the field it arrived in, is not trusted: routing keeps looking up the
  tree and logs the mismatch.
- Routing is by organization codes **only** (decision 2026-09-18). The ODK
  submitter is never used to decide a unit. The submitter's name is carried as
  data — the WHO VA form has a submitter name field, web intake records the
  submitting user, and sync promotes ODK's `SubmitterName` into
  `va_submissions.va_data_collector` — but it says who filled the form, not
  where the death belongs.
- Codes are matched case-insensitively, and are read whether ODK delivers the
  field bare (`org_phc_code`) or inside a group path (`.../org_phc_code`).
- When nothing in the payload resolves, the submission falls back to the unit
  named on its ODK form mapping (`map_project_site_odk.org_unit_id`) — for a
  project whose single Central form serves many interviewers, typically a
  district or the project root. An inactive fallback, or one belonging to
  another project, is ignored.
- When there is no fallback either, the submission stays **unrouted** and
  appears in the project's unrouted queue. Every `data_manager` of the
  project, at any scope including `org_unit`, sees that queue and may route a
  case to a unit inside their own subtree (decision 2026-10-02; the owner
  accepted that a district data manager sees unrouted cases that may belong
  to another district). In an organizational project the `project_pi` may
  route too, across the whole project (see
  [Access Control Model](access-control-model.md), `project_pi`).
  Implemented in digitva-0wc stage 3.
- `va_submissions.org_unit_resolution` records how the unit was decided:
  `form_field`, `mapping_fallback` or `manual`.
- Routing is **idempotent**: the same payload always yields the same unit, so
  re-running a sync rewrites nothing. A payload change re-routes the
  submission, so a corrected form moves the death to the right unit.
- A **manual pin** by a data manager sets `manual`; a data manager pins only
  to a unit inside their own subtree. A pin is never overwritten by a later
  sync. Clearing the pin hands the submission back to routing.
- A project with no organization tree is left alone entirely: its submissions
  stay unrouted, which is what unrouted means for it.
- Web-intake submissions route by the same rules, since the web questionnaire
  carries the same fields and the project-site's ODK mapping supplies the same
  fallback.
- Deactivating a unit does not rewrite the submissions already attributed to
  it; the next sync of an affected submission re-routes it.
- Web intake refuses submission outright if a draft's unit was deactivated
  after the draft was started, rather than letting it fall back or go
  unrouted silently — see [Web Intake Policy](web-intake.md), "Submission".

## Coding scope

A project may fix the level within which a death may be coded, with
`va_project_master.coding_scope_level_id`. Leaving it NULL means no
unit-based coding scope. The level governs **coding and reviewing** only (the
`coder` and `reviewer` grants; `coding_tester` is exempt); data managers,
In-charges, supervisors, interviewers, death reporters and viewers always
cover their grant's whole subtree. The screen calls it "Coding & review
scope".

- A coder granted at a unit **at or below** the scope level codes inside that
  unit's own subtree.
- A coder granted **above** the scope level is governed by
  `above_scope_coding_mode`: `code_any` lets them code their whole subtree,
  `view_only` (the default) lets them code nothing.
- `view_only` means the person **sees the cause of death and the submission
  data for their subtree, read-only, and codes nothing** (decision
  2026-09-18). Both halves are implemented.
- A `coder` or `reviewer` grant at **`project` or `project_site` scope** on a
  tree project is a grant at the **top of the tree** (decision 2026-10-02,
  `digitva-7xq`). It is therefore above any scope level: with no
  `coding_scope_level_id` it codes every submission in its scope; with one
  set it codes them only under `code_any`, and under `view_only` codes
  nothing. A `project` grant's scope is every submission of the project; a
  `project_site` grant's is every submission whose form is on that
  (project, site) pair, keyed on the pair, never the bare site id. Both
  include **unrouted** submissions of that scope.

### Per-unit coding gates

Coding can additionally be gated per organization unit, not only per
project-site. `map_org_unit_coding_gate` holds at most one row per gated
unit (`coding_enabled`, `coding_start_date`, `coding_end_date`,
`daily_coder_limit`); **no row means no gate**, never a closed unit.

- **Inheritance:** the nearest gated ancestor wins. A gate on a CHC applies
  to every PHC beneath it unless that PHC sets its own gate, which then
  governs its own subtree. Resolved with one ltree query
  (`org_grant_service.resolve_unit_coding_gates`), never a per-row walk up
  the tree.
- **Precedence against the site gate:** both apply; the stricter of the two
  wins. A unit gate can only narrow what `va_project_sites` already allows
  for that submission's site, never widen it — enabled only if both are
  enabled, the window is the intersection of both windows, and the daily
  limit is enforced as two separate ceilings (site and unit) against the
  same allocation count, never merged into one number and never
  double-counted.
- **Waivers:** `coding_tester`, the project PI and the site PI waive unit
  gates exactly as they waive site gates, at the same project/site
  granularity. A unit-scoped `coding_tester` waives gates only within its own
  subtree. A waiver lifts gates, never scope.
- The on-screen reason a coder sees names the specific unit when a unit gate
  is what actually blocks coding (e.g. "Coding for Yelahanka PHC ended on
  ..."), not a site-level reason that would not be true for that submission.
- A project with no organization tree is unaffected, as everywhere else in
  this policy.

See `.tasks/org-per-unit-coding-gates.md` for the full design record.

### Viewing scope

- The **viewable** unit set is the whole subtree of every active grant,
  regardless of the project's coding scope level: oversight does not shrink
  because coding does. A `project` or `project_site` coder or reviewer grant
  views every submission of its project, or of its (project, site) pair,
  routed or not, whatever the coding scope level. It is resolved separately from the codeable set
  (the `VIEW` lenses of `app/services/authz`), and the two are never substituted
  for one another — that separation is what stops a viewer becoming a coder.
- A read-only **area** surface lists the submissions routed to those units,
  marking which are also codeable, and opens any of them in the same read-only
  rendering the data manager sees. Coding, allocation and the pick list are
  unaffected: a unit a person may only view never yields work.
- A `vaview` action is therefore gated against the viewable set while every
  other coding action is gated against the codeable set.
- A project with no organization tree is unaffected, as everywhere else.
- The same rule governs the reviewer track, using reviewer grants.
- A project with a coding scope level must use `pick_and_choose` coding
  intake: random allocation would hand a coder submissions from outside
  their scope. The admin API refuses the combination either way round.

### What enforcement actually means

- A unit-scoped grant reaches the **forms** of its unit's project; which of
  that project's **submissions** may be opened is then narrowed by the routed
  unit. Both halves are needed: the first makes the project visible, the
  second keeps the coder inside their own units.
- The narrowing applies **only to projects with an active organization tree**.
  A project without one keeps the form-and-site model exactly as before —
  this is what makes the change safe to add to a shared filter path.
- An **unrouted** submission of a tree project is reached by no unit grant
  for viewing, coding or reviewing until a data manager routes it. That is
  deliberate: attributing a death to the wrong unit is worse than leaving it
  in the queue. A `project` grant still reaches it (its scope is the whole
  project), and so does a `project_site` grant when the submission's form is
  on that pair, subject to the coding scope rule above for coding and
  reviewing. The one exception is the unrouted queue itself: every
  `data_manager` of the project, unit grants included, sees it in order to
  route (see "Submission routing").
- The check is applied in two places, because a list filter alone is not
  authorization: the pick list and dashboard counts filter by unit, and
  opening or being allocated one submission is gated separately
  (`authz.require`). Every coding and
  reviewing action passes through the gate, rather than each action
  remembering to ask. The same rule, as `authz.can` for one submission and
  `authz.scope_filter` for a list, applies the
  project and project_site rule, so the coder and reviewer validators, view
  pages, attachments, pick list, allocation, reviewing list and workflow
  history agree.
- `coding_tester` waives coding gates (site and unit), not scope. A tester
  codes only submissions its grants reach under the rules above; a unit
  tester reaches only its own subtree.

## Not yet implemented (later phases of the plan)

- unit dimensions in dashboards and analytics beyond those built (the
  submission CSV export's unit columns, the analytics MV's unit columns, the
  data manager's Org unit filter and the per-unit breakdowns of the DM KPI
  outcome and critical-path panels are implemented — see
  [Implementation Report](../current-state/health-system-organization-model.md#open-questions))

## Worker account entry and multi-unit coding/supervision scope

For a new worker whose level and cadre have default roles, Add worker uses
email and confirm email, or an explicit No email address choice requiring
the same ten-digit mobile number twice. Browser and server validate the
number and confirmation before creating any account, grant or worker. An
optional mobile supplied with email must also contain exactly ten digits.
Year of birth and sex are optional and apply only to a newly created account;
linking an existing account preserves its profile and password. Email accounts
receive verification mail; mobile-only accounts return a one-time sign-in
code shown before the roster refresh, and when mobile device enrolment is
available the creator may also generate a one-scan Expo QR code for the linked
account. An empty default-role mapping still creates only a roster worker.

- **Existing account lookup (`GET /admin/api/organization/<project_id>/users/lookup`):**
  an administrator or project PI entering an email address or ten-digit mobile
  number in Add/Edit worker may look up an existing active `VaUsers` record by
  exact email or normalized phone match so the UI can pre-fill the account's
  name and skip redundant confirmation and demographic inputs.
- **Suggestions while typing (`...users/lookup?q=...&suggest=1`, digitva-r8op):**
  from 3 typed characters of an email, or 4 digits of a mobile number, the
  same endpoint also returns up to 8 matching **active** accounts
  (case-insensitive contains match on email, or on the canonical mobile
  number), the exact match first, then prefix matches, then the rest by
  name. Each suggestion carries only the user id, name, email and mobile,
  under the exact lookup's disclosure rule (a project PI sees only the
  channel being typed). Choosing one runs the exact lookup, so the form fills
  and links exactly as above. Owner decision 2026-10-22: every admin and
  project PI may see all matching accounts, not only those in their
  projects. The endpoint stays at 60 requests a minute; the page waits for a
  pause in typing and makes one request per pause.
- **Enrolment email (digitva-o0nq):** saving a worker that newly gains an
  interviewer or death_reporter grant emails the person the app enrolment
  QR and the app download link ([mobile-sign-in.md](mobile-sign-in.md),
  section 6). A worker row's **Resend enrolment email** action sends a fresh
  one.
- **Per-worker multi-unit coding & supervision grants (`coding_unit_changes`, `supervision_unit_changes`):**
  the Edit worker panel lists, for a worker linked to a `VaUsers` account, one
  tick list per role: `coder`, `reviewer`, `coding_tester` and
  `interview_supervisor`, over the units at the worker's level in the same
  project. Grants are validated through `access_grant_service` and the
  `level × cadre` allowed roles (`validate_org_unit_grant`) and written
  through `authz.can_grant`. Owner rule 2026-12-16 (digitva-v84xl): an
  existing unit grant is dropped only when its tick is removed on screen.
  - **The panel sends changes only**, never the full list: per role
    `{"add": [unit ids], "remove": [unit ids]}` (`coding_unit_changes` maps
    each coding role to one; `supervision_unit_changes` is one such object),
    relative to what the panel loaded. A grant someone else added after the
    panel loaded therefore survives the save.
  - An added unit creates that role's grant (the worker's cadre) only if none
    is active there. Nothing is pre-ticked for a role the worker does not
    hold, and no role is added because another is ticked.
  - A removed unit revokes only that role's active grant at that unit, with
    the `can_grant` check; with no active grant it is a no-op.
  - Units in neither list are never touched; an empty or absent change set
    writes nothing; a unit in both lists of one role is refused (400).
  - Cadreless grants (mentoring-institute grants) are not listed in the unit
    lists, not re-cadred and not revoked here, even on a same-level unit; they
    are managed in Mentoring institutes and the users grid. They still count
    in the row's role badges. An add over an existing inactive cadreless grant
    is refused (400, "A grant without a cadre exists here; manage it in
    Mentoring institutes or the users grid.", after the `can_grant` check) and the row is not reactivated or re-cadred.
  - A malformed payload (changes not an object, `add` or `remove` not lists) is
    refused with 400. A body still carrying the old `coding_unit_ids` or
    `supervision_unit_ids` is refused with 400 "This page is out of date;
    reload it.". Unit changes and a relink of the account (`user`) in one save
    are refused ("Change the linked account and the placement or unit ticks in
    separate saves."). A project-scope data manager may not send unit changes (403).
  - On create, an empty change is not sent, so the account's default grants
    stand.
  The old `coding_unit_ids` and `supervision_unit_ids` payload keys are gone;
  the worker row still returns `coding_unit_ids_by_role` and
  `supervision_unit_ids` as the loaded state.

## Project-scoped mentoring institutes and bulk VA mortality presets

- **Mentoring institutes (`GET /admin/api/organization/<project_id>/mentoring`, `POST /admin/api/organization/<project_id>/mentoring/grants`):**
  an administrator or project PI can inspect the project's District units
  (`level_code = 'district'`, sitting under State / Province when a State node
  is present), the mentoring institutes linked to them
  (`map_mentor_institute_org_unit`), and the active institute staff
  (`map_mentor_institute_user`), and assign or revoke unit-scoped mentoring
  grants (`coder`, `reviewer`, `coding_tester`, `collaborator`, `data_manager`
  - all Non-PII). The project tab shows one card per attached institute with
  its staff; "Edit roles" opens a per-person drawer, a matrix of the units
  inside the subtrees of the districts the person's institutes are attached to
  (rows) by the five roles (columns). One Save posts every role at once
  (`{"user_id", "roles": {role: [unit ids]}}`) and applies all or none; a unit
  outside those subtrees refuses the whole save. The drawer also sends the
  units it showed (`unit_ids`), and the save revokes only on those units, so
  a grant on a unit the drawer did not show (for example after its district
  was detached) is kept. A grant with a cadre is a health-system grant: the
  tab lists it apart, in red, as a **PII** grant (Tier 3) with its cadre, the
  drawer shows it read-only and marks that role and unit "PII", and the save
  never revokes it; it changes only through the person's placement (People &
  Grants); the drawer links there, opening that person's People & Grants
  drawer (`/admin/project-roster?project_id=<id>&person=<user_id>`). The
  drawer's "Grant history" lists the member's grants in the project, Non-PII
  and PII, active and ended, with who first granted each, when, and when it
  last changed (`GET .../mentoring/history/<user_id>`, read from the grants
  table, at most 100 rows, newest change first; 404 for an account that is not
  an active mentoring institute member). Each change is also written to the
  grant audit log. The overview, the roles save and the history are open to
  an administrator and the project's PI (organization projects only), so a
  project PI sees each member's PII grants by unit and cadre and who granted
  them; project data managers and institute admins do not use this tab.
  Placing an existing account creates the worker record before the
  cadre's default grants in the same transaction, so a mentoring institute
  member can be placed and receives those PII grants (the guard needs the
  worker record). The single-role body still works. Attaching or
  detaching mentoring institutes on a district remains restricted to
  administrators (`POST /admin/api/organization/<project_id>/mentoring/districts`).
- **Bulk VA mortality presets (`GET/PUT /admin/api/organization/<project_id>/va-presets`):**
  an administrator or project PI can view and bulk-update `map_org_unit_va_presets`
  (`hiv_mortality` for `Id10002` and `malaria_mortality` for `Id10003`: `high`,
  `low`, `veryl`, or `null` to inherit from the nearest ancestor unit) across
  any subset of units in the project.
