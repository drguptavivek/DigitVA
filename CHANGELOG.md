# Changelog

What landed, newest first. Details live in the commits and the linked docs;
`handoff.md` holds only what is next.

## 2026-12-17

- **Send email through Amazon SES (`digitva-atc5y`).** `MAIL_BACKEND=ses`
  sends the same messages as raw SES v2 mail through the EC2 instance role,
  with no stored keys; SMTP stays the default. See
  [email delivery policy](docs/policy/email-delivery-policy.md). Deployed to
  staging 2026-12-17 and switched on there with `MAIL_BACKEND=ses`; queued mail
  verified live.

- **Reduce repeated backend test setup (`digitva-h8846`, `digitva-kxnfr`, `digitva-28tlh`, `digitva-w314x`).**
  Eligible migration tests can clone an opt-in PostgreSQL template.
  Schema-drift checks share one full Alembic replay, base test fixtures
  reuse password hashes per worker, and the polling rate-limit test stubs
  Celery worker inspection. The timing-order experiment was removed after
  exposing test isolation failures. See [test harness policy](docs/policy/test-harness.md).

- **Freeze training corpus media once per source version (`digitva-l0f2p`).**
  After `flask training-demo freeze-media --apply` publishes a verified snapshot,
  trainee CSV imports and participant adds reuse its private files through
  case-scoped attachment records. Downloads recheck source consent and existing
  batches retain their files. Migration `a47f39ade286`. Staging publication and
  timing checks are pending. See [training policy](docs/policy/training-demo-project.md)
  and the [data model](docs/current-state/data-model.md#mas_training_corpus_media).

## 2026-12-16

- **Staging deployed `92aa251a9` and backfilled training SmartVA results (`digitva-mm9q8`, `digitva-5xsz7`):** verified both volume snapshots, the deployment database backup, the running revision, migration head `b6d2f8a4c1e9`, and ten minutes of health and service logs. The deploy preserved the hosted APKs. A separate verified database backup preceded the SmartVA dry run and apply. The backfill copied 259 results, and the verification dry run found zero left to copy. Staging rollback target: `c77a044462da78c01e500107c837f1662262a5ed`.

- **One-session workflow and faster checks (no deploy):** the multi-agent team (team-lead, fixer, gh-committer, full-test-runner, documentation-updater, security-auditor) is removed; one session does the work end to end and runs `independent-reviewer` on risky diffs. New `make check-*` targets (`scripts/run-check.sh`) keep full output in `logs/test-runs/` and print a report of at most 12 lines; `check-py` runs the whole suite under `-n 8` in about 12 minutes and fails if a worker dies or fewer tests ran than were collected. Dev Postgres gets 4 GiB, 60 connections and `synchronous_commit=off`. Staging snapshot, queue and APK-offer steps moved into `docs/current-state/release-process.md`; facts from the beads memory store moved into their docs. Docs: `AGENTS.md`, `docs/policy/test-harness.md`, `docs/current-state/release-process.md`.
- **Central slot and training SmartVA concurrency fixes (`digitva-x5x4n`, `digitva-ulqtr`):** bounded Central requests fail promptly on connection table or row lock contention and count elapsed acquisition time against pacing; pool checkout and HTTP are separate. The training SmartVA backfill locks candidate submissions in SID order and rechecks eligibility before applying, avoiding a second active result. No migration; staging deploy and backfill remain on hold for the owner's go. Docs: `docs/policy/not-codeable-odk-central-sync.md`, `docs/policy/training-demo-project.md`.
- **Worker panel saves only changed unit ticks (`02b5fabd2`, `digitva-v84xl`, not deployed):** the organization worker panel sends only the units added and removed per role, so a save no longer rewrites ticks the editor did not change. Docs: `docs/policy/organization-model.md`, `docs/current-state/health-system-organization-model.md`.
- **Data manager sends a Not codeable web case back to the interviewer (`482b62384`, `digitva-wc76f`, not deployed):** web data manager dashboard only (the Collect screen is `digitva-2ig4a`); a sent-back Not codeable stays in the Not codeable KPI buckets; the reason and remark reach only a data manager with triage and admin. A phone revision of a Not codeable case that was not sent back is refused (409 `revision_locked`; the phone keeps the answers). Docs: `docs/policy/interview-revisions.md`, `docs/policy/data-manager-workflow.md`, `docs/policy/coding-workflow-state-machine.md`, `docs/policy/not-codeable-odk-central-sync.md`, `docs/current-state/api-v1.md`, `docs/current-state/device-collection-api.md`, `docs/current-state/workflow-and-permissions.md`, `docs/help-corpus/data-management.md`.
- **SmartVA card shows before a result exists (`08ecb1b7a`, `digitva-k0fty`, not deployed):** web coding now shows the SmartVA card with a placeholder until a result arrives. Docs: `docs/current-state/expo-client.md`.
- **Coder-slot line dropped from the training welcome and Coding screens (`e12d4059a`, `digitva-m3ony`, not deployed):** removed from the web welcome page, the Expo Training and Coding screens and the ten string packs (key removal only). Docs: `docs/help-corpus/training-and-demo.md`, `docs/policy/training-demo-project.md`.
- **SmartVA result copied onto each training copy (`6c14d3fec`, `digitva-8jhxc`, not deployed):** new copies carry the source's SmartVA result; `flask training-demo backfill-smartva` (dry run by default, `--apply`, `--revert`) fills existing copies. Not yet run on staging. Docs: `docs/current-state/cli-reference.md`, `docs/policy/training-demo-project.md`.
- **Training View case is read-only (`f6db77b1e`, `digitva-vif1l`, not deployed):** View case on a training queue opens read-only (web and Expo). Docs: `docs/policy/training-demo-project.md`.
- **One person may hold one role on several units; bulk assign never revokes (`6b49d8958`, `digitva-1bfhj`, not deployed):** the grid and bulk assign no longer revoke a person's role at other units. Docs: `docs/policy/dm-user-grant-management.md`, `docs/current-state/admin-and-setup.md`, `docs/help-corpus/administration.md`.

- **Coder recodes own Not codeable; finals sync to Central (`31c3dea45`, `digitva-p0qar`, not yet deployed):** a coder can undo their own Not codeable inside the recode window; Not codeable counts once per form; a recode that ends in Not codeable retires the old final; finals sync to ODK Central. Admin reopen is unchanged (coder B's result wins). Open issue: the wait for a Central slot is unbounded. Docs: `docs/policy/not-codeable-odk-central-sync.md`, `docs/policy/coding-workflow-state-machine.md`, `docs/policy/final-cod-authority.md`, `docs/policy/coding-allocation-timeouts.md`, `docs/policy/kpis.md`, `docs/policy/case-list-views.md`, `docs/current-state/state-machines.md`, `docs/current-state/api-v1.md`.
- **One-click quick picks on every final COD field (`ce439fd0b`, `digitva-2k8rz`, not yet deployed):** web and Expo (also offline Collect Plus, and for reviewers), masked or not; UI only, only the final COD is recorded, not its lineage; the V89 button is kept. Docs: `docs/policy/final-cod-quick-picks.md`, `docs/policy/doris-cod-workflow.md`, `docs/policy/coder-browser-presentation.md`, `docs/current-state/doris-cod-workflow.md`, `docs/current-state/doris-ui-tokens.md`.

- Staging deploy of `c77a04446` (owner go, `scripts/deploy-staging.sh`), from `6e894f122`: phones are now offered Collect and Collect Plus `0.3.38`. Rollback image: `6e894f1224090d63710b9ec2ec707c797e186faf`.
- **Collect `0.3.38` released (pin `c77a04446`):** all built on CI at versionCode 3382, release certificate verified. Artifacts: `android-v0.3.38` arm64 sha256 `5a9b4734f1e62daf14b260921093aed762265119b7f0d6f66e3c31ccecf0ed31`; `collect-plus-v0.3.38-plus.1` arm64 sha256 `d7822fef123574800bfeeb1ad33486df8288a2edcc934d7c01fcea97b3865e83`; web export `expo-web-v2026.12.16.2` sha256 `18afcaf3bf5693b2bebd981c4047239d8eea188296d7b44e861ae3a082f661f1` (it supersedes `expo-web-v2026.12.16.1`, sha256 `165f474685ffdd8565e433071f030d5ce72ac573e5882d1b7491bef7b18f4128`, pinned in `6e894f122`). Docs: `docs/current-state/android-release-builds.md`.
- **Unanswered WHO question titles wrap (`241432774`):** on Android tablets an unanswered question title was clipped to one line, because the shrink style was applied only once the question was answered. It now wraps in both states.
- **Enrolment server box drops autofilled emails (`efb212bac`):** some Android autofill services ignore `autoComplete="off"` and `importantForAutofill="no"` and put an email in the server address box. A server address never holds `@`, so the box now drops such input.
- **Old-id search (`21df2cb52`, not yet deployed):** the server now sends `old_ids` on phone case rows; the `0.3.38` phone does not use them yet, the next APK (0.3.39) will. Sent and revision rows on the phone still lack `old_ids`.

- Staging deploys on 2026-12-16 (owner go, `scripts/deploy-staging.sh`):
  1. `38b9d1e7189f5fd3621aecfba4251d1175de31a4`: verified backup, migration `b6d2f8a4c1e9`, then behind the maintenance page with beat paused, `flask case-numbers backfill --apply --backup-verified` (28 s; register rows 698, drafts 204, case submissions 529, unlinked submissions 8,794, training aliases 400, devices 790; a rerun found zero). Checks: every register id in the new format, no submission without a number, no repeated (case, interview), 698 old-id aliases, 1 second interview, every device has a valid code, 1 audit row, the S001 training copies numbered in session order.
  2. `6e894f122`: verified backup; the web export `expo-web-v2026.12.16.1` is live. Rollback: `sudo -Hu ubuntu env SKIP_BACKUP=1 bash scripts/deploy-server.sh 38b9d1e7189f5fd3621aecfba4251d1175de31a4`.
  No APK is published or pinned, so phones are not offered an update.
- **Training sessions settled on case numbers (`a7c52a5e9`, `8e13dc37d`, `b0d41eb5a`, `digitva-t1fe`):**
  Session code `S1000` is allowed again. The trainer report has `session_case` and a TRN01 `case_number` column. The Expo workspace shows one case label. The backfill numbers training copies in session order. A revisions guard keeps training cases in the training area, and "VA Form ID" wording is now "case number". The training panel footer div is restored. Both training case lists are out of git (real data, copied to servers by hand, listed in `.git/info/exclude` on staging).
- **Collect `0.3.38` (`38b9d1e71`) and pin `6e894f122`:** the version is bumped; no APK is published or pinned. `6e894f122` pins web export `expo-web-v2026.12.16.1` (sha256 `165f4746...`). Beads export `6b44f29e6`.
- **Training panel onboarding actions (`510ba3922`):**
  Each active participant row in the training sessions panel now has Resend invite (unverified email) or Password email (verified), plus Sign-in code and Sign-in QR, using the existing admin-only user endpoints; a code or QR is shown once, in the row. The existing-user search lists name and email, the date added, whether the account is activated, and mobile. Docs: `docs/current-state/admin-and-setup.md`.
- **Readable case numbers (`digitva-awv5d`, `digitva-gwgcb`; migration `b6d2f8a4c1e9`; commit `f3a361bf1`):**
  Every case now shows one number everywhere: `PROJECT-######` (for example `XMP001-000123`), drawn from a per-project PostgreSQL sequence `case_number_seq_<project_id>` that heals itself (a drawn number that already exists moves the sequence above the project's highest and draws again). A second or later interview adds `/n`. The server issues each enrolled phone a code (one letter and 4 digits, never I, L, O or S, never reissued) and a case started offline shows the phone alias `CODE-NNN` in brackets until and after sync. Old ids (`XM01-000123`, training `<session>-<nnn>`) stay searchable as aliases. Search is scoped to the caller's grants and a hidden number answers like a missing one. Labels and search follow the one format on Collect (web and phone), the coding and review queues, data management, the site PI report and the exports (Export Data, the coded COD snapshot, the SmartVA results and likelihoods exports and `/cases/export.csv` carry `case_number`, `interview_seq` and `phone_alias` at the end; the SmartVA input does not). Training copies and synthetic demo rows get a number when created. `POST /api/v1/intake/outstanding` answers 200 `{device_code}` instead of 204; old APKs ignore the body. The migration's downgrade restores old register and open-draft ids from the aliases, or refuses and drops nothing. `flask case-numbers backfill` renumbers existing cases and interviews and codes existing devices; `--apply` needs `--backup-verified` and `--actor` and writes an audit row. `digitva-gwgcb`: a training-area guard in `mobile/digitva-collect/src/revisions.ts`. Not yet cut over on staging: the backfill still needs its rehearsal and the owner's go. Reviews: independent review LAND (after one BLOCK, fixed), security audit, full suite 9083 passed with 1 known flake (`digitva-wd09`). Docs: `docs/policy/case-numbers.md`, `docs/current-state/data-model.md`, `docs/policy/web-intake.md`, `docs/current-state/api-v1.md`, `docs/current-state/expo-client.md`, `docs/policy/offline-api-contract.md`, `docs/policy/offline-bundle-and-transfer.md`, `docs/current-state/data-manager-dashboard.md`.
- **Phone update prompt moves to after unlock (commit `98f1184d3`):**
  Collect and Collect Plus now offer a newer app after each PIN unlock (Download or Later), at most 4 times a day, asking the network at most once in 6 hours. It replaces the once-a-day check at app start. Strings are in 10 locales; the Hindi uses the loanword form and needs the owner's review. Docs: `docs/policy/expo-client.md`, `docs/help-corpus/mobile-app.md`.
- **Public coder-training help page (`digitva-oz8se`, commit `5737cc65c`, follow-up to `6c809595e`):**
  The user-management screenshot is dropped and the sign-in email on the remaining screenshot is covered.
- **Coder training help page (`digitva-oz8se`, no migration):** a public help page, Help → Coding Workflow → "Coder Training (Medical Officers)" (`/help/coder-training`), takes a medical officer from account creation by the data manager and sign-in (web password, phone QR or code) through the coding queue, reading a case (sections, colour codes, summary, narrative and audio, documents, notes, NQA, Social Autopsy), the DORIS certificate, ICD-11 search and postcoordination, DORIS and CoDEdit rule reports, Step 1, the VA cause card, the final cause, not-codeable reports, My coded cases and recoding, with 28 screenshots of the dev test project TST001 and an invented case (test-account emails blurred). Files: `app/templates/help/pages/coder-training.html`, `app/static/help/coder-training/`, one line in `app/services/help_registry.py`.

## 2026-12-15

- Staging deploy of `fc6d343e0073d6620940bca1c47099593f927c33` from `ba7161122` (owner go, `scripts/deploy-staging.sh`): `DEPLOY_STAGING_OK`, verified backup and EBS pre-deploy snapshots of root and `/data`, Celery queues empty before, migration `e3b9d1a7c5f2` (data only), head `e3b9d1a7c5f2`, `/health` 200, 0 error lines in app, worker, beat, jobs and DORIS logs over 10 minutes, all 14 hosted APKs (0.3.25 to 0.3.37, Collect and Collect Plus) match their hashes. HP0001 in `va_research_projects` now reads "Hamirpur Himachal  PRS", the same as `va_project_master`. Server image run 49594033338, `ghcr.io/drguptavivek/digitva-app:fc6d343e0073d6620940bca1c47099593f927c33`, `sha256:a01ba872ab2751ff5dc80ea693094b6b3ea81219ebeb45c1c294ef70f8579c7f`; no new web export or APKs. Rollback: `scripts/deploy-staging.sh ba71611225f616c0d21160357f247fc3215cc060` (the migration needs no reverse). Not checked: signed-in staging pages.
- **Project renames now reach the coding and reviewer menus (`digitva-wnpu9`, migration `e3b9d1a7c5f2`):**
  Admin edits `va_project_master`, but the coding and reviewer project menus read `va_research_projects`, which first form sync copied once and nothing ever updated. Staging HP0001 showed as "Hamirpur Himachal" after being renamed "Hamirpur Himachal PRS". The menus and the coding-page nickname now read `va_project_master`. `app/services/legacy_project_service.py` copies code, name, nickname and status on every ORM update of a project (an `after_update` hook) and creates the row at first form sync. The migration copies the current values into rows that differ (no-op downgrade: the old values were stale copies). Docs: `docs/current-state/data-model.md`.

## 2026-12-14

- Staging deploy of `ba7161122` from `19d02fb01` (owner go, `scripts/deploy-staging.sh`): `DEPLOY_STAGING_OK`, verified backup and EBS pre-deploy snapshots, migrations at `d7a4c2e9f1b8` (no new migration), `/health` 200, 0 error lines in app, worker, beat and jobs logs, all 14 hosted APKs (0.3.25 to 0.3.37, Collect and Collect Plus) match their hashes, the 133 Odia edited rows intact. Web export `expo-web-v2026.12.14.1` (run 49204307656, `sha256:4576d47abe8b0916bcaeb89ae25c145a56e6be2edaf714e498922847097561e2`) pinned in `ba7161122`; server image run 49205161679, `ghcr.io/drguptavivek/digitva-app:ba71611225f616c0d21160357f247fc3215cc060`, `sha256:6d08b9899a1b953acdb20e529952a564b7ffcc1bc0bc41384edf4f3d3b0e3618`. Rollback: `sudo -Hu ubuntu env SKIP_BACKUP=1 bash scripts/deploy-server.sh 19d02fb01d560bc0b100ed6d99fdcba09dc7a2d0`. Not checked: signed-in staging pages. Dev backup of the Odia rows before the merge is local only.
- **Translator Workbench AI proposals no longer stick at "queued" (`580a87a04`):**
  A proposal job not finished 360 s after its last status update now reads as failed, and the proposals bar shows why (not started: busy or down worker, may still run; or stopped mid-run). Before, a job the worker never ran, as on dev after a stale worker rejected the new `track` argument, polled "queued" until its status expired. Docs: `docs/current-state/translations.md`.
- **Translators dialog (`580a87a04`):** the Translators card moved to a dialog opened by a Translators button at the top of the Instrument Translations page. The user box searches accounts by email or name (the admin user search), and languages show their names, e.g. "Odia (or)", sorted by name (`locale_names` added to `GET /admin/api/translators`). Docs: `docs/policy/translator-access.md`.
- **Translator Workbench caution lines (`580a87a04`):** each field section now says "AI can make mistakes. Check every proposal against the English." beside Proposals and "Kindly read all text carefully before you save." beside Final submission.
- **Translations under More for administrators (Collect web app) (`580a87a04`):**
  Administrators now see Translations (the Translator Workbench) under More, just before Admin console; translators see it as before. The server gate (`admin` or `translator`) is unchanged. Docs: `docs/policy/translator-access.md`, `docs/current-state/admin-and-setup.md`.
- **Odia reviewer's staging edits kept as human text for every instance (`digitva-u34fj`, no migration) (`580a87a04`):**
  The 133 Odia rows an Odia-speaking reviewer edited on staging on 2026-12-13 stay the live human text there and are now committed as the snapshot `resource/instrument_translations_or_staging_human_edits_2026_12_13.json`, loaded on dev or a rebuilt database with `scripts/merge_instrument_translations.sh --apply --accept-human` (the English-pasted `language` hint is skipped). `merge-rows` now marks a stored machine draft human when a human row has the same text, so those rows no longer show as unreviewed drafts. A snapshot, not a migration: a migration would run on staging too, where these rows already are the live text. The 'Human proposals' card approach was dropped. Dev now holds all 133 as `edited`, plus 13 earlier staging human rows promoted the same way. Docs: `docs/current-state/translations.md`.

## 2026-12-13

- Staging deploy of `19d02fb01d560bc0b100ed6d99fdcba09dc7a2d0` from `009b29b91` (owner go): web export `expo-web-v2026.12.13.1` (run 49142533611), server image run 49143257555 (`sha256:3c6cef592ebe7aa79c1aea02c83ee0f4b435ad80c3eca8b4b32f8fd61e630fef`), verified backup, migrations `c4e8a1f2b7d3` and `d7a4c2e9f1b8` (create tables only), head `d7a4c2e9f1b8`. Ships the Translator Workbench and translator role (entries below).
- **Translator Workbench review page re-laid out (`digitva-3f97d`, no migration):**
  The Admin Console sidebar "Translator Workbench" link now navigates (the panel click handler had swallowed it). The review page gives each field (prompt, hint, validation message, each option, guidance) its own section card: English beside "Currently live", issue notes, proposals in columns, then Final submission. Next browses in order without saving; the primary button and Flag & Next go to the next unreviewed item, wrapping around. One "AI proposals (all fields)" header menu regenerates every field in one job per model. AI badges read e.g. "GPT · gpt-6.2-sol · Unvalidated". Issue notes in the workbench and review PDFs use plain-word labels, internal validation rule numbers ("Rule #88", "per owner rule #18", "Policy #88") are dropped, and the workbench shows audit notes in full (the PDF truncates each line at 120 characters). Docs: `docs/current-state/translations.md`, `docs/current-state/admin-and-setup.md`, `docs/policy/translator-access.md`.
- **Duration-exceeds-age check (`digitva-x2qo`):**
  Added `withDurationAgeCheck` and `digitva_age_days_max` in `vendor/who-va-2022/src/instrument.ts` (Collect native, Collect web, and web intake; composed version `2026111301-33f8055789`; ODK forms untouched). Checks fixed-unit and dynamic-unit durations (`days`, `weeks`, `months`, `years`, social autopsy `sa13`–`sa19` days, `doris_surgery_when_unit`, and `id10120_unit`/`id10161_unit` under 1 year) against exact dates (+1 day slack) or the active typed-age branch ceiling, with inline `constraintReasons` translations (`en, hi, kn, mr, ta`, English fallback for `bn, ml, or, kha`) and ODK parity test exclusions (`tests/web_only_rules.py`). Policy: `docs/policy/digitva-who-form-overrides.md`.
- **Translator role, multi-provider machine drafting, and snapshot/glossary tooling (migration `c4e8a1f2b7d3`):**
  Added per-language translator allocation (`auth_translator_locales`, `app/services/authz/translators.py`), scoped Instrument Translations and UI Strings panels (`/admin/api/translators`), `GET /api/v1/me/access` `translator_locales`, Google Vertex AI (`vertex_translation_service.py`) and Anthropic Claude (`anthropic_translation_service.py`) context-aware machine drafting with parent-question human context (`machine_translation_context.py`), `_LOCALE_SCRIPT` guards (`sinh, thai, laoo, mymr, kok->deva`), bounded glossaries (`resource/questionnaire_glossary.json`, `resource/machine_translation_glossary.json` via `scripts/build_machine_glossary.py`), and `merge-rows` / `export-rows` snapshot tooling. Docs: `docs/policy/translator-access.md`, `docs/policy/ui-strings.md`, `docs/current-state/translations.md`.
- **4-stage blinded linguistic validation across 19 `WHO_2022_VA` locales (`digitva-2t20l`, `digitva-pewni`):**
  Audited `31,027` items (`7,188` human + `23,839` machine) across Wave 1 (`ta, or, kn, bn, mr, ml, gu, hi`) and Wave 2 SEAR (`ne, si, id, th, my, te, pa, as, kok, mai, bho`), applying **7,929** `source='machine'` fixes directly on dev DB (`*_machine_fixes.json`) and queueing **3,168** `human` fixes (`*_human_corrections.json`, leaving dev human rows untouched and keeping SEAR `MasInstrumentLocales` in `draft`). Refreshed `resource/instrument_translations_dev_machine_drafts_2026_12_12.json` (`38,018` rows across 30 locales). Process log & methodology: `docs/current-state/translations.md` (Section 10), `docs/policy/linguistic-validation-methodology.md`, `resource/linguistic_validation_2026_12_12/README.md`, and `provenance.json`.
- **Translator Workbench, Bilingual Questionnaire PDFs, OpenAI proposals, and Provenance UI (`digitva-gqp5t`, `digitva-ji3zh`, `digitva-i8os1`, migration `d7a4c2e9f1b8`):**
  Added `map_translation_reviews` and `map_translation_proposals`, the 4-track question-by-question workbench (`/admin/translator-workbench`, `app/routes/translator_workbench.py`, `app/services/translator_workbench_service.py`, `app/services/ui_string_screens.py`, Expo web **Translations** nav link in `mobile/digitva-collect/src/web/navTabs.ts`), WeasyPrint printable `published` and `review` questionnaire PDFs (`app/services/instrument_translation_pdf.py`, `app/templates/admin/instrument_translations_pdf.html`, Noto fonts & Pango/HarfBuzz in `Dockerfile`), OpenAI `gpt-6.2-sol` single-item + Batch API + host-CLI pack tooling (`app/services/openai_translation_service.py`, `app/services/translation_batch_proposals.py`, `scripts/run-cli-proposals.py`, populating `32,076` unvalidated `gpt-6.2-sol` proposal rows across 12 Indian locales), and provenance badges separating `4-Stage Validated` vs `Raw Machine Draft` vs unvalidated AI proposals (`resource/linguistic_validation_2026_12_12/provenance.json`). `.dockerignore` excludes the ~47 MB of validation Markdown reports and `*_machine_fixes.json` from server Docker images while keeping `provenance.json` (~6 KB) and `*_human_corrections.json` (~3.5 MB) in the image (and keeping the full ~50 MB archive in git). Docs: `docs/current-state/data-model.md`, `admin-and-setup.md`, `cli-reference.md`, `api-v1.md`, `runtime-and-operations.md`.

## 2026-12-11

- Phones are offered Collect and Collect Plus 0.3.37 on staging (owner go):
  both arm64 APKs copied from the `009b29b91` image into
  `private/android-hosted` after `sha256sum -c`; the update endpoints and
  downloads report 0.3.37 with the release hashes. Rollback: rename the two
  files to `.off`. Docs: `docs/current-state/android-release-builds.md`.
- Staging deploy of `009b29b91` from `06ae57702` (owner go): ships the MIS
  export (`digitva-anqvm`, migration `f3b8d2a6c1e9` adds the nullable
  `va_users.user_deactivated_at`) and the longer expiries (`digitva-he0on`).
  Old-APK audit clear: no mobile code reads `expires_in_minutes` or
  `expires_in_hours` (only the admin pages show them), the expiries are
  enforced only on the server, and the migration is one nullable column.
  Celery idle before the deploy. Migrations at `f3b8d2a6c1e9` (head),
  `/health` 200, no log errors in app, workers or beat, `digitva-logship`
  active. Image run 48765495533
  (`sha256:7eb041fe361c1583b4ed37b9eabdcb3c562ad134522f99bdfe2a3d57175ef920`);
  verified backup and snapshots (see private/). The 25 translation
  corrections (`digitva-0l6o`) were applied on staging before it, after a
  verified backup; a re-run reports all 25 already applied.
- Project Setup, All Users tab: **Export MIS** opens a dialog and downloads
  `GET /admin/api/projects/<id>/users-grid/members/mis.csv` (admin, project
  PI, project-scope data manager; same export permission and 30 per hour as
  the roster export). Columns: name, email, phone, status, date created,
  email verified and its date, mobile onboarded and its date, date
  deactivated, date removed from project, and units and roles. Options:
  include deactivated, include removed, accounts created all, today, last 3
  or last 7 days. Removed users keep their name but their email and phone
  are blank. Audited as `project_members_mis_exported` (row count and
  options only). Docs: `docs/policy/dm-user-grant-management.md`,
  `docs/current-state/admin-and-setup.md`.
- New nullable `va_users.user_deactivated_at` (migration `f3b8d2a6c1e9`,
  additive, no backfill): a model hook stamps it on every ORM status change
  to deactive and clears it on reactivation. It is blank for accounts
  deactivated before 2026-12-11. Docs: `docs/current-state/data-model.md`.
- Longer expiries: sign-in code 90 minutes to 6 hours; verify-email link,
  worker enrolment email code and public contact-form confirm 24 hours to 3
  days. The issue-code response now reports `expires_in_minutes: 360` and
  `expires_in_hours: 6.0`. Docs: `docs/policy/mobile-sign-in.md`,
  `account-onboarding-and-passwords.md`, `public-privacy-and-data-requests.md`,
  `docs/current-state/authentication-and-onboarding.md`, `api-v1.md`,
  `workflow-and-permissions.md`, and the help corpus (`account.md`,
  `administration.md`).

## 2026-12-10

- Staging deploy of `06ae57702` from `cf24d8f8d` (owner go): ships the
  relevance fixed-point fix (`digitva-68b7u`), the SmartVA age guard
  (`digitva-5pcu5`), the attachment-sync fix (`digitva-x0eb`), the Typesense
  restart, container log shipping (`digitva-uxpuj`, first install on the host)
  and the translation corrections command (not run on staging; `digitva-0l6o`),
  with web `expo-web-v2026.12.10.3` and the Collect and Collect Plus 0.3.37
  APKs in the image (phones are still offered 0.3.35; offering 0.3.37 is a
  separate owner go). Old-APK audit clear (no route, response, auth or
  migration change; the submit strip still never rejects and only drops
  hidden answers; Celery queues empty before the deploy). Migrations
  unchanged at `e7a2c4d9b1f3`, `/health` 200, no log errors in app, workers
  or beat; `2026111301-7fb12ea9f6` is recorded. `digitva-logship` active,
  rsyslogd AppArmor profile enforced, `/etc/logrotate.d/rsyslog` diverted,
  `/data/logs/digitva/<service>.log` written for every service, `logrotate
  -d` clean. Image run 48479831678
  (`sha256:a3dce83bf3a3eb7fad003f2d24a1c886f97293cbe42823717580ae7855023163`);
  verified backup and snapshots (see private/).
- SmartVA no longer reads a stale hidden age answer as the record's age
  (`digitva-5pcu5`). The ageInDays-blank rule for a manual neonate or child
  (`digitva-wo5e`) now counts only the fields of the record's own group
  (`isNeonatal`/`isChild`, else `age_group`); an ODK adult or older child with
  a leftover `age_child_days` or `age_neonate_days` again gets ageInDays from
  finalAgeInYears.
- Answered pregnancy questions are no longer dropped when a stale hidden
  answer hides them (`digitva-68b7u`, P1). With `Id10077` changed yes -> no,
  the leftover `Id10077_a` "less" hid `Id10296`, so Collect hid the required
  `Id10302`/`Id10305` and the engine and server removed them from the
  submission. The engine (`validation.ts`), the server
  (`strip_irrelevant_answers`) and the Collect coding strip now drop only
  what is hidden at the fixed point, judging each pass on all answers minus
  the previous pass's hidden set; a shared corpus
  (`vendor/who-va-2022/tests/fixtures/hidden-answer-strip-corpus.json`)
  keeps the three in step.
- Server container logs now survive deploys (`digitva-uxpuj`, owner choice
  "a simple log shipping with rsyslog"; "need to have all logs"). Containers
  stay on Docker's `json-file` driver; `docker-compose.images.yml` tags each
  line with its compose service and caps each container at 5 x 50 MB. A
  second rsyslogd on the host (`digitva-logship.service`: root with no
  capabilities, `ProtectSystem=strict`, AppArmor-confined; Ubuntu's own
  rsyslogd runs as `syslog` and cannot read Docker's root-only container
  directories) tails the files with imfile into
  `/data/logs/digitva/<service>.log` (`root:adm` 0640). No in-memory queue
  and an offset saved after every line, so a crash repeats lines rather than
  skipping them. Kept 180 days by age only, rotated daily and hourly past
  50 MB; untagged demo-stack lines, visitor IPs included, go to `demo.log`
  (owner 2026-12-10, one marked switch). The host's syslog and kern.log are
  kept 180 days for OOM-kill records. `make prod-pull` installs it after
  `up -d` and never fails on it; `deploy-staging.sh` prints `logship=`. The
  app image sets `PYTHONUNBUFFERED=1` and `PYTHONFAULTHANDLER=1`
  (`digitva-32yww`). Known gaps: lines written just before a container is
  removed, and a file Docker rotates while the shipping is down. rsyslog
  8.2312 can start a new log that reuses the inode of a removed short log
  at the old offset; a sweep at every start drops such orphan offsets, and
  `make prod-pull` restarts the shipping after `up -d` and reads every new
  container's log from byte 0 (repeats, no gap), so only a manual recreate
  outside a deploy keeps that corner.
  Ubuntu's `/etc/logrotate.d/rsyslog` is diverted with `dpkg-divert`, not
  overwritten. Container test: `deploy/host/tests/rsyslog-harness.sh`,
  last run "ALL PASS (31 checks)". Not yet on staging (owner
  go). Policy `docs/policy/server-log-retention.md`; runbook
  `docs/current-state/split-production-deploy.md#container-logs`.
- Attachment sync no longer lazy-loads expired ORM state from worker
  threads: `va_odk_sync_form_attachments` reloads `va_form` and builds the
  first client in the calling thread after its rollback, fixing "session is
  provisioning a new connection" (`digitva-x0eb`).
- Staging deploy of `cf24d8f8d` from `f68d139ea` (owner go): ships the
  hidden-answer fixes (`digitva-ctj9`, `digitva-2i0y`, `digitva-1ri4`,
  `digitva-asur`), the young-child age fix (`digitva-wo5e`, `digitva-rdo6`),
  WHO form `2026111301` (`digitva-lakv`; composed `2026111301-7fb12ea9f6`)
  and the ODK date-rule fixes (`digitva-ctxt`, `digitva-72ra`), with web
  `expo-web-v2026.12.10.2` and the Collect and Collect Plus 0.3.36 APKs in the
  image (phones are still offered 0.3.35; offering 0.3.36 is a separate owner
  go). The first web export, `expo-web-v2026.12.10.1`, failed on the cache
  build's file-order check, fixed in `9f2f94db8`. Old-APK audit clear (no
  route, response, auth or migration change; the submit strip still never
  rejects); `2026081401-56d5cad0da` stays recorded, so older drafts keep their
  rules. Migrations unchanged at `e7a2c4d9b1f3`, `/health` 200, no log errors
  in app, workers or beat. Image run 48397031312
  (`sha256:c0dd0b2f6d7ab953b17b89254aa0eed7f80acf7d16ecd5cb3070110922c9205f`);
  verified backup and snapshots (see private/).
- An answer to a hidden question now reads as blank in constraints,
  calculations and label text, not only in skip logic (`digitva-2i0y`,
  `digitva-1ri4`, `digitva-7eb3`, `digitva-s94t`), as JavaRosa reads a
  non-relevant node. A birth date left behind when "date of birth known"
  turned to "no" no longer fails the age-group check or submits a stale
  `ageInDays`/`isNeonatal`. The server recalculates submitted calculations
  over the answers it keeps, which corrects stale values from older clients;
  a clean payload is unchanged. SmartVA prep, phone SmartVA and the data
  manager's SmartVA-input export drop hidden answers from DigitVA-engine
  payloads only; ODK payloads are untouched. Existing records are not
  rescored. The seed and load-test interviews now send `Id10023_b`. Policy:
  `docs/policy/va-web-form-options.md`. Tests:
  `tests/services/test_web_form_relevance_service.py`,
  `tests/services/test_smartva_input_fixtures.py`,
  `vendor/who-va-2022/tests/hidden-answer-expressions.test.ts`.
- Applied 25 site-confirmed corrections to the WHO_2022_VA instrument
  translations (hi 11, kn 7, mr 5, ta 2) on dev; recorded in
  `resource/translation_review_2026_12_08/site_translation_corrections_2026-12-08.json`.
  Added `flask instrument-translations apply-corrections` (dry run by
  default; applies a row only while its stored text still equals the
  recorded previous text). hi `Id10487` completed after the site text proved
  cut off. By owner decision, three hi rows (`Id10334`, `Id10308`,
  `Id10182_units`) use the language reviewers' wording instead of the site
  text, which changed their meaning; the site text is kept in the record.
  Staging pending an owner go (`digitva-0l6o`).
- The ta/kn/ml/bn/or UI language packs were committed unwired inside
  unrelated earlier commits (for example the Collect 0.3.35 release). They
  are not shown to users and are tracked under `digitva-0l6o`; gu/mr/te are
  still untracked.
- A generated ODK form no longer reports a death before the birth as "in
  the future" (`digitva-72ra`, owner 2026-12-10). `Id10023_b` and `Id10024`
  have one ODK constraint for both checks, so their one message now names
  both: "Date of death cannot be in the future or before the date of birth."
  and "Year of death cannot be in the future or before the year of birth."
  An ODK-only message fills every language column of its row with its own
  text or the English, never an older translation or pyxform's `-`; this
  also gives `Id10071` the English registration-date message in languages
  that had no translation of it and showed `-`.
  New forms only; forms on ODK Central are untouched; the web form keeps
  its separate per-reason messages. Docs:
  `docs/policy/va-form-project-configuration.md`. Tests:
  `tests/services/test_xlsform_service.py`.
- The WHO instrument JSON can be rebuilt from its sources again without
  pulling in unreviewed changes (`digitva-ctxt`). Three ODK-only rules (the
  death-before-birth checks on `Id10023_b` and `Id10024`, the registration
  check on `Id10071`) move to a new `odk_questions` map in
  `resource/who_va_2022_deviations.json`. The ODK form applies it after
  `questions` and its output is byte-identical; the instrument build skips
  it, because the web runtime already adds those rules in `instrument.ts`
  and would otherwise add them twice. A test now requires a rebuild to equal
  the checked-in `who-va-2022.instrument.json` byte for byte. Docs:
  `docs/policy/va-form-project-configuration.md`. Tests:
  `tests/services/test_xlsform_instrument_builder.py`,
  `tests/services/test_xlsform_service.py`.
- DigitVA Collect drops answers to hidden questions when an interview is
  finished, on every path: Finish, an incomplete outcome, an interviewer
  revision and a supervisor correction (`digitva-asur`). ODK Collect does the
  same on finalise. Drafts keep them until then; the consent-refusal finish is
  unchanged, and the server's submit strip stays authoritative. A blocked
  Finish already strips the draft early (`digitva-njuz`, P3).
- The WHO VA 2022 reference form moves to WHO's November 2026 release
  (`2026111301`, `digitva-lakv`, owner 2026-12-09); the composed version is
  now `2026111301-7fb12ea9f6`. Its one routing change is adopted as WHO
  wrote it: `Id10304` (sharp abdominal pain in early pregnancy) is asked when
  she died pregnant or after an abortion or miscarriage in the last 6 weeks,
  instead of the old post-delivery rule that never asked it of a woman who
  died pregnant. WHO also fixed the two values DigitVA had kept against
  `2026081401` (`Id10304_a` relevance, #94; `Id10230` agegroup, #95), so
  both deviations are retired (`digitva-mdj` closed). Drafts and submissions
  on a `2026081401-*` version keep the old rule; ODK site forms keep it until
  republished (updated copies prepared, not published). The pre-existing
  date constraints in `resource/who_va_2022_deviations.json` that a full
  rebuild would bake into the base JSON were left out of this change.
  Docs: `docs/policy/va-form-project-configuration.md`,
  `docs/policy/digitva-who-form-overrides.md`,
  `docs/kb/WHO_VA_2022_Docs/id10304a-v2-relevance-defect.md`.
  Tests: `tests/services/test_xlsform_service.py`,
  `tests/services/test_xlsform_instrument_builder.py`.

## 2026-12-09

- A manually entered neonate or child now reaches SmartVA and the stored age
  with the age the interviewer typed (`digitva-wo5e`, `digitva-rdo6`).
  SmartVA prep no longer fills an empty `ageInDays` with 0 when
  `age_neonate_days` or `age_child_*` is present: it stays blank, as in the
  WHO form and ODK, and SmartVA reads the typed age from its own field
  (owner 2026-12-10, no days filled in). Adults are unchanged. Stored
  normalised age reads `age_child_days`, `age_child_months` and
  `age_child_years` by `age_child_unit`, and the neonate fields only when
  `isNeonatal` is not false. Existing records are not recomputed.
  Tests: `tests/services/test_smartva_manual_young_age.py`,
  `tests/services/test_who_age_normalization.py`.
- A hidden answer no longer drives skip logic (`digitva-ctj9`, field
  tester's report). Changing `Id10077` from yes to no, dk or ref after
  answering "died within 7 days" left the hidden `Id10077_a` = "less" in
  force: `Id10077_b` stayed shown under dk/ref, and the illness history
  (illness duration, signs and symptoms, health service use, risk factors,
  neonatal/child) stayed skipped. The engine now judges relevance on the
  answers that are shown, to a fixed point, as the server's submit strip
  already did. Hidden answers stay in the draft so switching back restores
  them. The visit note is exempt, named in the engine rather than flagged in the
  definition, because it reads register-prefilled identity behind the consent
  gate and phones keep definitions served before this rule. Clearing hidden
  answers outright was rejected: correcting one controlling answer, such as
  an age, would wipe whole sections. The audit found 147 hideable questions
  driving about 1000 conditions, so the fix is engine-wide, not a per-question
  patch. Policy: `docs/policy/xform-expression-evaluator.md`. The form
  definition and its version are unchanged. Phones get it with the next APK/web
  export; the web form with the next server deploy. Audit of affected
  submissions: `digitva-01sf`.

## 2026-12-08

- Staging deploy of `f68d139ea` from `60690f5c7` (owner go): ships
  `digitva-ns2y`. Old-APK audit clear (no route, response, auth or migration
  change). Migrations unchanged at `e7a2c4d9b1f3`, `/health` 200, no log
  errors. Beat restarted 13:37Z and sent the SmartVA run archive sweep at
  14:37Z, its first run: 200 scanned, all refused as `unscrubbed`, nothing
  uploaded or deleted, as expected until the owner-gated scrub. Image run
  48071431633; verified backup and snapshots (see private/).
- Beat now sees schedules seeded after it starts (`digitva-ns2y`, deployed
  2026-12-08): the 16
  schedule-change signals go through `app/tasks/beat_signal.py`, which
  upserts `celery_periodictaskchanged` id=1, the only row
  sqlalchemy_celery_beat reads. The old inserts added sequence rows beat never
  read, so the SmartVA run archive sweep seeded 5 s after beat loaded on
  staging never fired. Old sequence rows left in place (harmless, no
  migration).
- Staging, owner go: the KEM001MH0101 backfill released the 33 complete
  cases stuck in `attachment_sync_pending` (`digitva-9ai6`): 33 → 0,
  `ready_for_coding` 175 → 208, no ODK downloads. The extra case selected as a
  SmartVA gap is consent_refused and missing_in_odk, correctly unchanged;
  the false gap count is `digitva-rkaf`.
- Staging deploy of `60690f5c7` from `0a457becf` (owner go): migration
  `e7a2c4d9b1f3` at head, SmartVA run archive sweep seeded, web
  `expo-web-v2026.12.07.2` and APKs unchanged, `/health` 200, no log errors.
  Old-APK audit clear (no route, auth, session, web or mobile change). Image
  run 48015795786; verified backup and snapshots (see private/). Ships `digitva-9ai6`,
  `j68i`, `fvf6`, `rkhg`, `aycy` and `9ubr`.
- `digitva-9ubr` (deployed 2026-12-08; reviewed): the attachment integrity
  check counts only `<form>/media/<name>` objects (other keys under the prefix,
  SmartVA runs and backups, are a `non_media_keys` count), counts unlinked web
  and phone uploads as referenced, scopes `--form-id` to that form's media on
  S3 and on disk, and reports legacy rows with no storage name as
  `legacy_rows` outside `clean`, so staging can report clean. Fixes two
  local-store hazards behind `--quarantine-orphans`: a live draft upload was
  treated as an orphan and moved, and a form-scoped run walked and moved every
  other form's media. A form id must be a single plain segment naming a known
  form; the run reports `quarantined_files`.
- `digitva-rkhg`, `digitva-aycy` (deployed 2026-12-08; reviewed): the
  SmartVA archive overview's last failure now includes archived runs whose
  later attempt was refused and shows the newest attempt, not the newest run
  start. Repair that rebuilds a legacy AMR row's MP3 now records the new
  storage_name, so the row leaves the legacy set instead of writing an object
  no row names. Adds the staging S3 operations runbook
  ([docs/kb/staging-s3-operations-runbook.md](docs/kb/staging-s3-operations-runbook.md))
  for the scrub, the legacy audit.csv re-fetch and the KEM release.
- `digitva-fvf6` (deployed 2026-12-08; reviewed, security clear): on the S3
  store the ODK attachment sync now rotates an existing row to the fresh
  object (storage_name, etag, mime type, download time) and queues the old key
  for post-commit cleanup. Before, it rotated only when a local file path
  existed, so with `ATTACHMENT_STORE=s3` a changed ODK attachment kept serving
  the old object and orphaned the new one, and a legacy row could become `s3`
  with no storage_name. Sync never deletes a local file on an S3 write, so the
  shared legacy per-form audit.csv stays. Unblocks the legacy audit.csv
  re-fetch `digitva-cwff`.

## 2026-12-07

- `digitva-j68i` (deployed 2026-12-08; reviewed, security clear): SmartVA
  run directories archive to S3 on an hourly beat sweep
  (`SMARTVA_RUN_ARCHIVE_SWEEP_MINUTES`, 200 runs per tick, Redis lock shared
  with the button) instead of only on a button press, which had left 999 runs
  (251 MB) on the staging VM. Before any upload every CSV is checked against
  the run's form-type sealed set; a run with sealed values is refused
  (`unscrubbed`) and nothing is uploaded or deleted, so a deploy before the
  local scrub cannot leak. Local copies are deleted only after a size plus
  MD5/ETag match. Failures cool off for `SMARTVA_RUN_ARCHIVE_RETRY_HOURS` (new
  column `archive_attempted_at`, migration `e7a2c4d9b1f3`); an
  already-archived run that fails keeps its S3 record. Logs carry error class
  names only.
- `digitva-9ai6` (deployed 2026-12-08; reviewed, security clear): the ODK
  sync now also selects complete cases left in `attachment_sync_pending` or
  `smartva_pending` (not `missing_in_odk`) and the existing repair advances
  them to `ready_for_coding` with no ODK call. Before, only cases with a gap
  were repair candidates, so 33 complete KEM001MH0101 cases on staging never
  reached coding. Opt-in flag on `_build_repair_map_for_form`, passed only by
  the sync and backfill, because the per-case repair reuses that helper and
  would otherwise re-fetch from ODK.
- Staging deploy of `0a457becf` from `d4fc40bb9` (owner go): migrations at
  head (`c5e8a1d3f7b2`), `minerva_jobs_worker` on queue `jobs`, web
  `expo-web-v2026.12.07.2`, `/health` 200, no log errors. The old-APK audit
  was clear: new error codes appear only on the web-only export-job routes.
  verified backup and snapshots (see private/). This ships
  `digitva-q9kt`, `wa14`, `hla5`, `15fa7a9ec`, `627c5a8e4` and the ICD-11
  client tokens.
- `digitva-wa14`, `digitva-hla5` (deployed 2026-12-07; reviewed, security
  clear): export and members-import jobs run on their own Celery queue `jobs`,
  consumed by a new `minerva_jobs_worker` (concurrency 1, prefork, 300 MB
  per-child cap, 768m limit; dev measured +160 MiB idle, ~290 MiB at an
  export peak; owner chose it over sharing the main worker). Deploy removes
  that worker by container name so a rollback past it does not abort with the
  maintenance page left on. A finished export whose download would be refused
  now reports `failed` with `scope_changed` or `expired` and no download link,
  so the pages show a translated message instead of raw JSON.
- `digitva-q9kt` (deployed 2026-12-07; reviewed, security clear):
  data-management CSV exports and the project members import run as Celery
  jobs. Start returns 202 with a job id; the web clients poll and then
  download (exports) or render the result (import). Job state lives in
  `va_background_jobs` (migration `c5e8a1d3f7b2`). The download re-checks the
  owner and the user's own access. The synchronous GET exports stay for
  older pinned web bundles. Hindi strings now say एक्सपोर्ट, not निर्यात.
  See [Background Jobs](docs/policy/background-jobs.md).
- `15fa7a9ec` cuts app-host memory: gunicorn workers restart on memory (over
  300 MB after 30 s idle and 10 min age; over 450 MB after the request), with
  a 20,000 request backstop; no XLSForm preload; beat starts from the bare
  `make_beat.py` (123 to 59 MB); ICD-API on workstation GC (`DOTNET_gcServer=0`,
  2 GB cap kept: startup aborts under 1 GB). `digitva-hfxm`;
  [runtime and operations](docs/current-state/runtime-and-operations.md).
- `627c5a8e4` fixes staging's slowest endpoints (`/admin/api/users` 1,395
  statements to 1; area summary 181 to ~35 ms; `/cases` keys-first paging)
  and cuts the analytics MV refresh, 56% of DB time: skipped when no input
  table was written (forced at least every 6 h), 64 MB work_mem, and
  data-manager actions queue the refresh on the worker. `digitva-064i`;
  [submission analytics](docs/current-state/submission-analytics.md).
  Full backend suite before both: 8690 passed, 7 skipped.
- Staging host has a 2 GB swapfile (`vm.swappiness=10`): both OOM kills
  (Nov 20, Dec 2) hit ICD-API ~30 s into a deploy with ~270 MB free.
- Exports-as-jobs follow-ups: `digitva-4mud` (retire the synchronous GET
  exports), `digitva-bhsv` (import preview PII retention).

## 2026-12-06

- EBS snapshots: daily x7 and weekly x4 on every volume, monthly policies
  disabled and their snapshots deleted (owner decision; bd memory
  `ebs-snapshot-hygiene`).
- `digitva.causeofdeathindia.com` 302-redirects to digitvav3 through the
  MINErVA nginx (config backup, see private/); v2 EC2 retirement is
  `digitva-invz`, on or after 2026-12-13.

## 2026-12-03

- Staging now offers Collect and Collect Plus 0.3.35 arm64 APKs from
  `private/android-hosted` (owner go). Both public update endpoints report
  0.3.35, and full downloads of both APKs match the release sizes and hashes.
  SSM command `02e98de0-a5bc-4e1c-ab4c-4ee5b48c657c` completed at 04:08:56 IST.
  The hosted 0.3.34 files remain available for rollback with their prior hashes.
- Staging, demo, and legacy v2 PostgreSQL backups replicate from Mumbai to a
  Compliance-locked Hyderabad bucket. At rollout, 91 daily dump and checksum
  pairs, three monthly pins, and the deployed release recovery set were
  verified. Isolated database restores passed for all three environments.
  See [Immutable Backup and Recovery](docs/current-state/immutable-backup-recovery.md).
- Staging deployed `d4fc40bb96ce0fc50ba589577c1b9e4e2e8f9e27` with Expo web
  `expo-web-v2026.12.03.1`. `DEPLOY_STAGING_OK` confirmed migrations at head,
  healthy app and DORIS, maintenance off, and unchanged hosted APK checksums.
  Public checks confirmed the exact build revision, API compatibility 1,
  live Expo JavaScript and English dictionary matching the release archive,
  and HTTP 200 for both hosted 0.3.34 APK downloads.
  Fresh verified S3 backup (see private/).
  Rollback target `6325e28d9a907851ee7784588ddda165bcdb040f`.
- `8c70d9ce9` Collect 0.3.35 preserves drafts when starting death reports and
  interviews offline, across consent changes and lock, and when an offline
  death registration reaches the server. Code and Review queues show language
  names and accept up to 50 language selections. Five draft UI translations
  remain available in the debug Android emulator. The web release ships the
  English and Hindi baseline UI dictionaries and the vendor form labels.
  The backend characterization fixture now derives analytics months from
  the test clock, fixing two month-boundary failures. Verification included
  6,837 mobile tests, TypeScript and the production web export, plus 40
  focused backend and 161 migration tests. Reviewer gave LAND.
- GitHub Actions built both Collect APK architectures (46954579147), the
  Collect Plus APK (46954580674), the Play AAB (46949332543), and the Expo
  web export (46949332534). Artifacts and checksums are recorded in the
  [Android release runbook](docs/current-state/android-release-builds.md#digitva-035-artifacts-2026-12-03).
- `d4fc40bb9` pins the verified arm64 APKs and Expo web export. The server
  image from that commit passed GitHub Actions run 46958872108. The Play AAB
  is available as an artifact.

## 2026-12-01

- Staging phones are offered 0.3.34 (owner go): the two 0.3.34 APKs are in
  `private/android-hosted` (Collect 70,159,360 bytes, sha `7725b031…1bfb`;
  Collect Plus 151,098,192 bytes, sha `51154994…8d95`), confirmed through
  `/api/v1/app/android/latest` (with and without `?variant=plus`) and
  `/download/android`. Rollback: rename them to `.off`; phones already on
  0.3.34 cannot downgrade without an uninstall (loses unsent work). Docs:
  `docs/current-state/android-release-builds.md`.
- Staging deployed `6325e28d9` (0.3.34 live; owner go; `DEPLOY_STAGING_OK`,
  build_revision `6325e28d9`; safe for old APKs, the diff since `504f9a0f0` is
  help text and pins). Pushed `681637b78..6325e28d9`: `9f2b2f8cb` (dev DB gets
  2 GiB) and `6325e28d9` (pins Collect `android-v0.3.34`, Collect Plus
  `collect-plus-v0.3.34-plus.1`, web `expo-web-v2026.12.01.1`, was `.11.27.4`).
  Builds: APK run 46485803412 (versionCode 3342, release cert `6D94718A`
  verified), Collect Plus 46485809625, web 46485815028, server images 46490036270
  built at `6325e28d9`. Verified backup and snapshots (see private/). Rollback target `504f9a0f0`. Phones are still offered 0.3.33; no Play
  AAB was built; signed-in pages and a device test unchecked. The earlier
  `504f9a0f0` image carried the 0.3.33 APKs and old web export; the release
  order is APKs and web export, pin, then server image.
- Staging deployed `504f9a0f0` (0.3.34 code, but its server image was built
  before the APKs and web export, so it still carries the 0.3.33 APKs and
  `expo-web-v2026.11.27.3`; to be rebuilt after the pin; owner go given to the Committer;
  `DEPLOY_STAGING_OK`, build_revision `504f9a0f0`, migrations at head, 0
  restarts, 0 tracebacks in 10 min). Old-APK audit of `6999aa3fd..504f9a0f0`:
  safe. Verified backup and snapshots (see private/). Rollback to `6999aa3fd`. Builds: server
  images run 46485820701 and web export `expo-web-v2026.12.01.1` OK; APK and
  Collect Plus still building. Phones are still offered 0.3.33, nothing is
  pinned, signed-in pages are unchecked. Not on staging yet: `0494c7fb0`
  (docs) and `040db2833` (help).
- `504f9a0f0` Bump DigitVA Collect to 0.3.34.
- `040db2833` Mentoring-institutes help: administrators registering an
  institute, attaching districts, staff link/create/remove (grants kept or
  lapsed, account deactivation rules), Non-PII and view-only data manager, and
  no self-placement; contextual entry corrected. Files:
  `app/templates/help/pages/mentoring-institutes.html`,
  `app/services/contextual_help_service.py`. Help tests: 18 passed.
- `0494c7fb0` Changelog and handoff for the mentoring, Filters and
  regression-fix landings.

Push gate green at `75b93bc40`: full backend -n 4, 8662 passed, 0 failed.

- `4d3f8f86d` One Filters button on every list, Sort dropped (`digitva-3fyc`).
  Hindi labels await owner review. Docs: `docs/policy/case-list-views.md`,
  `docs/current-state/expo-client.md`.
- `e1681dc2f` Mentoring rework (`digitva-mbv4`, `yg9j`) and `digitva-rneg`.
  Members are view-only and never export; a member's leftover `project_pi`
  confers nothing (closes a proven self-placement escalation); owner "Keep for
  everyone": no non-admin places, grants, revokes or deactivates themselves, and
  a batch or import that includes the caller is refused whole (400). The
  People & roles CSV is limited to admin, PI and acting DMs; the grant cache
  format is bumped. DMs can resend verification from the roster, recorded as
  `verification_sent`. Docs: `docs/policy/access-control-model.md`,
  `organization-model.md`, `dm-user-grant-management.md`, `area-dashboard.md`,
  `district-reference-model.md`, `case-list-views.md`,
  `docs/current-state/admin-and-setup.md`.
- `75b93bc40` Two push-gate regressions fixed: the admin-only account-status
  message and the demo CSV 404 (`people_roles.py`, `org_grid.py`).
- Owner closed `digitva-y96b` and `3ko3` (not reproduced on staging).

## 2026-11-30

- `b1ee163a9` Collect 0.3.34 batch (pushed; version still 0.3.33, the bump,
  CI builds, pin and deploy wait for the owner's go). Gate: full backend
  (-n 2) 8545 passed, migrations 161/161, full jest 6807 passed, tsc and
  `check-web` clean; reviewer LAND, security audit clean. Beads `digitva-qspx`
  (Server address autofill), `2mww` and `ztsa` (a draft row at consent;
  consent ticks kept on lock), `rbcm` (detailed debug log; export capped at
  the newest 10,000 entries and redacted; `fflate` pinned at 0.8.3), SmartVA
  country codes (India to IND), Select re-anchored above the keyboard, and
  `digitva-xokm` (native resume adopts the current form for a pinless draft
  whose bundle does not match; root cause probable, field check after 0.3.34
  ships; stays open). Docs: `docs/current-state/expo-client.md`,
  `docs/policy/expo-client.md`, `docs/design/collect-petrol-theme/README.md`.
- `bca12c604` Help drift fixes (pushed). People & Grants help in
  `user-roles.html`, `profile.html`, `dm-grants.html` and the Project Setup
  contextual entry (drawer, row Sign-in QR, Devices); four contextual slugs
  that 404ed repointed (`/help/users`, `/help/odk-sync`, `/help/field-mapping`,
  `/help/system-health`); new `tests/routes/test_help_contextual_slugs.py`
  (fails on the old tree). Help tests: 18 passed. No bead.
- Docs: ops gotchas (ingress inode restart, staging `docker exec`, builder
  prune, ICD-10 import ban) in `docs/current-state/split-production-deploy.md`;
  flaky tests and worktree setup in `docs/current-state/test-harness.md`.

- Staging deployed `6999aa3fd` (owner go; image run 46279665150; backup
  verified by `deploy-staging.sh`; no migrations; hosted APK checksums
  unchanged; `/` 200 and `/admin/` redirects to sign-in). Carries the
  People & Grants drawer (`digitva-t4jb`), the repeat placement answered
  with the existing worker, and the Standalone SmartVA country dropdown
  (mobile source only). Rollback to `19fc01be4`.

## 2026-11-29

- Project Setup People & Grants (`digitva-t4jb`). Coding
  Languages column and an admin-only bulk "Set Coding Languages" (audited
  `coding_languages_changed` per user changed). Edit user side drawer:
  profile with a checkbox language dropdown, email and mobile read-only,
  placement editor, project-wide and unit roles with Remove, a folded Past
  grants list with Reactivate, phones with Sign out or Revoke, activity
  folded. The person panel now lists only this project's grants, for an
  admin too (policy `docs/policy/dm-user-grant-management.md`, Roster User
  Panel). Fixes: Add grant needed two clicks (picker width shift); grid
  placement saves after the first row reported failure and skipped the
  refresh, so retries placed people twice (a repeat placement now
  returns the existing one); a stale Remove re-activated the grant (toggle takes
  `expected_status`, 409); window.confirm replaced inline; bulk actions
  apply only to ticked rows still shown; custom-unit ticks survive reloads;
  full screen no longer hides drawers. Project App QR buttons removed (each
  user's Sign-in QR replaces them); Status filter for inactive accounts.

## 2026-11-27

- Staging runs `19fc01be4` (deployed 2026-11-27 evening, owner go; migrations
  at `a4d7e2c9b1f6`, verified DB backup (see private/);
  rollback: `sudo -Hu ubuntu env SKIP_BACKUP=1 bash scripts/deploy-server.sh c7b1ac797bc4fa4d45a33f6dfb6a85d2c774f54d`).
  Web export `expo-web-v2026.11.27.4` (pinned in `19fc01be4`). It carries:
  the Redis fail-open (`6d3cbed61`, `digitva-248z`: ban check, 405 recorder
  and Flask-Limiter no longer 500 every request when Redis is down), ingress
  gzip (`329a75b05`, `digitva-qq5l`), the web network-error mapper and
  closed-draft guard (`0ad457383`, `digitva-k34z`, `digitva-y96b`) and the
  ICD-11 client tokens (`f09e6ec6f`, no token issued). The ingress container
  did not pick up the new config on its own (single-file bind mount keeps the
  old inode), so `digitva-digitva_ingress-1` was restarted. Checked on
  staging: ui-strings/hi 476,747 to 72,263 B and the app entry bundle
  3,012,881 to 765,847 B with gzip, `Vary` and `immutable` kept, the new web
  build is served (its network-error text is in the bundle), health 200,
  `/api/icd11-client/` answers JSON, no errors in the app or worker log for 20
  minutes. Then checked in the browser pane: the new release's asset worker verifies
  and caches the gzip-encoded bundles (size and SHA-256 over the decoded
  bytes) and serves them on the second load; PNGs and the font stay
  unencoded. Not checked: the translations endpoint (needs a session), MP3,
  PATCH rate per draft (`digitva-3ko3`, `digitva-y96b`), a Redis outage (not
  simulated on staging).
- Filter dropdowns scroll their field to the top before opening
  (`digitva-jhc5`, `ec9503bd5`, owner's design): on the phone the keyboard
  hid the Sort and filter Site and unit menu. Opt-in via the panel that owns
  the scroll view (`src/ui/revealField.tsx`); other dropdowns unchanged.
  Reviewer subagent LAND after one fix round (pre-scroll anchoring, stale
  offset on reopen, web scroll on every dropdown). Verified: full Jest 370
  suites, check-web, Collect Plus debug on the emulator (menu at full height
  under the field, visible above the keyboard, reopen fine), and dev web at
  390x700: the queue filter sheet scrolls the field up without moving the
  page; the death registration unit dropdown (no panel) stays put and opens
  above the field. Opening above cannot happen on the phone today
  (`digitva-wlfr`).
- Dropdowns open at the field (`digitva-329t`, `c7cd883bb`): ProjectSelect
  and Select (org-unit pickers) anchor their menu below the field, or above
  when there is no room, on every width; the bottom sheet is gone. Reviewer
  subagent LAND on `221eab308` (owner chose a subagent; the reviewer session
  was not running), picked unchanged onto main. Verified: full Jest 369
  suites, check-web, and dev web at 375x812: project menu below the field
  inside the edges, searchable unit picker flips above near the bottom. Not
  checked on a device (`digitva-wlfr`). Later the same day, Collect Plus
  debug on the emulator: Code queue project menu fine; the searchable unit
  dropdown in Sort and filter is hidden by the keyboard (`digitva-jhc5`).
- Staging offers 0.3.33 to phones (owner go 2026-11-27): Collect and
  Collect Plus 0.3.33 copied from the `c7b1ac797` image into
  `private/android-hosted` after checksum checks; `/api/v1/app/android/latest`
  (both variants) reports 0.3.33 and the public downloads match the release
  hashes. 0.3.31 stays in the folder. Not device-checked.
- ICD-11 API client tokens (`digitva-ddpf`, `f09e6ec6f`, reviewer LAND on
  `caeb70638`, cherry-picked unchanged onto the handoff commits): admin-issued,
  scoped, expiring, revocable bearer tokens for `/api/icd11-client/v1/`
  (terminology only, no case data); migration `a4d7e2c9b1f6`; docs
  `docs/policy/icd11-client-api.md`, `docs/current-state/icd11-client-api.md`.
  Verified: dev upgraded to `a4d7e2c9b1f6`, full backend suite 8539 passed /
  7 skipped (schema drift included); admin "ICD-11 API clients" panel on dev:
  issue with one-time secret, search 200, wrong scope 403, bad token 401,
  revoke then `TOKEN_REVOKED` 401, issued/revoked audit rows. Https only is
  enforced at the ingress (`digitva-lkow`), not on dev. Not deployed; no live
  token issued (owner go each).
- Staging runs `c7b1ac797` (owner go 2026-11-27): the queue and cards set,
  the Local cases row, the web screen cache and screen stack, queue
  tab-return, and the 0.3.33 pins. Collect 0.3.33 (run 46014399596), Collect
  Plus 0.3.33 (run 46014404642), web `expo-web-v2026.11.27.3` (run
  46014394366) and the Play AAB (run 46014411448, artifact only) were built
  on CI from `724a310f9`; both APKs verified (release certificate, versionCode
  3332, staging origin, checksums) and pinned by `c7b1ac797`; image run
  46018403010. 0.3.32 (`android-v0.3.32` from `197551ff1`) was published
  before the tab-return fix landed and is never pinned; its Collect Plus
  build and web `.27.2` were cancelled before publishing, and the owner chose
  0.3.33 now. Before: verified backup and snapshots (see private/). Old-APK audit of
  `eeb8e4815..` the deployed tree: safe. After: `/api/v1/app/version`
  reports `c7b1ac797`, migrations at `a40477e55b72`, app, worker and beat on
  the new image with no restarts and the worker ready, no tracebacks, public
  pages and sign-in 200, `/api/v1/me/access` 401 signed out, the image holds
  the 0.3.33 APKs. Phones are still offered 0.3.31; the demo stays on
  `eeb8e4815`. Not checked: signed-in pages.
- Web sidebar clicks no longer pile screens up (`digitva-hre5`): a screen
  with a later menu section above it is not rendered, Back still walks the
  sections, and case screens (workspace, case detail, training cases) are
  never covered, so their unsaved input survives. Web only.
- Returning to the app or browser tab keeps the Code queue's tab, page and
  filters and shows the last page while it reloads (`digitva-1xof`);
  Refresh and conflicts still go to Available; the phone still drops rows
  on background. Both reviewed by the independent reviewer (hre5 after two
  fix rounds); landed after the 0.3.32 bump, so they reach the web through
  the second web release `expo-web-v2026.11.27.2` and phones with the next
  APK. Full Jest 369 suites / 6739 passed and check-web passed on main.
- The queue and cards set landed together (owner 2026-11-27: finish every
  bead of the work first), each piece reviewed by the independent reviewer:
  - Code and Review queues sort and filter on the server (`digitva-wqz7`):
    search and the interviewer filter follow the per-project collector
    redaction rule, the deceased's name is never searched, values are
    bound and allow-listed, a search over 128 characters is a 400. History
    lists and Coded/Reviewed counts now leave out confirmed duplicates,
    consent-withdrawn and held cases (owner decision,
    docs/policy/case-list-views.md). Additive `total` on the lists. No
    index for the search yet.
  - A Sort and filter panel on the web and phone queues (`digitva-znbm`):
    Site and unit moves into it; "Recodeable" in My coded cases' workflow
    state is a server filter on the same rule as the Recode button (owner);
    the old client-side form/project/site search is retired (owner). Every
    filter joins the web screen-cache key.
  - Phone Reported deaths search and filter on the server (`digitva-aunm`);
    a refused case shows under All only with its own Refused badge (owner).
    Fixes the reporter cards reading Waiting for every case.
  - Phone Interviews and Reported deaths use the shared case card with copy
    and call icons (`digitva-2b7d`): copy text carries no name, phone,
    address or GPS; the call icon dials the row's own informant number
    without showing it. Lock now and My interviews come off Reported deaths.
  - The reporter's own list sends the unit name (`digitva-grf9`).
  - A year-only date of death is marked (`digitva-xmlw`): migration
    `a40477e55b72` adds nullable `va_death_register.date_of_death_year_only`
    (no default, no backfill; old rows stay unknown), set by every
    date_of_death writer; keys omitted while unknown. Dev upgraded.
  - Old-APK audit of `eeb8e4815..` this tree: safe; only additive keys and
    optional params old APKs never send; no sync, submit, upload or device
    route changed. Full Jest 368 suites / 6732 passed and check-web passed
    on main; full backend on main 8494 passed, 0 failed.
- Web screens show their last answer at once on a sidebar revisit and
  refresh behind it, instead of flashing Loading (`digitva-pav3`): an
  in-memory cache keyed by user (never stored on disk), cleared on sign-out
  and user switch. A refused or failed refetch (401, 403, 5xx) takes the
  cached rows down and drops the entry; only a network failure keeps the
  rows already on screen. Web only, the phone app is unchanged. Reviewed by
  the independent reviewer (one block fixed); full Jest 366 suites / 6699
  passed and check-web passed on main.
- docs/current-state/expo-client.md says where the coding case lists
  render (only NativePendingWorkspace), replacing a stale card-location
  line (`digitva-gzmp`, docs only, reviewed).
- Collect Plus coders have their Local cases row again, at the top of the
  Code tab (`digitva-5cqm`); `d024b5ad0` had removed it, so Plus builds
  0.3.20-0.3.31 reached offline cases only from the coding fallback screen
  or a deep link. Owner 2026-11-27:
  Code tab only, never on Home (docs/policy/field-data-collection.md keeps
  coder links off Home). The offline case screen says why a case is closed
  instead of showing the raw `offline_case_access_revoked`. Collect app and
  docs only. Reviewed by the independent reviewer; full Jest 364 suites /
  6690 passed and check-web passed on the landed tree. Not device-checked:
  no test phone profile has offline coding on.
- Code and Review queues follow the Site and unit place filter on the
  server and share one case card (`digitva-lqmo`, owner-settled
  2026-11-27): name or case id, language and last-action pills, a place line
  and Site and unit options only for projects where the user sees personal
  data (server-side `pii_scope` gate, `pii_visible` per project on
  /me/access), Died / Interviewed / last-action dates, a copy icon on every
  card, a Pending coding tile for reviewers, Hindi for the remaining queue
  labels. Phone death details are two cards; the shared web language button
  is 44px, matching the project picker. API changes are additive keys plus
  PATCH /profile/languages widened to coder or reviewer; no migration, no
  old-APK change. Year-only death dates wait on `digitva-xmlw`. Reviewed by
  the independent reviewer (one PII block fixed in `88cf72fb8`; the
  duplicate guard taught that the reviewer in-scope count is covered in
  `cbfd0c80b`). Full backend on main: 8440 passed, only the known
  date-dependent `digitva-jajs` failing; full Jest 363 suites / 6686
  passed; check-web passed.
- Web Add a Death uses the phone's Register a death layout (`digitva-ctj2`,
  owner request): section cards (Deceased, Place, Identifiers, Informant,
  Notes), the phone's field order and spacing, stacked choice lists for Sex
  and birth-date precision. Behaviour changes: the primary button is now
  "Save" (saves only) and "Save and start interview" is secondary, the
  reverse of before; the Required word hides once a field's error shows.
  Field constants and ChoiceList moved verbatim from the phone's register
  screen into `src/registrationFormLayout.tsx` (no APK behaviour change).
  Open test gaps: edit mode, and address hidden while consent is closed.
- Web Start an interview has no Project dropdown of its own: the title-row
  Project is the only choice, with one "Site and unit" field built like Add
  a Death (`digitva-oo77`). Inactive units and tree sites with no selectable
  unit are no longer offered; the server already refused both. Owner rule
  `place-picker-pattern` recorded in bd memories.
- Both reviewed by the independent reviewer; full Jest 362 suites / 6637
  passed on main; tsc clean.
- Web Add a Death picks its place like the phone: one searchable "Site and
  unit" field instead of a site button row plus a unit dropdown
  (`digitva-vbr2`). In a project with a unit tree a web registration needs
  a unit (owner, 2026-11-27, `docs/policy/web-intake.md`); the server rule
  is unchanged, so older APKs are unaffected. Consent and informant fields
  stay closed until a place is chosen. The phone's target rule moved
  verbatim into `src/registrationTargets.ts`. Reviewed by the independent
  reviewer; full Jest 362 suites passed after the coordinator routed the two
  new files' type imports through `src/api.ts` (api-entry-point guard).
- Web Deaths: the "Add a Death to List" form shows the title-row Project
  for a new death and narrows its site choices to that project
  (`digitva-zxw0`, owner request, follow-up to `digitva-uee4`); the form
  and the Reported deaths list share one selected project. Reviewed by the
  independent reviewer; full Jest passed on main; `make check-web` passed.
- Web: the project switcher sits in the page title row just left of the
  language switcher on Code, Review, Deaths and Interview, and is a dropdown
  even with one project (`digitva-uee4`, owner request). The phone keeps its
  plain one-project line. The deaths list no longer flashes "No reported
  deaths" while it reloads. Two review rounds by the independent reviewer;
  full Jest 361 suites / 6623 passed on main; `make check-web` passed. The
  one-project dropdown is covered by Jest only (no dev account has exactly
  one project).
- Web profile nudge: the "My Profile" link renders in the app font instead
  of the browser's serif (`digitva-a2yf`); the link text is an RN Text
  inside the same `<a>`. Reviewed by the independent reviewer; Jest
  profile-nudge 4/4, `make check-web` passed. Not looked at in a browser.
- Staging deployed to `eeb8e4815` on the owner's go (rglh token reply,
  l2dg Social Autopsy split and layer mapping, public VA definitions).
  Old-APK audit and the independent reviewer's read found nothing breaking.
  In-flight count before the deploy: 0 WHO_2022_VA cases newly needing the
  Social Autopsy analysis (the script reads `social_autopsy_collect_enabled`,
  which exists only after `e7a4c2f9b1d3`; run pre-deploy without that line).
  verified backup and snapshots (see private/).
  Verified: migrations at head `f3c9d1a7b5e2`; app, worker and beat on the
  new image; signed out, `/help/va-definitions.json` returns 200 with 63
  definitions and `/help/va-definitions` points at it.
- Demo upgraded to `eeb8e4815` on the owner's go (runbook
  `docs/current-state/public-demo-deployment.md` §9): demo dump first, image
  revision label checked, previous env saved (see private/). Verified: demo migrations at
  `f3c9d1a7b5e2`; app, worker, beat and public DORIS on the new image; home
  page 200 with both signup links, `/help/va-definitions.json` 200, public
  DORIS codeinfo 200.

## 2026-11-26

- KB: `docs/kb/icd11-postcoordination-axes.md`, all 41 postcoordination
  axes of the 2026-01 MMS (crawled from the local ICD API) with the WHO
  Reference Guide notes, as input for the DORIS builder redesign. Beads
  filed: chapter accepted as an axis value; ICD-11 picker leaves the
  Android keyboard open (`digitva-6k5g`).
- The VA cause definitions help page works signed out (owner request
  2026-11-26): it loads from the new public `GET /help/va-definitions.json`
  (active rows; code, title, sanitized definition) instead of the
  role-gated `/api/v1/va-definitions`, which still serves the coding modal.
  Before, signed-out visitors got the "Session Expired" popup. Route auth
  golden matrix gains that one public route. Full suite 8406 passed plus the
  matrix rerun. Not on staging. Policy: `docs/policy/va-cause-definitions.md`.
- WHO_2022_VA maps every DigitVA layer (`a2ceee4a9`, `158e523a5`,
  `digitva-l2dg`, owner decision 2026-11-26): the sa*, equity and
  DORIS-support fields join the standard mapping, so the layer switches
  alone decide the questionnaire. Migration `f3c9d1a7b5e2` backs up both
  form types' rows in `_mig_bak_*` tables and restores them exactly on
  downgrade (rehearsed, md5 identical); drop them later (`digitva-k7o6`).
  Offline display pack regenerated (content sha256 ac5cfc7c…). Full suite
  8401 passed after the three category-count tests were updated. Dev
  upgraded; not on staging.
- Token refresh and password sign-in build their reply before committing
  (`digitva-4pii`): a reply that failed after the rotation was committed
  left the phone with a retired token, its retry was revoked as
  `refresh_retry_race`, and the interviewer had to sign in again before
  sending (seen on dev while a model ran ahead of its migration). Same
  order the enrolment routes already used; status codes and shapes
  unchanged. The engine's microphone-denied message now says "in settings",
  not "in the browser", in English, Hindi and French (`digitva-puhr`);
  the phone shows it after the next `npm run vendor:build`.
- "Collect Social Autopsy" is its own project switch (`585b08cb3`,
  `digitva-rglh`, owner decision 2026-11-26): it alone adds the
  `social_autopsy` form layer; Coder SA needs it on, Reviewer SA needs both.
  Migration `e7a4c2f9b1d3` backfills it from `social_autopsy_enabled`, so
  no project changes on deploy. Full suite 8390 passed. Dev upgraded; not
  on staging. Policy: `docs/policy/social-autopsy-analysis.md`.
- VA cause case definitions on the phone and web workspace keep their line
  breaks: numbered criteria, "•" bullets and OR lines each on their own
  line instead of one run-on paragraph (owner report 2026-11-26). Reaches
  staging with the next web release and APK.
- Staging runs `5a3f994b3` (owner go 2026-11-26): the main home page links
  to the public demo. Templates and config only, no migrations. Before: verified backup and snapshots (see private/). Hosted
  APK checksums unchanged; version endpoint, home page link, sign-in, web
  app and DORIS page checked; no log errors.
- The public demo runs `5a3f994b3` (owner go 2026-11-26), ahead of main
  staging, which stays on `634711950`. Image from CI run 45830367976,
  revision label checked. Before: verified demo dump and env copy (see private/). No migrations. Verified: version
  endpoint, home page sign-up buttons, sign-up, sign-in, DORIS page and a
  cluster-code lookup (200), no log errors, memory within limits.
- The public demo's home page and nav bar offer "Create a demo account"
  (owner request 2026-11-26); before, only the sign-in page linked to
  `/vaauth/signup`. Shown only with `PUBLIC_DEMO_ENABLED`; staging and dev
  are unchanged. The main home page links to the demo instead ("Try the
  public demo", `PUBLIC_DEMO_URL`, default the demo origin; empty hides it).
- Phones are offered 0.3.31 (owner go 2026-11-26): Collect and Collect Plus
  copied from the `634711950` image into staging's `private/android-hosted`,
  checksums verified before the rename; both `latest` endpoints report
  0.3.31. No device check yet. Docs:
  `docs/current-state/android-release-builds.md`.
- Staging and the public demo run `634711950` (owner go 2026-11-26): the
  0.3.31 pins and the public DORIS cache fix (`digitva-a3xk`). Before: verified backups, snapshots and env copy (see private/). The demo moved from `ad9603e0e`
  (six migrations, applied on boot; head `b5e2c8d4a9f7`). After, on both
  hosts: `/api/v1/app/version` reports `634711950`, public pages 200, the
  DORIS cluster code `NC32.Y&XK9J&XJ36W&XA3WG1` answers 200 with its full
  title (it was 500 on both before), no errors in the app logs, the demo's
  memory limits hold and the shared ICD container answers 200. Phones are
  still offered 0.3.29. Not checked: the demo's sign-up, coding and review
  flow (runbook section 6 steps 1-9 need a throwaway account) and the signed-in
  staging pages. The full suite before the push: 8365 passed outside
  `tests/migrations` and 155 passed inside, run alone. 16 migration tests had
  failed while a second full suite ran at the same time: they use fixed
  scratch database names.
- Public DORIS demo: "Use complete expression" on a `&` or `/` cluster
  (staging, `NC32.Y&XK9J&XJ36W&XA3WG1`) no longer fails with "The server
  returned an invalid response." (`digitva-a3xk`). The standalone public app
  never initialised the shared cache that cluster titles use, so codeinfo,
  selection-check and process raised `KeyError: 'cache'` as an HTML 500. It
  now keeps its own small in-process cache (at most 500 entries, 5 minutes
  each), never the signed-in app's Redis, so anonymous traffic cannot fill or
  evict what logged-in users rely on; a test fails if the cache is missing.
  The main app was unaffected. Both staging DORIS services had the bug (main
  `doris_public_service` and the demo stack's `demo_doris_public_service`);
  not yet deployed to either. A cache audit filed `digitva-248z` (a Redis
  outage 500s every request), `digitva-2c6m` (7-day ICD search and title
  caches with no invalidation) and `digitva-nleu` (Redis `KEYS` busts).
- Staging deploy of main (owner go 2026-11-26): staging runs `cb5c903c1`
  (from `a4b9fd083`), web `expo-web-v2026.11.26.1` (CI run 45766821548,
  sha256 `fc2d4a5d...b5d0`), image run 45768720745, APK pins unchanged at
  0.3.30, no migration. It carries the project-sites 500 fix
  (`digitva-b94q`), ICD-10 VA definitions on WHO_2022_VA_2026
  (`digitva-31ac`) and the web org-unit lineage pickers. Before: full suite
  8380 passed, 0 failed; verified backup and snapshots (see private/). After: containers on
  `cb5c903c1`, migrations at `b5e2c8d4a9f7`, no errors in the app log,
  public pages 200, `/api/v1/me/access` 401 signed out, the served web entry
  bundle matches the release. No grant or access code changed, so no `/me`
  snapshot was taken. Signed-in pages are not verified.
- Staging: the 153 cadre-less interviewer grants kept their access with the
  ANM cadre (owner 2026-11-26, `digitva-hofh`). All 153 were DEMOHP
  (Hamirpur Demo) interviewer grants at DH01 CMO Office (District), created
  2026-11-23 by one admin, with no worker record; 152 of the people held no
  other grant. `scripts/demohp_cadreless_to_anm.py` placed ANM at the
  District level (interviewer allowed and default, as SN), enrolled each
  person as an ANM worker at DH01 (no invitation, no new grant) and set ANM
  on their grant, one commit, one `grant_cadre_assigned` grants.log line
  each, actor testadmin. It refuses unless the cadre-less list is exactly
  that set. After a verified backup (see private/):
  `flask org cadreless-grants` lists 0; `/me/access` (cookie and bearer)
  is unchanged for all 662 users; `/organization/me` changed for 259 only
  as a placement does (the 153 see ANM on their unit, DH01 colleagues see
  the 153 by name, cadre and role, 105 users above see the count). Revoking
  them, the alternative, would have left 152 people with no access.
- Org-unit pickers name each unit with its lineage on a muted line
  underneath, nearest ancestor first ("PHC-AAM 2 < Community Health Centre <
  District Hospital"), on the closed field and in the list, and search
  matches the lineage (`digitva-p6fs.35`). Web: Register a death, Direct
  interview, the case filters' "One unit". APK: Start an interview and
  Register a death sheets. Shared `src/ui/OrgUnitSelect.tsx` and
  `src/ui/orgUnitLabel.ts`; levels are not shown. Filter values stay unit
  names, so old links keep working. Client only: no API, migration or stored
  value change. Users filter still bare names (`digitva-p6fs.36`).
  `docs/current-state/expo-client.md`.
- ICD-10 VA cause definitions follow WHO_2022_VA_2026 (owner 2026-11-26,
  `digitva-31ac`). `VA_DEFINITION_SCHEMES` maps ICD-10 to WHO_2022_VA_2026,
  as ICD-11 already was, so the VA code and definition shown for an ICD-10
  code come from the 2026 revision's mappings (and its R-code withdrawals
  and DigitVA overrides). On dev that changes the all-ages VA code of 153
  ICD-10 codes and gives 84 more codes one. Server lookup only: no stored
  value, no migration, no APK change (the offline pack is ICD-11 and was
  already on WHO_2022_VA_2026). Staging check before deploy (staging runs
  a4b9fd083): an ICD-10 code that WHO_2022_VA_2026 does not map, or a missing
  or inactive WHO_2022_VA_2026 scheme, gives an empty result, not an error.
  `GET /api/v1/va-definitions/for-icd` answers 404 "No VA cause is mapped"
  and the coding panel shows nothing for ICD-10, as for any unmapped code; it
  never gates selection or submit.
- The data manager's project-site list (`GET /data-management/api/project-sites`,
  user management's site pickers) answered 500 for every data manager with an
  active site since the collection gate (`87fff09cd`, 2026-11-06): its query
  never selected the four gate columns the shared serializer reads. It now
  selects them and answers 200 with the same fields as the admin list; the
  route matrix row moves from 500 to 200, nothing else changes
  (`digitva-b94q`).
- Staging release 0.3.30 (owner go 2026-11-25): staging runs `a4b9fd083`
  (from `b754a36`), migrations `1f037b4717e4`, `c3a7e1f9d4b2`, `b5e2c8d4a9f7`
  applied, web `expo-web-v2026.11.25.1`, Collect and Collect Plus 0.3.30
  published and pinned (not yet hosted for phone updates). Before it: four
  read-only reviews of `b754a36..f4a6a7dab` and one of the last commits (no
  blockers), full pytest 8379 passed, Jest, tsc and check-web green, verified backup and snapshots (see private/).
  The `/me` access snapshot of all 662 users before and after differs only in
  date fields (`server_time`, `project_today`, `today_count`); no role,
  project or PII change. `flask org cadreless-grants` dry run: 153
  interviewer unit grants without a cadre, nothing written (`digitva-hofh`).
  The 0.3.30 web and Plus builds first failed on a CI timing flake in
  `native-supervisor-revision`, fixed in `56bde4541` (`digitva-cpxy`).

## 2026-11-25

- Route auth matrix findings decided (owner 2026-11-25, `digitva-r8nh.39`):
  - by design, recorded in `docs/policy/api-v1.md` and `access-control-model.md`:
    device tokens carry device roles only (an admin's phone is an interviewer),
    unknown-device decommission answers 200, the deletion request needs no
    body, and three public JSON routes;
  - the matrix now also records a coder, a data manager and an interview
    supervisor on every rule, and builds the reporting views its rows need
    (18 former 500/503 values are real outcomes; test only);
  - `/help/icd-codes/search-demo` sends signed-out visitors to login;
  - the KPI dashboard warns "Refresh failed: the numbers may be stale." when
    `dm-kpi/refresh` reports `mv_refreshed: false` (the 200 is kept);
  - DORIS clinical refusals add a top-level `code` equal to `error.code`.
  Found on the way: `/data-management/api/project-sites` 500s for a data
  manager with an active site (`digitva-b94q`, not fixed here).

- COD bucket editor lists ICD-11 codes not mapped to the scheme (owner
  2026-11-25, `digitva-rzmh`). The "Codes Not Mapped To This Scheme" card follows
  the ICD-10/ICD-11 toggle. The ICD-11 view lists default-release categories
  with no active ICD-11 mapping, read-only: no bulk map, no Final COD or
  SmartVA counts (those are ICD-10). Chapter X extension codes are listed as
  not assignable, so the default "Assignable: Yes" filter hides them; on dev
  WHO_2022_VA_2026 has no other unmapped ICD-11 code. A scheme without ICD-11
  mappings says so instead of listing the catalogue. Same route with
  `?icd_classification=` (default icd10, response unchanged but for the new
  key); policy rule 20a.
- Web Home: Project progress reads as a table, and admins get a Data
  management button (owner 2026-11-25, `digitva-pnaz`). Each project's name
  sits on its own line over Deaths reported, Interviews done and Coded in
  aligned columns, with percentages muted below; it fits a phone. The fold's
  header no longer counts projects: it counted progress grants while the
  table lists every project in the area, so an admin saw "5 projects" over
  ten. With Data management gone from the More menu (`digitva-t8oa`), an
  admin without a data role gets the Home button as the way in. Web only.
- Grant forms: the cadre dropdown starts at "none" again for every role
  except coder, interview supervisor and death reporter (owner 2026-11-25,
  `digitva-oqa1`). Since `digitva-4650` listed "none (mentoring-institute
  staff only)" last, every role preselected the first allowed cadre, so
  saving without touching the dropdown attached one. Admin Access Grants and
  the data manager's user and grant forms; template-only, no route or
  migration. A grant that needs a cadre and names none is still refused by
  `org_grant_service.check_grantee`.
- Web app: Home cards in a fixed order, a leaner More menu, and compact
  dropdowns for offices and units (owner 2026-11-25, `digitva-t8oa`). Home
  role cards now read Interviews, Coding, Review, Data management instead of
  sorting by backlog. The More menu drops Website and Data management (Home's
  Data management card is the way in). Mentor view picks its office from one
  "Project – District Office" dropdown; Add a Death and the Reported deaths /
  VA Interview "One unit" filter pick a unit from a searchable dropdown of
  hierarchical names ("CMO Office › CHC › PHC"). One shared `src/ui/Select`.
  The unit breadcrumb now always ends in the unit's own name, so a unit code
  repeated in another project no longer borrows that project's name. Web
  only: no APK change, no route, no migration. See
  `docs/current-state/expo-client.md`.
- COD bucket editor's VA code dropdown names the default code (owner
  2026-11-25, `digitva-dvba`). The first option of Edit Disease read "No
  explicit code (use the default)"; it now reads the code the bucket falls
  back to, e.g. "Default: VAs-01.10 — Pertussis", or "Default: no VA code".
  Choosing it still stores no explicit code, so saving never pins the
  derived code. The editor payload gains `default_va_code`. No route and no
  migration.
- COD bucket editor shows the selected disease's VA case definition (owner
  2026-11-25, `digitva-2q9z`). Selecting a disease bucket shows a card
  below the editor with its effective VA code, title and WHO case
  definition. It falls back to "No active VA definition" or "Could not load
  VA definitions", and it follows the selection and a saved code change.
  The card reuses the definitions the editor already loads. Template-only:
  no route and no migration.
- COD bucket editor shows and sets each disease bucket's VA cause code
  (owner 2026-11-25, `digitva-0o3z`). Each disease shows its code, e.g.
  "VAs-01.09 Pulmonary tuberculosis", in the headings, the mapping header
  and the dialogs. Edit Disease has a dropdown of active VA Definitions.
  - **Storage:** an explicit code is stored in the new nullable
    `mas_cod_bucket_nodes.va_code` (migration `b5e2c8d4a9f7`, additive).
    It wins over the code `node_code` derives.
  - **Unchanged:** `node_code` is never renamed, so the override CSVs, the
    ICD-11 generator and Apply DigitVA overrides keep working.
  - **Readers updated:** the coder VA-definition lookup, the public ICD-to-VA
    list, the overrides help page, exports and snapshots.
  - **Refused:** a code that is badly formed or not an active definition, a
    code on a group node, and a code another bucket in the scheme and age
    scope already holds.

  The phone's offline pack picks an explicit code up only in the next APK.
  Rule in `docs/policy/cod-bucket-reporting.md` ("VA cause code of a
  bucket"). No route added; the route matrix is unchanged.

- Allowed and default roles per level × cadre (owner 2026-11-25,
  `digitva-4650`, `docs/policy/organization-model.md`): each cadre at a level
  now has an allowed-roles list, with default roles a subset pre-ticked at
  enrolment. They replace the five capability ticks, which are no longer read
  or written; migration `c3a7e1f9d4b2` adds the list and backfills it from
  the ticks, defaults and existing grants. Every health-system unit grant
  names a cadre allowed its role. Mentoring-institute grants carry no cadre
  and are Non-PII, data manager included; a mentor sees PII only when
  enrolled as a worker with a cadre. Every interview supervisor reaching a
  case may correct its interview; In-charge and data manager may not. The
  grid shows allowed roles and defaults with a sticky header, and the "Who
  can do what?" cards name their role. `flask org cadreless-grants` lists
  (and, owner-gated, revokes or clears) grants that no longer fit
  (`digitva-hofh`). Route auth matrix unchanged. Follow-ups: drop the old
  columns (`digitva-8qh6`), rerun training setup (`digitva-veq5`),
  web-intake.md wording (`digitva-wytz`).
- DigitVA overrides help page (owner 2026-11-25, `digitva-j5n2`): public,
  read-only `/help/digitva-overrides`, listed under Coding Workflow and
  linked as "View overrides" next to "Apply DigitVA overrides" in the admin
  ICD-10 browser. It lists every DigitVA layer on top of WHO's releases:
  - the 260 ICD-10 allowability rows
  - the `WHO_2022_VA_2026` ICD-10 owner decisions
  - the ICD-11 decisions, with WHO-annex fixes kept apart from DigitVA's
    own choices

  Rows are grouped by decision with date and bead. Each ICD-10 row shows
  whether it is applied on this server. The page makes 4 indexed queries
  keyed on the listed codes, and a missing CSV drops only its own section.
- Cross-site requests cannot act as the user (owner 2026-11-25,
  `digitva-r8nh.39`, `docs/policy/api-v1.md` rule 5): the auth API's CSRF
  exemption is now 13 named views instead of the whole blueprint; sign-in
  cookies are same-site, with any other env value logged as an error and
  replaced with Lax rather than stopping the app; no route sends CORS
  headers. The admin System health panel lists the cookie and CSRF settings
  the server runs with, ok or warning. Route auth matrix unchanged.

- ICD-10 allowability overrides layer (owner 2026-11-25, `digitva-ghqe`):
  "Apply DigitVA overrides" in the admin ICD-10 browser and
  `flask icd10 apply-overrides` re-apply the owner's selectability
  decisions on top of a policy import:
  - `Q00`-`Q99` at all ages
  - decision 15's `V01`-`V89` and `Y85` not selectable at three characters
  - `R00`-`R94` withdrawn except `R50` and `R54`

  The decisions live in
  `WHO_2022_VA_2026_icd10_allowability_overrides.csv` (260 rows), next to
  the released policy JSON, which stays untouched. A test keeps the CSV
  equal to the three migrations' lists. Applying is idempotent, commits in
  one transaction, and returns every changed row with its previous values;
  the page downloads that as a receipt. Rule in
  `docs/policy/who-2022-icd10-coding-allowability.md` ("DigitVA
  allowability overrides layer"). Checked on dev in the browser: with R10
  and R17 turned back on, apply turned them off and reported 2 rows
  changed.

- Every route's auth outcome is pinned before the request-principal refactor
  (`r8nh.6` step 1, owner 2026-11-25: matrix first, then review): 725
  method/rule keys x device bearer, cookie, cookie+CSRF and none, with admin
  columns on `/api/v1`, in `tests/fixtures/route_auth_matrix.json`. Test only.
  Findings for the owner in `r8nh.39` (a bearer admin is an interviewer on
  every `/api/v1` rule; open JSON endpoints; 14 CSRF-exempt cookie writes).
- ICD-10 symptom codes withdrawn from coding (owner 2026-11-25,
  `digitva-82l9`): every `R00`-`R94` family, `R10` included, is no longer
  coding-selectable. Coding search hides them on every surface. The masked
  Step 1 save refuses them with 400 `invalid_cod`, and the coder and
  reviewer finals with 422 `final_blocked`, a code APK 0.3.29 already
  shows. `R50`, `R54` and `R95`-`R99` stay selectable. Bucket rows and
  saved assessments are untouched, so already-coded deaths still report.
  Data migration `1f037b4717e4` records the rows it changed, and downgrade
  restores exactly those. Rule in
  `docs/policy/who-2022-icd10-coding-allowability.md`. Re-importing the
  released 2026 policy JSON undoes it until the overrides layer
  (`digitva-ghqe`) lands. Targeted tests 103 passed; no full suite yet.

- Browser interview autosave (owner 2026-11-25, `digitva-jrm5`, with
  `digitva-96wi` and `digitva-t382`): saves on section navigation, every
  20 s and when the page hides, each only when the answers changed; never
  per answer and never blocking navigation; latest wins (one save in
  flight, one waiting); a network failure retries after 2 to 60 s and on
  `online`; a refusal settles every waiting save. The language switch no
  longer waits two 600 ms debounces. Rule in `docs/policy/web-intake.md`
  ("Browser autosave"), behaviour in `docs/current-state/expo-client.md`.
  The phone still saves on every change to its local store. Checked on dev
  in the browser; jest 358 suites, vitest 1030, `make check-web`. Staging
  findings filed P1: `digitva-qq5l` (no compression), `digitva-3ko3` (save
  burst, re-check after deploy), `digitva-y96b`, `digitva-k34z`.
- Data-manager COD snapshot export drops the payload `unique_id` column
  (behaviour change, owner 2026-11-25, `r8nh.38`): it now follows the
  submissions export rule, written down in `docs/policy/data-manager-workflow.md`
  ("Identifiers each DM export may carry"). Nothing in the repo reads the
  column; rows join other exports by `va_sid`. Also the last two repair
  helpers leave `sync_tasks`, with the owner-approved patch-target edits
  (`r8nh.13`). Full suite 8306 passed (2 KPI subtests, `digitva-jajs`).
- Code audit refactors, wave 6, backend leftovers (owner go 2026-11-25; same
  protocol, no reply, status, error-code or CSV byte change; URL map
  identical): intake browser save/submit pre-steps in the service and public
  names for its helpers, submit's resubmit branch untouched for `r8nh.34`
  (`r8nh.9`); services queue sync tasks through `task_dispatch`, three repair
  helpers out of `sync_tasks`, Celery task names identical (`r8nh.13`);
  admin and DM update-user share the email and language checks, and the five
  DM CSV exporters are column specs with one writer, pinned by golden files
  from the old code (`r8nh.15`; quirks in `r8nh.38`); users-grid read in
  `org_grid_read.py` (`r8nh.14`).
- Code audit refactors, wave 5, backend (owner go 2026-11-25; same
  protocol, no reply body, status or error-code change; URL map of the app
  identical, 710 rules): `routes/api/intake.py` split into the
  `intake/` package with one refusal-transition check
  (`interview_intake_gate`), supervisor phone death edit pinned first
  (`r8nh.9`); services no longer import routes, shared helpers moved to
  services and `app/tasks/common.py` (`r8nh.13`); data-manager API filter
  parsing, typed not-found errors, sync preview, export cache and unrouted
  queue moved to services (`r8nh.15`; pre-existing bugs pinned in
  `r8nh.37`); workspace per-mode functions, org grid ops split, shared
  demo/signing-key checks (`r8nh.11`, `.14`, `.17`). Full suite 8267
  passed; the 2 KPI subtest failures are pre-existing (`digitva-jajs`).
- Collect: the supervisor's death report edit has the browser's fields
  (informant, phones, ABHA, GPS, registration numbers) (`cbd1d06a0`,
  `digitva-hftq`; owner decision 2026-11-24). Same server validation and
  permission; values stay in memory only. Old apps omit the keys and the
  server changes only the keys sent. Policy: mobile-sign-in.md "Interview
  supervisors on the phone". Owner also decided `data_manager` stays off
  the phone for now. Full Jest, tsc, `make check-web`.
- Collect: the interview's Delete recording button is back in view
  (`digitva-j9vk`). Since 0.3.24 the audio player's seek bar took the whole
  row and pushed Delete off the right edge; the player now shrinks to leave
  it room. Maestro flow 30 passes again.
- Code audit refactors, wave 4, Collect app (same protocol: characterization
  tests first, refactor with tests unedited, independent equivalence review;
  no API, request, response code or error-code change): one code-to-message
  table for web and phone error texts (`063646862`, `04f885738`, `r8nh.23`);
  coding workspace guard list `withGuard`, `WorkspaceApi` split in four,
  DorisPanel draft writes in one place (`08a9540de`..`d120993b6`,
  `r8nh.24`); case actions, staff form, settings hooks, online paging and
  revision helpers moved out of the mega-screens, supervisor paths pinned
  first (`2e3e8f315`..`6486cfa0f`, `r8nh.26`); interview consent/refusal
  shared, draft SQL and loading out of `form.tsx` (1,603 to 1,072 lines)
  (`c7243188a`, `5c9dea321`, `r8nh.22`). tsc, full Jest, `make check-web`;
  Maestro 60/70/75/81 pass on the new bundle (flow 70 runs about 36-61 min,
  so `run-suite.sh` needs per-flow caps above an hour: `digitva-flkc`).

## 2026-11-24

- App versions screen (`digitva-jrzd`, owner-requested): a read-only "App
  Versions" tab in project setup and on the data-manager roster page shows
  active devices per app version (seen in 7 and 30 days, behind the hosted
  release) and the roster people seen on them in the last 30 days. Same
  roster gate; no contact details or device ids. Policy
  `docs/policy/app-versions-screen.md`. Additive only.
- Code audit refactors, wave 3 (same protocol; second slices): terms gate
  split into its steps and template helpers in `app/template_helpers.py`
  (`86e0b78ec`, `75c56e519`, `r8nh.8`); bulk grid operations through an
  `OPERATIONS` registry (`8deb42cdf`, `3bf569cd5`, `r8nh.14`); workspace
  redaction evaluated once, `_Case` in the workspace service (`81e3963fd`,
  `a0f82281d`, `r8nh.11`); one enrolment reply builder for the four enrol
  routes (`8ab54897a`, `6231a7dde`, `29125de92`, `9c9129196`, `r8nh.17`);
  Collect `ErrorCode` constants for server error codes (`a225937b8`,
  `4f33b9469`, `r8nh.20`). KPI golden test no longer fails before 13:00
  UTC (`618337718`, `r8nh.35`). Owner held `r8nh.16` and `r8nh.12`
  (closed; behaviour changes filed as `r8nh.33`, `r8nh.34`).
- Phone supervision tidy (`c31195040`, `digitva-hftq`): tiles stay in view,
  state filters scroll on one labelled line, the phone's own back closes an
  open case; e2e fill flows no longer append to a prefilled name. Dev Metro
  allows screenshots until 31 Dec 2026 (`.env.development`, policy
  expo-client.md "Screen capture").
- Supervisor Edit interview on the phone landed (`3aec13d32`, `5d093e821`);
  Maestro flow 75 drives it.
- Code audit refactors, wave 2 (same protocol; landed unattended after
  clean reviews and full suites): kpi services import-safe, `DmScope` in
  `app/services/kpi/scope.py` (`4bdb1b566`, `r8nh.16` slice 2a); case
  workspace built in `app/services/workspace_service.py` (`1beec5cc1`,
  `r8nh.11`); Collect `src/api.ts` split into `src/api/` with an
  entry-point guard test (`6ac5341b8`, `r8nh.20`); `web_intake_service`
  split into `app/services/web_intake/` (`02e09fcd3`, `r8nh.12`); route
  error replies through `request_helpers.error`, blueprint no-store hooks
  dropped where the app hook covers them (`c51f926fe`, `r8nh.5`; the
  reviewing and so helpers kept as they were).
- Code audit refactors, wave 1 (epic `digitva-r8nh`, move-only first
  slices, each with characterization tests written first, existing tests
  unedited and an independent equivalence review): golden coding-rule
  vectors shared by server and phone (`f09c13079`, `r8nh.25`, closed);
  request hooks moved to `app/hooks/` (`05f04adca`, `r8nh.8`);
  `device_auth_service` split into `app/services/device/` (`f93236605`,
  `r8nh.17`); dm-kpi queries moved to `app/services/kpi/` (`6a19385b8`,
  `r8nh.16`); `organization_service` split into `org_*` modules
  (`17c7799e4`, `r8nh.14`). Old module paths remain as facades. Found and
  filed, not fixed: `r8nh.30`, `r8nh.31`, `r8nh.32`.

## 2026-11-23

- Published Collect 0.3.29 and Plus 0.3.29 releases and web
  `expo-web-v2026.11.23.2`; deployed `b754a36` to staging with the APKs in
  the hosted download folder (metadata checked for both variants).
- Supervisor Edit interview on the phone (`digitva-hftq`, policy
  interview-revisions.md "Supervisor correction"): a separate native screen
  loads the submitted interview online, keeps the answers in memory only and
  sends a `supervisor_correction` at once; the interviewer's encrypted
  revision queue is untouched. The shared revision snapshot hashes with
  expo-crypto where the phone lacks `crypto.subtle`.
- Code audit fixes, owner-approved (epic `digitva-r8nh`; `04b674f92`,
  `d47083f8a`, `822ab7d55`, `be70ec72c`): Collect revision upload skips only
  a paused project instead of stopping at the first 403 (`r8nh.1`, policy
  interview-revisions.md); reviewer final-COD refusals match the coder's
  through one shared core (`r8nh.2`, final-cod-authority.md "Refusals");
  the global admin toggle is grant-audited (`r8nh.3`); dashboard caches key
  on grant scope and a data-manager action bumps one dashboard generation
  instead of clearing all of Redis (`r8nh.4`, data-manager-workflow.md).
  Refactor children `r8nh.5`-`.29` are filed, not started.
- Supervisors on the phone (`digitva-hftq`, policy mobile-sign-in.md
  "Interview supervisors on the phone"): an explicit `interview_supervisor`
  unit grant enrols and signs in (password only, no sign-in QR; intake-off
  projects do not count); device credentials carry only that grant, so
  In-charge, PI and data manager supervision stays browser-only (one bearer
  rule in `authz.supervision._covering_grants`). Collect gets a Supervision
  entry, the supervision list and case screen (components moved to
  `src/supervision/`, shared with the web) and a supervisor death-report
  edit. Phone Edit interview still to come; screens await design review and
  a device check.
- Supervisor corrections, server and browser (`digitva-6dh9`,
  `digitva-5izv`, `digitva-76de`; policy `3e969f49f`): "Can edit
  interviews" tick on the level x cadre grid (migration `a7d3e9c5b2f1`); a
  supervisor of a ticked cadre with personal-data access corrects a
  completed interview in reach until the coder finalises (reason
  `supervisor_correction`, "Last edited by" on the case); any supervisor
  edits the death report from the supervision case; supervision rows show
  the village. Phone screens and supervisor sign-in on the phone follow
  (`digitva-hftq`).
- Collect coding screen (`dd805322c`, `758fe5b8d`, `05bece88b`): DORIS shows
  the interview's and the death report's dates of death under its own, red
  when the day differs (workspace adds `reported_date_of_death`); the case
  summary (age, sex, district/state, Project, DEMO) like the web, project
  alone for organization projects (`is_org_project`, `digitva-98ad`); ICD
  titles for saved Step 1 codes (`digitva-t0h1`); the queue's refresh icon
  spins instead of a row that shifted the cards.
- Collect: Reset DORIS asks first in the app's own dialog (`07f2ca9d1`); Add
  profile on a revoked phone offers re-enrolment, and a PDF failed on the
  phone no longer says "connect to the internet" (`7149891e5`,
  `digitva-koe3`, `digitva-hbvz`); Set PIN clears both rows on a mismatch
  (`digitva-eqy8`); Coding languages clears the status bar.
- COD form PDF checked on the dev emulator: `COD-form-<case id>.pdf`, Coded
  by shown.
- Deployed `1dc8322` to staging (web `expo-web-v2026.11.23.1`), carrying the
  Collect fixes above and the bulk invitation pacing; Collect 0.3.29 APK,
  Plus and Play AAB built on CI from `30b1578`.
- Test isolation: the S3 checksum test restores `DB_BACKUP_TMP_DIR`, which
  had broken the export streaming tests under `-n 4` (`f34093911`).
- Bulk invitation email: project-user imports queue invitations 2 s apart
  (`INVITE_PACE_SECONDS`); `email.send` retries transient SMTP failures up
  to 6 times with capped (10 min) jittered backoff and logs one masked line
  per attempt, "gave up" on the last (`9cd81495e`, `digitva-u03r`;
  docs/policy/account-onboarding-and-passwords.md section 5.1).
- Demo/training projects open only through explicit grants: the flag no
  longer gives admins and coders/reviewers elsewhere automatic access; it
  still drives demo retention and KPI exclusion
  (docs/policy/demo-coding-retention.md "Access", `digitva-sssq`).

## 2026-11-21

- Collect 0.3.28 coding screen: tablet rail with the phone panel's rows
  (icons, yes-counts, 48dp), no Exit button (`33980ec4c`, `dd957f07a`).
- Sign in again on a revoked device offers to enrol it again, with the
  device-limit picker (`f4f1d8bfc`, `048d1606f`, `digitva-dbcw`).
- DORIS dates: calendar icon, year dropdown, "Mon" placeholder; menus stay
  inside the safe area and long ones open without a pause; estimated age
  recomputes from the dates and shows the interview's age beside it, without
  the "from interview" badge once they differ (`c07651c4e`, `444a26190`,
  `2b20298fe`, `0595c28a1`, `ce372b1ba`, `28c798f4a`).
- "COD form (PDF)" on the case view, shared as `COD-form-<case id>.pdf`;
  "Coded by" now names the coder on their own form; the editor heading is
  "DORIS" (`c5f86de19`, `2c9dbc832`, `ac4bb7b75`, `28c798f4a`).
- Coding on by default in Collect Plus (`9d2ddf43f`); coded-case "Copy
  details" for support (`2c9dbc832`).
- Flashes removed: queue header on tab switch, case open, COD form jump,
  Code tab mode guess, section switch now holds a skeleton
  (`e1393fb5b`, `09f3b894d`, `dc72ea60d`, `28c798f4a`, `digitva-2rm2`).
- Phone NQA tab no longer shows the symptoms card (`digitva-70nl`); PIN
  backspace steps back a box (`892a040dd`).
- Bead audit: closed verified-done beads; remainders filed as new beads.
- Staging deployed at `2549743` with web `expo-web-v2026.11.21.1`
  (`DEPLOY_STAGING_OK`, previous `c622782`). CI's --runInBand run had
  failed on a long-menu test's late FlatList log (`e76af1702`).

## 2026-11-20

- Per-identifier rate limits key on an HMAC, so Redis holds no raw email,
  mobile number or username (`ab8121231`, `digitva-mu7m`); buckets reset
  once at deploy.
- The web masked Step 2 card matches the frozen Collect screen: Step 1
  certificate, assigned causes, SmartVA, previously saved final, Collect's
  wording (`7d36d6054`, `digitva-trbd`).
- Four tests no longer fail just after midnight IST (`67b3b798f`).
- Old-APK audit of `f2333a29e..main`: safe (no migrations, additive
  responses, no upload/sync change); check the old-APK picker by hand.
- Privacy page: cookies and browser storage section; website sends no
  diagnostics (`d52f16faf`, `6fcdaad2e`). App diagnostics are opt-in with a
  one-time prompt at native start (`378781685`; needs a new APK).
- Users page revokes unused enrolment codes and devices; a shared phone
  signs out only the target unless the viewer sees everyone on it
  (`f8ce15a1f`, `digitva-342x`).
- Coders cannot code cases they collected outside self-coding projects, by
  any path (`aa81162f6`, `digitva-yeg3.1`).
- Offline coding asks the project's NQA; server gates NQA and SA
  (`0f934482a`, `digitva-p8uj`; phone SA is `digitva-088j`).
- Home page shows coded cases, interviewers and interviews by year; same
  figures at `/api/v1/public/totals.json` (`e108e7205`).
- Mentor view, web: per-coder progress, read-only case list, notes to coders;
  migration `e3b7c9d1f5a2` (`10b495f9a`, `digitva-oux5`).
- DPDP consent withdrawal: record on a case, excluded everywhere, sealed
  in authz for non-admins, admin Withdrawn cases page and undo; migration
  `f4c2a8e6b1d9` (`digitva-4gu7`). Erasure not built.
- WHO-format cause-of-death certificate per coded case, print to PDF,
  PII by the existing gate; the Collect app makes it on the phone
  (`digitva-d819`, needs a new APK).
- State machine diagrams from code (`1eabae74b`,
  docs/current-state/state-machines.md). One full suite per push
  (`f8a4e42a1`).

## 2026-11-19

- Collect uses no WebView (`digitva-mb0d`): every variant shows the in-app
  ICD-11 picker (`react-native-webview` removed; the server picker page stays
  for released APKs). Selected ICD Codes is an in-app Table A1 list bundled
  from the cause-list CSV (`digitva-mb0d.1`). Coding languages are edited in
  the app; the device token may now set the coder's own languages, and
  `GET /profile/` adds `available_languages` (`digitva-mb0d.2`, policy:
  coding-workflow-state-machine.md). The native sign-in screen's "I have a
  code" and "Forgot password" run in the app (`digitva-mb0d.3`): the code
  step is shared with the welcome screen, and the new
  `POST /api/v1/auth/forgot-password` shares one function with the web page.
- Sign-in identifiers (owner 2026-11-19): the app's mobile field holds +91
  and 10 digits; the app's sign-in APIs and the web sign-in, "I have a code"
  and forgot-password forms refuse a mobile number over 16 characters. The
  rate-limit key is normalised before it is cut, and Flask-Limiter's breach
  log line no longer carries the key (an email or mobile number) on any
  endpoint (`digitva-4koe`).
- Required ICD-11 postcoordination stays a picker rule (`digitva-nhzt`,
  owner 2026-11-19): a server refusal of bare stems (`e0c49ae2c`) was
  reverted the same day because DORIS itself returns bare stems and VA
  mapping by first stem makes the causing condition irrelevant to the VA
  cause. Rationale in docs/policy/icd11-code-selection-principles.md §4.
  Public DORIS demo rebuilt on the coder's web DORIS editor
  (`_doris_certificate_editor.html`), so the two cannot drift (`digitva-knh9`).
- Web DORIS editor (and so the demo) matches the frozen Collect DORIS screen
  (`digitva-knh9`): Use DORIS result shows code and title, line search at 3
  characters after 500 ms (also in standard Collect's picker page), pregnancy
  note, first Part I line fixed, Remove Part II, 8 conditions per line,
  Collect's pre-Process checks and 422 field lines, Collect's result card and
  Details (no separate Technical details), picker Close, Hierarchy, "Show all
  N" and the 20-match note. `.dockerignore` drops local APK build folders
  that had filled Docker's disk. `digitva-mb0d` filed: no WebView in Collect.
  Rou1 audit: of 22 ready P1 beads only `digitva-rou1` was done (closed).
- Narrative dictation tip (`digitva-kkdb` step 1): Id10476 shows "Tip: tap the
  microphone on your keyboard to dictate (Hindi or English)" in English and
  Hindi; composed definition `2026081401-56d5cad0da`, served-definition and
  station fixtures re-signed. Statistics causes tile says its count is this
  period's, not the all-time Final COD tile (`digitva-7amd.17`). Device checks
  on release Collect Plus 0.3.25 closed `digitva-9cll.8` (offline DORIS demo)
  and `digitva-bged` (offline picker and Build, airplane mode).
- Roster sign-in codes (`digitva-42yo`): a deactivated account gets no code
  from the project roster, admin or not, so the endpoint agrees with the grid
  and person page that never showed the button. `digitva-sjts` closed as
  fixed by `1ddf592a2`; the grant-then-issue residual is kept on purpose for
  onboarding ASHAs and ANMs (docs/policy/mobile-sign-in.md). `digitva-iycg`
  closed: a queue test proves a return hides the held case before the
  server answers.

## 2026-11-18

- Phone web bottom bar: Interview, Code and Review drop the "VA" prefix there
  (page titles and menus keep it), so "VA Interview" no longer wraps to two
  lines and lifts its icon on a 390 px iPhone 17e. Home-page flicker
  `digitva-2cy0` closed: not reproduced on Expo web iOS Safari (idle, poll,
  lock/unlock video) or the Android tablet 0.3.25.
- iOS Safari interviews (`7ed274698`, `digitva-te2a`): the web app no longer
  treats a `/me/access` re-read that differs only by `server_time` as a new
  session, so a screen lock or app switch no longer re-initialises the open
  interview ("Before you begin" again, unsent answers dropped). Saving on
  `visibilitychange`/`pagehide` was rejected: Safari freezes that request and
  it holds the save queue until its 30 s timeout. Direct VA interview follows
  the page's Project filter. The WHO "Interview language" question offers the
  project's Narration languages (native script, `en` kept for English) on the
  web, Collect and Collect Plus; the ODK form is unchanged (owner: ignore ODK
  for now).
- Collect 0.3.25 (`4926c6ea4`). Web export `expo-web-v2026.11.18.2`
  (`eab2be4e…6946`, checksum verified after download) pinned for the server
  image; the APK pins stay at 0.3.24 until the 0.3.25 builds finish.
- Staging deployed `c7e473ab8` (owner's go). More iOS Safari fixes
  (`digitva-te2a`, not yet deployed): the case header's saved-section count
  is the draft's total, not the sections one save wrote (8 -> 2); the phone
  tab bar stays hidden while a text field has focus (Safari does not always
  shrink the visual viewport) and on `/interview`, where Back to collection
  is now a back arrow before the Case ID; `.at()` and `Object.hasOwn`
  polyfilled for iOS 15.0-15.3; the Flask intake page sends keepalive only
  for the unload save (a lasting flag capped every later save at 64 KB and
  stopped the duplicate check). A `pagehide` save was rejected again for the
  frozen-request reason above. Filed: `digitva-fllj` (Safari 7-day storage
  eviction of unsent attachments), `digitva-y4ly` (leave dialog after a
  resume with nothing edited).
- Phone bottom bar keeps Home, Deaths, VA Interview, VA Code and VA Review;
  the rest under More (`1ed1a4506`). An old browser (iOS Safari < 15.4,
  Chrome < 108) shows a warning icon beside the language button
  (`c4c19989b`, `196bccffd`). Tabler refresh icon (`8ff6c707a`). Web export
  `expo-web-v2026.11.18.3` and Collect / Plus 0.3.25 APKs pinned for the
  server image; Android not rebuilt (later commits are web-only apart from
  a Plus queue icon).
- Staging deployed `560dafe5e` (owner's go) and serves the 0.3.25 APKs
  from `private/android-hosted`, checksums verified. Checked on dev: Safari
  on iPhone 17e and iPad Air; release 0.3.25 on a Pixel Tablet emulator
  (demo account) shows Hindi (हिन्दी) as an interview language.
- Web interview leave guard (`digitva-y4ly`): Back to collection no longer
  asks "not finished saving" after a save or a resume with nothing edited.
  The form hands over a new answers object after a save even when nothing
  changed, so the guard now compares the answers with the last saved or
  loaded ones. Web export `expo-web-v2026.11.18.4`; staging deployed
  `f2333a29e` (owner's go) and checked in Safari on an iPhone 17e: Back to
  collection leaves with no dialog.

- Releases from `7b7412950`, pinned in `docker-compose.yml` for the server
  image: Collect `android-v0.3.24` (arm64 `cf6bc738…4c3a`), Collect Plus
  `collect-plus-v0.3.24-plus.1` (prerelease, `ad3e6f6c…0def`), web export
  `expo-web-v2026.11.18.1` (`b331824b…af1c`); release certificate
  `6d94718a…6d361767`, checksums verified after download. Play AAB built
  (run 44161580345); the Play upload is the owner's.
- Collect Settings gains Appearance: Light / Dark / System (the stored
  preference existed with no phone control). Policy: `docs/policy/expo-client.md`.
- ICD-10 code titles (`digitva-t0h1`): the workspace payload gains an
  additive `code_titles` map (one query on `mas_icd10_2019_2`; ICD-11
  values already carry their title), so the phone shows code and title in
  the Step 1 summary and a reopened ICD field. Old apps ignore the key.
- Phone Step 2 (owner order): SmartVA sits under "Your Step 1 Assigned
  Causes" and saving Step 1 scrolls to it; the ICD field lifts to the top
  while results load; a `final_blocked` reason shows under the save button
  (it showed only on the blocking section's panel); the busy spinner
  replaces the button label instead of overlapping it; the section panel
  clears the navigation bar; the Android 9 keyboard inset also clears when
  the app leaves the foreground (a keyboard closed while the ICD-10 Browser
  was open blanked half the page).
- Phone coding pages (owner 2026-11-18): the section rail becomes a left
  pull tab so no page text sits under it (an inset column was rejected as
  too narrow); the title is centred with the section icon; the bottom tab
  bar is hidden in the case workspace; disease Diagnosed/Absent panels are
  lab-report tints. Then: field ids as a faint corner tag, fixed answer
  column, full-width indented narration, gaps between cards, tinted card
  fields with a wrapping ICD field, and a stale Android 9 keyboard inset
  cleared on the next touch (it blanked half the page after the ICD
  browser). Policy: `docs/policy/coder-browser-presentation.md`.
- Android 9 photos (`68f418d71`): the Samsung A730F discarded every camera
  and gallery image because `WRITE_EXTERNAL_STORAGE` was blocked and
  expo-image-picker needs it below Android 10. It is now declared up to API
  28 only (read up to 32); verified on Android 9 and 16 emulators. Policy:
  `docs/policy/phone-attachments.md` section 7.
- Keyboard room on Android 9 (`cf077cf71`): edge-to-edge windows there do
  not shrink for the keyboard, so the root view pads by the covered height.
- Collect 0.3.24 APK and Play AAB built on CI from `68f418d71`. Document
  scanner untested (emulator camera crashes): `digitva-e2ju`.

## 2026-11-17

- High contrast is neutral greys (owner 2026-11-17, `digitva-24gv`): dark
  grey on almost white by day, reversed by night; only error red, Yes/No
  and DORIS line colours keep hue. Web Settings gains the switch, and the
  browser workspace, DORIS card, ICD-11 picker and header follow it. Web
  selected state and demo badge match the phone; the picker CSS and Flask
  `base.css` move from the old blue to Petrol. Policy: expo-client.

- Placement changes replace unit roles (owner 2026-11-17): moving a
  worker's unit or cadre revokes their unit roles at the old unit and
  grants the new cadre's defaults at the new unit; removing a placement
  revokes that unit's roles; all-or-nothing for non-admins, audited
  (`docs/policy/dm-user-grant-management.md`).
- Coding parity, web vs phone (`digitva-9cll.22.10`-`.17`, branch
  `claude/interesting-gagarin-35f2af`): DORIS prefill and saved
  administrative data for every coder whatever their PII access (owner
  ruling), offline manner-of-death prefill; phone narration/documents/audio
  gallery; phone question/answer grid with Petrol Yes/No colours; summary
  card gating, Diagnosed/Absent grouping and tidy headings shared with web
  (`categoryLayout.ts`); phone Previous/Next with blocked reason and Notes
  on every page; owner Step 2 and final-cause card order; web Yes/No on
  Petrol tokens and AMR playback via the stored MP3. Item 11 closed with no
  change. Policies: doris-cod-workflow; current-state: api-v1,
  coder-component-inventory.
- Roster onboarding: per-person sign-in QR on People and grants (death
  reporters, interviewers and now coders, owner 2026-11-17), Show/Hide
  QR, expiry in the project time zone, live "Onboarded" status; resend
  password email, remove placement and remove from project with confirm;
  Enrol worker and Project App QR open in place; Unit / Cadre on two
  lines. Collect 0.3.24 (coder QR on the Users screen, SA remark limit).
- Roster "Export CSV" on People and grants: name, email, phone in the
  members-import format, so a roster can be uploaded into another
  project; admin/PI/DM only, audited as `project_members_exported`
  (`docs/policy/dm-user-grant-management.md`).
- Security audit run-7 (`digitva-l9dp`, all 9 leads reproduced then
  resolved): non-admin sign-in QR refuses verified-email show, live
  phones and outside members; mentoring-institute staff refused in
  non-admin roster import, codes and edits; a bare outside membership
  added after this project's grant (dated by its last change) no longer
  locks the project out; DM language changes audited; institute staff
  removal keeps accounts other projects use; closed-session trainees and
  revoked interviewers lose revise/read of submitted cases (unsent real
  drafts kept, 9xn9.22); reviewer initial/finalize get training scope;
  social autopsy remark capped at 4000. Owner accepted the account panel
  (.4) and post-close trainer reports (.8). Policies: mobile-sign-in,
  dm-user-grant-management, web-intake, training-demo-project.
- `81196f17d`, `fafa0fbdc`: backend performance survey filed as epic
  `digitva-f41g` (21 beads, not fixed, unmeasured).
- `e6a17915d` deployed to staging (owner's go; backup verified, migrations
  at head; previous `019e8ac7e`). Staging's hosted APK folder still tops
  at 0.3.20.
- `4a2080879`: coding parity PR #775 merged into main (changelog conflict
  only; full backend suite 7771 passed, Jest 5306, check-web green).

## 2026-11-16

- **Deployed to staging as `019e8ac7e`:** project roster work from
  `9b12b986c` through `019e8ac7e` — device-limit sign-out and chooser,
  8-character sign-in codes valid 90 minutes, redeeming a code inside the
  app, roster filters (role, no unit, created date), per-role unit grants
  edited inline, full-screen roster, PII badge; training media scope and
  test fixes (`86dfb2179`); owner location strings (`4f0d2f504`).
- **On main, not deployed** (server image `e6a17915d` built):
  - Roster: inline grant removal, unit names in full, worker code hidden
    (`1ab0a8b7a`–`0cb9224c8`); members uploaded without access
    (`527fc1628`, migration `d8a2f4c6e1b3`); tabs renamed (`dcb77e06d`);
    roster open to PIs and data managers with code generation
    (`292f78bfb`); phones told at once when grants change (`9e62eda9b`,
    `access_changed`); each roster person gets a page with profile,
    coding languages, grants, phones, activity, reset password and remove
    from project (`690420cc3`, `digitva-eyp3`;
    `docs/policy/dm-user-grant-management.md`).
  - Site collection and coding gates as two cards (`34553e677`).
  - SmartVA inputs written as integers for whole numbers (`e0d390589`,
    `digitva-mv3q`; `docs/policy/smartva-generation-policy.md`).
  - SmartVA parity kit and ICD-11 iOS Simulator harness (`36ec8097a`);
    unsigned iOS Simulator build check (`ad5e2dfdd`).
  - Public demo hosts the DORIS training service (`1dcaac4a5`,
    `digitva-9cll.9`).
  - Collect 0.3.21 (`baf9fe2f7`), 0.3.22 (`3865ce932`), 0.3.23
    (`f32d241d9`, pinned `e6a17915d`): UI language asked first
    (`8800871f0`), lighter web start-up bundle (`db3aa9a2d`), quality
    panels on phones (`73641e476`), directions to the death place and
    consent filling Id10013 (`48bcf040d`).

## 2026-11-15

- `d45ac7b1b`: training split into interviewer, coder and self-coding
  sessions; per-coder random 10 of an English set; own/standard queues;
  admin import creating accounts; graduation granting coder/interviewer only
  (migration `b4e8c2a6d0f3`; `docs/policy/training-session-types.md`;
  `digitva-xe2x` closed). Coding languages line and PATCH profile languages.
- `b527dc2c8`: Maestro suite by happy path, enrolling only needed roles; web
  supervisor check; phone stays on tab after NQA/social autopsy save.
  Not deployed (staging `fcca7b2de`).

## 2026-11-12

- `7e7007766` (D14–D26, `digitva-9xn9.14`; `digitva-8z9m`; `digitva-fowp`): run-6 low
  data-loss items, unit-writer phone for in-reach holders, standalone stale
  codings kept for recode, dev app memory limit 8g. Run-6 epic closed.
- **Run-6 audit fixes, second batch, and owner decisions** (not deployed):
  - `ff0761757` (D11–D13, `.11`–`.13`): backup gate reads the newest row;
    restore swaps in a scratch database; boot.sh stops on an unknown
    revision; rollback runbooks corrected. Restore swap and staging checker
    still need one supervised run (`digitva-rbj8`).
  - `ff5f50eb0` (D9, lead 7, lead 12, desktop PIN; `.9`, `.21`, `.22`):
    station keeps cases until their interview lands, confirms the server key
    before pinning, locks and never erases on wrong PINs. Includes the
    earlier desktop-station code.
  - `efb539594` (leads 4–6, S3, D10; `.18`–`.20`, `.23`, `.10`; `.22`;
    `digitva-9cll.14`; `digitva-dn15`; `digitva-mx6j`): WHO proxy path check,
    CSV formula guard, ODK URL quoting, S3 inline allowlist, COD import
    snapshot (migration `a9d3e6b1c4f8`); per-project PII in supervision,
    own-case coding block, masked platform user search; consent "No"
    confirmation; offline coding always sends the interview, stale and
    recoded codings with history; non-leaf ICD-11 refused with a child list;
    raw SmartVA input export, no BOM on SmartVA input; DM cache scoping.
    Docs: `docs/policy/offline-api-contract.md`,
    `docs/policy/dm-user-grant-management.md`,
    `docs/policy/doris-cod-workflow.md`, `docs/policy/icd11-ect-production.md`.
- **Run-6 audit fixes** (`digitva-9xn9`, not deployed):
  - `4fd66b8ba` (D1, `.1`): an ODK edit to a finalised case is re-fetched and
    held as `finalized_upstream_changed` in every sync path.
  - `8b11109b4` (D2, `.2`): `ReviewState` no longer counts as a payload
    change, so a not-codeable decision survives a sync.
  - `ffa623a2e` (D3, `.3`): a phone backup restore brings consent back.
  - `4d5df4782` (D4, `.4`): blank workbook cells leave existing workers and
    units as they are.
  - `9abf7afdf` (D5, `.5`): a superseded copy keeps the late interviewer's
    files.
  - `2582c138e` (D6, `.6`): a phone interview naming a file the server lost
    is refused (409 `attachments_pending`); new builds hold it when the file
    is not on the phone either.
  - `5841b05c2` (leads 1–3, `.15`–`.17`): dashboard text is escaped, and
    attachments are served inline only for a safe type list.
  - `5f6fe16ff` (D8, `.8`): after a failed phone save, Finish no longer
    completes the older copy.
  - `b754fbbb5` (D7, `.7`): a failed delta check downloads changes since the
    watermark instead of running the gap check.
- **Run-6 owner decisions** (`b4deba337`, `.22`): policy baselines for
  supervision PII, draft grants, own-case coding, user search, station key
  pinning, member switch, wrong PIN and consent "No".
- **Staging deploy `22a9fca67`** (previous `210ea326e`): the COD reset
  dialog says WHO_2022_VA_2026 resets to the WHO baseline.

## 2026-11-11

- **Staging deploy `210ea326e`** (previous `73a14cba4`), migrations at head
  `f2b7d4a9c1e6`.

- **Effective ICD-11 policy file** (digitva-hef1;
  docs/policy/who-2022-icd11-coding-allowability.md). The draft service and a
  new `resource/icd11_mms_2026_01_policy_effective_2026_11_11.json` now carry
  the 2026-10-26 rules (chapter 22 not selectable, KD3B.Z selectable), so a
  re-import no longer undoes them; `flask icd11 policy-import` defaults to it.
- **Removed about 99 MB of unread files**: the old SmartVA binary, ICD-10
  2010/2016 XML and the duplicate 2019 XML, old manual-override scheme
  exports, two terminology PDFs, the PHMRC folder and an SRS statistics PDF.

- **Public demo DORIS and revision reporting** (`digitva-9cll.9`).
  Deployed the isolated DORIS service on the demo host with image
  `73a14cba4`. The public help page and API served a synthetic DORIS and
  CoDEdit result over HTTPS. The app version API reports the full image SHA.

## 2026-11-11

- **COD buckets: WHO baseline, then DigitVA overrides** (digitva-ozd1;
  docs/policy/icd11-cod-bucket-schemes.md). Reset of WHO_2022_VA_2026 now
  yields WHO's mappings for ICD-10 and regenerates ICD-11 (it used to delete
  every ICD-11 row); a snapshotted admin "Apply DigitVA overrides" action
  layers the ICD-10 overrides CSV and the `layer=digitva` ICD-11 decisions.
  Reset then apply equals the migrated state. Migration f2b7d4a9c1e6 adds the
  snapshot reason. Generator inputs ship in the image.

## 2026-11-10

- **Public demo deploy `73a14cba4`** (`digitva-77v5.10`, previous
  `c8b749f7b`). Verified the demo S3 database dump before applying 11
  migrations to `e5c1h7d3k9a2`. The app, worker and scheduler run the same
  image as v3. Checked health, sign-up, the public dashboard, the web app,
  both arm64 APK downloads at 0.3.20, and a synthetic DORIS run from the
  demo app container. The public DORIS help route remains tracked in
  `digitva-9cll.9`.

- **Staging deploy `73a14cba4`** (previous `9464fa016`): pins Collect 0.3.20
  (arm64 and armeabi-v7a on GitHub `android-v0.3.20`) and Collect Plus 0.3.20
  (arm64, `collect-plus-v0.3.20-plus.1`); staging hosts both arm64 APKs and
  `/api/v1/app/android/latest` reports 0.3.20 for both variants.

## 2026-11-09

- **Staging deploy `9464fa016`** (previous `0e1a5e308`).
- **Saved on server** (`5c567811c`; n3ec): the draft fetch lists the
  attachment ids the server holds; the phone labels them instead of asking to
  re-record. Cold start checked on the CI release (mvfe, gnpw closed).

- **Staging deploy `0e1a5e308`** (previous `176093dd1`; old-APK audit clean).
- **Simple fixes for open Collect beads** (`0e1a5e308`; q32b, 39zq, kwri,
  b8dp, naux, zyei, gnpw, nih5, rd0u): migration tests run serially after the
  parallel suite; web photo is a capture file input only; Interviews keeps its
  last list in memory; gate notice on Register; tab and chip sizing.
- **Send queued work on leaving Collect** (`40ee1a528`; bxff): upload in the
  60 s before the store locks; the device-key outbox design was dropped.

## 2026-11-08

- **Collect flashing, speed and UX fixes; last-used form language only**
  (`7d238868f`; epic a9s1).
- **Collection hold** (`b8732d608`; migration `e5c1h7d3k9a2`): uploads outside
  the collection period are accepted and held; extending the period releases
  them; data managers release or reject.
- **Collection gate on the phone; area dashboard on the project clock**
  (`edf8b1375`; dj29, at68).

## 2026-11-07

- **Collect e2e fixes, GPS capture, Code and Review tabs; staging deploy**
  (`d024b5ad0`; beads frgn, kspl, vz9f, c86x, xpaf, b3hl, vpez, 1wov, 961u,
  xq0i, toyw, toyw.1, cy9u, d9zg, 2gw7, 35iw, 6zib, 6i9u, oll6, bl3b, frnc,
  jb4t, 5leu): fixes from the 2026-11-06 simulator and phone run
  (`docs/current-state/collect-e2e-run-2026-11-06.md`), native GPS chain with
  warmup (`docs/policy/native-location-capture.md`), project choice instead of
  a silent default, project-time-zone "today", audio Replace/Delete
  confirmations, web live camera, simpler field-role Home and Interviews, and
  random seeded passwords off debug. Deployed to staging 2026-11-07 after the
  old-APK audit (no held standalone codings on staging); the staging seed
  wrote test.all's 2 new grants.
- **LDH manuscript moves to Google Drive only; appendix screenshots** (no beads):
  the manuscript and appendix are edited on Drive, and
  `scripts/manuscript-drive.sh` pulls them into git-ignored
  `private/manuscript-drive/` and pushes edits back to the same files, refusing
  when Drive changed since the pull. The `docs/manuscript` .docx files are now
  symlinks to that copy, and `scripts/build_digitva_ldh_manuscript.py` exits
  instead of rebuilding over Drive edits. Appendix section 11 adds figures
  S1–S21 (six legacy-versus-Collect workflow pairs, then coding, reporting and
  administration screens, synthetic or test cases only), cited in Results.

## 2026-11-06

- **LDH manuscript analysis package and owner inputs** (no beads): the
  de-identified data sheet, Stata do file and check reproduce all 143 table 2
  and Results values (`scripts/stata/build_package.sh`, `pipeline.md`; the
  package itself stays in git-ignored `private/digitva-ldh-data/`). Manuscript:
  21 references, all live Zotero citations (Leitao, Tunga, Maqungo, Tripathi
  added; physician-versus-algorithm and document-cost claims softened),
  contributors, sustainability, invoiced hosting cost (US$416, March 2025 to
  May 2026); main text 3499 words excluding citations.
- **iOS top gap, WHO input centring, demo links removed** (`digitva-jupw`, `digitva-gs8l`):
  with a mode bar and no header, the screen below also padded the status bar,
  leaving an empty band on iOS forms and consent; only the mode bar owns it
  now. Single-line WHO inputs drop vertical padding on iOS so text centres.
  The profile list no longer shows the public demo dashboard and reports
  links; the header DEMO badge stays.
- **Dashboard days on the project clock, gate form fixes, manuscript version
  dates** (`397d3a7af`; `digitva-apee`, follow-up `digitva-at68`):
  dashboards, KPIs, reports, AI questions and the coded-COD export take an
  event's day, "today" and "last N days" on its own project's timezone, each
  project on its own clock in one query; the core analytics view stores the
  project-local day (migration `d8a4c6e2f1b3`, drops and rebuilds the view:
  check staging dependents first). Area dashboard windows stay UTC pending
  `digitva-at68`. Timezone and site gate editors no longer overflow on phone
  or tablet widths. Manuscript: both versions described as coding on DigitVA
  (collection in ODK), authors, funders (CDC Foundation, ICMR), states,
  hosting and costs filled in; 3500 words. Policy:
  `docs/policy/project-clock-and-gates.md`, `docs/policy/kpis.md`.
- **Plain Collect asks no coding question** (`digitva-qfji`): offline coding
  is Collect Plus only, so plain Collect skips the first-launch "Enable
  ICD-11 / DORIS coding" question and online coding defaults on (server
  permissions still decide; the Settings switch can turn it off). Plus still
  asks, default off. Policy: `docs/policy/field-data-collection.md`.
- **PIN lockout and reset, reopen, standalone draft pin and one-step coding**
  (`2d78e9660`; `digitva-kfi`, `digitva-7amd.13`, `digitva-5bzf.12`,
  `digitva-9cll.23`, `digitva-9cll.24`, `digitva-9cll.22.2`,
  `digitva-7amd.24`, `digitva-5kl3`, `digitva-r4o5`): wrong PINs lock out
  (1/5/15/60 min after 5 tries) instead of wiping; "Forgot PIN?" resets after
  a password sign-in begun from it; standalone phones erase only by typed
  choice. Ready unsent interviews can be reopened (phone-only record).
  Standalone drafts go read-only only on a questionnaire version change.
  Standalone coding is one step with View and Revise. PDF attachments open;
  sign-in names `project_intake_off`. Policy: `docs/policy/field-data-collection.md`
  "Wrong PINs and PIN reset". Not yet checked on a device.
- **Project clock, data-collection gate, coder daily cap, repeated recodes**
  (`87fff09cd`; `digitva-apee`, `digitva-jeyy`, `digitva-fkec`,
  `digitva-g7xq`): projects have a timezone and every project "today" (gate
  dates, daily limits, the coder cap) follows it. A collection gate per site
  and unit (on/off, inclusive dates, per-interviewer daily limit) refuses
  only a brand-new web start; uploads, phone pushes, edits, a registered
  death's interview and refusals are never refused, and `/me/access` carries
  the gate additively without touching the interview or register_death
  actions. Coders get 200 new cases per project per day (recode, demo and
  tester allocations excluded; `va_allocations.va_allocation_kind`); the
  one-recode rule is withdrawn, the window running from the first final of
  the current coding round. Also: all help pages public, AI-question
  suggestions on the AI page, public home slides and KPIs (opted-in projects,
  duplicates excluded), the target completion date field, tooltip and help
  fixes, the How-Do-I corpus and chatbot policy, and the LDH manuscript.
  Migrations `e4b7c2d9a6f1`, `a7d3f9c2e5b1`, `b8e4c1d7f3a2`, `c3f9a2d6e8b4`.
  Policy: `docs/policy/project-clock-and-gates.md`. Full backend suite on the
  combined tree: 7,357 passed; the 4 real failures fixed, 1 flaky.
- **Collect Petrol redesign, accessibility and server UI languages**
  (`digitva-3qah`, `digitva-khxv`, `digitva-s028`, `digitva-dt1e`,
  `digitva-22i1`, `digitva-esw2`): every Collect screen reachable on the
  emulator was reviewed over nine rounds and frozen; the reference set (light,
  dark, high contrast, Large text) and the owner's exceptions are in
  `docs/design/collect-petrol-theme/README.md`, the shared rules in
  `docs/current-state/expo-client.md`. Settings gained text size (Small,
  Medium, Large, times the phone's font scale, capped at 2.0), high contrast
  (AAA) and screen-reader support, and a 30 s warning before auto-lock
  (`docs/policy/expo-client.md`). UI languages are now added in admin and
  served as packs (`GET /api/v1/ui-strings`, public because the sign-in screen
  is translated; `mas_ui_locale`, migration `921a78710fbf`); phones cache them,
  drop a language only on a well-formed list without it, and a draft in a
  project language without a UI pack no longer fails to resume
  (`docs/policy/ui-strings.md`). The WHO form's Petrol look applies only when
  the host passes a theme, so the Flask web form keeps its look apart from
  readable read-only answers, muted WHO hints and the required mark kept with
  its word. The shared coding screens change on the phone only. The iOS Keychain wipe
  on reinstall was removed. Also carries the in-progress iOS, SmartVA and
  standalone app work interleaved in the same files (owner's call; tested
  together). App: 285 suites, 4,928 tests; web export builds; vendor 1,007
  tests; UI-language backend tests pass. The full backend run's remaining
  failures are other uncommitted work (home KPIs, public help, AI search).
  Not verified: TalkBack/VoiceOver on a device (`digitva-eizq`), Hindi review
  (`digitva-jt1w`), the coding tools offline (engine `load_failed` on the
  emulator), Play screenshots (`digitva-fthd`).
- **Security audit run-5 fixes** (`digitva-ssg7`, 11 beads): an external
  audit's 10 unvalidated findings were re-traced; 9 held, 1 more was found in
  review. PII is now decided per project (`docs/policy/access-control-model.md`
  rule 4): a PII grant in one project no longer unblinds another, lists and
  exports decide per row, and blinded coders/reviewers no longer see the
  interviewer's name. Deactivating a mentoring institute or removing a member
  deactivates their unit grants in its districts, and a member's old `site_pi`
  confers no In-Charge powers (`docs/policy/organization-model.md`). On
  sites-only projects `project_pi` stays PII (owner), mentors get PII only as
  data manager, and "has a tree" means an active org level everywhere. A
  reviewer's Step 1 on replaced data no longer passes the final-review gate. A
  stale cookie after a password reset no longer dead-ends web login. The demo
  device cap is enforced (never-opened enrolments count for 24 h) and a shared
  demo device no longer blocks account purge (`docs/policy/public-demo.md`). A
  standalone push to a project with self-coding off keeps the interview and
  refuses only the coding, `self_coding_required`; refusing code-enrolled
  devices outright was rejected because older APKs push adopted records
  through them (`docs/policy/offline-api-contract.md` 17). Request bodies are
  capped at 2 MiB app-wide with per-upload limits before CSRF parsing.
  Data-manager verification resends need profile-edit reach and are rate
  limited. Full suite: 7,286 passed; the two failures it raised were adjusted
  tests (one memoised query, Werkzeug's readinto) and pass.

## 2026-11-05

- **32-bit phones get the 32-bit APK** (`digitva-n5zf`): a Samsung on
  Android 14 refused the arm64-v8a APK as "not compatible" because its
  Android is 32-bit only. The mobile-app help page now links the release's
  `armeabi-v7a` asset on GitHub, and the app's update check sends a phone
  whose `DigitvaDeviceInfo.supports64Bit()` is false to that asset instead
  of the server's arm64 APK. APKs already installed lack the check and keep
  the old behaviour until updated once. Collect Plus stays arm64 only.

- **Deployed to staging as `f01f3e68f`** (web `expo-web-v2026.11.05.1`;
  old-APK audit since `3ab5c2d69` found no blocker): the staging-bug batch
  and the 5 Nov reporting work, migration `d3c8e5a1f7b4` at head,
  `flask cod-buckets rebuild` run (four schemes, ~7,880 rows each), worker
  restarted. Rollback: `sudo -Hu ubuntu env SKIP_BACKUP=1 bash
  scripts/deploy-server.sh 3ab5c2d69bfa166d95d2d5923e43babab71823e1`.

- **Staging bugs from the owner's interview and DORIS trials:**
  - Re-consent after a refusal brings the prefilled answers back
    (`digitva-lgzl`; `docs/policy/respondent-consent-notice-draft.md`,
    `docs/policy/offline-api-contract.md`). The first resume rebuilds the
    prefill from current sources only (unit presets such as Id10002/Id10003,
    interviewer, deceased block, registration answers), on the server and on
    the phone, online and offline; nothing typed before the refusal returns.
    Response shapes are unchanged for old APKs.
  - DORIS clusters (`digitva-iae8`; `docs/current-state/doris-cod-workflow.md`):
    the selection title of a "&" or "/" cluster joins every part's title with
    " + " (it showed only the stem, hiding the causing condition), and an
    expression that repeats a part (`BD1Z/BA01/BD1Z`) is refused with
    "… appears more than once …"; both pickers stop appending a part that is
    already there. The ICD-11 postcoordination golden set (24 fixtures) was
    re-recorded for the joined titles with the owner's approval; the record
    command now turns the ICD cache Redis off.
  - The Deaths page has the Project selector and refresh at the top right,
    as VA Interview does, wrapping under the actions on a phone
    (`digitva-i92f`).
  - The "another interviewer started this interview" banner names that
    interviewer (`digitva-vg51`, owner: an operational need inside the
    organisation; `docs/policy/web-intake.md`). Additive
    `other_draft_started_by`; reporter-only viewers still see neither.

- **Screen-check fixes on the web app** (`digitva-kgjk`;
  `docs/policy/digitva-who-form-overrides.md`), from a check of every input
  screen at 375, 768 and 1366 px:
  - NQA and Social Autopsy answer rows get padding, a 44 px height and
    rounded corners; columns follow width and label length, and three short
    options share one line (the flex basis subtracts the gaps).
  - DORIS choice rows use the most columns in which every label fits on one
    line ("Not stated" no longer wraps at 768 px); below desktop width the
    page scrolls clear of the Notes button.
  - Training coding, review and interview cases open again: the collection
    gate read only the last segment of the route name.
  - Social Autopsy labels fill `${sa_tu13}`-style references with the chosen
    unit (or drop the "(in …)" part), and a bare ODK time shows as HH:MM;
    both in the server's category rendering, so web, phone and the offline
    pack agree.
  - "Coding case released." shows in the success colour, not as an error.
  - The interviewer-name prefill always passes WHO's letters-only rule.
  - The interview's Sections button and the web menu draw their icons; the
    ICD-11 coding-note ☰ stays (it is text).
  - Id10004 (season of death) stays asked; WHO's red "completed by the
    central office" hint is removed in every language (interviewers know the
    season best); WHO's label and guidance stay (composed version
    `2026081401-132dfd439e`).
  - Hindi: "सहेजें" becomes "सेव" app-wide; the stale-save choice reads
    "कौन से जवाब रखने हैं?" and "मेरे जवाबों को इस्तेमाल करें".

- **Web controls draw state with vectors and theme tokens** (`digitva-mle7`):
  ticks, crosses, chevrons and radio dots are drawn shapes from the shared
  `src/ui/controls.tsx` (CheckMark, XMark, Checkbox, MenuChoiceRow,
  RemovableChip), not text glyphs that render differently per font; scrims
  and shadows use the `ui.scrim`/`ui.shadow` tokens, so dark mode follows.
  The Area filter splits into a scope choice (all, my field areas, one unit)
  and a unit list with breadcrumbs. Merged onto the Statistics filter panel
  and applied-filter chips already on main.

- **Staging's slow pages and failures fixed** (`digitva-20z5`;
  `docs/policy/cod-bucket-reporting.md`,
  `docs/current-state/cod-bucket-reporting.md`, `docs/policy/web-intake.md`,
  `docs/policy/mobile-sign-in.md`, `docs/current-state/api-v1.md`), from the
  4 Nov staging slow-request and error logs:
  - Cause-group reports read a precomputed `map_submission_cod_bucket`
    (migration `d3c8e5a1f7b4`): one row per death, active scheme and matching
    age band, with every filter column stored and indexed, so a report is one
    indexed aggregate at bucket level. Inactive schemes hold no rows; a rollup
    table was rejected as unneeded. A worker diff-syncs it after each hourly
    MV refresh and after an admin scheme, band, node, mapping or alias edit;
    the edit itself clears the scheme's readiness stamp, so reads fall back to
    live derivation until the rebuild lands. `flask cod-buckets rebuild`
    fills it. CSV export streams; an unknown scheme is a 400.
  - The aggregates and area summary run with JIT off: the planner's
    over-estimate of the recursive ICD-11 chain made Postgres JIT-compile a
    query that runs in milliseconds (42 s on staging).
  - Gunicorn warms the translation bundles before forking
    (`gunicorn_app.conf.py`, passed by `boot.sh` only, so the 192 MB public
    DORIS container does not load it); a malformed UI-string bundle is a
    clean error, not a 500.
  - A stale browser draft save names who last changed the draft and offers
    "Use my answers": an explicit overwrite that keeps the replaced version
    as history. Merging was rejected: sections from two editors may
    contradict each other.
  - Device sign-in no longer counts sessions ended by a password or factor
    reset against the three-device limit; refusals log `device_revoked` and
    `device_limit` without PII.
  - The public-demo purge and the synthetic demo reset delete the derived
    cause-group rows with the demo cases.
  Staging rollout (`digitva-3jcb`, owner's go): migrate, run
  `flask cod-buckets rebuild`, restart the Celery worker.

## 2026-11-04

- **ICD-11 answers cached in their own Redis** (`digitva-er7p`;
  `docs/current-state/doris-cod-workflow.md`,
  `docs/policy/icd-coding-search-vocabulary.md`,
  `docs/current-state/runtime-and-operations.md`): WHO ICD-11 API reads (GET
  lookups and the `mms/search` POST, 200/404 only) and our own coding search
  `search_icd11_mms` are cached for 30 days in `minerva_icd_cache_redis_service`
  (128 MB, allkeys-lru, no persistence), never in the shared Redis, whose
  64 MB volatile-lru would otherwise evict Celery, rate-limit, authz and ban
  keys. A separate database number was rejected: maxmemory and eviction are
  per instance. Coding-search keys carry a stamp of the catalogue and
  vocabulary edit times, so a policy or vocabulary edit is never served
  stale; empty results are not cached; `flask icd11 clear-cache` covers
  raw-SQL migrations. DORIS and CoDEdit processing is never cached; a Redis
  failure falls through to the live call. Values are JSON, not pickle. All
  Redis images are pinned to 7.4.12 (staging already ran 7.4.12). On dev a repeated DORIS search fell
  from 12.7 to 0.4 ms and a coding search from ~30 to ~4.5 ms.
  Deployed to staging with the Statistics work as `3ab5c2d69` (web
  `expo-web-v2026.11.04.1`; old-APK audit since `589c9b384` found no
  blocker). On staging a repeated DORIS search took 1.3 ms instead of 47 ms,
  and a coding search 16 ms instead of 499 ms.

- **Statistics lists every interview and its numbers agree** (`digitva-vfll`;
  `docs/policy/case-list-views.md`, `docs/policy/area-dashboard.md`,
  `docs/current-state/api-v1.md`): Deaths, Interviews and Codings now also
  list submissions with no death-register row (sites-mode projects such as
  ICMR01 and UNSW01), read-only and keyset-paged with each union branch
  limited on its own. No backfill or migration, as the owner asked: writing
  register rows for old submissions would change workflow data. A new
  `GET /api/v1/cases/stage-counts` feeds the Overview, attention line and
  Projects cards from the same scoping as the tables, so on dev every
  project's Deaths/Interviewed/Coded/overdue counts equal its tab totals
  (7836/7811/7515 overall). Deactivated sites drop out for registered and
  unregistered rows alike; Interviews gains a Refused chip; empty names read
  "Not recorded"; count lines use the singular for 1; the synthetic demo
  seeder sets the interview date. The client keeps responses 60 s in memory
  (stale-while-refresh, shared in-flight requests, cleared on logout),
  prefetches the other tabs' first page, and changes tabs with setParams
  instead of stacking screens. No Redis: every endpoint answered under
  ~160 ms median. Tables start at a 1024 px window; below it rows are cards.

- **Statistics as operational dashboards** (`digitva-0xsv`;
  `docs/policy/area-dashboard.md`, `.tasks/statistics-operational-dashboards.md`):
  `/app/statistics` gains Overview, Deaths, Interviews, Codings and Projects
  tabs for oversight roles only, with a project multi-select, a Filters
  flyout and status chips. Case tables come from `/cases` (names only with
  PII access; overdue at 60 days from death and 15 days from interview;
  View opens interviewed cases). Collection, Coding, Reviewing and
  Statistics share one top-right Project control kept in the URL; the
  interviewer's Deaths list shows Coded and Not codeable; collaborators see
  reported deaths awaiting interview. The ICD-11 top-cause probe now uses
  its unique index (`coalesce(age_scope,'')`): 23.7 s to 0.42 s per area
  summary, and the DM COD reports with it. Includes the radio-button
  styling in `whoControlsWeb.tsx`. Open: `digitva-vfll` (sites-mode
  interviews missing from the tables), `digitva-omqx` (Hindi review).

- **DORIS demo fits a phone** (`digitva-i58a`): on screens up to 768px the
  ICD search pop-up shows only the search box, the results and a smaller
  Building/OK bar; line moves, remove, Reset, existing codes, uncoded entry and
  onset wait until the search closes. Results went from one row to about 370px
  on a 375×640 screen. The line controls and Search are 40px icon buttons
  (inline Lucide SVGs) on the title row, so the search box no longer collapses.
  Deployed to staging as `589c9b384` the same day (old-APK audit since
  `04d824757`: docs and demo CSS only). Before it, verified snapshots (see private/), and staging's
  `vendor/who-icd11-api` moved from `854513a` to the recorded `6be9169`; the
  Nov 1 deploy had left it behind, which failed the clean-checkout check.
  Nothing on staging uses that folder (it is in `.dockerignore`).

## 2026-11-01

- **Collect and Collect Plus 0.3.19**: version bump so the CI builds carry the
  browser interview attachments (`digitva-e621`; native builds pick up
  `metro.config.js`), the ICD-10 search fix (`digitva-zqk2`) and Expo ICD-10
  parity (`digitva-tk7j`) to phones. Published as `android-v0.3.19`,
  `collect-plus-v0.3.19-plus.1` and `expo-web-v2026.11.01.1` and pinned in
  `docker-compose.yml`; deployed to staging as `04d824757` the same day (old-APK
  audit since `3d5cf4f06`: no break).

- **ICD-11 engine released as code only** (`digitva-xw1s`;
  `docs/policy/icd11-local-api-runtime.md`, owner decision 1 Nov):
  `vendor/who-icd11-api` gains an MIT licence, a WHO notice, CI, and a
  tag-triggered draft release of `who-icd11-server` for Linux and macOS whose
  archives are checked to hold no WHO files; users download WHO's files at
  `--bootstrap`, pinned by SHA-256. Installed binaries now look for `./runtime`
  instead of the build machine's source folder. Not shipping WHO's files keeps
  the release clear of the unanswered licence questions.

- **Expo ICD-10 cause-of-death entry matches Flask** (`digitva-tk7j`;
  `docs/policy/coder-browser-presentation.md` "ICD-10 cause of death entry"):
  owner, 31 Oct, the Expo ICD-10 screens were "quite poor". `SimpleCodPanel`
  (browser, and Collect and Collect Plus online) now carries Flask's Step 1 and
  Step 2 headings, Important box, required markers and hints; Focused and Term
  match groups with each code shown once; the age/sex hidden-codes message
  (`explain=1`); the VA definition under a chosen ICD-10 code; ICD-10 Browser,
  Selected ICD Codes and VA Definitions on each cause field; Other conditions
  as one searchable multi-select; the Step 1 causes above Step 2; and Not
  Codeable as its own screen. The final save forwards the search id and the
  chosen code and 0-based rank, as Flask does. The workspace's guarded API is
  memoised: before, a SmartVA poll re-rendered the screen every 3 s and the
  search, definition and DORIS effects refetched each time on the phone.
  Not carried over: Flask's previous immediate/antecedent final causes (the
  workspace API does not return them).

## 2026-10-31

- **ICD-10 code search works in the Expo app** (`digitva-zqk2`): every ICD-10
  search in the Expo coding workspace (browser, and online coding on the
  phone) failed with "Unable to search ICD codes", because the shared request
  helper treated the search's JSON list reply as malformed. The search now asks
  for a list reply (`allowList`); every other route still requires an object.
  Found while comparing the Expo and Flask ICD-10 screens (gaps: `digitva-tk7j`).

- **Browser interview: audio, camera, image and PDF attachments** (`digitva-e621`;
  `docs/policy/web-intake.md` "Attachments", `docs/current-state/expo-client.md`):
  field report that the web interview could not photograph a paper narrative.
  The Expo web interview now uses the Flask questionnaire page's encrypted
  buffer, uploader and platform, imported from `app/static/js/intake/` (one
  implementation; `metro.config.js` adds the folder). Submit sends waiting files
  first. Signing out warns about unsent files and deletes the buffer; another
  user's sign-in deletes what the previous user left (owner, PII). An upload
  answered by a non-JSON 200 (captive portal) is retried, not counted as sent.
  The `/app/` pages allow `blob:` previews.

- **Offline coding shows the full coding workspace** (`digitva-9cll.22.8`;
  `docs/policy/doris-cod-workflow.md` "Offline coding workspace",
  `docs/current-state/expo-client.md`): Collect Plus offline coding opens the
  same `CaseWorkspaceScreen` as online coding, with categories, history, summary,
  narrative and attachments rendered on the phone from a server-generated
  display pack (95 KB, drift-tested) and checked against 14 golden server
  renders. The server's category render now labels multi-select answers that
  arrive as arrays (Collect submissions) and skips a lone `dk`/`ref` array as it
  skips the string.

- **`make collect-plus-local`** (`docs/current-state/expo-client.md`): every
  step to the Collect Plus arm64 APK in a pinned linux/amd64 container, from
  the working tree or `SRC=git REF=…`, with versions read from the release
  workflows and WHO inputs checked by sha256. Debug-signed, for local
  verification only; release APKs still come only from CI. First full run
  not yet made.

- **Parity and load run with the published 0.3.18 APK** (WHO technical note
  sections 5 and 6): `run_phone.sh` takes the engine, OpenSSL and libc++ from
  the Collect Plus 0.3.18 APK (stops if its engine differs from the pinned
  archive). Full run: 30,783 of 30,783 matched; 50,959 engine calls in 173 s,
  DORIS median 3.4 ms, engine RSS 511 MB to 1,082 MB over the run.

- **Full ICD-11 parity run and clean-room engine check**
  (`scripts/icd11-parity/results/`, WHO technical note section 5): `eval.sh full`
  on the SM-E146B with engine 2026.10.29.1 matched 30,783 of 30,783 request lines
  (30,088 identical, 695 refused on both sides, case-sensitive field names). An
  engine library rebuilt in a fresh Ubuntu container from the GitHub clone and
  WHO's public inputs matched 2,064 of 2,064 in `eval.sh quick`.

- **ICD-11 parity kit as one evaluation** (`digitva-9cll.22.7`;
  `scripts/icd11-parity/README.md`, `docs/current-state/icd11-android-engine-interface.md`).
  `scripts/icd11-parity/eval.sh quick|full` runs the phone engine and WHO's
  container on committed inputs and writes `results/<date>-<profile>-engine-<version>/`
  (gzipped request and reply tables, `summary.txt`, `run.json` with engine,
  phone, container digest, kit commit and dataset hashes). Datasets:
  `hash-synthetic-10k` (DigitVA's generated certificates), `clinical-variants-10k`
  (DigitVA's 2026-10-24 suite), `api-sweep` (8,909 picker reads over 401 codes)
  and the `golden` section (every WHO read of the frozen golden sets, 1,592
  rows). quick is 2,064 request lines, full 30,783. The runs of 2026-10-29
  and 2026-10-30 are backfilled in the same layout; the 2026-10-29 one must
  be read with the comparer of `0e2b603d1`. First `eval.sh quick` run: 472 of
  472, no mismatch.

## 2026-10-30

- **Collect and Collect Plus 0.3.18** (phone checks of 0.3.17, `digitva-9l5c`,
  `digitva-ljx2`, `digitva-v1e2`, `digitva-4j8h`; `docs/policy/field-data-collection.md`).
  **Questions:** delete is a red icon button and deleting or re-recording a
  recording, photo or file asks first; viewer actions (show, rotate, zoom) are
  icon buttons, and Camera, Choose image and Choose file carry icons. The
  medical certificate upload offers Camera and previews a saved image. Hindi
  choice labels no longer wrap early (Android mismeasured Devanagari in a
  flex row; the label now takes the row's remaining width). A recording stops
  and rewinds at its end instead of looping. **Standalone:** new interviews
  include the medical-record and death-summary photo questions (drafts keep
  their own set); the three tabs fit one row, rows show "Last edited" or
  "Completed" with the local time, and row buttons read Resume, Code and
  Revise. Completing an interview no longer shows "Something went wrong": an
  autosave racing Complete lost its guarded update and is now retried once.
  **Collect home:** the metric cards align their buttons, and Send now is
  disabled when there is nothing to send, on the home and in the Sync sheet.
  **Offline DORIS:** the standalone home starts the engine in the background
  when the Pending coding tab shows a record to code (a live engine answers at
  once and is not warmed again; one Android ended is restarted), and the
  coding screen shows a spinner with progress while DORIS starts.

- **Collect and Collect Plus 0.3.17.** **Standalone home** (`digitva-axim`,
  `digitva-31ci`; `docs/current-state/expo-client.md`,
  `docs/policy/field-data-collection.md`): records sit in In progress, Pending
  coding and Coded tabs with counts, each row titled by the deceased's name,
  age (the form's calculated age) and sex, with the UUID beneath; coded rows
  offer only Revise coding. The list re-reads on every return, which 0.3.16
  did not: a new draft or a just-finalized interview stayed hidden or "In
  progress" until Lock and unlock. Export, Back up, Restore and Enrol moved
  to Settings; the backup reminder opens Settings, Lock now stays on the
  home, and crash-leftover export files are still swept when the home opens.
  **DORIS picker** (`digitva-9cll.22.1`): Use, Build, Details, related chips,
  staging and OK hide the keyboard, so the coder sees the pick take effect.
  Found in the phone proof (`digitva-9cll.5`) and filed: finalize error after
  completion (`digitva-ljx2`), coding parity across web, Collect and Collect
  Plus (`digitva-9cll.22` and children), standalone direct coding
  (`digitva-9cll.23`), coded-case View and Revise (`digitva-9cll.24`).

- **Collect and Collect Plus 0.3.16** (version bump for the release that carries
  the standalone interview gate, the language menu, the picker badge fix and
  the VA cause bucket below). **Technical note for WHO** on offline ICD-11 and
  DORIS in Collect Plus: `docs/manuscript/who-technical-note-offline-icd11-doris.md`
  (draft).
- **Standalone interviews start only with a complete profile**
  (`digitva-0vz7`; policy `docs/policy/field-data-collection.md` interview
  start gate, `docs/policy/smartva-generation-policy.md`). Collect Plus
  standalone setup, Home and the form route refuse a new interview until
  interviewer name, age, sex, country and HIV/malaria levels are complete; the
  form prefills and locks Id10010/a/b and Id10002/Id10003 from the profile, so
  nothing blocks once an interview has started. An interview with no frozen
  SmartVA settings takes them from its own Id10002/Id10003 at completion.
  Drafts started before this keep opening as they were.
- **The 文A button opens a language menu** on Collect and Collect Plus,
  with the current language ticked, instead of switching on one tap; a stray
  tap no longer changes the language. **DORIS picker badges stay on one line**:
  on Android the badges' own wrapping box shrank to its widest pill and stacked
  "+ Build" over "J"; the pills now sit straight in the result's second line,
  which wraps. **Release process reference** in
  `docs/current-state/release-process.md` (server image, web export, APKs, Play
  bundle, engine, staging; pins, order, recipes).
- **VA cause bucket shown while coding, by the analytics rule** (`digitva-to74`;
  baseline `docs/policy/va-cause-definitions.md`, as built in
  `docs/current-state/doris-cod-workflow.md`). The web DORIS panel and Collect
  Plus show the bucket's section, `VA cause: <label> (<code>)` and the WHO
  definition when there is one. An unmapped code shows `VA cause: not mapped`,
  for information only; it never blocks submission. The COD snapshot, the
  `/for-icd` lookup and the offline pack (schema 2, 18,505 codes, with its
  `db_revision`) share one SQL helper. Before this change, 10 codes showed a
  different VA cause than analytics and 6,600 showed none. Collect Plus reads
  the pack in every mode; an online `/` cluster asks the server for WHO's
  causing condition. The snapshot view's SQL is unchanged byte for byte, so
  there is no migration. Old APKs keep working: the API keeps its old keys and
  still returns 404 for an unmapped code.

- **Only final ICD-11 codes reach a DORIS certificate** (`digitva-9cll.12`,
  policy `docs/policy/doris-cod-workflow.md`). An extension code alone or a
  category with children, including as a `/` cluster part, is refused at
  selection with `422 INVALID_SELECTION` on the server, the offline port and
  both pickers; WHO flags these only after Process (CoDEdit) or recodes them to
  `.Z` (DORIS). Both pickers show "Choose specific ▸" or an "Extension" marker
  in place of Use on such rows; the Collect Plus rows also gain a "Use" pill
  with a tick, "+ Build (required)" for mandatory stems, bold titles, and
  Clear after OK. The certificate editor puts Estimated age after the dates,
  as WHO's workspace does. Golden corpora approved by the owner and
  re-recorded (455 fixtures: 238 search, 44 postcoordination, 173 DORIS).
  Every check from search to final save is catalogued in
  `docs/current-state/doris-validation-checks.md`, with its known gaps (seven
  filed as beads). The phone now refuses a blank Part I line between causes
  with the web's words; it already refused, with other words.
- **Web interview: an empty locked question stays editable** (`digitva-k7m4`).
  A new web interview opened the interviewer name (Id10010) locked and empty;
  the draft store now keeps the pre-fill on first open, and the form engine
  (`vendor/who-va-2022`) locks a question only once it has a value. The server
  still restores the profile's value on save and submit.
- **`/app/doris-demo` reloads on the web** instead of returning 404: the route
  added with Try DORIS was missing from the Flask SPA allowlist.
- **Collect Plus codes completely offline, the way the web does** (epic
  `digitva-9cll`; design `.tasks/2026-10-29-android-offline-doris-parity.md`,
  as-built interface `docs/current-state/icd11-android-engine-interface.md`).
  The engine exposes one generic call (`digitva_icd11_call(op, json)`: search,
  codeinfo, entity, foundation entity, DORIS, CoDEdit) returning WHO REST JSON
  with bounded replies; the old fallback exports are gone (WP1, WP1b). The app
  ports the server's DORIS rules to TypeScript (`whoEngineApi`, `dorisTerminology`,
  `dorisCertificate`, `dorisProcessing`, `piiBoundary`) and routes every guidance
  call offline (`dorisGuidance`) (WP2, WP3). Collect Plus gets a React ICD-11
  picker (WP4; the website keeps its JS picker): flat result rows with J/K and
  postcoordination badges, Build with mandatory axes, details, hierarchy,
  related terms, a one-row footer and two panes on tablets. Golden sets recorded
  from `whoicd/icd-api:2.6.0` (456 fixtures, owner approval of the lists pending)
  replay exactly: search 238, codeinfo/selection 182, DORIS 173, guidance 485.
  On the emulator a postcoordinated `CA40.1Z/1D82` gives DORIS and CoDEdit
  results equal to the WHO container.
- **Try DORIS in Help** (WP6, `digitva-9cll.8`): Collect Plus on Android, also
  before sign-in, offline, nothing saved; WHO's six synthetic certificates or a
  blank one. Help before the PIN now offers nothing that needs an unlocked
  account (review finding: it could reach Sign out of a locked account).
- **Layout:** phones locked to portrait (`expo-screen-orientation`), tablets
  rotate; dragging any scroll view closes the keyboard (app and VA form); the
  certificate form's administrative fields no longer stretch or overlap,
  Estimated age follows the two dates, codes on a line and the Step 1 ⓘ sit
  inline.
- **Engine build on CI** (WP8, `digitva-9cll.10`): `build.sh` and
  `Bridge.csproj` build on Mac or Linux (the Mac rebuild reproduces library
  `8bfdc258…` and archive `d3fe3c3a…` byte for byte); the manual
  `icd11-engine-build.yml` workflow builds from WHO's image by digest, fails on
  `rd_gen.xml` drift, checks exports and 16 KB alignment, and uploads an
  artifact only. Not yet run on GitHub; engine release 2026.10.29.1 is pinned
  but not published (owner step).

## 2026-10-29

- **Collect and Collect Plus 0.3.15** published from `d8a3a9149` and pinned in
  `docker-compose.yml` (`android-v0.3.15`, `collect-plus-v0.3.15-plus.1`;
  checksums and signer verified), carrying the change below.
- **Collect shows only what the app and the account state allow** (owner rule
  2026-10-29, after the staging phone check; audit of every native screen).
  Plain Collect no longer mentions or offers offline coding: its ICD-11 / DORIS
  card says coding uses the server and needs a connection, and the "Local
  cases" chip and "Local coding" profile row appear only in Collect Plus.
  Project access, its refresh button, Send now (Settings and the Sync sheet) and
  "Profile and project access" appear only after the PIN unlocks an account, so
  Settings opened from the lock screen no longer offers buttons that answer "Not
  checked" or a generic error. A coder who cannot reach coding is told the real
  reason (unlock, sign in, accept terms, access blocked) instead of "coding is
  done on the web". Standalone accounts get their own wording for the ICD-11
  card, Help (no Sync or server lines) and PIN screens (a forgotten PIN cannot
  be recovered). Help hides the full-guide button without a server and its
  Settings shortcut on Settings. Hard-coded English labels moved to the string
  files; Hindi added for them and for the coding queue's `codingDoneOnServer`
  and `codingRefused_*` messages (owner review pending). Reaches phones with the
  next APK.
- **Web interview: consent no longer loops.** After a granted consent (or
  resuming a refused interview) the web interview reloaded its own address, which
  for a new interview names only the project and site, so each reload started a
  fresh draft and asked consent again (seen on staging, HP0001, 08:37 UTC; the
  orphaned drafts each hold a consent). Both reloads now go to `?draftId=`, the
  address "Resume interview" uses. A manual browser refresh during a new
  interview still starts another draft.
  Shipped in web release `expo-web-v2026.10.29.2` (from `a4d7bce83`), now
  pinned in `docker-compose.yml`.
- **Offline ICD-11 engine: phone parity kit and vendored bridge source.** On the
  SM-E146B, the engine shipped in Collect Plus 0.3.14 matched the official
  `whoicd/icd-api:2.6.0` container on all 20,010 certificates (10,000 new
  deterministic synthetic ones, our earlier 10,000-case suite and its 10
  erroneous cases), on 91 of 92 search texts (an empty text is refused over REST,
  answered in-process) and on all 57 code-info inputs, including postcoordinated
  and malformed ones. Phone DORIS median 3.5 ms, search 3.5 ms; start 20.9 s,
  peak 1,050 MB. The kit (`scripts/icd11-parity`) pins the engine and APK by
  SHA-256 and generates its inputs from hashes, so runs repeat byte for byte. The
  Android C# bridge, its project and reflection lists, and the NativeAOT build
  command now live in `mobile/digitva-collect/modules/digitva-icd11/engine-src`
  instead of only in `private/`.
- **Pinned Collect 0.3.14, Collect Plus 0.3.14 and web `expo-web-v2026.10.29.1`**
  in `docker-compose.yml` for the staging image (checksums verified after
  download; `docs/current-state/android-release-builds.md`). A pre-deploy audit
  of the server diff since staging's `cede1270c` found no break for phones on
  Collect 0.3.6 to 0.3.13.
- **Collect-based project defaults and consent notice defaults**
  (`digitva-7amd.25`, `.26`; owner decisions 2026-10-29). A new project
  defaults to Web Intake `direct` (migration `c7a3f9e1b5d2` changes only the
  column default; existing projects keep theirs) with the web-capture defaults
  and the equity questions on. A seeded or filled consent notice has no blank:
  identifiers are kept one year from the interview, then erased, and the
  de-identified answers permanently (consent settings default to 365 days,
  erase); a district line and a mentoring-institution line fall back to the
  health worker and the central team. The erasure job that makes the promise
  true is `digitva-7amd.27`. The paging query-count test no longer flakes:
  the parallel workers share one Redis cache (`digitva-hs7e.19`). The Collect
  Plus release fetches the SmartVA submodule and finds `sdkmanager` again. See
  `docs/policy/web-intake.md`, `docs/policy/respondent-consent-notice-draft.md`.
- **Phone acceptance fixes, Collect 0.3.14** (`digitva-7amd`, from the phone
  run on staging TST001: CHO interview, MO masked ICD-11 DORIS coding, district
  data manager). Phone: "Go" in Problems to fix no longer crashes the app (React
  Native 0.86 defines a global `HTMLElement`, so the form now detects DOM
  elements by their methods, `.1`); a timeline write no longer fails the next
  draft save with "Something went wrong / Not saved", and saves keep the draft
  timeline (`.3`); the interviewer name prefilled from the account passes the
  form's letters-and-spaces rule (`.9`); age is estimated from a birth month and
  year (`.11`, `docs/policy/digitva-who-form-overrides.md`); drafts show the
  deceased's name instead of "Untitled interview" (`.12`); Home counts
  interviews, with attached files noted apart (`.15`,
  `docs/policy/phone-attachments.md`); offline, the list says revisions need a
  connection (`.19`). Web coding: the queue no longer flips tabs in a loop, so
  My coded cases and Recode are reachable (`.2`); the image viewer's close
  button is visible and a zoomed image pans (`.5`); Save Step 1 stays on the
  cause-of-death section (`.6`); the selected cause is labelled and duplicate
  suggestion buttons and banners are gone (`.7`). Server: a revision keeps the
  interview's start (`start` and `Id10011`; `.4`,
  `docs/policy/interview-revisions.md`); the TST001 seed is ICD-11 with DORIS
  and presets HIV and malaria mortality Low on DH01 (`.8`, `.16`); data-manager
  counts say they are hourly, statistics wording is count-neutral, an all-zero
  Unrouted row is hidden, a single-root user opens on the units below it, and
  phone/web cases show no ODK status or "Edit in ODK" (`.14`, `.17`, `.18`,
  `docs/policy/area-dashboard.md`). Release builds keep the Hermes source map as
  a workflow artifact (`.10`). The admin Projects panel now says Web Intake
  also gates the Collect app (`.24`). Tests: app 3,350, form package 974,
  backend 7,042 passed, six skipped; `make check-web` passed.
- **Refused cases can be revisited** (`digitva-hs7e.15.2`): families often agree
  on a later contact, so a submitted refusal no longer holds a shared case; the
  case is `refused` and the team restarts it after fresh consent. Recording a
  new refusal clears teammates' open interviews once to refusal-only answers
  (files and saved versions included); repeat saves of that refusal and
  inherited case refusals clear only their own interview. Phone sync now uses
  the attempt's own consent, so a teammate's fresh grant is no longer re-cleared.
  Staging had no held cases to backfill. Full backend suite: 7,029 passed, six
  skipped. See `docs/policy/respondent-consent-notice-draft.md`.
- **Staging-safe TST001 seed** (`digitva-rlk6`): `flask seed test-project
  --staging --actor-email <admin>` creates no admin or project PI account
  (no testadmin, test.pi or SADEMO grant) and gives each new account a random,
  unrecorded password; dev mode is unchanged. See
  `docs/current-state/test-project-tst001.md`. Full backend suite: 7,032 passed.
- **Query-count diagnostic** (`digitva-hs7e.19`): the paging stats test prints
  the extra SQL statements if its counts differ; the assertion is unchanged.

## 2026-10-28

- **Final staging verification** (`digitva-hs7e.17`, `.18`): deployed
  `36c30e3f35c033216f46844ff64bbb8c71264c86` through the verified-backup wrapper
  after owner-approved image run `40690687725`. Public API reports compatibility
  1 and that exact build. Populated the hosted override only after variant-safe
  code was live; both public APK downloads matched size and SHA-256, the page
  shows both sizes, and older APKs remain. Migrations at head and services
  healthy. Verified S3 backup (see private/);
  rollback image `3147fc3a43b8db0e504bd1e8f029395e9a30dab0`. Four session test
  databases were dropped only after confirming idle. No Play submission.
- **Public APKs and matched deployment pins** (`digitva-hs7e.17`): published
  signed arm64 Collect 0.3.13 (67,927,662 bytes) and Collect Plus 0.3.13
  (141,184,458 bytes, prerelease). Fresh public downloads matched their build
  checksums. Pin both APKs and `expo-web-v2026.10.28.2`, whose tests/export/profile
  passed in run `40689771530` from source `9ea377d7b`. Server deployment and
  hosted override population are a separate verified step.
- **Server compatibility and separate APK downloads** (`digitva-hs7e.18`, `.17`):
  public API contract/deployed-build endpoint, manual Settings compatibility
  check scoped to the selected server, separate Collect/Plus update and download
  selection, and actual APK sizes on the download page. Unknown/offline checks
  preserve work. Owner explicitly authorized public Plus alongside Collect;
  written WHO redistribution confirmation remains pending. Local signed 0.3.13
  APKs passed identity/signature and 16 KB checks; normal was installed without
  clearing data. Current mobile: 232 suites/3,329 tests, types and web export pass.
  Backend: 7,015 passed, one non-reproduced query-count failure, six skipped;
  the entire 20-test paging file passed serial and two-worker reruns. Final
  release API tests: eight passed, ten subtests. No coding-list path changed;
  follow-up investigation retains the unexplained full-run failure.
- **Staging deployment** (`digitva-hs7e.17`): deployed server
  `3147fc3a43b8db0e504bd1e8f029395e9a30dab0` after the owner approved image run
  `40679243131`. Verified S3 database backup, migration `b4e7c2a9d6f3` at head,
  healthy app/WHO/DORIS services and public web manifest
  `expo-web-v2026.10.28.1`. Existing public Collect 0.3.10 APK and unrelated
  server settings were preserved. Rollback image: `c8b749f7b88a1a853dcd1e7e83d2070bb76624f4`.
- **Staging web input** (`digitva-hs7e.17`): pin the matched
  `expo-web-v2026.10.28.1` export from `efe8bd636`, verified against its app and
  WHO questionnaire checksums. Release run `40678407080` passed all 3,322 mobile
  tests, types and bundle gates. Android, SmartVA and server ICD image pins stay
  unchanged; server publication/deployment follows separately.
- **Matched web release input** (`digitva-hs7e.17`): fetch the pinned SmartVA
  source before mobile tests so generated symptom checks also work in a clean
  release checkout. No native engine artifact is added to the web release.
- **Bundled native coding** (`digitva-hs7e.3`, `.5`, `.12`, `.13`, `.13.1`):
  Plus includes SmartVA and WHO ICD-11/DORIS code/data in its installed package.
  SmartVA runs after valid local completion, fills missing/stale results on
  coding entry and retains manual regeneration. Frozen options and encrypted,
  answer/version-bound caches preserve provenance. Native libraries support
  16 KB pages; no runtime engine/data download is offered. Policy and runtime:
  `docs/policy/smartva-generation-policy.md`, `docs/current-state/expo-client.md`.
  SmartVA mobile-core source is pinned to `790af12` in the owner fork.
- **Device mode boundaries** (`digitva-hs7e.6`, `.7`, `.11`): explicit server,
  standalone and demo setup, manual password enrolment, project/profile access
  details and persistent mode banners. Standalone needs explicit logout from
  both server slots. Cross-server account-ID collisions fail closed before
  token/store use; serialized sign-in and refresh writes protect those bindings.
  ICD-11/DORIS coding starts disabled and can be enabled in Settings.
- **Consent refusal is a hard stop** (`digitva-hs7e.15`, `.15.1`, `.16`): either
  interview or data-processing refusal permits only broad deceased age/sex and
  essential audit metadata. Save, upload, attachment, identifier and bundle
  ingress enforce the same rule. Fresh-version resume prevents stale answers
  returning after a grant. Registration-only staff have a minimal offline-safe
  refusal receipt. Standalone English/Hindi notices are editable in Settings;
  recorded consent retains its wording. Submitted shared-refusal hold resolution
  remains open as `.15.2`. See `docs/policy/respondent-consent-notice-draft.md`.
- **Coding integrity and local history** (`digitva-hs7e.4.1`–`.4.5`): exact coding
  revision acknowledgements, durable refusal notices, allocation ownership under
  locks, scoped encrypted coded-list cache and bundled VA definitions/mappings.
  SmartVA batch processing rechecks refused/duplicate state under row locks.
- **Phone screens and notices** (`digitva-hs7e.8`–`.10`, `.14`): simpler setup and
  Settings text, actual phone date/time, bundled English/Hindi, offline software
  notices and corrected first-run safe area. The owner-approved screenshot
  allowance covers normal and Plus builds until `2026-11-25T08:12:11Z`.
- **Combined validation**: backend 7,013 passed, 6 skipped, 5,469 subtests;
  mobile 232 suites / 3,322 tests, TypeScript and web export passed. Default
  Rust 10 tests and mobile-core 8 tests passed. Local release APK installed on
  SM-E146B Android 15 and an Android 13 emulator; both passed offline engine
  checks with expected synthetic results. APK 141,185,658 bytes, target API 36,
  all 33 native libraries 16 KB aligned. Phone SmartVA scored the three age
  groups in 245/34/28 ms; DORIS returned expected BA41.Z. These are functional
  checks, not clinical validation. No staging/store publication; remaining
  physical acceptance, signing and WHO/Hindi clearance are in `handoff.md`.

- **Account deletion** (`digitva-et16`, `digitva-kdba`): demo users confirm
  their password to delete their own account on the phone or website; staff
  file a request, reviewed and marked handled on the admin Users page.
  Security/sign-in audit records are retained. New endpoints and additive
  migration `b4e7c2a9d6f3` preserve existing APK contracts.
- **Google Play bundle preparation** (`digitva-6o4b`): Play builds hide hosted
  APK updates, use a higher versionCode and a manual signed AAB artifact
  workflow. This does not publish to Google Play or deploy a server.
- **AI project/site matching** (`digitva-g72d`): the planner receives only
  authorized project/site IDs and names so it can use exact identifiers.
  Organization-unit metadata is excluded from this change.
- **Unified app workflow** (`digitva-6rxf`): shared local profile and local/online
  case navigation, with online coding in the app. Offline coding requires
  self-coding and actual coder access in the same project. Engine startup is
  deferred. Upload/editor leases, exact receipts and snapshot checks retain
  work through retries and concurrent edits.
- **Device controls** (`digitva-65m5`): three live devices per account without
  silent eviction; self, admin and scoped data managers can decommission an
  account/device pair while preserving encrypted unsent work.
- **First-party diagnostics and timelines** (`digitva-yv2n`): enabled minimal
  daily hardware/use/error aggregates, Settings off switch, own-server analytics
  API, 90-day retention and small-cell suppression. Interview/coding timelines
  stay in authorized row-level submission metadata. Native submissions save
  locally before background upload with timeouts.
- **Emulator development** (`digitva-a770`): Plus 0.3.12 debug APK installed on
  arm64 emulator; HMR verified without restarting the app. Helper script keeps
  existing app data and uses Metro port 8082. Releases retain Play AAB and APK
  paths; release/privacy review information is prepared without publication.
- **Worktree reconciliation** (`digitva-vks8`): all seven old worktree directories
  retired; branch refs and verified private source archives/older phonefix APKs
  retained (596 MB). Only the active main checkout remains.
- **Validation** (`1daa556f9`): full backend 6,750 passed, 6 skipped, 5,401 subtests with
  two workers; mobile 207 suites / 3,025 tests and TypeScript passed; real
  emulator HMR and normal pre-commit web export verified. The four-worker
  migration run exceeded PostgreSQL's
  1 GB limit; resource follow-up is `digitva-07lz`. Final audit found no
  material issues after fixes. Final bounded telemetry-reader/logger regression:
  25 tests / 3 subtests passed; diagnostics payloads are not parsed by the request
  logger. Large-backlog paging follow-up: `digitva-uf9j`.

## 2026-10-27

- **Public demo live** at https://digitvademo.causeofdeathindia.com (image
  `c8b749f7b`): own database, S3 user on `demo/`, Let's Encrypt on the proxy.
  First start needed three fixes: the demo compose sets the PII key path
  (`4d1cb7a2e`), the image ships the migration seed folders (`2c11c6365`), and
  the demo mounts `docs/` read-only for boot-time reference data (`9b8c33351`).
  Headers and titles carry `SITE_ENV_LABEL` (DEMO on the demo; set STAGING on
  staging if wanted); the Expo app shows a DEMO badge and title from the
  server origin, and its compiled demo host is now `digitvademo`.
- **Expo web export pinned to `expo-web-v2026.10.27.1`** (from `d011406a7`);
  the image had carried the 25 October export, so staging's `/app/` still
  lacks today's web changes until its next deploy.

- **Staging deployed** at `17e43e4d8` (migration head `f3d9b5c7a2e4`):
  public pages, contact form, AI questions and the rest of the day's set.
  The first attempt failed health checks: the app's `.venv` named volume
  still held the 25 October dependencies (no `pglast`). Fixed forward by
  removing the volume; `scripts/deploy-server.sh` now drops it on every
  deploy. Vertex AI checked from the staging app: `gemini-3.5-flash` in
  `asia-south1` answers through a dedicated service account
  (`digitva-vertex`); `gemini-3.5-flash-lite` returns 429 (no quota yet).
  A Gemini client bug ("client has been closed") is fixed with a
  regression test.

- **Contact us form** (`digitva-gyfj.1`): name, email, topic (general,
  consent, deletion, technical), message. Animal slide-to-slot puzzle with
  the target kept server side, plus the existing proof-of-work check, a
  honeypot and rate limits (per IP, and per inbox with plus-tags and Gmail
  dots folded). Double opt-in: the message waits 24 h in the cache and is
  emailed to `PUBLIC_CONTACT_EMAIL` only after the sender confirms by POST
  from the emailed link; the link carries only a token. The form shows only
  when that address and outgoing mail are configured. Mail logs now mask
  recipients for every email. Security review: no high findings; the
  low ones are fixed or recorded in the policy.
- **APK builds** of `60aef7ee8` (build only, not published): Collect and
  Collect Plus both succeeded.

- **Staging-safe release** (`digitva-weiq`, `digitva-g67f`):
  - The AI questions migration `a9e4c7f2b3d6` no longer needs a superuser.
    Without the privileges it creates the tables, skips the reader role and
    function, and the feature answers 503 `not_configured` until a superuser
    runs `deploy/sql/ai_reader_setup.sql`. Staging's `digitva_app` is not a
    superuser, so the old form would have kept `boot.sh` retrying the upgrade
    and the app down.
  - Maintenance page on the ingress (`deploy/maintenance/`): shown
    automatically on 502/503/504 while the app restarts, and switched on by
    `scripts/deploy-server.sh` for the pull and migrations. API paths get
    JSON 503 `maintenance` with `Retry-After`, which phones treat as transient.
  - Upgrade audit against staging (commit `d7f8ac86`, APK 0.3.10): no data
    loss path. Owner accepted that project-scope grants on tree projects see
    masked PII under the three-tier rule.
- **Owner answers to the Collect Plus defaults** (`digitva-5bzf` notes):
  profile org code may name any level (`.13`, server already routed it);
  enrolled Plus phones get an encrypted backup of unsent work, no CSV
  (`.14`); sign-in QR needs an interviewer or death-reporter grant again
  (`.15`, reverses S8).
- **Public pages** (`digitva-gyfj`, draft pending legal review): `/privacy`
  with a Consent section, `/contact` (Contact us), `/data-requests` (Consent
  and data requests), linked from every footer; organisation details from
  `PUBLIC_*` config. Policy `docs/policy/public-privacy-and-data-requests.md`.
- `AGENTS.md`: staging deploy rules and the web-bundle boundary.

- **KPI refresh: every KPI computed live from workflow events**
  (`digitva-0hul`, `digitva-r5s0`):
  - **Policy:** `docs/policy/kpis.md` rewritten as 18 core panels out of 35
    registered (16 merged, 1 retired), grouped by results-chain stage, with
    analytic views.
  - **Source of truth:** stored daily aggregates are no longer read.
    `bucket_flow_by_day` replays workflow events to end of day in the
    viewer's timezone. `kpi_tasks`, `flask kpi` and the recompute hooks are
    deleted; the table stays.
  - **Bugs fixed:** grid total showing 0; a time-to-code fan-out with
    negative durations; case-sensitive language matching (English coders
    went from 0 to 97); the recode window hard-coded at 24 h; blocked forms
    counting coded cases; the training project leaking to unit data
    managers; deactivated coders counted as available.
  - **New KPIs:** O-UNK, D-QG-09 at WHO bucket level, EQ-01, EQ-02,
    AD-FCOD, AD-COV, D-WF-02 (outcome, equity and critical path).
  - **Registry:** `app/data/kpi_registry.json` with a loader, a drift test,
    the help page rendered from it, a `kpi` search kind and 9 catalog
    entries.
  - **Review fixes:** equity XLSForm spec, chart filters, burndown timezone,
    CSV guard, temp-file sweep, admin booleans.
- **Bug fixes:**
  - `digitva-fvbc`: a dead session gets 401 before CSRF; the client pauses
    autosave and shows a sign-in prompt.
  - `digitva-x928`: no session save on unmodified API GETs.
  - `digitva-783d`: SmartVA export header order is deterministic.
  - `digitva-mubf`: the COD report and snapshot use the same mapping rows.
  - `digitva-8dzk`: `allocation_exists` answers 409.
  - `digitva-p6fs.27`: advertised and downloadable translations agree.
  - `digitva-fb5` (partly): label-code audit and fix CLI; 16 rows still
    need a speaker.
  - `digitva-46xk`, `digitva-jish`, `digitva-wh4w`: Collect revise layout,
    stuck uploads and low-end performance.
  - `digitva-owbz` (partly); `digitva-e1t9` race fix plus retry (still open).
  - `digitva-ke83.8`: the corpus parity test now compares real values;
    `digitva-ke83.7` was already fixed.
  - `digitva-l945`, `digitva-yeg3.26`: DM cards equal lists; `org_unit`,
    `visit_note` and date-of-death filters; pending is 6 states; org-unit
    picker.
- **Collect Plus standalone** (epic `digitva-5bzf`; slices S0 to S8):
  - S0 policy baseline; S1 equity layer (migration `b4f8d2e6a1c3`); S2
    offline allowability pack; S3 device UUID binding (`c7a3e9d1f5b8`); S4
    standalone onboarding; S6 export and passphrase-encrypted backup; S7
    bundled consent; S8 coder sign-in QR; S5a server import
    (`f3d9b5c7a2e4`).
  - New web-bundle guard test keeps native-only code out of the web export.
  - S5b app push after enrolment (`digitva-5bzf.7`): a separate push queue
    from the standalone store; a record is deleted only after the server
    acknowledges it; coding whose answers changed is not sent. Deleting a
    sent draft now removes its offline-coding row for every account. Audio
    on tree projects can stall at the file step until the draft endpoint
    accepts no unit. Tested with a mocked network only.
- **More policies recorded:** Collect correction loop (`digitva-ydnl`),
  interview support and its edge model (`digitva-fixy`, `.1`), EAVA and
  InterVA5 (`digitva-13gs`), document vision-language model
  (`digitva-sxg9.1`); the earlier narrative AI, geography, equity, DHS,
  BYOK, `digitva-lep4` and DuckDB entries are below.
- **AI questions for data managers** (`digitva-qwvt`, `digitva-qwvt.1`):
  - **Asking:** data managers and admins ask in plain language at
    `/data-management/ai-questions`. Claude Sonnet (default) or Gemini,
    chosen per question from the enabled providers, writes SQL over
    per-request temp tables built with the caller's scope. The provider
    never sees result rows (owner decision: aggregates only,
    `docs/policy/ai-analytics-questions.md`).
  - **What questions can read:**
    - `ai_cube`: case counts with language, org-unit names, consent mode
      and final-saved week;
    - `ai_org_levels`;
    - `ai_staff`: staff counts, with no names;
    - `ai_coder`: named coder results, for data managers and admins only.
  - **How answers come back:** comparative where possible, with a peer
    reference line. Questions needing data DigitVA does not hold get "This
    data is not captured in DigitVA: …" and run no SQL.
  - **How the SQL runs:** through `digitva_ai_run`, a SECURITY DEFINER
    function owned by `digitva_ai_reader` (migration `a9e4c7f2b3d6`), after
    a pglast allowlist check. Time, memory, temp files, output and joins
    are capped, and advisory locks are released after each run. `SET ROLE`
    alone was rejected because the reader could switch back to the session
    user.
  - **Without the model:** 12 built-in reports, 94 catalog questions and
    saved queries run with no model call or quota.
  - **Search:** Typesense (192 MB, internal only) gives typo-tolerant search
    over catalog questions, the user's saved queries, role-filtered help
    pages and VA definitions, with an in-process fallback.
  - **Live test:** checked live with Claude on dev. Prompt caching is
    working, at about 0.5 cents a question.
  - **Not yet:** not deployed (staging freeze).
- **Policies recorded, built later** (owner 2026-10-27):
  - narrative AI on a local workstation, with PII detection and
    de-identification (`digitva-sxg9`, `docs/policy/narrative-ai-processing.md`);
  - consent item 7 and purpose `narrative_automated_processing`, added to
    the default consent seed (English and Hindi; legal review pending);
  - country-neutral geography codes, rural/urban area type, facility ids
    and boundary-pack maps (`digitva-v1oi`);
  - an `equity` form extension with DHS-aligned choices (`digitva-r9lk`);
  - DHS Program data links (`digitva-1835`);
  - per-project AI keys stored with the post-quantum envelope
    (`digitva-6383`);
  - ODK credentials moved off Fernet to the post-quantum envelope
    (`digitva-lep4`);
  - a DuckDB store for all reports, in the next version (`digitva-2476`).

- **ICD-10 annex-only vs ICD-11 widened, recorded as a decision**
  (`digitva-7pl2`): ICD-10 projects have no DORIS, so the WHO annex list stays
  their check that a final is a WHO VA cause code; ICD-11 is wider because
  DORIS may return any real cause. Age tables are DigitVA decisions (WHO
  publishes sex lists only); ICD-10 keeps refusing age conflicts. Docs only.

- **ICD-11 allowability follows WHO** (`digitva-kmm2`, `digitva-443q`,
  `digitva-oh7j`, `digitva-xmpx`): chapter 22 injury-nature codes are no
  longer a final COD and `KD3B.Z` is selectable again (migration
  `b8d4f2a6c1e9`, which also drops the "Draft: " note prefix). A `/`
  cluster's allowability, VA cause, training report and definition use the
  causing condition WHO codeinfo names (`FB80.B/2F9Z` counts as `2F9Z`);
  migration `c5e8a2f4b7d1` rebuilds the COD snapshot and detail views so
  reports follow it. Sex conflicts still refuse; age conflicts at the final
  and the masked DORIS Step 1 ask for confirmation, recorded in
  `icd11_provenance` with DORIS's plausibility warning. The picker offers
  "Causing condition not known" on a required causing-condition axis.
  Station rejections stay `final_blocked`. Also: the reviewer page's own
  saves, the DORIS editor flag and definition lookup, and two React Native
  Web warnings (Notes tab text node, `textDecoration`). Full suite 6,392
  passed (one old test updated to the new rule); mobile jest 2,767; code and
  security reviews; checked on dev with a 3-year-old training case.

## 2026-10-26

- **ICD-11 allowability decisions recorded** (`digitva-oh7j`, `digitva-xmpx`;
  follow-ups `digitva-kmm2`, `digitva-443q`, `digitva-7pl2`): the selection
  principles separate allowability, VA cause mapping and expression building,
  each with its basis. Owner decisions, not yet implemented: sex conflicts
  block and age conflicts warn for the final COD (DORIS only warns on both;
  WHO has no age table), and a required-axis stem may stand alone when the
  causing condition is not known (WHO RG 2.7.2.1). Review found chapter 22
  accepted as a final COD and `KD3B.Z` refused, against WHO; dev holds no
  such finals. Docs and beads only.

- **ICD-11 axes load when WHO lists an uncoded window root** (`digitva-cth7`):
  `_axes` now skips scale roots with no code and no children (WHO "window"
  entities such as FB80.B's "Neoplasms of the musculoskeletal system") instead
  of failing the whole axis panel with "WHO ICD-11 guidance is unavailable";
  they stay in the axis search scope. New
  `docs/policy/icd11-code-selection-principles.md` grounds the code, axis,
  extension, first-stem and allowability rules in the WHO ICD-11 Reference
  Guide and marks each DigitVA narrowing with its owner decision. The
  `/app/` reload allowlist gains Collect Plus's `offline-coding` and
  `offline-profile` routes (full suite had failed on them after `e59273d7e`).
  `docs/policy/icd11-local-api-runtime.md`
  `docs/policy/icd11-local-api-runtime.md` records WHO's reply on offline use
  (not written permission; servers stay on the official image). Full suite:
  6,356 passed, 1 failed (the allowlist, fixed and rerun: 3 passed).

- **Collect Plus pure offline coding** (`digitva-zjqq`): entirely offline mode
  for the Plus variant — install without a server, record interviews, and code
  them via the on-device DORIS engine. Local device identity minted at first
  run and an offline coder/facility profile (including the SmartVA
  HIV/malaria inputs) captured in Settings; coding saves to a new encrypted
  `offline_coding` table with device/profile provenance. Nothing syncs while
  unenrolled and no masking applies (collector and coder are the same person);
  enrolled sync with org-match routing is `digitva-tb0j`, and the server does
  not re-run DORIS on offline results. Mobile jest 185 suites / 2,760 tests
  and `make check-web` pass (screens are platform-split after the new routes
  briefly broke the web export via expo-sqlite).

- **Three-Tier PII boundary hardening and security audit remediation**
  (`digitva-2yo5`, `digitva-0v8f`, `digitva-9qoq`): enforce strict Tier 1 and
  Tier 2 Non-PII redaction in `ResolvedGrants.is_pii_grant` and
  `pii_visible_user_ids` (removing the `collaborator_pii`/`interviewer` early
  short-circuit on organization-tree projects), remove `collaborator_pii` from
  `MENTOR_ROLES` and `project_mentoring_overview`, and prevent Mentoring
  Institute `site_pi` unit grants from expanding via `ResolvedGrants.oversees`
  into Tier 3 `data_manager`/`interview_supervisor` powers. Remediate the
  `run-1` security audit findings: reject incapable worker `home_cadre_id`
  substitutions and enforce active-user, active-pair, and mentor-grant guards
  in `bulk_apply_project_users_grid`; cap offline station `bundle_seq` gaps
  against `MAX_BUNDLE_SEQ_GAP` (`10000`) before `generate_series`; scope
  `project_mentoring_overview` scientist PII to project-linked institutes;
  enforce `SUBMISSION_MAX_BYTES` and `check_device_answers` on `save_draft` and
  `submit_draft`; enforce `training_scope` isolation across intake attachment,
  prefill-policy, coding, and DORIS clinical routes; return trimmed
  `_identifier_reply` on `PATCH /api/v1/intake/deaths/<death_id>` and gate
  `case_prefill` on `interviewer_reaches`; and require manageable-user scope and
  unit-writer contact redaction in `PUT /data-management/api/users/<id>`. Full
  pytest suite 6,356 passed.

- **Three-tier Inside vs Outside health-system PII boundary, 7-level hierarchy,
  and parent-unit deactivation choice** (`digitva-ewa5`): codify and enforce the
  three-tier PII boundary on organization-tree projects across
  `docs/policy/access-control-model.md`, `docs/policy/district-reference-model.md`,
  `docs/policy/organization-model.md`, `docs/policy/case-list-views.md`, and
  `docs/current-state/health-system-organization-model.md` — Tier 1 (Project
  level: `project_pi`, `data_manager@project`, and project-scoped coding/viewer
  roles) and Tier 2 (Mentoring Institute lead and scientists) sit outside the
  health system and are Non-PII (blinded), while Tier 3 (Health-system unit
  grants at `org_unit` scope for non-mentoring-institute staff, including
  `In-charge`, unit `data_manager`, `interview_supervisor`, `interviewer`, and
  in-system doctors) is PII across within-tree and cross-tree scope, with
  exceptional PII granted via `data_manager` at the attached District unit.
  Expand `DEFAULT_LEVEL_TEMPLATE` to 7 levels (`state` optional at depth 1 above
  `district`, `taluka`, `chc`, `phc`, `subcentre`, `village`) with optional-root
  depth handling across `organization_service`, `mentor_institute_service`, and
  `/api/v1/organization/<project_id>/units`. Require an explicit operator choice
  (`reparent_children_to_org_unit_id` with subtree `ltree` path rewrite or
  `cascade_deactivate_children=True`) when deactivating a unit that has active
  child units, add level-change and optional-to-required tree-integrity guards,
  and surface the Three-Tier PII banner, `In-charge` terminology, and deactivation
  modal in `organization.html`, `project_setup.html`, and `access_grants.html`.
  Full pytest suite 6,353 passed.

## 2026-10-25

- **Training interview collection parity and consent panel layout**
  (`digitva-eiym`): reuse `CollectionPanel` on `/training/interview` when the
  participant holds the `interviewer` role so training matches real project
  collection (`Report a death`, `Direct VA interview`, refresh control, and
  `My interviews (N)` | `Reported deaths (M)` tabs routing to
  `/training/reporting` and `/training/interview/form`), scope
  `getIntakeContext`, `getDrafts`, and `getSubmittedRevisions` automatically
  when `csrf.training` is set, and deduplicate `org_units` in
  `interviewer_context` when a participant holds both `interviewer` and
  `death_reporter` on the same unit. Redesign `RespondentConsentPanel` and
  `StationConsentPanel` with a bordered notice box, readable language buttons
  (`English`, `हिन्दी`), `Select all` / `Clear all`, and left-aligned
  `ConsentCheckboxRow` items with required/optional pills. Jest 180/2713,
  `make check-web`, and training pytest 111 passed.

- **Interview welcome card, live case summary strip, and TRN01 DPDP consent**
  (`digitva-ydgv`, `digitva-idvp`): render the project welcome note (`Before
  you begin` / `intake_note` when `intake_screen` is enabled) before mounting
  the questionnaire on new Expo web and native phone drafts, and keep
  `ServerDraftStore.load()` pin-only writes from prematurely stamping
  `initialData` or `current_section` onto unstarted server drafts. Render the
  `Case id <unique_id> · <unit or project/site>`, save state (`Saved HH:MM:SS
  (N sections)` / `Not saved yet`), and live `Name / DOD / Age / Sex` summary
  strip on Expo web `InterviewScreen` for both direct and registered-death
  interviews. Configure `TRN01` (`setup_training_project`) to use the standard
  welcome default (`web_intake_intake_note = NULL`) and require respondent DPDP
  consent using the seeded English and Hindi draft notices pending legal review
  while preserving existing notices, retention, contacts, and single-stage
  settings (`docs/policy/training-demo-project.md`). Jest 180/2711,
  `make check-web`, and full pytest 6346 passed.

- **Published matched web release** (`digitva-9f8n`):
  `expo-web-v2026.10.25.2` from `1892f085d`, publication run40200511607.
  WHO/app builds and publish passed; both downloaded archive checksums, matching
  source/component metadata and strict web profile verified. Compose pins and
  staging remain unchanged; server image/deployment are separate steps.

- **Web acceptance and deployment handoff** (`digitva-3yaw`; implementation
  `3eaaf3b0c`): record measured performance, recovery checks and remaining vendor
  test limitations. Document matched WHO/app publishing, verified app pins,
  protected server-image build, SSM deployment and rollback. Close completed
  `digitva-k2s1`, `digitva-k2s1.1` and `digitva-bc56`; retain queued work in the
  rewritten handoff. No release publication or deployment during closeout.

- **Matched WHO and DigitVA builds** (`digitva-k2s1.1`, `digitva-k2s1`,
  `digitva-bc56`): build WHO as a verified package artifact before the app job,
  record its version/commit/hashes in the asset manifest, and publish both as one
  matched release. Preserve the complete web archive hosting contract. Correct
  Metro's web-control adapter resolution so native WHO code stays out of startup;
  local Docker export passes the strict gate (about 30% less initial gzip JS).
  Direct interview links return to their explicit training/collection list after
  saving. App Jest180/2706, typecheck, Node33 and artifact round trip passed;
  paired CI40198746587 passed; both downloaded artifacts and the final strict
  bundle profile verified. Three-trial poor-network home startup improved
  6.269 to 4.990 s; the owner accepted 1.492 s slower cold direct interviews.
  WHO download retry and offline-save/reconnect/reload passed in Chrome.
  See docs/current-state/expo-connectivity-profile.md. No staging deployment.

- **WHO preloaded web package entry** (`digitva-k2s1`): add an explicit
  `/web/preloaded` namespace using the canonical instrument and shared renderer.
  Preserve ordinary WHO root/web/native loading and exports. CI40191960858
  correctly rejected the first split because its nested instrument import put
  the form JSON into initial common code; keep that placement gate enforced.

- **WHO interview loading and training routes** (`digitva-k2s1`, `digitva-bc56`):
  isolate the WHO core and renderer behind one asynchronous browser boundary,
  keep coding/registration controls lightweight, and warm only verified public
  interview assets after eligible login. Add CI checks for all initial scripts
  and canonical instrument placement. Keep training flows under
  `/training/interview`, `/training/coding`, `/training/reporting` and
  `/training/reviewing`, with legacy redirects and consistent scoped API reads,
  saves and configuration. Jest180/2705, typecheck, Node18 and backend519/125
  subtests passed; live HMR training form opened and saved. CI-only production
  export and connectivity acceptance follow this commit; no staging deploy.

- **Web startup and local navigation** (`a14f6fa24`; `digitva-grmg`, `digitva-cklz`): paint
  the saved/system theme before React starts and keep navigation/loading status
  visible while deferred screens load. Route the local HMR legacy home links
  `/vaindex` and `/index` to Flask so Admin's logo returns to the app. CI export
  `40185993778` passed; final archive startup HTML and SHA-256 verified.

- **Web coding recovery and delivery** (`b133babc1`; `digitva-akbt`, `digitva-k2s1`,
  `digitva-55zu`, `digitva-dmcl`, `digitva-26h6`): recover permitted COD fields,
  remarks and pending notes after reload; reset to interview prefill; show VA
  references inline and refresh SmartVA independently of its drawer. Add opt-in
  Docker HMR, deferred interviewer loading and release-versioned public-asset
  caches. Non-publishing CI export `40185207054` passed; connectivity profiling
  remains open. This code change does not deploy a new staging version.

- **Shared SSM helper** (`digitva-gxvx`): move to `scripts/ssm.sh` so deployment
  and load-test watchdog commands use the same helper outside the load-test folder.
- **Web parity release** (`digitva-pjc8`): publish and pin
  `expo-web-v2026.10.25.1` (CI run `40160961967`, source `3ad5cefdb`), so the
  next server image includes the DORIS parity fixes; archive checksum verified
  against the published checksum asset and GitHub asset digest.
- **Digitvav3 parity deployment** (`digitva-pjc8`; image `d7f8ac86e`, CI
  `40161375783`): verified database backup before SSM deployment, healthy
  services, migration head unchanged, live web entry matches the release bytes,
  hosted APK 0.3.10 preserved. Reusable Mac wrapper `scripts/deploy-staging.sh`
  replaces the scratchpad procedure; usage in the split deployment runbook.
  Independent review and nine shell checks passed; command dispatch keeps child
  processes from consuming the script source through standard input.
- **Builds only on GitHub Actions** (`a57176256`, `16bf80760`, `775da2c0e`): new
  `expo-web-release.yml` and `collect-plus-release.yml`; the ICD-11 engine bundle is the
  public release `icd11-engine-v2026.10.25.1` (`scripts/package-icd11-engine.sh`,
  `scripts/publish-icd11-engine.sh`). Both workflows passed a non-publishing run.
- **Collect Plus "WHO files" and engine hardening** (`digitva-hs7e`; `cf44110b2`,
  `a5c69a71f`): first-setup / missing-file / "Update WHO files" download rule, setup
  record of real WHO file changes, size check with restore from shipped copies,
  priority worker in `:icd11`, progress events, bundled libssl
  (`io.github.ronickg:openssl:3.3.2-1`), atomic writes, Gradle heap via the config plugin.
- **Collect Plus icon** (`f6c5aa3cf`): the DigitVA icon with a "+" badge, plus build only.
- **DORIS parity, Expo coding screen** (`digitva-gfx8`; merge of the gfx8 branch,
  `5afb21ef1`): 422 field errors shown, half-entered interval blocks Process, UCOD
  titles and WHO notes persisted with the saved result, reports behind Details, empty
  Part II dropped, sex 9 "Unknown"; station bundles pass the plain envelope again.
- **DORIS parity, public demo** (`digitva-4m61`; `8e2219a8c`, `1a5744173`,
  `913089896`): "rejected" shows WHO's reason, compact result card, WHO title as
  condition text, 503 shown as unavailable, strict selection check, 8 conditions per
  line, soft warnings, shared result rows.
- **DORIS engine check** (no code change): a third-party 10,010-case DorisEngine 1.2.1
  reference suite matched our server's DORIS (`whoicd/icd-api:2.6.0`, engine 1.1.176)
  on cause, URI, rejection, report and errors for every case. Owner: stay on 1.1.176
  until WHO ships 1.2.1 in ICD-API.

## 2026-10-24 (late)

- **Collect Plus phase A** (`digitva-hs7e`; `18215a8aa`, `ca3a0e64e`, `85f08b5b4`):
  `APP_VARIANT=plus` build with the offline ICD-11/DORIS engine (our ICD-API 2.6.0
  NativeAOT bridge) in a bound `:icd11` service, background warm-up, engine check
  screen, profileable release, Perfetto trace sections; `scripts/android-profile.sh`,
  `scripts/android-trace.sh`. On the SM-E146B: ready about 20 s after launch, search
  35-220 ms, DORIS 7-180 ms, `:icd11` about 530 MB steady.
- **Phone app 0.3.10 offline gate** (`digitva-5u65`, `2aef46bb3`): no server calls while
  the phone has no network; one sync on reconnect. Hosted on staging as a local upload.
- **Coding screen fixes** (web `expo-web-v2026.10.24.10`, deployed at `73561675a`):
  notes panel renders above the header with a Close button, compact SmartVA and DORIS
  cards, associated VA code and case definition under the chosen cause.

## 2026-10-24

- **Death not before birth** (`digitva-08bj`): the year of death `Id10024` cannot be before the year of birth (`Id10021`, `dob_month_year` or `dob_year`; the same year is valid), and the exact death date `Id10023_b` cannot be before a partial birth date (`Id10023_a` already had the check). Definition version `2026081401-7ee547b8e7`; policy in `docs/policy/digitva-who-form-overrides.md`.
- **Native Statistics and Data management screens in the Expo web app** (`digitva-jv14`, `digitva-3f72`): `/statistics` replaces the Flask `/area/` hop (per-unit bars, drill-down, period, causes, staff view; `/area/` redirects; shown to every grant holder), and `/data` holds the data manager Overview (11 counts, URL-driven filters and sort, upstream-change review, panels, exports) and Causes tabs. Pipeline tab follows (`digitva-mmj8`). Design and inventory: `.tasks/2026-10-24-expo-dashboards-dm-mentor-district.md`; policy `docs/policy/area-dashboard.md`, `docs/policy/data-manager-workflow.md`.
- **Data manager API fixes** (`digitva-10fd`, `digitva-208a`, `digitva-4xpd`, `digitva-i347`, `digitva-ujbi`, `digitva-d92d`): redacted viewers cannot sort by coder; bad dates, schemes and day counts are 400 not 500; list rows carry `has_smartva_failed`; admin reaches the list, counts, exports and sync APIs; sync runs filter by scope before the 25-row cap; sync POSTs are rate limited; empty dates sort last; the gender filter ignores case; the area cause rows carry `suppressed`.
- **Address hints on free-text place questions** (`digitva-xrqv`): `Id10054`, `Id10055`, `Id10057`, `Id10072` gain an en + hi hint saying an address or place name is wanted, not a category. Definition version `2026081401-5a091ba784`; policy `docs/policy/digitva-who-form-overrides.md`.
- **Date of registration check** (`digitva-y5te`): `Id10071` cannot be in the future or before the date of death (year only when the day is unknown). Definition version `2026081401-0e105c1d52`; policy in `docs/policy/digitva-who-form-overrides.md`.
- **Phone app 0.3.3** (`3c2131d03`): release of everything below. CI run
  `android-v0.3.3` awaits approval; until it is pinned, staging serves a
  locally built 0.3.3 (`docs/current-state/android-release-builds.md`).
- **Consent chip and delete a never-sent draft** (`digitva-wy90`, `0a32821c0`):
  the interview shows its consent decision and lets the interviewer change it;
  an unsent draft can be deleted. The previous decision is not kept: the
  server rejects `supersedes` for unsent consents, so only the latest decision
  is sent.
- **Demo purge and station fixture** (`1f7289d3f`): the demo purge covers
  `auth_sign_in_tokens`; the station fixture is regenerated; the UI string
  source check is named once.
- **Celery beat crash loop fixed** (`44bfe72be`): a circular import of the UI
  string service crash-looped beat on staging between the first pull-only
  deploy and this fix.
- **Android `android-v0.3.2` hosted on servers** (`ec1b2d34f`): CI-built APK
  pinned in `x-release-pins`; staging deployed at `ec1b2d34f`.
- **Screenshots allowed in release APKs until 2026-10-30** (`a68e92a2d`,
  `digitva-om65`): `EXPO_PUBLIC_ALLOW_SCREENSHOTS_UNTIL`; remove afterwards.
- **Expo web `expo-web-v2026.10.24.2` to `.4`** (`.4` from `b907cd7d5`,
  pinned in `1b3760ae4`, `073490e15`, `1a429aeab`): the pins for the changes
  below. `.1` was never used.
- **Form colours follow the app theme** (`digitva-klzc`, `f273c99c7`): a
  `FormTheme` prop replaces the engine's hard-coded greens.
- **Form usability pass** (`digitva-e49e`, `digitva-man7`, `digitva-12ks`,
  `digitva-v5zz`, `digitva-kkdb` step 1, `92da1f8e7`): a problems popup whose
  rows jump to each field (Go), age assists, narration language taken from the
  script, a compact footer, a year control, safe insets, a revision reason and
  a dictation tip.
- **In-app confirm dialog and submit banner** (`digitva-8ehe`, `digitva-0d3a`,
  `00da8d2a2`): releases are confirmed in an app dialog, web submits in a
  banner, instead of the browser's.
- **Interviewer FAQ and daily update check** (`digitva-zgl2`, `digitva-2vrs`,
  `a9bfd29fe`, `c77dba3e6`): the Help sheet carries the FAQ; the phone checks
  once a day for a newer APK and offers it only when its link is https.
  `c502a2bc0`: the server tells the phone which APK version it offers.
- **Attachments in phone interviews** (`3a19c7aad`, `061360ca4`,
  `50cafaf56`): audio recording, photos and PDFs; interviews started without a
  case can carry them; narrative recordings pause and resume.
- **Phone clock check** (`digitva-ltqg`, `57adf7bbc`, `05d3b3a7e`): the server
  records each upload's clock offset and flags a wrong clock; the phone warns
  above 5 minutes and blocks data entry above 4 hours, measured from the
  server `Date` header and saved with the check.
- **Azure machine translation of missing UI strings** (`digitva-cqw9`,
  `9dd2440d3`): drafts in the Indian languages saved as candidates an admin
  reviews, never live; migration `q7c2n5x9d4b8`; `1f7289d3f` fixes a
  constraint name with `89f755b1156c`. Azure Translator is configured and
  verified on staging (2 Punjabi drafts).
- **Users screen redesign** (`digitva-9npt`, `f454c601d`): fly-out filters,
  quick chips, one line per user, a Status popup and the sign-in QR dialog.
  `6140258b6`: the users list filters on the server and returns a status
  summary per user.
- **Sign-in QR for data collectors and death reporters** (`digitva-3g19`,
  `digitva-mhjg`): policy `55df618f1`; server `a62b78a70` (migration
  `f3c8a1d5b7e2`); phone `e6e56b254` (redeem, six-box PIN, optional long-PIN
  field) and `9b397cc4d` (PIN longer than six digits, fingerprint or phone
  screen-lock unlock, the screen-lock weakness stated plainly). Security
  review done.
- **Phone consent parity and owner form defaults** (`99b340c5c`): the phone
  asks for respondent consent, explains refused uploads, defaults `Id10051`
  yes and `Id10053` "-", and prefills residence `Id10055`.
- **Phone app polish** (`c96197359`): only work that can be sent counts as
  unsent ("unsent" means ready to send), the phone says why anything stays,
  and the language switch sits in the header.
- **Names on coding screens** (`9ee184c5c`): shown to coders cleared for
  personal data and to the submitter in a self-coding project.
- **Phone shell** (`2ea4f8d5a`, `e6f60fa81`, `80be9f235`): one toast system,
  full-height forms, a header, bottom tabs, account menu, Settings, Help and
  an exportable error log; a Home dashboard, a searchable Interviews list and
  site picker, deceased names on rows, empty, loading and offline states.
- **CI builds the server image** (`7e2174a14`, `server-images.yml`): pushes
  `ghcr.io/drguptavivek/digitva-app:<sha>` (public package); servers only pull
  (`docker-compose.images.yml`, `make prod-pull`, `scripts/deploy-server.sh
  <sha>`). Staging adopted it 2026-10-24: first pull-only deploy `1a429aeab`,
  then `1b3760ae4`, `44bfe72be`, `ec1b2d34f` (migrations `e7b2c4d8f1a3`,
  `f3c8a1d5b7e2`, `q7c2n5x9d4b8`, `89f755b1156c`; analytics MV refreshed;
  build cache pruned).
- **Full suite**: 6226 passed on 2026-10-24, then the 2 failures were fixed. An
  earlier 252-failure run came from stale test databases (`create_all` never
  adds columns): drop `minerva_test_*` after schema changes.

## 2026-10-23

- **`finalAgeInYears` on web and app submissions** (`digitva-wsab`): set by
  the ND01 rule (ageInYears, else ageInYears2, else "000") so `va_deceased_age`
  is no longer 0 ("Age: 0" on coding cards); migration `e7b2c4d8f1a3` backfills
  existing web/device payloads in place, reversibly. Refresh the analytics MV
  after it runs. `docs/policy/who-2022-age-derivation.md`.
- **Expo web `expo-web-v2026.10.23.3`** (from `d31d1ef8d`: Training menu and screens) pinned in `x-release-pins`.
- **Training in the Expo app** (`digitva-r2pf`, `digitva-rcwt`): a Training
  menu (Interview, Coding, Review by training role) and `/app/training`;
  every request excludes the training project by default (Flask and API),
  `?training=1` widens to it only for an active participant, trainer tools opt
  out; one active allocation per coder/reviewer per side (migration
  `d6a1f3b8c2e4`). `docs/policy/training-demo-project.md`.
- **Phone app 0.3.2** (`digitva-zm9w`, `digitva-2cy0`): transactions stay on
  the keyed SQLCipher connection (expo-sqlite's exclusive transaction opened
  an unkeyed one) and `busy_timeout` 5 s; background refresh never redraws an
  open form, failures are a toast with the Ref line and back off; Refresh
  spinner; the Ref line keeps native function names and the cause; emblem
  icon; `.dev` debug variant; screenshots allowed in builds that set
  `EXPO_PUBLIC_ALLOW_SCREENSHOTS_UNTIL` (temporary, until 2026-10-30,
  `digitva-om65`).
- **Android `android-v0.3.1`** (CI run 39938767176 from `8da64237c`, Ref line
  under generic errors) published and pinned for `/download/android`.
- **Expo web `expo-web-v2026.10.23.2`** (from `a531ba664`: Ref line, server
  reason and Fix line on refused submits) pinned in `x-release-pins`.
- **Unknown exact date of death** (owner 2026-10-23): when `Id10022` is not
  yes and `Id10024` holds the year, the case gets 1 July of that year (capped
  at today), never replacing a date on file; web submit, revision and ODK case
  creation. A direct start with only the year no longer fails at submit.
  `docs/policy/web-intake.md`.
- **Identity refusals name the questions**: the 422 "Record the name, date of
  death and sex" carries `fields` (Id10017/18, Id10019, Id10022 + Id10024 or
  Id10023_a/_b), and the web page shows them as "Fix: Section › Question".
- **Web submit refusals show the server's reason** (`digitva-l3r8`): a 422 on
  interview submit shows the server's rule text (consent, Id10013, identity)
  with the `Ref:` line, and web 400/422/5xx messages carry the `Ref:` line,
  instead of "Check the highlighted fields" with nothing highlighted.
- **SmartVA batch failure split** (`digitva-vv4h`): a multi-case whole-run
  failure reruns each case alone, so one bad case no longer fails the batch.
- **Intake device submit CPU** (`digitva-9m11`, `digitva-anzv`): section
  relevance evaluated once per pass; interviewer context and locked death
  built once per submit. ~11% less CPU, 75 -> 68 SQL statements per submit.
- **Slow-request log** (`digitva-cpak`): `logs/slow_requests.log` with
  `SLOW_REQUEST_LOG_MS`; `docs/current-state/runtime-and-operations.md`.
- **Load-test harness** in `scripts/loadtest/`;
  `docs/kb/load-test-and-optimizations-2026-10.md`.
- **On-screen error reference** (`digitva-l3r8`): the Expo app's generic
  "Something went wrong" (and web "server could not complete") messages now
  carry a `Ref:` line with HTTP status, code, method and masked route (or the
  local error class), UTC time and app version, so a field screenshot is
  enough to find the failing request. No tokens, server text or answers.
- **Staging at `f23339810`**, confirmed: with the worker at `cpu_shares` 128,
  request p50 is within ~30-75 ms of the worker-paused baseline at full
  SmartVA throughput, 0 5xx. Runbook: `git submodule sync` before the update.
- **SmartVA worker CPU weight** (`digitva-g8iu`): worker containers run with
  `cpu_shares` 128 (demo worker 128 against its app's 256), so gunicorn keeps
  the CPU under load. Staging p50 coding.available 252 ms vs ~580 with `nice`
  alone (it cannot cross container cgroups) and 142 with the worker paused.
- **Expo web `expo-web-v2026.10.23.1`** (from `19c05ba07`, carries the DORIS
  remark) pinned in `x-release-pins`.
- **Staging A/B on `d120dae27`**: `nice -n 10` on the workers did not lower
  request latency; `cpu_shares` 128 did (`digitva-g8iu`).
- **Sync master data and single-form resync** (`digitva-tn21`,
  `digitva-jvgp`; `docs/current-state/odk-sync.md`). The sync upsert reads
  form type and category config once per call instead of 3 queries per
  record; the single-form force-resync fetches page by page and still commits
  once. On failure it now rolls back before recording the error, so that
  run's sync-issue ("missing in ODK") flags are not saved, as in the main sync.
- **DORIS remark in the Expo app** (`6848a6f8b`, `digitva-p9j0`): the final
  cause-of-death step sends the coder's or reviewer's remark, as the web form
  does. Needs an Expo web release and pin.
- **Deploy runbook**: `git submodule update --init vendor/smartva-analyze`
  after the pull and in rollback.
- **Celery workers under `nice -n 10`** (`digitva-295w`): main and demo
  workers yield CPU to gunicorn (demo worker also gets
  `--max-memory-per-child=300000`). Staging A/B re-test pending.
- **Allocation lock order** (`digitva-nw4b`): every coding allocation locks the
  case's workflow row before inserting the allocation; a remaining deadlock
  answers 409 `conflict`, not 500. Migration `c5e7a9b1d3f6` drops an INVALID
  leftover of its concurrent index before rebuilding it (`digitva-hbrs`; no
  new revision, a no-op where it already applied).
- **Streaming exports and paged ODK sync** (`digitva-lj7u`;
  `docs/current-state/data-manager-dashboard.md`, `odk-sync.md`). The
  data-manager submissions and SmartVA-input CSV exports stream rows through a
  server-side cursor into a temporary file: peak memory ~+60 MB at any size
  (was ~+500 MB for 7k rows), byte-identical output. The main ODK sync fetches
  and upserts 250 records at a time with one commit per form, batches its
  per-record lookups (5 -> 3 queries per record) and reads only the columns it
  needs for sync-issue marking and repair planning (+131 -> +38 MB per form).
- **Staging deployed at `f05091920`** and load-tested (200 users): 0
  allocation 500s, SmartVA queue ≤6, Python services −175 MB idle, COD refresh
  7.7 -> 2.6 s; request latency doubles while the SmartVA worker runs
  (CPU-bound, `digitva-295w`).
- **smartva-rust 3.0.2** (`digitva-kyxr`): a Rust panic in the library fails
  that one SmartVA run instead of ending the worker child; runs record the
  library's own version (`smartva_version`). Pinned in `x-release-pins`;
  `vendor/smartva-analyze` at `cb89e05`, now on SmartVA-Analyze main.
- **SmartVA backlog ~10x faster** (`digitva-96ik`;
  `docs/current-state/smartva-analysis.md` Throughput). A starting completion
  run takes up to 49 other queued completion runs of its form (same trigger,
  Redis flag `smartva-plain:<sid>`) into one engine run; their own tasks skip.
  Run-button and regenerate requests stay per case. Worker children recycle
  mainly on memory (`worker_max_memory_per_child` 300000 KB) with a 1000-task
  backstop (was 100). Dev backlog: UNSW01 20 -> 195 tasks/s, ICMR01 (6,932
  cases) 11.6 -> 136 tasks/s; stored results identical on all 7,897 cases.
- **Per-request DB work cut; lost allocation race is 409** (`digitva-lb6b`,
  `digitva-kxit`, migration `c5e7a9b1d3f6`). The unit coding-gate scan returns
  early when no gate exists; the stale-allocation sweep on allocation requests
  runs at most every 30 s (`CODING_STALE_SWEEP_MIN_INTERVAL_SECONDS`); an
  unchanged cookie session is re-saved at most once a minute
  (`SESSION_REFRESH_WINDOW_SECONDS`; idle timeout still 30 min); `area_summary`
  cached 60 s per user. Allocation 39 -> 34 statements, session-store writes
  1 -> 0 per request (`tests/test_request_query_counts.py`). Two coders racing
  for one case: the loser gets 409, not 500.
- **COD snapshot refresh ~2.5x faster** (`digitva-o7a6`, migration
  `b7e2d4f6a8c1`; `docs/current-state/submission-analytics.md`). The 34 payload
  fields come from one `jsonb_to_record` decode instead of 34 detoasts, and
  analytics MV refreshes run with JIT off. Dev REFRESH CONCURRENTLY 3.3 s ->
  1.3 s (staging estimate 7.7 s -> ~3 s); view contents identical. The upgrade
  rebuilds `va_submission_cod_snapshot_mv` WITH DATA (~1-3 s). The ICD-11
  ancestor-chain MV (`digitva-3xko`) was shelved: small gain, see the bead.
- **SmartVA in-process** (`e00cd1249`, `digitva-5gsq`; `docs/current-state/smartva-analysis.md`
  Throughput). The worker calls `libsmartva_rust.so` through ctypes instead of
  a subprocess per run: 8.2 -> 17.7 tasks/s on a real worker, identical stored
  results on all 965 UNSW01 cases. `SMARTVA_RS_LIB=""` falls back to the
  subprocess. Worker cap raised to `--max-memory-per-child=300000` (owner) for
  the child's 236-240 MiB peak.
- **Dev Postgres** memory limit 1 GB in `docker-compose.override.yml`
  (owner); production keeps 756 MiB.
- **Releases** (`441cc7457`): `android-v0.3.0` (CI run 39833431056, Latest) and
  `expo-web-v2026.10.22.5`, both from `21ccf04dc`, pinned in `x-release-pins`.

## 2026-10-22

- **Public demo** (`4178edb00`, epic `digitva-77v5`; policy
  `docs/policy/public-demo.md`, runbook
  `docs/current-state/public-demo-deployment.md`). Off unless
  `PUBLIC_DEMO_ENABLED`. Username sign-up with proof of work (web
  `/vaauth/signup`, app `/api/v1/auth/demo-signup`); phone enrolment without QR
  (`/api/v1/auth/demo-enroll`, 3 phones, a 4th replaces the oldest); own-case
  collection, coding and review; CoD report and own download
  (`/public-demo/cases`); public aggregate dashboard
  (`/public-demo/dashboard`); limits (500 accounts, least-recent idle 7+ days
  evicted, 10 submissions each, per-IP and global caps); 30-day purge, off until
  `PUBLIC_DEMO_PURGE_ENABLED`; `flask public-demo setup|purge`; own Redis
  namespace, Celery queue and beat allowlist; separate compose project
  `docker-compose.demo.yml` on network `digitva_icd`. Migration `b4d6f8a2c9e1`.
- **Process memory** (`be62e5c71`, `digitva-xt4b`, `digitva-345y`; numbers in
  `docs/current-state/runtime-and-operations.md`). pandas, numpy, pyodk and
  openpyxl import on first use (`tests/test_startup_imports.py` guards it);
  gunicorn `--preload` with `gc.freeze` before fork and a post-fork SQLAlchemy
  pool reset; beat boots without blueprints (`DIGITVA_REGISTER_ROUTES=0`);
  worker child replaced past `--max-memory-per-child`.
- **digitva-collect 0.3.0** (`21ccf04dc`): version for the release carrying the
  demo's Try-the-demo enrolment (versionCode 300).
