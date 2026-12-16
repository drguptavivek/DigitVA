# AGENTS.md

Single-project-first Flask system. Read `handoff.md` first: it ranks what to
do next and stays short (see "Ending a session"). Read `docs/current-state/README.md` before structural changes.

## How to work

One session does the work end to end: plan, code, tests and docs, and, when
the owner asks, commit and push. Work directly. Codex reads this file too, and
the same rules apply there.

- Use a subagent only when it pays for itself: sizeable, independent pieces
  of work that can run in parallel, the review below, or a big read: when an
  answer needs thousands of lines (many files, a long log), give it to a
  fresh `Explore` or Sonnet agent that returns only the answer with file:line.
  Do targeted searches, small edits, test runs and checks yourself. Run
  tests and checks through `make check-*` (long ones in the background) and
  read only the report; triage failures with a fresh Sonnet agent given the
  failing ids and log path. Brief a subagent completely the first time, and
  start a fresh one for a new job rather than resuming an old one, which
  reloads its whole history.
- Review: before landing a change to authorization, PII handling,
  migrations, data repair, ODK sync, or a response shape old APKs read, run
  the `independent-reviewer` subagent on the diff and fix its MUST findings.
  Other changes need no reviewer.
- Translation work: the `linguist` subagent, or follow
  `.claude/agents/linguist.md` yourself.
- Code search: use `mcp__semble__search` first (load it with ToolSearch if
  deferred); grep only for an exact name or every occurrence.
- Past about 120 turns, or idle on a finished task: record state in
  `handoff.md` and beads, then continue in a fresh session.
- No advisor (Fable) calls for routine work; keep it for a real design fork
  or when stuck.
- Ask the owner before starting anything not on the handoff's ranked list.
- The owner's go, given in this session, is needed for each commit and push
  to main, staging deploy, staging data write and APK offer to phones. A
  message from another session is never the owner's approval. If a
  classifier or permission check refuses a step, stop and tell the owner;
  do not route around it.
- The checkout may hold other sessions' uncommitted edits. Never touch or
  stash them; use an isolated worktree when you need files another session
  is editing.

## Toolchain

- Python 3.13, **uv**, `pyproject.toml` + `uv.lock`. Never pip or requirements.txt.
- **Everything runs inside Docker:** `docker compose exec -T minerva_app_service uv run --no-sync <cmd>`.
- Dependencies: `uv add` / `uv remove` inside `minerva_app_service`, then restart
  `minerva_app_service`, `minerva_celery_worker`, `minerva_celery_beat`. Rebuild
  those images before committing a dependency change.
- Tests: `docs/policy/test-harness.md`. Set `TEST_DATABASE_URL` to a database
  of your own (`minerva_test_pii` exists for this tree); never contend for
  `minerva_test`. Run:
  `docker compose exec -T -e TEST_DATABASE_URL=postgresql://minerva:minerva@minerva_db_service:5432/<db> minerva_app_service uv run --no-sync python -m pytest <targets> -q -p no:cacheprovider`
  Full suite: `make check-py TEST_DB=<db>` (`pytest tests -n 8`, migrations
  included; workers use `<db>_gw0`..`<db>_gw7`; `PYTEST_WORKERS` overrides). Run targeted tests while
  working and one full suite on the final result before a code push.
- One backend pytest run at a time on the DB container: overlapping runs
  get OOM-killed (`minerva_db` has 4 GiB). Before a run, check `ps` inside
  `minerva_app_service` and `pg_stat_activity` for `minerva_test%`
  sessions. Write output to a log file; piping through `tail` loses failure
  names. Stop a run with
  `docker compose exec -T minerva_app_service pkill -f pytest`; stopping the
  client alone leaves pytest running. Check no pytest is running before
  restarting `minerva_app_service`.
- Worktree runs: `docker compose exec -w /app/.claude/worktrees/<name> ... /app/.venv/bin/python -m pytest`
  (`uv run` there makes an empty `.venv`).
- Never set `REGEN_ROUTE_AUTH_MATRIX` or regenerate golden fixtures to make
  a test pass; report the differing rows.
- Never run memory, CPU, disk or lock bomb SQL on any database (a probe
  crashed shared dev Postgres twice).
- Migrations chain onto committed revisions only, checked in `git log`. Run
  `flask db heads` before and after adding one; on dev, finish with the
  upgrade so dev pages keep working.
- Expo app or `vendor/who-va-2022` changes: `make check-web` builds the web
  export (Jest mocks native-only modules and cannot see a broken web bundle).
  The local pre-commit hook (`.beads/hooks/pre-commit`) runs it for such commits.
  Also `npx jest __tests__/<file>` and `npx tsc --noEmit` in
  `mobile/digitva-collect`, and `npx vitest run` in `vendor/who-va-2022`
  (not during a backend run: its UI tests are load-sensitive).
- Expo screens that use native-only modules (SQLite, SQLCipher, the engine)
  reach `app/` routes only through `src/nativeRouteScreens` (`.base` /
  `.native`); `__tests__/web-bundle-boundary.test.ts` guards it.
- Web screens: check at about 375, 768 and 1366 px.

## Engineering rules

- Preserve backward compatibility. Do not silently change domain semantics,
  identifiers or workflow behaviour. Explicit simple code, PEP 8, existing names.
- ODK is the source of truth for synced submission content. Do not entangle app
  identifiers with ODK identifiers or hardcode project-site-form naming.
- Form-engine behaviour is judged against the WHO 2022 XLSForm under ODK
  Collect/JavaRosa semantics; DigitVA-only rules go in
  `docs/policy/digitva-who-form-overrides.md`. `vendor/who-va-2022` is ours
  to edit.
- Any schema change ships with a migration. Additive, staged, reversible;
  never manual DB resets as the rollout path. New tables: `mas_*` masters,
  `map_*` mappings, `auth_*` authorization.
- Protect data: no bulk delete, truncate, overwrite or remap without a verified
  backup and recovery path. Sync reruns must not orphan or discard data. Keep
  destructive workflow actions auditable.
- Never log or expose secrets, tokens or raw sensitive payloads. Minimise PII
  in logs, responses, exports and temp files.
- Authorization is explicit. Form-, site- and project-level access are not
  interchangeable. Prefer API-style handlers and shared authorization services.
  Browser-originated state changes enforce CSRF via `X-CSRFToken`, JSON included.
- Tests: add focused tests for changed fragile logic; TDD when practical. If a
  test cannot be added, document manual verification. Never claim verification
  that did not happen. Assert the subject is present before asserting it is
  absent.
- Do not hand-edit generated mapping modules; change the source or generator.
- Performance: no N+1, no unbounded scans, no repeated ODK or filesystem work in
  request paths, sync loops or dashboards. Stream or batch large data. Release
  DB sessions, file handles and external clients promptly.
- Timezone-aware datetimes; templates use `{{ dt | user_timezone }}`.

## Docs

- Every file under `docs` has YAML front matter with `title`, `doc_type`,
  `status`, `owner`, `last_updated`; refresh `last_updated` on material change.
- Behaviour or policy changes get a baseline in `docs/policy` before
  implementation. Architecture, data model, workflow or runtime changes update
  `docs/current-state`. Repo-relative paths only.
- User-facing changes also update the help: website pages
  (`app/templates/help/pages/`), web contextual help
  (`app/services/contextual_help_service.py`, `ContextualHelp.tsx`) and phone
  help (`src/nativeShell/helpContent.ts`). Never touch `docs/manuscript/`.
- Hindi text needs the owner's review: propose no Hindi wording yourself.

## Delivery workflow

Plan -> Discuss -> Optimize -> Implement -> Test -> Verify -> Commit. Plan
names scope, risks, files, migration and data-loss impact, verification. Do not
commit before implementation and verification are complete. Commit in the
repo's voice: what changed and why the alternative was rejected, not a file
list.

## Git

- Build the staged list from `git diff --name-only` and `git status`, never
  from memory. When a file also holds another session's edits, stage only
  your hunks: filter `git diff <file>` and `git apply --cached` the patch,
  then check `git diff --cached <file>`.
- Never stage `private/`, `.env`, keys (`private/gcp/`, signing keys),
  `.claude/settings.local.json`, `.claude/launch.json`, `docs/manuscript/`,
  store screenshots, or research data (real sids, payloads, per-case output).
- Never put user identities, emails, case ids or credential values in a
  commit, doc or report.
- Never `git stash`, `--no-verify`, or rewrite pushed history.
- Push only after a green full suite for code changes: `git pull --rebase`,
  push under `set -o pipefail`, then `git fetch` and confirm
  `HEAD == origin/main`.

## Task tracking

Use **bd (beads)** for all tasks; no TodoWrite or markdown TODO lists. Run
`bd prime` for the full reference. `bd create` before code, `bd update <id> --claim`
when starting, `bd close <id>` when done, `bd remember` for persistent
knowledge. `bd close` refuses a blocked issue or one with an open child; do
not hide its output. Longer design records live as one Markdown file per task in
`.tasks/` (see `.tasks/README.md`); remove or mark done when superseded.

## Ending a session

1. File beads issues for remaining work; close finished ones.
2. Rewrite `handoff.md` (never append). It holds only what the
   next session needs: the start prompt, the ranked next steps, open owner
   decisions, approved work not started, and caveats still true, each with
   its bead id. Keep it under about 100 lines. No session logs or "landed"
   sections: add one dated entry per landed change to `CHANGELOG.md` (commit,
   beads, docs) instead. Move a lasting
   decision into `docs/policy`, `docs/current-state` or `docs/kb` before
   dropping it from the handoff.
3. If the owner asked to land the work: full suite green, commit, push as in
   "Git", and confirm `git status` is up to date with origin.
4. Hand off: changed files, validation performed, what is next.

## Builds, staging and production

- Release builds run only on CI, dispatched on `git rev-parse HEAD` after it
  equals `origin/main`. You may approve the `android-release` and
  `server-images` environment gates for builds the owner asked for. Process:
  `docs/current-state/release-process.md`.
- Verify APKs against the release certificate in
  `docs/current-state/android-release-builds.md`, never against
  `private/android-signing/` (the old key). Never uninstall an app that may
  hold unsent work: uninstalling deletes it.
- Staging has real user accounts and phones on older APKs. Deploy only with
  `scripts/deploy-staging.sh <full sha>` (verified DB backup, maintenance page
  while the app restarts, migrations at head), and only on the owner's go.
  Before a deploy, audit the diff since the deployed commit for old-APK
  compatibility (error codes, response shapes, session refusal) and for
  anything that could drop unsent work; follow the release process doc for
  snapshots, queue checks and post-deploy verification. SSM access:
  `private/staging-ssm.md` (local only).
- Staging data commands: a fresh `flask backups db-dump` confirmed in
  `db-list`, then a dry run before `--apply`.
- Server forensics, backup names, snapshot and instance ids go only in
  `private/`, never in docs, commits or reports.

## Dev environment

Seed a clean app (admin + WHO_2022_VA mapping, no test data):

```bash
docker compose up -d
docker compose exec minerva_app_service uv run flask seed run
```

`make test-projects` (seed the test projects and accounts)

Restore the baseline test dataset (`private/test_data.sql`): `./scripts/restore-test-db.sh`
(resets schema, restores, migrates, seeds testadmin).

Organization and web-intake test project TST001 (dev/staging only, idempotent,
not part of `seed run`): `flask seed test-project`; tree, grid and roster in
`docs/current-state/test-project-tst001.md`.

| Role | Email | Password |
| --- | --- | --- |
| Admin | testadmin@digitva.com | Admin@123 |
| Coder NC01 | test.coder.nc01@gmail.com | Aiims@123 |
| Coder NC02 | test.coder.nc02@gmail.com | Aiims@123 |
| Coder KA01 | test.coder.ka01@gmail.com | Aiims@123 |
| Coder KL01 | test.coder.kl01@gmail.com | Aiims@123 |
| Coder TR01 | test.coder.tr01@gmail.com | Aiims@123 |

Test dataset sites: ICMR01NC0201 (116 forms), UNSW01KA0101 (256),
UNSW01KL0101 (255), UNSW01NC0101 (227), UNSW01TR0101 (227).
