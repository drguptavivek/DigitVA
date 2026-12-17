# Handoff

Start prompt: "You are the DigitVA Team Lead, a fresh session. Read CLAUDE.md
(AGENTS.md: review-cost rules, one fresh agent per run), this handoff and
`bd prime`. You coordinate; you do not land or deploy. Route tests, review,
security audit and commits through the team in `.claude/agents`. Start with
ranked step 1."

## Team (set by the owner 2026-11-30)

Roles in `.claude/agents`: Team Lead, Full test runner, Independent Reviewer,
Security Auditor, GH Committer/CI Runner/Deployer (sole lander), Documentation
Updater. Working sessions never commit, push, stash or deploy. Gate approvals
the classifier refuses go to the owner in the Committer's session.

## Staging & Demo state

Staging runs `e749ca763` (deployed 2026-12-17, owner go; previous `92aa251a9`): phones are offered
Collect and Collect Plus `0.3.38` (not device-checked). Case numbers are cut
over; Translator Workbench live; 133 Odia edits intact (`digitva-u34fj`).
Rollback image `6e894f1224090d63710b9ec2ec707c797e186faf` (pins offer `0.3.37`;
phones on 0.3.38 cannot downgrade). Release files:
`docs/current-state/android-release-builds.md`; order: APKs and web export,
pin, then server image. Scheme: `docs/policy/case-numbers.md`.
Watch `demo.log` size. Demo runs `eeb8e4815` (`0.3.33`); the `0.3.33` Play AAB has expired.
Main is `02b5fabd2`; staging is undeployed for `21df2cb52..02b5fabd2`
(old ids, `2k8rz`, `p0qar`, `1bfhj`, `vif1l`, `8jhxc`, `m3ony`, `k0fty`,
`wc76f`, `v84xl`). Nothing is in flight.

## Owner decisions waiting

- **Workbench proposal queue:** own Celery queue for proposal generation.
- **EBS snapshots:** prune the 2026-12-11 pre-deploy set. **Retire v2 EC2**
  (`digitva-invz`, on or after 2026-12-13).
- **Age repair** (`digitva-rgr0u`): recompute 12 children with stored days `0`;
  recheck final CODs? Plan `.tasks/staging-age-repair-2026-12.md`.
- **Linguist staging steps:** draft upload; remove Odia English copies
  (`uquj7`); the `3,168` queued human fixes; the 11 non-SEAR locales; native
  review (`digitva-4vvhi`) of new locales; `ur`/`dv` RTL check; Vertex on
  staging; `x2qo` messages check; `.agents/agents/*.md` is untracked.
- **Close stale P1s:** `1ri4`, `7eb3`, `asur`, `77ti`.
- **WHO form:** `h2b4` report and patch; `ic7j` close; `0iay` close.
- `vhbf`, `tt875`, the kn/mr email, site ODK publishing, `zw97`.
- **Each its own go:** staging deploy; upgrade the demo; upload a Play AAB;
  first ICD-11 client token (`zcmg`); Homepage KPIs flag for ICMR01, UNSW01,
  KEM001, TELE01.
- **Consent withdrawal erasure** (`4gu7`); `r8nh.2`, `.37`, `.38`.
- **Owner items:** `ddv.2`, `xw1s`, `91f2`, `fb5`, `3kpb`, `gyfj`, `9cll.10`,
  `jb4t`, `kkdb`, `wawz`, `qtmq` (hold), WHO technical note, engine provenance
  (no go), Hindi string review.

## Ranked next steps

1. One staging deploy (`scripts/deploy-staging.sh <full sha>`; owner's go;
   old-APK audit from `0.3.15`). Note for the audit: `wc76f` locks revisions
   of a Not codeable case that was not sent back (409 `revision_locked`; the
   phone keeps the answers).
2. SmartVA backfill on staging (`digitva-8jhxc`): verified backup, then
   `flask training-demo backfill-smartva` dry run, then `--apply`; owner's go.
3. Cleanup: drop test DBs `minerva_test_p0qar`, `_2k8rz`, `_trio`,
   `_land1216`, `_wc76f`, `_v84xl`; remove the landed worktrees `wc76f`,
   `hidden-answer-leaks-a03e21`, `training-trio`, `2k8rz`, `p0qar`.
4. Open bugs: `digitva-nj4ov` (phone sent and revision rows lack `old_ids`;
   0.3.39 APK uses them), `digitva-r4bp3` (six host node checks fail on main),
   `digitva-2ig4a` (Collect DM Send back for Not codeable),
   `digitva-gm76w` (P3, flaky contact-form test), `digitva-t8alf` (case ids
   removed from bead text), unbounded wait for a Central slot (`digitva-p0qar`).
5. Interviewer notice about the new case numbers.
6. `digitva-jadff` (owner-approved): form guidance that names only ODK should
   also name DigitVA.
7. Odia reviewer: confirm seven likely entry slips on staging
   (`digitva-uquj7` / `digitva-4vvhi`).
8. Staging checks and ops, each its own go: signed-in pages (workbench,
   Translations, Export MIS); age-repair dry run (`digitva-rgr0u`); archive
   sweep `ns2y`; `flask smartva scrub-runs --apply` then `--s3 --apply`;
   `cwff` re-fetch; `01sf` count (`docs/kb/staging-s3-operations-runbook.md`).
9. Device-check `0.3.38` (`xokm`, `6sty`, `9cll.5`).
10. Hidden-answer DM SmartVA-input export decides after the PII filter (P2);
    flaky tests `x4wyz`, `gm76w`, `test_odk_sync_memory_bounds` (P3).
11. P1 not started: `9cll.18`, `9cll.22`, `7amd.27`, `ddfx`, `1b50`, `bx43`,
    `65fr`, `209f`, `77v5`, `povs`, `9qer`, `q3iu`; `f41g.1`-`.4` ("dont fix for
    now"); owner's build order: `8wct`, `vg9c`, `hwxy`; refactor epic `r8nh`
    (ask first).
12. Delete `private/rehearsal/` and `minerva_rehearsal*` after phone testing.

## Boundaries still true

- Only the Committer commits, pushes and deploys, on the Team Lead's order;
  every landing has the Reviewer's land; owner questions come from the session
  that did the work. One backend pytest run at a time per test DB.
- Staging deploys only via `scripts/deploy-staging.sh <full sha>` on the owner's
  go. Release builds only on CI. Server records stay in `private/`.
- Coding is the same on web, Collect and Collect Plus; Collect screens and
  golden corpora are frozen; no WebView screens. On the owner's phone: no PINs,
  passwords or system settings; never uninstall apps holding drafts.
- Ops gotchas: `docs/current-state/split-production-deploy.md`; flaky tests:
  `docs/current-state/test-harness.md`.

## Caveats

- Untracked on purpose: `docs/manuscript/` deck files, `.claude/launch.json`,
  Play screenshots. `private/translation_review_2026_12_08_originals/` is
  gitignored and must never be staged.
- The hidden-answer worktree holds `68b7u` follow-ups; check against `main`
  before removing it (cleanup, step 3).
- Staging mail goes through Amazon SES since 2026-12-17 (`digitva-atc5y`,
  `docs/policy/email-delivery-policy.md`; host role and rollback in
  `private/ops-notes.md`). Queued mail is verified; the password and
  enrolment-QR emails are not yet tried live. Bounces are not suppressed by
  the app; the SES account list does that.
- Leave the 71 CHC05 staging grants alone; do not raise them.
- The 2026-12-16 move of DEMOHP trainees from CHC05 to JDR01 left CHC05 drafts
  on phones that cannot upload (`project_forbidden`). The owner chose to keep
  the move; those are practice drafts.
- The staging checkout keeps both training case lists outside git (real data,
  `.git/info/exclude`, `digitva-t1fe`). A `git clean -x` or re-clone drops
  them; the backups are on the server (see `private/`).
