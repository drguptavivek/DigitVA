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
Working sessions never commit, push, stash or deploy themselves.

## Start here

Staging runs `cf24d8f8d` (deployed 2026-12-10, owner go) with verified web
`expo-web-v2026.12.10.2` and the hidden-answer fixes plus WHO form
`2026111301` (composed `2026111301-7fb12ea9f6`; recorded in
`mas_instrument_versions` on first serve, `2026081401-56d5cad0da` stays
recorded for older drafts). Migrations are at head (`e7a2c4d9b1f3`),
`minerva_jobs_worker` consumes only `jobs` while the main worker consumes only
`celery`, and beat runs the hourly SmartVA run archive sweep (it refuses
unscrubbed runs until the scrub). The image carries the Collect and Collect
Plus 0.3.36 arm64 APKs, but staging still offers 0.3.35 from
`private/android-hosted`: offering 0.3.36 to phones is a separate owner go.
Release files and checksums are in
`docs/current-state/android-release-builds.md`. Fresh S3 backup
`pg_dump_minerva_20261209T205939Z.dump`; EBS snapshots
`snap-0c21acf0f6bdc2b5d` (OS) and `snap-030e51218d61cac59` (data). Server
rollback to `f68d139ea`:
`sudo -Hu ubuntu env SKIP_BACKUP=1 bash scripts/deploy-server.sh f68d139ea3e159dced0d3e5bd7d49f29d745d760`.
Signed-in staging pages and a physical-device check are pending.
On dev run `docker compose up -d minerva_jobs_worker` after pulling.
Release order: APKs and web export first, pin, then the server image.
The demo stack runs `eeb8e4815` (env backup
`/data/digitva-demo.env.pre-eeb8e4815`) with 0.3.33 (web
`expo-web-v2026.11.27.3`). Play AAB 0.3.33 is run 46014411448 (expires about
2026-12-11).

Pushed and gated green at `75b93bc40` (backend -n 4, 8662 passed), then
`504f9a0f0`, `040db2833`, `9f2b2f8cb`, `6325e28d9`; details in `CHANGELOG.md`.
- `digitva-xokm` (P1) stays open: native resume adopts the current form for
  a pinless draft. The field check is now due: the owner tests lock and
  resume on a phone that has 0.3.34. `9cll.15` and `9cll.22.5` are fixed in
  code, a device check is in progress. `9cll.22.18` (offline Not codeable):
  after 0.3.34.
- Mentoring rules in code (`access-control-model.md`): members are view-only
  and never export; a leftover `project_pi` confers nothing; no non-admin
  places, grants, revokes or deactivates themselves (400). Lapsing leftover
  grants on joining: possible later bead, not chosen.
- Linguist bead `digitva-0l6o`: 8 draft UI languages, not wired in; waits on
  the owner's go and native review.

Owner decisions waiting:
- Each its own go: upgrade the demo; upload the Play AAB; issue the first
  ICD-11 client token.
- Homepage KPIs: tick "Included in homepage KPIs" for ICMR01, UNSW01, KEM001,
  TELE01 (only HMR001 counts now).
- Staging checks: `6sty` heap (device measurement); training setup rerun
  `veq5` (until then a sub-centre reviewer trainee may get
  `grant_not_allowed`); signed-in pages unchecked since the deploys (`b94q`,
  `31ac`, queues, training, ICD search, System health, People & Grants,
  org-unit pickers): owner sign-in.
- Consent withdrawal erasure not built (`digitva-4gu7`). Final COD refusals
  `r8nh.2`; kept as is `r8nh.30`-`.32`, DM API bugs `.37`, `.38`.
- Owner items: `ddv.2`, `xw1s`, `91f2`, `fb5`, `3kpb`, `gyfj`, `9cll.10`,
  `jb4t`, `kkdb` step 2, `wawz` start, `qtmq` (on hold), WHO technical note,
  engine provenance and InterVA/InSilicoVA (no go), Hindi string review
  (includes the `3fyc` Filters labels).
- Policy `docs/policy/data-manager-project-setup-exports-and-2fa.md`: `8wct`,
  `vg9c`, `hwxy` wait only on the owner's build order (step 10).
- Staging performance (`digitva-064i`): turn on `log_lock_waits` on the
  staging DB to confirm draft-submit lock waits.
- Staging memory (`digitva-hfxm`): moving the demo stack (~840 MB) off the
  app host is the next lever. ODK backup to S3 waits on the owner's S3 key.
- Retire v2 EC2 on or after 2026-12-13 (`digitva-invz`).
- 24 pre-deploy EBS snapshots (tags `release=0.3.30`, `cb5c903c1`,
  `634711950`, `5a3f994b3`, `eeb8e4815`, `c7b1ac797`) never expire; delete
  when no longer needed.

## Ranked next steps

1. Staging operations after the 2026-12-08 deploy, each a separate owner go,
   all in `docs/kb/staging-s3-operations-runbook.md`:
   - the SmartVA run archive sweep has never fired on staging (beat loaded
     before it was seeded, `digitva-ns2y`): restart `minerva_celery_beat`
     (owner approval pending in the Committer session) or deploy the ns2y
     fix; then confirm the first tick refuses the unscrubbed runs;
   - `flask smartva scrub-runs --apply` (711 local inputs with sealed cells;
     until then the sweep refuses them as `unscrubbed`), then `--s3 --apply`
     for the 377 runs already archived; needs the owner's S3 bucket
     versioning check (console);
   - `digitva-cwff`, the legacy audit.csv re-fetch from ODK (1440 rows, may
     need a second run past the 30-min soft limit); UNSW01KL0101 and
     ICMR01NC0201 (370 rows) need their mappings activated first.
2. Skip-logic fix `digitva-ctj9` and the hidden-answer fixes are on staging's
   web form since 2026-12-10 and in the 0.3.36 APKs, which phones get only
   when the owner says to offer 0.3.36. Then `digitva-01sf`: count staging submissions whose
   illness history was skipped by it (read-only) and decide with the owner.
3. ICD-11 client tokens (`f09e6ec6f`) are on staging since 2026-12-07; the
   first live token needs the owner's go. `digitva-zcmg`.
4. Dropdowns `digitva-329t`, `jhc5` (in 0.3.34): `digitva-wlfr` is reachable
   with the Standalone country Select. Collect Plus debug is enrolled on
   emulator-5588.
5. Device-check 0.3.33/0.3.34: `5cqm`, `2b7d`, `znbm`, `aunm`, `1xof`, `dbcw`,
   `hftq`, `9m8o`, `9cll.5`, `9cll.22`, `tk7j`, `e2ju`.
6. `digitva-povs` (SMTP limits and relay logs for 21 and 23 Nov; 86 staging
   users need a resend if wanted); `hftq`, `flkc`.
7. Training `digitva-9qer`, `q3iu` (owner supplies
   `app/services/training_corpus/english_v1.txt`).
8. `dxg1` (not before 2027-01-20), `p6fs.36`, `088j`, `3vj8`.
9. P1 owner action: `yacr`, `ddfx`, `77ti`, `zkgx`; partly done `yeg3.1`,
   `9cll.22.3`, `r9lk`, `xjpk`, `xk41`, `rpqp`.
10. Refactor epic `digitva-r8nh`: next slices in the beads' notes; not started
   `.6`, `.7`, `.10`, `.18`, `.19`, `.21`, `.27`-`.29` (ask the owner first);
   bd memory `refactor-behaviour-preservation`; one writer on
   `app/__init__.py`.
11. `eizq`, `fthd`, `xxfz`, `xt9y`, `wawz` (CPU or edge model only); `f41g`:
   owner "dont fix for now". Queue search has no index yet (`digitva-wqz7`).
12. Approved 2026-11-27, not started (owner's build order, then a writer):
    `digitva-8wct` mandatory passkey-or-TOTP for admin, PIs, In-charge and
    data managers (14-day grace, reverses `authentication-factors.md`);
    `digitva-vg9c` data manager Project Setup and export limits;
    `digitva-hwxy` per-project consent placeholders. Tidy: retitle epic
    `digitva-sn1`; `digitva-om65` not due until 2026-12-31.

## Boundaries still true

- Only the GH Committer, CI Runner, Deployer commits to main, pushes and
  deploys, on Team Lead's order; every landing has the Independent Reviewer's
  land (`reviewer-reviews-everything`); owner questions come from the session
  that did the work (`owner-questions-from-sessions`).
- One backend pytest run at a time (DB container 2 GiB since `9f2b2f8cb`; bd memory
  `one-backend-run-at-a-time`).
- Staging deploys only via `scripts/deploy-staging.sh <full sha>` on the
  owner's go. Release builds only on CI.
- Coding is the same on web, Collect and Collect Plus
  (`coding-parity-all-surfaces`); Collect screens are frozen
  (`docs/design/collect-petrol-theme/README.md`); no WebView screens.
- Golden corpora are owner-approved and frozen. Required ICD-11
  postcoordination is a picker rule (icd11-code-selection-principles.md §4).
- On the owner's real phone: no PINs, passwords or system settings. Plus
  stays prerelease. No Fable agents.
- Ops gotchas: `docs/current-state/split-production-deploy.md`. Flaky tests
  and Expo worktree setup: `docs/current-state/test-harness.md`.

## Caveats

- Untracked on purpose: `docs/manuscript/` deck files, `.claude/launch.json`,
  Play screenshots. Dev DB: DEMO01 has English and Hindi narration.
- Test DBs: `minerva_test_codeapp`, `_consent`, `_pii`, `_cadre`, `_tst002`,
  `_sup` (and their `_gw*`).
