# Handoff

Start prompt: "You are the DigitVA Team Lead. Read CLAUDE.md, this handoff
and `bd prime`. You coordinate; you do not land or deploy. Route tests,
review, security audit and commits through the team below. Start with ranked
step 1."

## Team (set by the owner 2026-11-30)

Team Lead coordinates; one role each: Full test runner (suites), Independent
Reviewer and Critic (reviews every change), Security Auditor (auth, data,
exposure), GH Committer/CI Runner/Deployer (sole lander and deployer),
Documentation Updater (`handoff.md`, `CHANGELOG.md`, docs front matter).
Working sessions never commit, push, stash or deploy themselves. Gate
approvals the classifier refuses go to the owner in the Committer's session.

## Start here

Staging runs `009b29b91` (deployed 2026-12-11, owner go): MIS export
(`digitva-anqvm`, new column `va_users.user_deactivated_at`, migration
`f3b8d2a6c1e9` at head), longer expiries (`digitva-he0on`: sign-in code 6 h;
verify-email, enrolment email and contact confirm 3 days; owner decisions in
the policy docs), the SmartVA young-age guard (`digitva-5pcu5`) and web
`expo-web-v2026.12.10.3`. Staging offers Collect 0.3.37 and Collect Plus
0.3.37-plus.1 to phones since 2026-12-11 (`8767f7216`; not device-checked;
rollback: rename the two 0.3.37 files in `private/android-hosted` to `.off`).
The 25 translation corrections are applied on staging (`digitva-0l6o`
closed). Server rollback: `deploy-server.sh 06ae57702`. Release files and
checksums: `docs/current-state/android-release-builds.md`. Release order:
APKs and web export first, pin, then the server image (dispatch only when
HEAD == origin/main, on `git rev-parse HEAD`).
Export MIS has not been opened on staging yet; signed-in staging pages and
physical-device checks are pending. Watch `demo.log` size (56 MB after the
logship install re-read container logs).
The demo stack runs `eeb8e4815` with 0.3.33. The Play AAB 0.3.33 artifact
(run 46014411448) has expired; rebuild before any Play upload.

## Owner decisions waiting

- Staging age repair (follow-up to `digitva-5pcu5`, not backfilled): 13
  SmartVA results with a wrong age group (12 neonates, 1 child; MP01, ND01,
  RJ01; all ODK, active final COD) need
  `generate_for_submission(regenerate=True)`; 12 children with stored
  normalized days 0 (`rdo6` pattern) need a recompute command that does not
  exist yet; whether coders re-check those final CODs. Check that reruns are
  allowed for reviewer_eligible submissions first.
- Close stale P1 beads: `1ri4`, `7eb3` (hidden answers stripped on every
  submit path), `asur`, `77ti` (migrations shipped without the count).
- WHO form: `h2b4` report to WHO, patch items 1 and 5 or not; `ic7j` close as
  matching ODK; `0iay` close and drop the dead neonate-days injection.
- `vhbf` (DB logging, 180-day Postgres logs), `tt875` (CrowdSec), the kn/mr
  email, site ODK publishing, `zw97`.
- Each its own go: upgrade the demo; upload a Play AAB; first ICD-11 client
  token (`digitva-zcmg`).
- Homepage KPIs: tick "Included in homepage KPIs" for ICMR01, UNSW01, KEM001,
  TELE01.
- Consent withdrawal erasure not built (`digitva-4gu7`). Final COD refusals
  `r8nh.2`; DM API bugs `r8nh.37`, `.38`.
- Owner items: `ddv.2`, `xw1s`, `91f2`, `fb5`, `3kpb`, `gyfj`, `9cll.10`,
  `jb4t`, `kkdb` step 2, `wawz`, `qtmq` (on hold), WHO technical note,
  engine provenance and InterVA/InSilicoVA (no go), Hindi string review.
- Retire v2 EC2 on or after 2026-12-13 (`digitva-invz`). Pre-deploy EBS
  snapshots never expire; delete the old ones when no longer needed.

## Ranked next steps

1. Staging operations, each a separate owner go
   (`docs/kb/staging-s3-operations-runbook.md`): confirm the SmartVA run
   archive sweep fires (`digitva-ns2y`); `flask smartva scrub-runs --apply`
   then `--s3 --apply` (needs the bucket versioning check); `digitva-cwff`
   audit.csv re-fetch (activate the UNSW01KL0101 and ICMR01NC0201 mappings
   first).
2. The staging age repair above, once the owner decides.
3. `digitva-01sf`: count staging submissions whose illness history the
   `ctj9` skip bug skipped (read-only), now that 0.3.37 is offered.
4. Device-check 0.3.37 on a phone: install over 0.3.35 with drafts, lock and
   resume (`digitva-xokm`), `6sty` heap, the `9cll.5` offline coding journey.
5. New bugs from 2026-12-11: DM SmartVA-input export decides hidden answers
   after the PII filter (P2); flaky `test_odk_sync_memory_bounds`
   steady-state statement count (P3).
6. P1 work not started: `9cll.18`, `9cll.22`, `7amd.27` (retention erasure),
   `ddfx` (Aadhaar sweep, owner), `1b50`, `bx43`, `65fr`, `209f`, `77v5`.
   `f41g.1`-`.4`: owner said "dont fix for now".
7. `digitva-povs` (SMTP relay logs; 86 staging users may need a resend);
   training `9qer`, `q3iu` (owner supplies the corpus).
8. Approved 2026-11-27, waiting on the owner's build order: `8wct`
   (mandatory passkey or TOTP), `vg9c`, `hwxy`
   (`docs/policy/data-manager-project-setup-exports-and-2fa.md`).
9. Refactor epic `digitva-r8nh` (ask the owner first; bd memory
   `refactor-behaviour-preservation`; one writer on `app/__init__.py`).

## Boundaries still true

- Only the GH Committer, CI Runner, Deployer commits to main, pushes and
  deploys, on the Team Lead's order; every landing has the Independent
  Reviewer's land; owner questions come from the session that did the work.
- One backend pytest run at a time per test DB.
- Staging deploys only via `scripts/deploy-staging.sh <full sha>` on the
  owner's go. Release builds only on CI. Server forensics and backup names
  stay in `private/`.
- Coding is the same on web, Collect and Collect Plus; Collect screens are
  frozen; no WebView screens. Golden corpora are frozen.
- On the owner's real phone: no PINs, passwords or system settings. Never
  uninstall apps holding drafts.
- Ops gotchas: `docs/current-state/split-production-deploy.md`. Flaky tests:
  `docs/current-state/test-harness.md`.

## Caveats

- Untracked on purpose: `docs/manuscript/` deck files, `.claude/launch.json`,
  Play screenshots. `private/translation_review_2026_12_08_originals/` is
  gitignored and must never be staged.
- The hidden-answer fixer session holds uncommitted `68b7u` review
  follow-ups in its worktree; check them against main before landing or
  closing that session.
- Test DBs: `minerva_test_codeapp`, `_consent`, `_pii`, `_cadre`, `_tst002`,
  `_sup` (and their `_gw*`).
