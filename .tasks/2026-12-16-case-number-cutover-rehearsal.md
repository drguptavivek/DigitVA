# Case-number cutover: staging rehearsal

- Status: planned, waiting on owner decisions (below)
- Priority: P1 (handoff step 1)
- Created: 2026-12-16
- Bead: digitva-awv5d
- Policy: `docs/policy/case-numbers.md` (Rollout, Downgrade)

## Goal

Before the real staging downtime, prove on a copy of staging's database that
the cutover works and nothing is lost:
- migration `b6d2f8a4c1e9`;
- `flask case-numbers backfill`;
- old phones (0.3.15) still uploading;
- the downgrade.

The rehearsal also yields:
- measured timings, which set the downtime window;
- a tested runbook for the real cutover.

## Where it runs

Use a local copy on the Mac, with a separate database (`minerva_rehearsal`)
on the dev Postgres. Nothing on staging is written.

- Only a local server can be reached by an old phone build: a 0.3.15 debug
  build accepts `http://10.0.2.2:8051`. Release builds accept only
  `https://*.causeofdeathindia.com`.
- Debug builds on the Mac are allowed for testing (memory
  `builds-on-ci-only`, exception 2026-10-29).
- The copy holds real staging data (informant fields stay encrypted, and the
  staging PII key is not used). It lives in `private/`, is never committed,
  and is deleted at the end.

## Safety rails for the copy (set up before restoring)

- **No outbound calls from the copy:**
  - Stop `minerva_celery_worker` and `minerva_celery_beat` while the copy is
    in use. Otherwise they would run ODK Central syncs with staging's stored
    credentials, send mail and run SmartVA jobs.
  - Mail goes to the dev null backend only.
  - Before starting, check the dev `.env` for real SMTP or SMS keys.
- The dev app points at `minerva_rehearsal` only for the rehearsal. The
  normal dev database `minerva` stays untouched and is switched back at the
  end.
- No staging write, deploy or download without the owner's go:
  - Downloading the dump is a read of staging's S3 backup, so ask first.

## Steps

### 0. Get the copy (owner go needed)

- Take the latest verified S3 backup, `pg_dump_minerva_<date>.dump` (about
  42 MB, listed in `private/staging-deploy-backups.md`). Alternatively, take a
  fresh `flask backups db-dump` on staging.
- Restore it into `minerva_rehearsal` with `pg_restore --no-owner`.
- Record `flask db current`, which should be `e3b9d1a7c5f2`, and these
  baseline counts:
  - register rows by source;
  - submissions with and without a register row;
  - open drafts;
  - devices;
  - training copies;
  - deaths with 2 or more interviews;
  - max `death_number` per project.

### 1. Old code plus an old phone, before the cutover

- Run the app at staging's commit (`fc6d343e0`) in a worktree against the
  copy.
- Build an **0.3.15 debug** APK from tag `android-v0.3.15` in its own
  worktree and install it on the `DigitVA_Pixel_7` emulator.
- Enrol it with a TST001 test account on the copy, using an enrolment code
  made by the copy's admin.
- Leave the phone in each of these states:
  - **A:** a case registered online, interview submitted.
  - **B:** a case registered online, interview drafted, not sent.
  - **C:** a case registered offline, not synced.
  - **D:** a refusal, not synced.
  - **E (lost ack):** an upload whose reply the phone never receives. Use
    airplane mode at the right moment, or kill the app after the send.
- Repeat A to C with the current field APK (0.3.37, debug build from its
  tag) for a second baseline.

### 2. Cutover on the copy (time every step)

- Switch the app to HEAD (main after the id-swap commit).
- Run `flask db upgrade`. It must reach `b6d2f8a4c1e9`, and the refusal on
  repeated (project, death_number) pairs must not fire.
- Run `flask case-numbers backfill` as a dry run. Save the counts and compare
  them with the baseline.
- Run `flask case-numbers backfill --apply --backup-verified --actor rehearsal`,
  timed.
- Run it again: the dry run must report all zeros.

### 3. Invariants (SQL, saved to `private/`)

- **Register:**
  - every row's `unique_id` is `<project_id>-<6+ digits>`, with the same
    digits as its `death_number`;
  - every changed id has an `old_unique_id` alias.
- **Submissions:**
  - every one has a `case_number`;
  - no (`case_number`, `interview_seq`) pair repeats;
  - the deaths with 2 interviews show `/1` and `/2` in submission order.
- **Open drafts** carry the case's new number. Submitted payloads are
  unchanged: compare `unique_id`/`unique_id2` hashes before and after.
- **Sequences:** each project's sequence is above its highest register
  number and its highest submission number.
- **Device codes:**
  - every enrolled device has a code, all unique;
  - every code is listed in `map_issued_device_codes`;
  - none uses I, L, O or S.
- **Training copies:** each has a number and a `<session>-<nnn>` alias.
- **Audit:** one `case_numbers_backfill` row per applied run.

### 4. Screens and exports (browser, on the copy)

Check each of these at desktop width and at 375 px:
- the coding and review queues;
- the DM dashboard grid and its search;
- the site PI report;
- the case page;
- the certificate.

Check the searches:
- the new number;
- an old id (for example the 2026-12-15 POD001 copy's old id);
- `/2`;
- a bare number.

A number outside the user's scope must give the same "not found" as a
number that doesn't exist.

Check the DM submissions export, the SmartVA results and likelihoods exports
and `/cases/export.csv`: each must end with the three new columns.

### 5. Phones after the cutover

- **The 0.3.15 phone syncs:**
  - B and C upload and get new numbers;
  - D is accepted;
  - E's resend returns the same case, not a duplicate;
  - `/outstanding` answers 200 and the app shows no error;
  - the phone's case list either refreshes to the new numbers or keeps the
    old ones (record which); either is acceptable, but note it for the
    owner's notice.
- **0.3.37:** the same checks.
- **A new debug build from HEAD:**
  - it picks up its device code;
  - a new case shows `XMP…-000nnn [K….-001]` after sync;
  - alias search works;
  - the update prompt appears at most 4 times a day.

### 6. Rollback drill

- Run `flask db downgrade e3b9d1a7c5f2` on the copy:
  - old register and draft ids come back, compared with the baseline;
  - or it refuses cleanly, with nothing dropped. Record which, and why.
- Then upgrade and backfill again, as the real "roll forward after rollback"
  path.

### 6b. Web export pin

The server serves Collect web from the pinned `EXPO_WEB_TAG` in
`docker-compose.yml`. On 2026-12-16 that was `expo-web-v2026.12.14.1`, which
predates the case-number screens, so browser queues still show masked ids
even though the API sends `case_number`. The cutover image must pin a web
export built after the case-number commits. Follow the release order in
`docs/current-state/android-release-builds.md`: web export and APKs first,
then the pin, then the server image. In the rehearsal, serve a web export
built from HEAD and check the browser queue shows `TRN01-…` / `XMP…` labels.

### 6c. Training case lists outside git

`app/services/training_corpus/UNSW01NC0101.txt` and `english_v1.txt` are real
staging data, kept out of git (owner 2026-12-16). Staging bind-mounts its
checkout. So the deploy that removes `UNSW01NC0101.txt` from git would
**delete it from the staging checkout**, and legacy sessions would then fall
back to the first 200 eligible cases without any warning.

Runbook:
- Before the deploy, copy both files out of `/data/DigitVA/app/services/training_corpus/`.
- After the checkout moves, put them back.
- Keep both paths in `/data/DigitVA/.git/info/exclude`. Otherwise
  `deploy-staging.sh` refuses to run on a checkout that isn't clean.

### 7. Write the real runbook

- Measured times:
  - migration;
  - backfill;
  - total window, with margin.
- **Open point to settle:** `scripts/deploy-staging.sh` turns the maintenance
  page off once migrations are at head, but the backfill must run before
  users come back. The rehearsal decides between:
  - (a) a short runbook step: put the maintenance flag back on, stop celery
    beat, run the backfill, start beat, remove the flag; or
  - (b) a backfill hook in `deploy-server.sh`.
  Prefer (a) unless the backfill is slow.
- The phone notice for interviewers: which screens change, and what old
  phones show.
- Cleanup:
  - drop `minerva_rehearsal`;
  - delete the dump and the worktrees;
  - restore the dev settings;
  - restart celery.

## Owner decisions needed before step 0

1. **Run it locally?** That means real staging data on the Mac, kept in
   `private/` and deleted after. The alternative is a copy on the staging
   host: no old-phone test is possible there, and it writes to the live
   server.
2. **Which dump?** The last verified S3 backup (no staging write), or a
   fresh dump taken now (a staging write).
3. **0.3.15 debug build** on the emulator from the tag: OK to build locally?

## Done when

- Every check in steps 2 to 6 is recorded with its result in
  `private/case-number-rehearsal-<date>.md`.
- The runbook (step 7) is in `docs/current-state/` or the handoff.
- The owner has the downtime length and the phone notice.
