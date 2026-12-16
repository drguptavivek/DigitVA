# Handoff

Start prompt: "You are the DigitVA Team Lead. Read CLAUDE.md, this handoff
and `bd prime`. You coordinate; you do not land or deploy. Route tests,
review, security audit and commits through the team in `.claude/agents`.
Start with ranked step 1."

## Team (set by the owner 2026-11-30)

Roles in `.claude/agents`: Team Lead, Full test runner, Independent Reviewer,
Security Auditor, GH Committer/CI Runner/Deployer (sole lander), Documentation
Updater. Working sessions never commit, push, stash or deploy. Gate approvals
the classifier refuses go to the owner in the Committer's session.

## Staging & Demo state

Staging runs `c77a04446` (deployed 2026-12-16, owner go; from `6e894f122`):
phones are offered Collect and Collect Plus `0.3.38` (not device-checked).
Case numbers are cut over (migration `b6d2f8a4c1e9`, backfill applied once),
Translator Workbench live, 133 Odia edits intact (`digitva-u34fj`). Server
rollback image: `6e894f1224090d63710b9ec2ec707c797e186faf`, whose pins offer
APK `0.3.37` again; `android-v0.3.38` stays the newest GitHub release, which
older apps also read, and phones already on 0.3.38 cannot downgrade. Release files:
`docs/current-state/android-release-builds.md`. Release order: APKs and web
export, pin, then the server image (dispatch when `HEAD == origin/main`).
Case-number scheme: `docs/policy/case-numbers.md`.
Signed-in staging pages and Export MIS are unchecked. Watch `demo.log` size.
Demo runs `eeb8e4815` (`0.3.33`); the `0.3.33` Play AAB has expired.
Dev holds all 133 Odia edits plus 13 earlier staging human rows (local backup
in `private/`).

## Owner decisions waiting

- **Workbench proposal queue:** give proposal generation its own Celery queue
  (it waits behind ODK sync and long machine-translation runs).
- **EBS snapshots:** prune the 2026-12-11 pre-deploy (`009b29b91`) set.
- **Age repair** (`digitva-rgr0u`): recompute for the 12 children with stored
  days `0` (`rdo6` pattern); whether coders re-check those final CODs. Plan:
  `.tasks/staging-age-repair-2026-12.md`; targets:
  `private/age_repair_targets_2026-12-12.csv` (24 cases).
- **Linguist staging steps**: draft upload, remove Odia English copies
  (`uquj7`; the 133 Odia edits are now the human text); review the `3,168` queued human fixes
  (`resource/linguistic_validation_2026_12_12/*_human_corrections.json`);
  queue or hold the remaining 11 non-SEAR locales (`es, pt, fr, vi, lo, sw, ms,
  fil, ceb, zu, af`); clinician/native review (`digitva-4vvhi`) across all
  newly drafted locales (including `lo` `Id10366`, `ne` Devanagari numerals /
  `Id10077`/`Id10274_a`, `as` Bengali `র` in `ত্র` on 4 rows, `kok` Marathi
  drift, `ml` `ഐഡി10xxx`, `my`/`fil`/`ceb`/`th`/`ms`/`zu`/`af`); `ur`/`dv` RTL
  layout/bidi check (`vendor/who-va-2022` / Collect) before drafting RTL
  languages; Vertex on staging (off without key); native check of `bn`/`ml`/`or`/
  `kha` `x2qo` messages; `.agents/agents/*.md` is untracked.
- **Close stale P1s:** `1ri4`, `7eb3`, `asur`, `77ti`.
- **WHO form:** `h2b4` report to WHO, patch items 1 and 5 or not; `ic7j` close as
  matching ODK; `0iay` close and drop the dead neonate-days injection.
- `vhbf`, `tt875`, the kn/mr email, site ODK publishing, `zw97`.
- **Each its own go:** upgrade the demo; upload a Play AAB; first ICD-11 client
  token (`zcmg`). Homepage KPIs flag for ICMR01, UNSW01, KEM001, TELE01.
- **Consent withdrawal erasure** (`4gu7`); `r8nh.2`, `.37`, `.38`.
- **Owner items:** `ddv.2`, `xw1s`, `91f2`, `fb5`, `3kpb`, `gyfj`, `9cll.10`,
  `jb4t`, `kkdb`, `wawz`, `qtmq` (hold), WHO technical note, engine provenance
  (no go), Hindi string review.
- **Retire v2 EC2** on or after 2026-12-13 (`digitva-invz`).

## Ranked next steps

1. **Old-id search** (`21df2cb52`, ships with a later deploy): the server sends `old_ids` on phone
   case rows (server half goes in the next deploy); the `0.3.38` phone does
   not use them, the next APK (0.3.39) will.
2. **Training feedback beads:** `digitva-vif1l` (P1), `8jhxc`, `m3ony`,
   `2k8rz`, `p0qar`, `wc76f`.
3. **Interviewer notice** about the new case numbers.
4. Follow-up: sent and revision rows on the phone lack `old_ids`.
5. `digitva-jadff` (owner-approved): form guidance that names only ODK
   should also name DigitVA.
6. Odia reviewer: confirm seven likely entry slips on staging (`time_unit`
   months, language guidance in English, `SOCIAL_GROUP` general, `legal_war`
   neither, `RESIDENCE_TYPE` urban, `injury_place` 7,
   `doris_autopsy_requested`) under `digitva-uquj7` / `digitva-4vvhi`.
7. Signed-in staging page check (workbench, Translations under More, Export MIS).
8. Age-repair dry run (`digitva-rgr0u`), per-case report; apply only on owner's go.
9. Drop `minerva_test_x2qo`, `minerva_test_agerepair`, `minerva_test_pdf`,
   `minerva_test_casenum`, `_casenum2`, `_fix_train`, `_fix_review`, `_full`,
   `_panelfix`, `_oldid`; delete the local rehearsal copy (`private/rehearsal/`, DBs
   `minerva_rehearsal`, `minerva_rehearsal_trn`) once phone testing is done;
   remove the `x2qo` worktree (`.claude/worktrees/agent-a9591e64cb07ed2b0`).
10. Staging operations, each its own go
   (`docs/kb/staging-s3-operations-runbook.md`): archive sweep `ns2y`;
   `flask smartva scrub-runs --apply` then `--s3 --apply`; `cwff` `audit.csv`
   re-fetch; `01sf` count submissions skipped by `ctj9`.
11. Device-check `0.3.38`: install over `0.3.37` with drafts, lock and resume
   (`xokm`), `6sty` heap, `9cll.5` offline coding journey.
12. Bugs: hidden-answer DM SmartVA-input export decides after the PII filter (P2);
   flaky tests `x4wyz` (engine vitest UI under parallel runs) and
   `test_odk_sync_memory_bounds` (P3).
13. P1 not started: `9cll.18`, `9cll.22`, `7amd.27`, `ddfx`, `1b50`, `bx43`,
   `65fr`, `209f`, `77v5`; `f41g.1`–`.4` ("dont fix for now"); `povs`, `9qer`,
   `q3iu`; waiting on owner's build order: `8wct`, `vg9c`, `hwxy`
   (`docs/policy/data-manager-project-setup-exports-and-2fa.md`); refactor epic
   `r8nh` (ask first; bd memory `refactor-behaviour-preservation`).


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
- The hidden-answer fixer session holds uncommitted `68b7u` review follow-ups
  in its worktree; check them against `main` before closing it.
- Test DBs: `minerva_test_codeapp`, `_consent`, `_pii`, `_cadre`, `_tst002`,
  `_sup`, `_x2qo`, `_agerepair`, `_pdf`, `_casenum`, `_casenum2`, `_fix_train`,
  `_fix_review`, `_full`, `_panelfix`, `_oldid` (and `_gw*`).
- The 2026-12-16 move of DEMOHP trainees from CHC05 to JDR01 left CHC05 drafts
  on phones that cannot upload (`project_forbidden`). The owner chose to keep
  the move; those are practice drafts.
- The staging checkout keeps both training case lists outside git (real data,
  `.git/info/exclude`, `digitva-t1fe`). A `git clean -x` or re-clone drops
  them; the backups are on the server (see `private/`).
