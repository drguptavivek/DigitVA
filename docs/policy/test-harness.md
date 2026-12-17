---
title: Test Harness Policy
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-17
---

# Test Harness Policy

## Architecture

The test suite uses pytest with a session-scoped PostgreSQL schema against the
`minerva_test` database. Tests run inside Docker:
`docker compose exec minerva_app_service uv run pytest tests/ -v`

### Schema lifecycle

- **Session start** (`conftest.pytest_sessionstart`): terminate stale connections,
  create schema via `db.create_all()`.
- **Session end** (`conftest.pytest_sessionfinish`): drop schema, dispose engine.
- **No per-class or per-test DDL.** The schema is created once and shared.

### Choosing a test database: one per tree

`TestConfig.SQLALCHEMY_DATABASE_URI` takes `TEST_DATABASE_URL` ahead of
everything else, falling back to `minerva_test` on the configured host. **A
worktree that is not on the same migrations as the shared checkout must set
`TEST_DATABASE_URL` to a database of its own.** The server already carries
several (`minerva_test_a`, `_b`, `_c`); add one rather than contend for the
default.

    TEST_DATABASE_URL=postgresql://<user>:<pass>@minerva_db_service:5432/minerva_test_<tree>

The name must contain `test`, or `conftest.pytest_configure` skips its
stale-connection cleanup.

### Parallel runs (pytest-xdist)

The full suite runs in parallel inside one pytest process:

    docker compose exec -T -e TEST_DATABASE_URL=postgresql://minerva:minerva@minerva_db_service:5432/<db> \
      minerva_app_service uv run --no-sync python -m pytest tests -q -p no:cacheprovider -n 4 --ignore=tests/migrations

then `tests/migrations` serially (`make test-parallel` does both). Under xdist a
worker died in the migration tests and its queued tests silently never ran
(`digitva-rd0u`).

`make check-py TEST_DB=<db>` is the faster path, about 12 minutes: it runs the
whole of `tests`, migrations included, under `-n 8` (`PYTEST_WORKERS`
overrides) through `scripts/run-check.sh`. `tests/conftest.py` queues
`tests/migrations` first. The script fails the run, even when pytest exits 0,
if the log shows a dead or crashed worker, or if fewer tests ran than were
collected. If the guard fires, rerun with `make test-parallel`.

- **Per-worker databases.** Each xdist worker (`gw0`..`gwN`) runs against
  `<db>_<worker>`, e.g. `minerva_test_pii_gw0`. `conftest.pytest_configure`
  creates it on first use (under an advisory lock, through the `postgres`
  maintenance database) and repoints `TestConfig` and `TEST_DATABASE_URL` at
  it, so the stale-connection cleanup, `create_all` at session start and
  `drop_all` at session end touch that worker's database only. The databases
  are left in place (empty schema) for the next run; drop them with the base
  database when a tree is retired.
- **The controller touches no database.** With `-n N` (N > 0) the controller
  process runs no tests and skips every database hook. `<db>` itself is not
  used in a parallel run; it need not exist.
- **Files stay on one worker.** The controller turns xdist's default
  `--dist load` into `--dist loadfile`: each migration test module creates and
  drops a fixed-name scratch database, and a class's `setUpClass` fixtures
  should be built once, not once per worker. Do not pass `--dist load`.
- **A crashed worker fails the run.** The controller also sets
  `--max-worker-restart 0` unless you pass one: xdist would otherwise respawn
  crashed workers (each with a new `<db>_gwN`) and can end with "no tests
  ran". A summary with fewer tests than expected is a failed run, not a fast
  one. The usual crash is memory: four workers need about 2 GB, so the dev
  override raises `minerva_app_service` to 3g (production keeps 1g; do not
  run `-n 4` in a 1g container).
- **subTest parameters cross a process boundary.** execnet cannot serialise
  enums, UUIDs or Decimals, so `conftest.pytest_report_to_serializable` sends
  any other subTest value as its `repr`. Results are unaffected; only the
  label in a parallel failure report shows the repr.
- **Serial is unchanged.** `-n0` or `-p no:xdist` runs exactly as before, on
  `<db>` itself. Use it for a single file or when bisecting.
- **Budget PostgreSQL memory too.** Parallel migration scratch databases share
  the database container even when worker databases are separate. If the
  database's memory limit is 1 GB, use `-n2` or serialize migrations; inspect
  Docker OOM/recovery evidence before treating a connection-error cascade as
  application failures (`digitva-07lz`). Do not raise shared runtime limits
  or weaken assertions to make a test run pass.
- **One run per base database.** Parallelism lives inside one run. Two runs
  on the same `<db>` share the same worker databases and terminate each
  other's connections, exactly as two serial runs on one database would. The
  single-runner rule in `CLAUDE.md` stands.
- **New tests must be parallel-safe across files.** Anything a test creates
  outside its database (a scratch database, a Redis key, a file path) needs a
  name no other test file uses, or a `uuid` suffix.

**Why it is not optional.** Session teardown calls `db.drop_all()`, which orders
drops from `db.Model.metadata` -- the models *this* tree imports. A table created
in that database by another tree's migration is not in this tree's metadata, so
`drop_all` never learns it must go first, and any parent it references will not
drop either:

    DROP TABLE mas_org_unit
    DETAIL: constraint fk_map_org_unit_coding_gate_org_unit_id_mas_org_unit
            on table map_org_unit_coding_gate depends on table mas_org_unit

That is not a flake and serializing runs does not help. It persists until the
missing model lands in every tree or the database is rebuilt, and it fails in
session setup -- so it presents as the whole suite being broken, in a tree whose
own code is fine. The general rule: **`drop_all` cannot order a table its
metadata has never seen.**

Sharing one database across trees also means whoever runs second terminates the
first run's connections (`pytest_configure` issues `pg_terminate_backend`
against every other backend on the database), and the victim fails in ways that
read as application bugs. Separate databases remove that class of collision
outright; serializing runs only narrows the window.

**One-off containers.** The image entrypoint runs `boot.sh`, which attempts
`flask db upgrade` against the dev database. A throwaway `docker run` for a
test database therefore needs `--entrypoint sh`, or it migrates something you
did not mean to touch on its way to doing what you asked.

### Opt-in migration database template

To compare full runs at eight workers, run the same selection with and without
`-p tests.migrations.template_database` in `ARGS`:

```sh
make check-py TEST_DB=minerva_test_h8846 \
  ARGS='tests -n 8 -p tests.migrations.template_database --durations=20'
```

The plugin builds one test database at revision `6c11b620f48f` in a separate
process and removes it after the run. An eligible migration test clones it
into a fresh scratch database and upgrades from there. The template must be
at or before the setup revision and strictly before the migration under test.
Full-chain, fresh-install and bespoke-schema tests still start from an empty
database, as do tests that exercise revisions at or before the cutoff.
Use the check runner's wall time, which includes template creation and cleanup.
The single-runner rule applies because the per-file scratch database names are
fixed.

The schema-drift checks share one database built by replaying Alembic from
empty to all heads. Each check uses its own read connection.

### Timing-based ordering experiment

The four-worker `--duration-order-from` experiment took 8m39s and failed
40 tests. The same suite passed in 9m25s with the standard ordering.
The option was removed. The remaining test isolation failures are tracked
in `digitva-40y9r`.

### Isolation: class transaction plus per-test savepoint

Nothing a test class writes ever reaches the database. `BaseTestCase`
(in `tests/base.py`) joins the scoped session to an external transaction:

1. `setUpClass()` opens one connection, begins a transaction on it, and binds
   `db.session` to that connection with `join_transaction_mode="create_savepoint"`.
   Base fixtures and class fixtures are seeded inside this transaction.
   Workers reuse the hashes of the three fixed base fixture passwords when
   creating fresh users for each class.
2. `setUp()` opens a SAVEPOINT on that connection, one level inside the class
   transaction.
3. `tearDown()` rolls back to the per-test savepoint. Class fixtures survive for
   the rest of the class.
4. `tearDownClass()` rolls back the class transaction and closes the connection,
   so no class can leak rows into another.

Because the session joins through a savepoint of its own, `db.session.commit()`
inside a test — from test code or from route code — only releases the session's
savepoint. Committing more than once in a test is safe; DDL such as materialized
view creation is rolled back with everything else, so a test that queries an MV
must build it itself.

Flask-SQLAlchemy's `Session.get_bind()` ignores an explicitly bound connection,
so `conftest.pytest_sessionstart` installs `ExternalTransactionSession`
(`tests/base.py`) as the session class before any session is used.

**Exception — code that opens its own engine connection.** Code that goes to
`db.engine` directly (the ODK connection guard keeps its state outside the
request transaction by design) runs on another connection and cannot see rows
held in the class transaction. Such a class sets `isolate_in_transaction = False`,
writes for real, and MUST delete what it created in its own `tearDownClass`.

**`_login()` and Flask-Login's cache.** The app context lives for the whole
pytest session, so `g._login_user` survives between requests. `_login()` clears
it before injecting the new session; without that a second `_login()` inside one
test is a silent no-op and any privilege-boundary assertion after it passes
vacuously.

### Base fixtures

`BaseTestCase._seed_base_fixtures()` creates shared reference data (admin,
project-PI, coder users; one project; one site) inside each class's transaction,
so every class gets a fresh copy. Class-level fixtures that reuse shared ids
(the BASE research project and site, form types, languages) must still be
get-or-create — see Rule 5 — because helper code and some tests seed the same
rows.

## Rules

### 1. Use BaseTestCase, never plain unittest.TestCase for DB tests

Any test that touches the database must inherit `BaseTestCase`. Never call
`db.drop_all()`, `db.create_all()`, or `db.session.remove()` in test
setUp/tearDown.

### 2. Never create a second Flask app inside tests

`conftest.pytest_sessionstart` creates one session-scoped app and pushes its
context for the entire session. Do **not** call `create_app(TestConfig)` inside
test methods, setUp, or setUpClass. Use `from app import db` directly — the
session-scoped context is already active.

**Exceptions.** Four places need an app the session app cannot be: the
migration guards (`tests/migrations/test_schema_drift.py`,
`test_attachment_state_backfill.py`) run `flask db upgrade` against a throwaway
database, and the object-store tests (`tests/services/test_attachment_store.py`
and everything importing its `make_s3_app`) need `ATTACHMENT_STORE=s3` without
imposing it on the session app. All four build the app through
`tests.base.create_app_without_celery_takeover()`, use a nested app context, and
never touch the shared session schema. No other test may follow them — and any
that does must go through that helper (see rule 7).

### 3. Tests that mock db.session do not need create_app

If a test mocks `db.session` or patches `app.db`, it can use those mocks
directly under the session-scoped context. No local app instance is needed.

### 4. Use unique IDs for class-scoped fixtures

Subclasses that add their own fixtures in `setUpClass` must use unique IDs
(e.g. `PROJECT_ID = "MYTEST01"`) to avoid conflicts with base fixtures and
other test classes in the same session.

### 5. Class-level fixtures that reuse shared IDs must be get-or-create

`setUpClass` runs outside the per-test savepoint and its writes are committed,
so they live for the whole session. Any class-level insert that reuses an ID
another class may also use — `BASE_PROJECT_ID`/`BASE_SITE_ID`, a derived
`FORM_ID`, reference rows such as `mas_languages` or `mas_form_types`, or a
fixture shared with a subclass — must be get-or-create (`db.session.get` or a
scalar select), never an unconditional insert. An unconditional insert raises
`UniqueViolation` the moment another class has already committed the row, and
the poisoned scoped session then breaks every later class.

For the legacy `va_research_projects` / `va_sites` rows use the shared helper
`BaseTestCase._ensure_base_research_project_and_site()`. It is opt-in: call it
from `setUpClass` when the class needs those rows; `_seed_base_fixtures()` does
not create them.

Two classes must not share a site ID across different projects: the analytics
MVs join `va_project_sites` on `site_id` alone, so a second active project-site
row for the same site duplicates every submission row in the MV.

### 6. Keep tests that don't need DB lightweight

Tests for pure functions, template rendering, or fully-mocked service calls
may use plain `unittest.TestCase` without inheriting `BaseTestCase`. Do not
pull in database infrastructure for tests that never touch it.

### 7. A test that changes global state must restore it

The app, its `extensions` dict and the Celery process globals are **session
scoped**: whatever a test leaves in them is what every later module sees. Two
real leaks came from this and both are fixed at the source:

- Stubbing an extension (`app.extensions["celery"] = object()`) must save the
  previous value and restore it from `addCleanup`/`tearDown`, including the case
  where the key was absent.
- Building a second app must not let it take over Celery. `celery_init_app`
  calls `set_default()`, and `Celery.__init__` also makes itself *current*, so a
  throwaway app silently becomes the app every `shared_task` resolves against —
  and `FlaskTask.__call__` then pushes that app's context and config. Use
  `tests.base.create_app_without_celery_takeover()` (see rule 2 for when a
  second app is allowed at all), which restores both globals.

The same applies to `app.config` overrides, `ATTACHMENT_STORE` in particular:
flip it through a helper that restores the old value and drops the cached
`app.extensions["attachment_store"]` — `DbBackupBase._pin_local_store` is the
pattern.

### 8. Use unique names for unique-constrained fields in tests

When creating test data inside savepoint-rollback tests, use unique names for
fields with unique constraints (e.g. `connection_name`). This prevents
conflicts when `commit()` inside the test releases the savepoint, making the
row visible to subsequent tests in the same class.

### 9. Isolate tests that trip the method-not-allowed ban

A route test that POSTs to a GET-only route (expecting 405) counts toward the
method-not-allowed IP ban. Every test-client request comes from the shared IP
127.0.0.1, and the ban is stored in the dev Redis under
`digitva_cache:digitva_test_method_not_allowed:ban:127.0.0.1` for one hour. After
a few runs every test-client request gets 403. Give such a test its own
`METHOD_NOT_ALLOWED_BAN_PREFIX` and `METHOD_NOT_ALLOWED_BAN_COUNTER_PREFIX`
(see `setUp` in `tests/test_request_method_abuse_control.py`).

### 10. Targeted runs miss the textual coverage guard

When a diff adds or changes a function that reads coding workflow state
(`VaSubmissionWorkflow`, `workflow_state`, analytics materialized views), add
`tests/test_duplicate_exclusion_coverage.py` to the targeted pytest set. It is
a textual guard (`COVERED_HELPERS` and `EXEMPT`) that the full suite catches
but a targeted run does not. Reviewers apply the same rule when they pick tests
to run for a diff.

## Checks that cannot fail for what they appear to test

Four separate times in one week a check passed while proving nothing. They
did not share a bug — each one was honest about its own logic. What they
shared is that the **subject of the assertion was absent**, so the
assertion passed against nothing:

- a migration replay that replayed the in-tree revisions rather than the
  committed chain, so a broken `down_revision` on origin could not surface
- two test classes whose `setUpClass` errored on a missing FK row (see the
  dual-table trap below); an errored class is not a failing class, and the
  suite stayed green
- a per-unit coding-gate test whose call short-circuited on a null
  `org_unit_id` and never reached the gate logic at all — it also passed the
  wrong form id, so the query it did run saw zero rows
- a redaction test written against a fixture (`DataManagerDashboardTests`)
  whose `coder_name`, `reviewer_name` and allocation-name columns are all
  empty, so "the name is gone after redaction" was true before redaction too

### Rule: assert the subject is present before asserting it is absent

Any test of the form *"X is not there after we do Y"* must first assert that
**X is there before Y**. Without that line the test cannot distinguish the
behaviour it is named for from a fixture that never contained X.

This applies most sharply to redaction, filtering, scoping and exclusion
tests, which are exactly the tests that guard access to personal data — and
exactly the ones whose silent passing is most expensive.

Two supporting habits:

- **A positive control in the same test.** Where the behaviour is
  differential ("this project is affected, that one is not"), assert the
  affected case in the same test. If the machinery is dead, the control
  fails and tells you so; the negative case alone cannot.
- **Treat an errored `setUpClass` as the whole class unverified.** pytest
  reports it distinctly from a failure and it is easy to skim past. A class
  that errored in setup has tested nothing, regardless of what the summary
  line says.

### Rule: patch the module object, not a dotted path through a package

`monkeypatch.setattr("pkg.module.attr", value)` resolves `pkg.module` by
attribute traversal, not by import. If the package's `__init__.py` re-exports a
name from the submodule, that name in the package namespace is the **function**,
and the traversal stops there: the patch hangs a stray attribute off a function
object and the real module global is never touched.

`app/decorators/__init__.py` does exactly this with `role_required`, so
`monkeypatch.setattr("app.decorators.role_required.current_user", stub)` is a
silent no-op. `raising=False` suppresses the one complaint that would have
surfaced it.

Patch the module object instead:

```python
_decorator_module = importlib.import_module("app.decorators.role_required")
monkeypatch.setattr(_decorator_module, "current_user", stub)
```

and do not pass `raising=False` to silence a target you have not verified --
that flag is for attributes that legitimately may not exist, not for making a
bad path quiet.

This one is worth calling out separately because the vacuity is structural
rather than fixture-shaped: nothing about the test data is wrong, and the test
reads correctly. Whether it fails loudly depends only on which branch the
un-patched object happens to take. The case that found it was patching a
`current_user` stub; it failed only because an anonymous user 401s on the deny
path. The same mistake on an admit-path test would have passed while asserting
against a decorator it never touched.

### Rule: when mutation testing, defeat the bytecode cache

CPython validates a cached `.pyc` against the source file's **size and
mtime**, not its contents. Two mutants of the same file that happen to be the
same length and are written in the same second are indistinguishable to that
check, so the second run silently executes the first one's bytecode.

This is not hypothetical. Mutating a gate to `if False:  # MUTATION: gate
never denies` and to `if True:  # MUTATION: gate always denies` produces two
files of exactly 40 characters on that line and identical total size. Written
a second apart, the never-denying and always-denying mutants failed
*identically* -- which is impossible, and was the only reason anyone noticed.
A bind-mounted worktree makes it worse: the container writes `__pycache__`
into the host tree, so the stale bytecode survives between containers.

Run mutations with `PYTHONDONTWRITEBYTECODE=1` or `python -B`, or vary the
mutants' length deliberately.

A mutation test measuring the previous mutant is the purest form of what this
section is about: it cannot fail for what it appears to test, and it fails
**open** -- the report says "positive controls verified" on evidence that
measured nothing. Note also what caught it: not a check, but noticing that a
result contradicted the mechanism. Keep enough of a model of what *should*
happen to recognise an impossible answer.

### Rule: a missing fixture can make an authorization test vacuous too

Three route tests for the viewer roles returned 500 because the analytics
materialized views did not exist -- conftest drops them and never rebuilds
them. Authorization had passed; only the MV query failed. Had those tests
asserted `!= 403` rather than `== 200`, they would have gone green while
proving nothing about either the route or the view.

Assert the status you actually expect. `not forbidden` is not a proof of
`reachable`, and on a route whose gate you are changing, the difference is
the whole test.

## Seeding a project: the dual-table trap

This repository keeps **two** project tables and **two** site tables, and
different foreign keys point at different ones:

- `va_forms.project_id` -> `va_research_projects`
- `va_sites.project_id` -> `va_research_projects`
- `va_project_sites.project_id` -> `va_project_master`

So a fixture that seeds only `VaProjectMaster` — the newer org-model master
table, and the one most people reach for — fails at the first `va_forms` or
`va_sites` insert with

    insert on va_forms violates fk_va_forms_project_id_va_research_projects

**Seed both project rows, and both site rows** (`VaSiteMaster` and `VaSites`),
matching the pattern in `tests/services/test_runtime_form_sync_service.py`.

This is not a quirk of one test. On 2026-09-18 it broke two separate new test
classes within an hour of each other, and in both cases the failure was in
`setUpClass`, which means **every test in the class errored without running a
single assertion**. Both times the suite reported errors rather than
failures, and both times the feature under test was entirely unverified while
looking merely "a bit red".

When a `setUpClass` errors, treat the whole class as unverified rather than
as a flaky fixture to retry.

## Key files

| File | Purpose |
|------|---------|
| `tests/conftest.py` | Session-scoped schema, connection cleanup |
| `tests/base.py` | `BaseTestCase` with savepoint rollback, shared fixtures |
| `config.py` (`TestConfig`) | Test database URL, pool settings, CSRF secrets |
