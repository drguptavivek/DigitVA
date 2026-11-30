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

Staging runs `504f9a0f0` (0.3.34 code, deployed 2026-12-01 on the owner's go;
old-APK audit safe; migrations at head), but its image still carries the
0.3.33 APKs and `expo-web-v2026.11.27.3`: the server image must be built after
the web export and APKs. Plan: verify APK 46485803412 and Collect Plus
46485809625, pin `android-v0.3.34`, `collect-plus-v0.3.34-plus.1`,
`expo-web-v2026.12.01.1`, push with `040db2833`, rebuild the image at the pin
sha, snapshot, redeploy. Rollback:
`sudo -Hu ubuntu env SKIP_BACKUP=1 bash scripts/deploy-server.sh 6999aa3fd48631e3ac7fbf596696a1460766efdd`.
Pre-deploy: dump `db-backups/minerva/pg_dump_minerva_20261130T184413Z.dump`,
EBS snapshots `snap-0645054959b2f76e2` and `snap-0121805e734d71bc3` (tag
`release=504f9a0f0`). Phones are still offered 0.3.33 and nothing is pinned:
offering 0.3.34 to phones (android-hosted) is a separate owner go (server image
run 46485820701 is the old build; web `expo-web-v2026.12.01.1` built). Signed-in
staging pages are unchecked. `0494c7fb0` (docs) and `040db2833` (help) are not
on staging yet.
The demo stack runs `eeb8e4815` (env backup `/data/digitva-demo.env.pre-eeb8e4815`)
with 0.3.33 (`android-v0.3.33`, `collect-plus-v0.3.33-plus.1`, web
`expo-web-v2026.11.27.3`; 0.3.32 never pinned). Phones are offered 0.3.33 since
2026-11-27 (0.3.31 in `private/android-hosted`). Play AAB 0.3.33 is run
46014411448 (expires about 2026-12-11). No device check of 0.3.31 or 0.3.33.

Pushed and gated green at `75b93bc40` (backend -n 4, 8662 passed): `bca12c604`
help drift, `b1ee163a9` 0.3.34 Collect batch (`qspx`, `2mww`, `ztsa`, `rbcm`
closed), `4d3f8f86d` (`3fyc` one Filters button), `e1681dc2f` (mentoring
`mbv4`, `yg9j`, `rneg`), `75b93bc40`, then `504f9a0f0` (bump to 0.3.34). Builds
are running; the pin waits for the owner's go.
- `digitva-xokm` (P1) stays open: native resume adopts the current form for
  a pinless draft; the check moves to a field phone after 0.3.34 ships (the
  0.3.33 repro is closed). `9cll.15` and `9cll.22.5` are fixed in code, a
  device check is in progress. `9cll.22.18` (offline Not codeable): after 0.3.34.
- Mentoring rules now in code (`access-control-model.md`): members are
  view-only and never export; a member's leftover `project_pi` confers
  nothing; owner "Keep for everyone": no non-admin places, grants, revokes or
  deactivates themselves (a batch or import including the caller is refused,
  400); the People & roles CSV is limited to admin, PI and acting DMs; the
  grant cache format is bumped. `rneg`: DMs resend verification from the
  roster (`verification_sent` event). Lapsing leftover grants on joining:
  possible later bead, not chosen.
- Linguist bead `digitva-0l6o`: 8 draft UI languages, not wired in; waits on
  the owner's go and native review.

Owner decisions waiting:
- Each its own go: the 0.3.34 pin; upgrade the demo; upload the
  Play AAB; issue the first ICD-11 client token.
- Homepage KPIs: tick "Included in homepage KPIs" for ICMR01, UNSW01, KEM001,
  TELE01 (only HMR001 counts now).
- Staging checks: `6sty` heap needs a device measurement; training setup rerun
  `veq5` (until then a sub-centre reviewer trainee may get
  `grant_not_allowed`); signed-in pages unchecked since the deploys (`b94q`,
  `31ac`, queues, training, ICD search, System health, People & Grants,
  org-unit pickers): owner sign-in. (`y96b`, `3ko3` closed by the owner.)
- Consent withdrawal erasure not built (`digitva-4gu7`). Final COD refusals
  `r8nh.2` (old-APK check); kept as is `r8nh.30`-`.32`, DM API bugs `.37`,
  `.38`.
- Owner items: `ddv.2`, `xw1s`, `91f2`, `fb5`, `3kpb`, `gyfj`, `9cll.10`,
  `jb4t`, `kkdb` step 2, `wawz` start, `qtmq` (on hold), WHO technical note
  (a WHO contact email), engine provenance and InterVA/InSilicoVA (no go),
  Hindi string review (includes the `3fyc` Filters labels).
- Policy `docs/policy/data-manager-project-setup-exports-and-2fa.md`
  (`b9762ba89`): `8wct`, `vg9c`, `hwxy` wait only on the owner's build order
  (step 10).
- 24 pre-deploy EBS snapshots (tags `release=0.3.30`, `cb5c903c1`,
  `634711950`, `5a3f994b3`, `eeb8e4815`, `c7b1ac797`) never expire; delete
  when no longer needed.

## Ranked next steps

1. ICD-11 client tokens on main (`f09e6ec6f`, migration `a4d7e2c9b1f6`);
   staging deploy and first live token need the owner's go. `digitva-zcmg`.
2. Dropdowns `digitva-329t`, `jhc5` (cleared for 0.3.34, in `b1ee163a9`):
   `digitva-wlfr` is reachable with the Standalone country Select. Emulator
   screens: private/screenshots/dropdown-329t-2026-11-27. Collect Plus debug is
   enrolled (Test Admin, HP2026) on emulator-5588.
3. Device-check 0.3.33 (no device check yet): `5cqm`, `2b7d`, `znbm`, `aunm`,
   `1xof`, `dbcw`, `hftq`, `9m8o`, `9cll.5`, `9cll.22`, `tk7j`, `e2ju`.
4. `digitva-povs` (owner gets SMTP limits and relay logs for 21 and 23 Nov;
   86 staging users need a resend if wanted); `hftq` (owner looks at
   private/screenshots/supervisor-phone-2026-11-24), `flkc`.
5. Training `digitva-9qer`, `q3iu` (owner supplies
   `app/services/training_corpus/english_v1.txt`; flows 96-98; N11; DEMO01).
6. `dxg1` (server picker page, not before 2027-01-20), `p6fs.36`, `088j`,
   `3vj8`.
7. P1 owner action: `yacr`, `ddfx`, `77ti`, `zkgx`; partly done `yeg3.1`,
   `9cll.22.3`, `r9lk`, `xjpk`, `xk41`, `rpqp`.
8. Refactor epic `digitva-r8nh`: next slices in the beads' notes; not started
   `.6`, `.7`, `.10`, `.18`, `.19`, `.21`, `.27`-`.29` (ask the owner first);
   bd memory `refactor-behaviour-preservation`; one writer on
   `app/__init__.py`.
9. `eizq`, `fthd`, `xxfz`, `xt9y`, `wawz` (CPU or edge model only); `f41g`:
    owner "dont fix for now". Queue search has no index yet (`digitva-wqz7`).
10. Approved 2026-11-27, not started (policy on main; owner's build order, then a writer):
    - `digitva-8wct` mandatory passkey-or-TOTP for admin, project PI, site PI,
      In-charge and every data manager; 14-day grace; admin reset, no
      recovery codes. Reverses `authentication-factors.md` for those roles.
    - `digitva-vg9c` data manager Project Setup: coding gates, units, grants
      via `authz.can_grant`; new case-key-details export; org-tree data
      managers see only staff names, village, birth date; drop their SmartVA,
      payload, COD snapshot and COD bucket exports; log every download.
    - `digitva-hwxy` consent placeholders editable per project; check the
      fill reads `contacts.dpo`.
    - Tidy: retitle epic `digitva-sn1` (only `sn1.1.7` open); `digitva-om65`
      not due until 2026-12-31.

## Boundaries still true

- Only the GH Committer, CI Runner, Deployer commits to main, pushes and
  deploys, on Team Lead's order; the full test runner runs suites; every
  landing has the Independent Reviewer's land (`reviewer-reviews-everything`);
  owner questions come from the session that did the work
  (`owner-questions-from-sessions`). `coordinator-owns-landing` is replaced.
- One backend pytest run at a time (the DB container has a 1 GiB limit, `-n 4`
  alone peaks near 800 MiB; bd memory `one-backend-run-at-a-time`).
- Staging deploys only via `scripts/deploy-staging.sh <full sha>` on the
  owner's go. Release builds only on CI.
- Coding is the same on web, Collect and Collect Plus
  (`coding-parity-all-surfaces`); Collect screens are frozen
  (`docs/design/collect-petrol-theme/README.md`); no WebView screens.
- Golden corpora are owner-approved and frozen. Required ICD-11
  postcoordination is a picker rule (icd11-code-selection-principles.md §4).
- On the owner's real phone: no PINs, passwords or system settings. Plus
  stays prerelease. No Fable agents.
- Ops gotchas (ingress restart, staging `docker exec`, ICD-10 import ban,
  builder prune): `docs/current-state/split-production-deploy.md`. Flaky tests
  and Expo worktree setup: `docs/current-state/test-harness.md`.

## Caveats

- Untracked on purpose: `docs/manuscript/` deck files, `.claude/launch.json`,
  Play screenshots. Dev DB: DEMO01 has English and Hindi narration.
- Test DBs: `minerva_test_codeapp`, `_consent`, `_pii`, `_cadre`, `_tst002`,
  `_sup` (and their `_gw*`).
