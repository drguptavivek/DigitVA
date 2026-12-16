---
title: Case and Interview Numbers
doc_type: policy
status: approved
owner: Vivek Gupta
last_updated: 2026-12-16
---

# Case and Interview Numbers

Bead `digitva-awv5d`. Baseline from the owner decisions of 2026-12-15. It is
implemented and awaiting the cutover (the staging deploy and backfill).

This policy covers DigitVA's own number for each case and interview. Numbers
issued by other systems (CRS, MCCD, death certificate) are covered in
`docs/policy/death-registration-identifiers.md`. Once this is built, it
replaces the unit-prefixed id described in `docs/policy/web-intake.md`
("Unique id").

## Problem

- **The same case is shown differently on different screens.**
  - Collect shows the register id `CHC01-000243`.
  - The coding and review queues show `Case 000008 · AAM02`. This comes from
    `shortCaseNumber` in `mobile/digitva-collect/src/workspace/caseLabel.ts`,
    which takes the digits out of the masked id (`unique_id2`,
    `AAM02-000008_…`) and drops the unit code. The `· AAM02` part is the
    unit or area on the place line, not part of the id
    (`docs/current-state/expo-client.md`, the queue case card). This is
    deliberate, but it means the queue never shows the full id.
  - The site PI report (`/sitepi/`) shows `va_sid`
    (`web-7359fc53-…-demohpo00301`).
- **The prefix depends on the unit.** The register's `unique_id`
  (`XM01-000045`) starts with a unit code.
  - Unit codes repeat across projects (one unit code can appear in several projects).
  - The prefix no longer fits once a case moves to another unit.
  - Only the 6-digit number, `death_number`, is unique, because it comes
    from one global sequence. On 2026-12-15 the highest value on
    staging was under 1,000.
- **Most interviews have no short id.** On staging (2026-12-15), 8,812 of
  9,322 submissions have no register row, mostly from older ODK projects.
- **The interview label is unusable.** `unique_id2` (`XM01-000045_055434341`)
  can't be read aloud, and 175 of its values are duplicated.
- **Offline cases have nothing to quote.** A case started offline on a phone
  gets its number only at sync.

## Owner decisions (2026-12-15)

1. **Case number format**: `<project_id>-<6 digits>`, for example
   `XMP001-000123`.
   - Each project has its own sequence.
   - The number grows to 7 digits after 999,999.
   - There is no check digit.
2. **Existing numbers keep their digits.** A case that already has a number
   keeps it, so `XM01-000123` becomes `XMP001-000123`. Gaps are accepted.
   - Each project's sequence starts above that project's own highest
     number (owner, 2026-12-15).
   - The same digits can therefore name cases in two projects (for example
     `XMP002-000045` and `XMP003-000045`). Screens always show the project
     code, and a bare number is resolved within the projects in scope.
3. **Phone alias.** A case started offline on a phone also has the phone's
   own number, `<device code>-<n>`, for example `K4821-003`.
   - It is shown in square brackets after the case number:
     **`XMP001-000123 [K4821-003]`**.
   - It is kept for good, and searching for it finds the case.
   - **Phone code format** (owner, 2026-12-15): one letter and 4 digits,
     for example `K4821`.
     - The letters I, O, L and S are never used. I, O and L can be misread
       as 1 or 0, and S keeps codes apart from training session codes
       (`S001`, `S002`…) (owner, 2026-12-16).
     - That leaves 220,000 codes.
     - A code is never issued twice, even after its device record is
       deleted (for example by the public-demo purge). Every issued code is
       recorded permanently (owner, 2026-12-16).
     - Codes are never reused, and a code never matches a unit code or a
       project id. No unit code has this shape on dev or staging
       (2026-12-15), and a new unit code that a phone could be issued is
       refused. Codes starting with I, L, O or S (such as the 1000th training
       session's `S1000`) are never issued, so they stay allowed.
   - **Phone counter** (owner, 2026-12-15): shown with at least 3 digits
     after the hyphen, for example `K4821-003`. It grows to 4 digits after
     999. Search ignores the leading zeros, so `K4821-3` also finds it.
4. **Interview number.**
   - The first interview of a case shows the case number alone
     (`XMP001-000123`).
   - A second or later interview adds `/<n>`: `XMP001-000123/2`, `/3`.
     Interviews are numbered in the order the server receives them.
   - A revision updates the same interview and keeps its number.
     `revise_submission` (`app/services/web_intake/revision.py`) locks and
     updates the submission it is given and never creates a new `va_sid`.
   - Searching for `XMP001-000123/1` finds the first interview.
   - Second interviews are rare: on 2026-12-15, 1 death on staging had two
     submitted interviews and 525 had one.
5. **One format everywhere.** Every screen, export and search shows and
   accepts the same number: Collect (web and native), the coding and review
   queues, the site PI report, data management and exports.
   - The SmartVA results and likelihoods exports and `/cases/export.csv`
     carry the three columns case number, interview number and phone
     alias (owner, 2026-12-16). The SmartVA input file does not.
   - The Collect coding workspace names the case by this label, as "Case
     number" (no longer "VA Form ID"), in its header, details, Notes panel,
     held-case line and Code now release prompt; only a case without a
     number shows the masked form id (owner, 2026-12-16). Help pages ask
     people to quote the case number.
   - The phone alias is shown to everyone who can see the case, including
     viewers without staff-identity access: it names a phone enrolment,
     not a person (owner, 2026-12-16).
6. **Old ids are aliases.** Existing `unique_id` values (`XM01-000045`) stay
   searchable, and searching for one finds its case.
7. **Older interviews are backfilled lightly**, the training project
   included (owner, 2026-12-16). The 8,812 submissions that
   have no register row get a case number stored on the submission only.
   - No register rows are created.
   - They do not appear in worklists, duplicate checks or dashboard counts.
   - Many lack a name, sex or date of death, which register rows require.

## Allocation

Only the server assigns case and interview numbers. A number is never
reused, and gaps are accepted.

- **Sequence per project.** Each project has its own PostgreSQL sequence,
  `case_number_seq_<project_id>`, named with a quoted identifier.
  - A migration creates the sequences for existing projects, each starting
    above that project's highest existing number. Creating a project creates
    its sequence.
  - The staging app role must be able to create sequences (check before
    building).
  - The allocator self-heals. If a drawn number already exists in the
    project (after a partial restore or a row copy), it moves the sequence
    above the project's highest number and draws again. A full
    `pg_dump`/`pg_restore` already carries sequence positions.
  - `nextval` does not hold a lock, so a long ODK sync never blocks web
    registrations in the same project.
- **Web, register and online Collect.** The number is assigned when the case
  is created, in `_allocate_unique_id` (`app/services/web_intake/scope.py`),
  where `unique_id` is assigned today.
- **ODK sync.**
  - A synced submission with a register row gets a case number on its case.
  - A synced submission without a register row gets the number on the
    submission itself (decision 7).
- **Offline Collect and Collect Plus.** No numbers are reserved for phones.
  - Each enrolled device gets a phone code at enrolment (decision 3), for
    example `K4821`, stored on `auth_devices` and unique across the system.
    Every enrolment inserts a new `auth_devices` row
    (`app/services/device/registry.py`, `_add_device`), so a reinstall gets
    a new code and a reset counter can never repeat an old alias.
  - Phones enrolled before this change get a code by backfill. The code
    reaches a phone only once it runs the new APK: an in-place update keeps
    the enrolment, and the phone fetches its code at its first sync after
    the update.
  - **Old APKs never use a code.** They ignore it, start offline cases with
    no number (as today) and show only the case number after sync.
  - Generated codes never match a project id or a unit code, so `K4821-003`
    can't be read as a case number.
  - A case started offline takes the next counter on that phone (`K4821-003`)
    and shows it straight away.
  - The counter is one per phone, across all projects, so `K4821-003` names one
    case wherever it was collected. Collect and Collect Plus on the same
    handset are separate enrolments with separate codes.
  - Only a **new case** takes a phone number. A second interview of a case
    the phone already holds shows that case's number, and the server adds
    `/2` at sync. A second interview started offline as a new case, because
    the phone didn't know the death was already reported, is a separate
    case with its own phone number; it is caught as a possible duplicate,
    as today.
  - At sync, the server assigns the real case number and stores the alias,
    then returns both.
  - The server builds the alias from the device code of the authenticated
    device. It accepts only the counter from the phone, so no phone can
    claim another phone's alias.
  - **Lost acknowledgements.** On a patchy signal the server can store a
    case while the phone never hears the reply, so the phone sends it again.
    - Uploads are already idempotent: interviews on `client_draft_id` and
      registrations on `client_death_id`
      (`app/routes/api/intake/uploads.py`,
      `docs/policy/offline-api-contract.md`).
    - A resend returns the stored case, so numbering must follow the same
      rule. The server looks up the existing case **before** it allocates,
      and a resend gets back the same case number, alias and `/n`. It never
      gets a new number, never makes a second case, and is never logged as
      an alias conflict.
    - Numbers are allocated in the same transaction that creates the case.
      A failed or rolled-back attempt leaves at most a gap, which is
      allowed.
    - A test covers it: upload, drop the reply, resend, and expect one case
      and one number.
  - **An alias never blocks a sync.** If the alias is already taken (for
    example a phone that repeats a counter), the server stores the case
    without the alias and logs the conflict.
  - The alias is a label for display and search only. The phone and the
    server keep matching cases by `client_death_id`.
- **Interview order.** A submission belongs to its case through the
  draft's `death_id` (`va_web_intake_drafts`). `interview_seq` is the next
  number for that case. If two interviews arrive at once and collide on the
  unique constraint, the server retries. A legacy ODK submission that later
  gets a register row keeps the number it already has.
- **The id fields on new cases.** From the cutover, the existing
  `unique_id` column and the `unique_id` and `unique_id2` payload fields of
  new cases carry the new case number, so only one scheme is live.
  - Every caller of `_allocate_unique_id` changes in the same step:
    `web_intake/drafts.py`, `web_intake/register.py`, `odk_case_service.py`
    and `registration_refusal_service.py`.
  - Training demo copies (`training_demo_service.py`) keep their own
    `<session code>-<nnn>` `unique_id`. Session codes start with S (`S001`,
    `S1000`), a letter no phone code uses, so the two can't be confused.
  - Each training copy also gets a case number from its project's
    sequence when the session creates it, not only through the backfill
    (owner, 2026-12-16). Its `<session code>-<nnn>` stays searchable as an
    alias.
  - The trainer report (page and `cases.csv`) shows each copy's place in
    the session as `session_case` and its case number as `case_number`
    (owner, 2026-12-16). The CSV's first column was `case_number` (the
    place in the session) and is now `session_case`.
  - Synthetic demo rows (`synthetic_demo_service.py`) also get a case number
    when they are created.
- **Collect Plus, stations and standalone mode**
  (`docs/policy/offline-bundle-and-transfer.md`):
  - An enrolled Collect Plus phone, an onboarded (enrolled) station and a
    demo enrolment each get a phone code, like any other enrolment. The
    server assigns the number when the case first reaches it.
  - Phones never send cases through a station: they sync directly. Only
    the desktop station builds bundles, from cases keyed in on the station
    itself. Those cases get a case number at ingest and **no bracketed
    alias** for now (owner, 2026-12-16). A station code and counter would
    need a desktop station change and is not planned.
    - The server accepts optional `phone_device_code` and `phone_case_seq`
      keys on a bundle record but ignores them. Nothing sends them, and a
      station-entered case gets no alias.
  - An unprovisioned standalone station or phone is a local sandbox. Its
    records are never ingested, so it has no code and its cases have no
    number.
- **Old APKs** (baseline 0.3.15) have no device code. Their cases get a
  number at sync, returned in the existing `unique_id` field, so the
  response shape does not change. Their cases have no alias.

## Downgrade

The migration's downgrade first restores old register and open-draft
`unique_id` values from the `old_unique_id` aliases. It refuses, dropping
nothing, when an old id is ambiguous, shared by several cases, or now taken by
another case. It then drops the added objects, which, as with any additive
migration, also drops phone aliases and training aliases. Nothing is lost
there: the training label lives on in `va_sid` and the payload.

## Storage

All schema changes are additive and ship with a migration. The answers of
submitted interviews and ODK content, including their `unique_id` and
`unique_id2` payload fields, are never rewritten. What changes is the
register and draft id columns (below), and the display, search and export
columns.

- **`auth_devices`**: add `device_code`, unique.
- **`va_death_register`**:
  - **`unique_id` is rewritten in place at cutover** (owner, 2026-12-15),
    for example `XM01-000123` becomes `XMP001-000123`.
    - The old value moves to `map_case_number_aliases`.
    - No separate `case_number` column is added to the register.
    - Old APKs read only `unique_id`, so they show the new number for
      existing cases as well.
  - `death_number` becomes the per-project number. It already holds the
    digits, comes from the global sequence and has no duplicates on dev or
    staging (2026-12-15). Add a unique constraint on (`project_id`,
    `death_number`).
  - Add `phone_alias` (text, nullable, unique).
- **`va_submissions`**: add
  - `case_number` (text). It is copied from the case, or set by the light
    backfill when there is no case. `va_uniqueid_masked` is not changed,
    because ODK sync derives it again from the payload.
  - `interview_seq` (int), unique together with `case_number`. This is the
    link between an interview and its case. Today the register holds only
    one `va_sid`.
- **`va_web_intake_drafts`**: the backfill renumbers `unique_id` on open
  drafts. Submission builds the payload's `unique_id`, `unique_id2` and
  `instanceName` from the server draft row
  (`app/services/web_intake/submission.py`). Without the renumbering, a
  draft started before the cutover would submit under its old id.
- **`map_case_number_aliases`**: links old `unique_id` values, and numbers
  from earlier projects, to the current case.

## Rollout

The switch happens in one go, during announced downtime (owner,
2026-12-15). There is no interim display step.

1. **Before the downtime**:
   - The code ships behind the cutover: sequences, device codes, the new
     columns, aliases, search, and the new display on every screen
     (including the queues' `shortCaseNumber` title).
   - The backfill is rehearsed on a copy of the staging database.
   - Old-APK checks on that copy:
     - Upload unsent work from a 0.3.15 build.
     - Check whether old phones refresh the id stored on cases they already
       hold.
     - **Old ids from phones.** Phones keep the id each draft was bound
       with, and report it to `POST /api/v1/intake/outstanding`
       (`draftUniqueIds`, stored in `outstanding_unique_ids`). After the
       cutover these reports carry old ids. They are shown as reported; an
       admin finds the case by searching the old id, which resolves through
       `map_case_number_aliases`.
2. **During the downtime**:
   - Show the maintenance page, as `scripts/deploy-staging.sh` does.
   - Take a verified backup.
   - Run the migration.
   - Run the backfill (`flask case-numbers backfill`). Without `--apply` it
     is a dry run that writes nothing. `--apply` requires `--backup-verified`
     and `--actor` (who runs it) and writes an audit record. It also gives
     existing training copies their `<session>-<nnn>` alias.
     - Cases with a number keep their digits under the project code
       (decision 2).
     - Sequences are set above each project's highest existing number.
     - Submissions without a case then draw numbers from those sequences,
       project by project, in order of submission date (decision 7).
       Training copies are the exception: they are numbered in session
       order, by session code (`S999` before `S1000`) and then copy number,
       so copy 1, 2 and 3 of `S001` get rising numbers (owner, 2026-12-16).
     - Device codes are assigned.
     - Where one death has two interviews, `/1` and `/2` follow submission
       time.
   - Bring the app back.
   - On staging, all of this needs the owner's go.
3. **Afterwards**:
   - Phones pick up their device code on their next sync.
   - **APKs.** A new APK is needed for the phone alias, the `/2` suffix and
     alias search on the phone.
   - **No forced upgrade.** Old APKs (baseline 0.3.15) receive the new
     number in the existing `unique_id` field, and `shortCaseNumber` still
     parses the new `unique_id2` shape. They match cases by internal ids,
     so unsent work still uploads. Upload acknowledgements carry the
     case's id only for on-screen notices; the phone matches its drafts by
     internal ids (`mobile/digitva-collect/src/sync.ts`,
     `src/nativeRoutes/worklist.tsx`).

## Security (IDOR)

- **Labels, not keys.** Case numbers and phone aliases are labels for
  search, never access keys.
- **Internal ids in URLs.** URLs and API paths keep `va_sid` and UUIDs.
- **Scoped resolution.** A number is resolved only through a search limited
  to the caller's grants (`app/services/authz`).
- **Same answer for hidden and missing.** A number outside the caller's
  access and a number that does not exist give the same "not found". The
  response does not reveal that the number exists.
- **Guessable on purpose.** Sequential numbers can be guessed. Authorization
  protects the data, not secrecy.

## Lookup

Every search box treats these as the same case:

- `XMP001-000123`
- `xmp001 123`
- `000123`, when one project is in scope
- `K4821-003`
- an old id such as `XM01-000123`

Case, spaces, extra zeros, and spaces around the dash are ignored. Search
returns every match in the caller's scope, so a form that fits two cases
shows both.

## Not planned

These were considered and declined on 2026-12-15:

- check digits
- QR codes
- random codes
- blocks of numbers reserved for phones
