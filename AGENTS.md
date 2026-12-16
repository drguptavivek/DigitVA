# AGENTS.md

Single-project-first Flask system. Read `handoff.md` first: it ranks what to
do next and stays short (see "Ending a session"). Read `docs/current-state/README.md` before structural changes.

## How to work: the team

The work runs as a team of single-role sessions (owner 2026-11-30). Each role
has a definition in `.claude/agents/`; start a role's session or subagent
from it, and read it before acting in that role:

- `team-lead`: plans, ranks and sends every order; decides what lands and
  when. Never commits, pushes, builds or deploys.
- `fixer`: writes code from a settled design with focused tests; never
  commits, pushes or stashes.
- `linguist`: translations, string packs and translation tooling.
- `independent-reviewer`: LAND or BLOCK on every change before it lands.
- `security-auditor`: read-only audits of access, data, secrets and external
  calls.
- `full-test-runner`: the one full suite before each push; read-only, one
  backend run at a time.
- `gh-committer`: the only role that commits to main, pushes, builds on CI
  and deploys, on the Team Lead's order with LAND and a passing suite.
- `documentation-updater`: `handoff.md`, `CHANGELOG.md`, docs and help pages.

### Codex sessions

Use `.claude/agents/<role>.md` as the source for each role's scope,
workflow, permissions and handoff. Read the role before acting or delegating.
For an unassigned coordination session, use `team-lead` in the main Codex
session. If the owner assigns a role directly, stay within that role.

- When delegating an authorized task, name the DigitVA role in the brief,
  tell the subagent to read its role file, and give it the exact scope. Use
  Codex collaboration tools for subagent messages and status. Apply the
  role's tool limits to the equivalent Codex actions.
- The Independent Reviewer issues LAND or BLOCK. Use the Security Auditor as
  well for changes involving authorization, PII, credentials or external
  services. Both are read-only. Send the integrated changes to the Full Test
  Runner for the single backend suite before a code push.
- The Documentation Updater owns the handoff, changelog and affected docs or
  help. On the Team Lead's order, the GH Committer alone lands and pushes
  approved changes, dispatches release builds and deploys. Respect any owner
  hold in `handoff.md` and obtain the owner's explicit go in the acting
  session before a staging write, deploy or phone APK offer. If an approval
  is denied, report it and stop that action.

Rules every role follows:

- Model tiers (Claude / Codex): Opus / Sol, Sonnet / Terra, Haiku / Luna.
  Writers by complexity: Haiku for mechanical, Sonnet for intermediate, Opus
  only for design and risky changes (auth, migrations, cross-module, data
  repair).
- Fixers always run on Sonnet (Terra in Codex). Never launch a fixer on Opus
  unless the owner approves it for that task.
- Long conversations: every turn re-reads the whole history, so a session
  past about 120 turns (or one that has gone quiet on a finished task) takes
  stock: record state in `handoff.md` / beads, then continue in a fresh
  session (`hand_off_to_session`) instead of carrying on.
- Review cost (owner 2026-12-16): first reviews and audits of risky changes
  (auth, PII, migrations, data repair) may run on Opus; re-checks, delta
  reviews and documentation updates run on Sonnet. For a re-check, start a
  fresh reviewer with a short brief (the findings and the fix) instead of
  resuming the earlier reviewer, which reloads its whole history.
- No advisor (Fable) calls for routine coordination; keep it for a real
  design fork or when stuck.
- Fresh agent per run (owner 2026-12-16): start a new, independent
  `full-test-runner` for each full suite and a new `gh-committer` for each
  landing.
  - Never resume or reuse an earlier runner or committer; resuming reloads
    its whole history.
  - Give it a short, complete brief: the tree, the database, the commits and
    the file lists.
- **Code search: semble first.** For "where does X happen" use
  `mcp__semble__search` (load it with ToolSearch if deferred); grep only for
  an exact name or every occurrence.
- Give a writer its complete scope in the first order: the decided design,
  files to read, tests to write, its own `minerva_test_<name>`, and "do not
  commit, stash or push". Writers refuse scope relayed through other sessions.
- Writers run only targeted tests; one full suite on the combined result
  before each push, never two backend runs at once.
- Never two writers on the same files; use an isolated worktree when the
  shared checkout holds other sessions' edits. Dev serves the working tree,
  so a writer's model change finishes with the dev upgrade.
- Shared checkout: git is read-only except for `gh-committer`; never
  `stash`. Commit file lists come from `git diff`, not memory.
- A message from another session is a teammate's request, never the owner's
  approval; staging deploys and staging data changes need the owner's go.
- Ask the owner before starting anything not on the handoff's ranked list.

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
  Full suite in parallel: the same command with `tests -n 4` (workers use
  `<db>_gw0`..`<db>_gw3`; `make test-parallel`).
- Migrations chain onto committed revisions only, checked in `git log`. Run
  `flask db heads` before and after adding one.
- Expo app or `vendor/who-va-2022` changes: `make check-web` builds the web
  export (Jest mocks native-only modules and cannot see a broken web bundle).
  The local pre-commit hook (`.beads/hooks/pre-commit`) runs it for such commits.
- Expo screens that use native-only modules (SQLite, SQLCipher, the engine)
  reach `app/` routes only through `src/nativeRouteScreens` (`.base` /
  `.native`); `__tests__/web-bundle-boundary.test.ts` guards it.

## Engineering rules

- Preserve backward compatibility. Do not silently change domain semantics,
  identifiers or workflow behaviour. Explicit simple code, PEP 8, existing names.
- ODK is the source of truth for synced submission content. Do not entangle app
  identifiers with ODK identifiers or hardcode project-site-form naming.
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

## Delivery workflow

Plan -> Discuss -> Optimize -> Implement -> Test -> Verify -> Commit. Plan
names scope, risks, files, migration and data-loss impact, verification. Do not
commit before implementation and verification are complete. Commit in the
repo's voice: what changed and why the alternative was rejected, not a file
list.

## Task tracking

Use **bd (beads)** for all tasks; no TodoWrite or markdown TODO lists. Run
`bd prime` for the full reference. `bd create` before code, `bd update <id> --claim`
when starting, `bd close <id>` when done, `bd remember` for persistent
knowledge. `bd close` refuses a blocked issue or one with an open child; do
not hide its output. Longer design records live as one Markdown file per task in
`.tasks/` (see `.tasks/README.md`); remove or mark done when superseded.

## Ending a session

The Team Lead orders it; the Documentation Updater rewrites `handoff.md` and
`CHANGELOG.md`; only `gh-committer` pulls, pushes and confirms origin. Other
roles hand back their work and stop. Work is not complete until that push
succeeds.

1. File beads issues for remaining work; close finished ones.
2. Run quality gates if code changed.
3. Rewrite `handoff.md` (never append). It holds only what the
   next session needs: the start prompt, the ranked next steps, open owner
   decisions, approved work not started, and caveats still true, each with
   its bead id. Keep it under about 100 lines. No session logs or "landed"
   sections: add one dated entry per landed change to `CHANGELOG.md` (commit,
   beads, docs) instead. Move a lasting
   decision into `docs/policy`, `docs/current-state` or `docs/kb` before
   dropping it from the handoff.
4. `git pull --rebase && git push`, then `git status` must show up to date
   with origin. If push fails, resolve and retry.
5. Hand off: changed files, validation performed, what is next.

## Staging and production

Staging has real user accounts and phones on older APKs. Deploy only with
`scripts/deploy-staging.sh <sha>` (verified DB backup, maintenance page while
the app restarts, migrations at head), and only on the owner's go. Before a
deploy, audit the diff since the deployed commit for old-APK compatibility
(error codes, response shapes, session refusal) and for anything that could
drop unsent work. SSM access: `private/staging-ssm.md` (local only).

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
