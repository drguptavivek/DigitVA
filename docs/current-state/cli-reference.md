---
title: CLI Reference
doc_type: current-state
status: active
owner: engineering
last_updated: 2026-12-16
---

# CLI Reference

All commands run inside the application container:

```
docker compose exec minerva_app_service uv run flask <group> <command> [options]
```

---

## `seed` — Bootstrap data

| Command | Description |
|---------|-------------|
| `seed run` | Seed languages, admin user, form types, field mappings. Safe to re-run. |
| `seed run --test` | Also create 5 test coder users (see [CLAUDE.md](../../CLAUDE.md) for credentials). |
| `seed test-project [--staging --actor-email EMAIL]` | Build test project TST001 (debug or testing app only). `--staging` (with `DIGITVA_ALLOW_TEST_SEED=1`) needs an active global admin as actor and creates no admin or `project_pi` account, with random unrecorded passwords. See [test-project-tst001.md](test-project-tst001.md). |

---

## `organization-demo` — Synthetic demonstration project

`organization-demo seed` creates the separate DEMO01 organization, ordinary
signed-in role accounts and synthetic starting cases. It requires
`DIGITVA_WEEKLY_DEMO_PROJECT_ID=DEMO01`, an explicitly supplied strong
`DIGITVA_DEMO_PASSWORD`, and development/testing mode or the staging-only
`DIGITVA_ALLOW_TEST_SEED=1` override. It refuses collisions with ordinary
projects/accounts and does not replace existing passwords.

`organization-demo reset --dry-run` validates the exact opted-in target and
reports counts. `organization-demo reset` first obtains a verified database
backup, then resets only synthetic operational data once per scheduled week.
The registered schedule is Sunday 23:00 Asia/Kolkata. Empty configuration
keeps the schedule disabled. See [organization-demo.md](../policy/organization-demo.md).

---

## `public-demo` — Public demo project

Refuses unless `PUBLIC_DEMO_ENABLED`. `--by` is an existing admin account (the
consent audit's actor). Policy: [public-demo.md](../policy/public-demo.md).

| Command | What it does |
| --- | --- |
| `public-demo setup --by EMAIL` | Create the public demo project (`PUBLIC_DEMO_PROJECT_ID`, default `PUB01`: organization, web intake `both`, self-coding, ICD-11/DORIS, English and Hindi narrations, recode window 5 minutes, medical records and death summary on), its site and web form, the template levels, the one unit `PUBDEMO`, and required consent with the seeded en and hi notice approved; or reset an existing one's policy settings. Idempotent; prints counts. |

## `training-demo` — Training & demo project (TRN01)

Needs `DIGITVA_TRAINING_PROJECT_ID=TRN01`; works in production once set. Output is
JSON with no case content. `--by` is the email of the administrator acting (the
grant audit trail's actor). Policy: [training-demo-project.md](../policy/training-demo-project.md).

| Command | Description |
|---------|-------------|
| `training-demo setup` | Create TRN01 (organization, web-only, ICD-11/DORIS, English and Hindi narrations), its levels, the Trainee cadre and the fixed district and CHC units, or confirm an existing one. Idempotent. Refuses an existing TRN01 that is not organization/web-only or has ODK mappings. |
| `training-demo create-session --name "..." [--coder-slots 20] --by EMAIL` | Create a session: root unit, `--coder-slots` (1 to 100, default 20) coder-slot units and 10 pseudonymised case copies per slot from the ODK form `UNSW01NC0101` (source cases repeat across slots beyond the ~200-case corpus). Prints the session summary and replacement counts. |
| `training-demo check-source [--form-id UNSW01NC0101] [--limit N]` | Read-only: pseudonymise the source cases (each once; all by default) in memory and print counts only (cases checked, replacements by type, cases that still hold an original value by kind). Writes nothing; needs no training tables. |
| `training-demo list-sessions` | Sessions with participants by role, coder slots used and cases coded. |
| `training-demo add-participant CODE EMAIL [ROLES] [--role ROLE]... --by EMAIL` | Add an existing user (never creates one) in one or more roles, all or nothing: a comma-separated `ROLES` or repeated `--role`. A role is `death_reporter`, `interview_supervisor`, `interviewer`, `coder` or `reviewer_data_manager`. A coder takes the next free slot. |
| `training-demo remove-participant CODE EMAIL ROLE --by EMAIL` | Deactivate that participation's grants; adding again reactivates them. |
| `training-demo report CODE --by EMAIL [--csv FILE] [--cases-csv FILE]` | Print the session report's totals as JSON (no case content); optionally write the coder table and the coded-case table as CSV. Holds the answer key: keep the files private. |
| `training-demo close-session CODE --by EMAIL` | Deactivate every active participant's training grants. Nothing is deleted. |
| `training-demo reopen-session CODE --by EMAIL` | Reactivate the grants of participants still active. |
| `training-demo backfill-smartva [--session CODE] [--apply] [--revert] --by EMAIL` | Copy each training copy's source SmartVA result onto copies that lack one (digitva-8jhxc), in every active session or `--session`. A dry run that prints counts unless `--apply`; rerunning adds nothing. `--revert --apply` deactivates only the results this backfill added, in any session (audited). |

---

## `users` — User management

Detailed policy: [`docs/policy/user-management-cli.md`](../policy/user-management-cli.md)

| Command | Description |
|---------|-------------|
| `users list` | List all users with status and admin state. |
| `users search --query=FRAG` | Search by email or display name (case-insensitive). |
| `users list-grants [--email=...]` | List access grants, optionally filtered by user. |
| `users create --email=... --name=...` or `users create --phone=... --name=...` | Create a user (no grants assigned); the password is generated, never typed. Email, unverified: a verification email goes and opening it emails the password. Email with `--email-verified`: the password is emailed now (nothing is created if it cannot be sent). No email: a 10-digit `--phone` is required and the password is printed once to the terminal. |
| `users reset-password --email=...` or `--mobile=...` | Break-glass: generate a new password, print it once to the terminal, end every session (`--onboarded/--require-password-change` optionally sets the terms flag). Fails without changing anything if the breach check is unreachable. |
| `users grant-admin --email=...` | Grant or reactivate global admin. |
| `users revoke-admin --email=...` | Deactivate global admin grant. |
| `users set-status --email=... --status=active\|deactive` | Activate or deactivate a user. |

Additional `users create` options: `--landing-page` (default: `coder`), `--timezone` (default: `Asia/Kolkata`), `--language` (repeatable), `--phone` (a 10-digit mobile number also becomes the sign-in number and must be unique; see `docs/policy/mobile-sign-in.md`), `--email-verified/--email-unverified`.

---

## `auth` — Break-glass sign-in recovery

Detailed policy: [`docs/policy/authentication-factors.md`](../policy/authentication-factors.md) section 8.

| Command | Description |
|---------|-------------|
| `auth reset-factors EMAIL --reason="..."` | Clear a user's active passkeys and inert legacy factor records; end every session; email a single-use, one-hour recovery link. Prints the link only if the email could not be sent. |

Run from a shell in the app container (shell access is the safeguard — no
further check). Never creates a user or changes a role; never prints an
existing secret. Requires `--reason`; exits non-zero for an unknown email.

---

## `form-types` — Form type management

| Command | Description |
|---------|-------------|
| `form-types list` | List all registered active form types. |
| `form-types register --code=... --name=...` | Register a new form type. Options: `--description`, `--template`. |
| `form-types stats --code=...` | Show statistics for a form type. |
| `form-types deactivate --code=...` | Soft-delete a form type (confirms first). |

---

## `org` — Organization master data

```bash
docker compose exec minerva_app_service uv run flask org seed-template <project_id> [--no-cadres]
docker compose exec minerva_app_service uv run flask org export <project_id> --out organization.xlsx
docker compose exec minerva_app_service uv run flask org odk-choices <project_id> [--out choices.csv]
docker compose exec minerva_app_service uv run flask org import <project_id> organization.xlsx            # dry run
docker compose exec minerva_app_service uv run flask org import <project_id> organization.xlsx --apply [--deactivate-missing]
```

Policy: `docs/policy/organization-model.md`.

## `xlsform` — The project's ODK form

```bash
docker compose exec minerva_app_service uv run flask xlsform diff --workbook <deployed.xlsx> --project <project_id> [--form-id <odk_form_id>]
```

Lists the survey rows and choices only the deployed workbook has, only the
generated form has, and the rows both have whose type, relevance, constraint,
calculation or choice filter differ. Nothing is merged or written. Policy:
`docs/policy/va-form-project-configuration.md` ("The ODK form is a project
output").

## `instrument-translations` — Instrument display languages

Startup and `seed run` import the thirteen documented bundled source locales
when canonical instrument fields exist. The import is atomic and serialized;
locales with an existing source, edits, approval or activation are preserved.
This creates drafts and never approves or activates a language. An operator
can also run `import-missing-sources` explicitly. If a project offers only
English, inspect `status` and complete administrator review and activation.
Narration-language choices are separate. Incomplete translations fall back to
English per string; machine guidance remains excluded pending human acceptance.

```bash
docker compose exec minerva_app_service uv run flask instrument-translations import-missing-sources [WHO_2022_VA] [--cross-check]
docker compose exec minerva_app_service uv run flask instrument-translations status [--instrument-code WHO_2022_VA] [--extensions]
docker compose exec minerva_app_service uv run flask instrument-translations import WHO_2022_VA hi docs/kb/WHO_VA_2022_Docs/ND01_ICMRVA_WHOVA2022.xlsx
docker compose exec minerva_app_service uv run flask instrument-translations import WHO_2022_VA hi <other.xlsx> --cross-check
docker compose exec minerva_app_service uv run flask instrument-translations import WHO_2022_VA hi <other.xlsx> --acknowledge-demotion
docker compose exec minerva_app_service uv run flask instrument-translations lifecycle WHO_2022_VA hi in_review
docker compose exec minerva_app_service uv run flask instrument-translations lifecycle WHO_2022_VA hi approved --approved-by testadmin@digitva.com
docker compose exec minerva_app_service uv run flask instrument-translations activate WHO_2022_VA hi
docker compose exec minerva_app_service uv run flask instrument-translations deactivate WHO_2022_VA hi
docker compose exec minerva_app_service uv run flask instrument-translations fix-label-codes [WHO_2022_VA] [--locale hi]   # dry run: lists mismatches
docker compose exec minerva_app_service uv run flask instrument-translations fix-label-codes --apply --backup /path/new-backup.json
docker compose exec minerva_app_service uv run flask instrument-translations fix-label-codes --restore /path/backup.json
docker compose exec minerva_app_service uv run flask instrument-translations apply-corrections WHO_2022_VA <corrections.json> [--apply --actor <email-or-id>]   # dry run by default; writes only where the stored text still equals db_now; --actor (required with --apply) is recorded as the editor  # --actor must be an active administrator
docker compose exec minerva_app_service uv run flask instrument-translations merge-rows WHO_2022_VA resource/instrument_translations_staging_human_extension_rows_2026_12_12.json [--apply --actor <email|id>] [--accept-human] [--locale hi]...   # merges snapshot files (header or per-row locale/source); dry run by default; human (imported/edited) beats machine, a stored human row is never overwritten, a human row with the same text as a stored machine row marks it human (counted replaced_machine), no locale or item is created; a human row is applied only with --accept-human AND when its file's header has a non-empty string taken_from (e.g. "staging"), else it is counted per locale as skipped_human_unconfirmed ("needs taken_from in the file and --accept-human"; the dry run shows what --accept-human would apply); machine rows need neither; --actor (user id or email) is required with --apply and becomes updated_by of every row written; one INFO log line per touched locale (counts, file base names, actor id, mode; no text); prints counts per locale and the first 20 conflicts (a conflict is an incoming human text that differs from a stored human text; an incoming machine row against stored human text is counted kept_human, not listed); re-runs report "already"; one commit at the end; locale versions bumped once each, only when a row was written  # --actor must be an active administrator
docker compose exec minerva_app_service uv run flask instrument-translations export-rows WHO_2022_VA /tmp/rows.json [--locale hi]... [--source machine|human|all] [--extensions-only] [--taken-from dev]   # writes the same snapshot format with header taken_from (1-40 letters, digits, space, dash, underscore; so merge-rows --accept-human can read it), sorted (locale, kind, key, field); questionnaire text only
docker compose exec minerva_app_service uv run flask instrument-translations export WHO_2022_VA hi [--output hi.json]
docker compose exec minerva_app_service uv run flask instrument-translations export-xliff WHO_2022_VA hi [--output hi.xlf]
docker compose exec minerva_app_service uv run flask instrument-translations export-pdf WHO_2022_VA [hi] [--version published|review|both] [--out FILE | --out-dir DIR] [--all-locales] [--include-guidance] [--only-issues] [--no-highlight] [--orientation auto|portrait|landscape] [--section all|who|social_autopsy|digitva_layers]
docker compose exec minerva_app_service uv run flask instrument-translations batch-proposals-submit WHO_2022_VA hi [--provider openai|anthropic] [--scope instrument|ui_screens|all] [--model gpt-6.2-sol] [--model-key KEY] [--out-dir output/batch_proposals] [--force] [--dry-run]
docker compose exec minerva_app_service uv run flask instrument-translations batch-proposals-import <batch_id> [--manifest PATH] [--out-dir output/batch_proposals] [--actor <email>]
docker compose exec minerva_app_service uv run flask instrument-translations cli-proposals-export WHO_2022_VA ta [--cli codex|claude|agy] [--scope instrument|ui_screens|all] [--model ...] [--model-key KEY] [--chunk-items 25] [--chunk-chars 3500] [--force] [--out-dir output/cli_proposals]
python3 scripts/run-cli-proposals.py output/cli_proposals/WHO_2022_VA_ta_codex_gpt_pack.json [--limit N] [--timeout 180] [--reasoning-effort low] [--dry-run]   # runs on host against local CLI runner
docker compose exec minerva_app_service uv run flask instrument-translations cli-proposals-import output/cli_proposals/WHO_2022_VA_ta_codex_gpt_pack.json [--results PATH] [--actor <email>]
docker compose exec minerva_app_service uv run flask instrument-translations import-xliff WHO_2022_VA hi hi.xlf [--as imported|edited] [--acknowledge-demotion]
```

`import` accepts any readable workbook for any locale (decided 2026-09-20:
importing a questionnaire source is a reviewed one-time activity, not a policy
gate the importer enforces — the "Translation sources" table in
`docs/policy/va-form-project-configuration.md` records which workbook a
language was reviewed against, for a human reader; no code reads it).
`--cross-check` is a plain dry run: read the workbook and report, writing
nothing. `--language-name` names a locale being seeded for the first time, if
the workbook's own language column does not carry one. `import` merges by
question `name` and by `list_name`/`name` for choices (against the WHO base
workbook **and** the DigitVA layer questions from the committed
`vendor/who-va-2022/src/generated/digitva-layers.reference.json` artifact),
splits cells packing English and the target language, keeps rows an
administrator has edited, overwrites a `machine`-sourced row (an LLM draft
awaiting review, decided 2026-09-20 — see "Machine-translated strings are not
served" in `docs/policy/va-form-project-configuration.md`) exactly as it
overwrites an `imported` one, and never creates a question. A workbook path is
still checked for containment: it must resolve under the workbook directory
(`docs/kb/WHO_VA_2022_Docs/`), the repository, or the process's temp
directory (where an admin upload writes its file); anything else is refused.
`import` never activates or deactivates a locale — `activate`/`deactivate` are
the only way, independent of coverage (decided 2026-09-19; no `--force` flag
exists any more, since there is no threshold left to bypass).

**Importing into an already-`approved` locale demotes it (decided
2026-09-20, digitva-dqh)** — see "A bulk re-import demotes an approved
locale, after warning" in `docs/policy/va-form-project-configuration.md`.
`import` and `import-xliff` are refused, naming the locale and the
consequence, unless `--acknowledge-demotion` is passed; with it, the import
proceeds and the locale ends `in_review`, deactivated, with its approval
cleared. Importing into a `draft` or `in_review` locale needs no flag and
never changes its state.

**Reference translation edits kept in the repo** (owner, 2026-10-20). The 36 Hindi
guidance hints and labels edited on staging (`source=edited`, last changed
2026-10-19 11:28 UTC) are saved as
`resource/instrument_translations_hi_edited_2026_10_19.xlf` (XLIFF 2.0, edited
units only, each `reviewed`). To restore them on any database, including
production at go-live, run:

```bash
docker compose exec minerva_app_service uv run flask instrument-translations import-xliff WHO_2022_VA hi resource/instrument_translations_hi_edited_2026_10_19.xlf --as edited
```

It writes only those 36 targets, keeps the locale's lifecycle state (importing
into an `approved` locale needs `--acknowledge-demotion`), and never deletes a
string. Re-export from the live locale before reusing it after more edits.

`lifecycle` moves a locale through its approval states: `draft` ->
`in_review` -> `approved` (decided 2026-09-20 — see "Approval before
activation" in `docs/policy/va-form-project-configuration.md`). `activate`
refuses a locale that is not `approved`, naming its current state; leaving
`approved` while a locale is still active is refused — deactivate first. The
CLI has no logged-in session, so approving from here requires
`--approved-by <user id or email>`, resolved to a `va_users.user_id` and
recorded as `approved_by_user_id`/`approved_at`; it is not accepted (and not
recorded) for `draft` or `in_review`. `status`'s `coverage` column is against
all translatable reference items now (labels, hints, guidance hints, choice
labels), with a label breakdown printed alongside it; `status --extensions`
also prints each locale's per-extension coverage, item and label breakdown
both, and `status`'s own table now carries a `lifecycle` column between
`active` and `ver`.

`export-xliff` writes the locale as an **XLIFF 2.0** document — the standard a
translator's CAT tool reads — with one `<unit>` per reference item: `<source>`
the English reference text, `<target>` the stored translation, and a segment
state of `translated`, `reviewed` or `initial` (empty target, nothing stored,
so the form shows English there). `import-xliff` writes the targets back.
`--as imported` is a bulk hand-back and leaves an administrator's `edited` rows
standing; `--as edited` marks what it writes as reviewed, which outranks a
later workbook re-import. It prints units read, written, unchanged, kept
edited, empty targets left alone, units the reference lacks, and targets over
the length cap. An empty target never deletes a string, a unit the reference
form does not have is reported and skipped, and a document with a DOCTYPE or
the wrong version, namespace, `srcLang` or `trgLang` is refused. The locale's
version moves only when a row changed. Scheme and rules:
`docs/policy/va-form-project-configuration.md` ("Interchange format").

**Running one `import` per documented language is an operator step on a new
install, not a migration** — migrations import no application code and must not
read reference workbooks. The Instrument Translations admin panel does the same
work through the browser. Policy: `docs/policy/va-web-form-options.md`
("Adding a language").

A fresh install already arrives with the twelve DigitVA-layer locales (`ar`,
`bn`, `es`, `fr`, `hi`, `kn`, `ml`, `mr`, `or`, `pt`, `sw`, `ta`) as `draft`
and inactive, carrying their `machine`-sourced strings — migration
`7134cb5dc7b6` (decided 2026-09-20, digitva-dms). Nothing is served until an
operator imports a real workbook (which finds and fills in the locale row
this migration created) and an administrator reviews and approves it.

## `ui-strings` — Expo UI strings

```bash
docker compose exec minerva_app_service uv run flask ui-strings machine-translate [--locale hi]... [--dry-run] [--limit N] [--provider azure|vertex|anthropic] [--model NAME] [--location REGION]
```

Drafts the missing Expo UI strings as `source='machine'` candidates through Azure
Translator (needs `AZURE_TRANSLATOR_KEY` and `AZURE_TRANSLATOR_REGION`), through
Google Vertex AI (`--provider vertex` or `MACHINE_TRANSLATION_PROVIDER=vertex`,
needs `VERTEX_PROJECT`, `VERTEX_LOCATION` and Application Default Credentials), or
through Anthropic Claude (`--provider anthropic` or
`MACHINE_TRANSLATION_PROVIDER=anthropic`, needs `ANTHROPIC_API_KEY` and optional
`ANTHROPIC_TRANSLATION_MODEL`). `--provider`, `--model` (`^[A-Za-z0-9._-]{1,64}$`)
and `--location` (`^[a-z0-9-]{1,32}$`, e.g. `global`) override the config for
that run only (passed to the job as a settings dict; the app config is never
written); `--model` applies to `vertex` or `anthropic` (refused for `azure`),
and `--location` applies only to `vertex` (refused for `azure` and `anthropic`).
Insert-only, never served until accepted. `--dry-run` counts and calls no
provider. Policy: `docs/policy/ui-strings.md`.

```bash
docker compose exec minerva_app_service uv run flask ui-strings bake --locale hi --out <dir>
```

Writes `<dir>/hi.json`: the bundled file with the accepted (`edited`) overrides
merged in, `en.json` key order, machine drafts excluded; stops on a placeholder
mismatch. Copy the file over `mobile/digitva-collect/src/strings/` and commit.

## `translations` — Carry translations across servers

```bash
docker compose exec minerva_app_service uv run flask translations dump <file.json> [--ui-strings/--no-ui-strings] [--questionnaire/--no-questionnaire] [--locale hi]...
docker compose exec minerva_app_service uv run flask translations load <file.json> [--dry-run]
```

`dump` writes every UI-string and questionnaire translation row (all sources,
authors as emails). `load` is insert-only and idempotent: existing rows are never
overwritten; it prints inserted / skipped_existing / skipped_unknown / errors per
store, locale and source. Policy: `docs/policy/ui-strings.md`.

## `instrument-translations machine-translate`

```bash
docker compose exec minerva_app_service uv run flask instrument-translations machine-translate [--locale hi]... [--dry-run] [--limit N] [--provider azure|vertex|anthropic] [--model NAME] [--location REGION]
```

Drafts the questionnaire strings a language has no translation or pending
suggestion for, as `source='machine'` rows (needs `AZURE_TRANSLATOR_KEY` and
`AZURE_TRANSLATOR_REGION`; with `--provider vertex` or
`MACHINE_TRANSLATION_PROVIDER=vertex`, `VERTEX_PROJECT`, `VERTEX_LOCATION` and
Application Default Credentials; with `--provider anthropic` or
`MACHINE_TRANSLATION_PROVIDER=anthropic`, `ANTHROPIC_API_KEY` and optional
`ANTHROPIC_TRANSLATION_MODEL`; Vertex and Anthropic translate each string with its
group, question, sibling options, bounded glossary, and human parent-question
wording as context). Insert-only, never served until accepted or edited.
`--dry-run` counts and calls no provider. `--provider`, `--model` and `--location` override the
config for that run only, as for `ui-strings machine-translate` (`--model` applies to `vertex` or `anthropic`; `--location` is `vertex`-only). Policy:
`docs/policy/va-form-project-configuration.md`.

## `icd11` — ICD-11 MMS master data

```bash
docker compose exec minerva_app_service uv run flask icd11 import [--export-path ...] [--release 2026-01] [--apply-policy-columns]
docker compose exec minerva_app_service uv run flask icd11 generate-seed-csv [--export-path ...] [--csv-path resource/icd11_mms_2026_01_hierarchy.csv]
docker compose exec minerva_app_service uv run flask icd11 stats [--release 2026-01]
docker compose exec minerva_app_service uv run flask icd11 policy-export [--release 2026-01] [--output policy.json]
docker compose exec minerva_app_service uv run flask icd11 policy-import policy.json [--release 2026-01]
```

`import` streams the frozen WHO Simple Tabulation export
(`docs/icd-causegrp-mappings/migration-artifacts/icd11-mms-2026-01-base-2026-09-16/`),
upserts on `(release, linearization_uri)`, marks source-missing rows inactive,
and preserves local policy columns unless `--apply-policy-columns` is passed.
`generate-seed-csv` regenerates the checked-in seed CSV consumed by the
`mas_icd11_mms` migration. Policy: `docs/policy/icd11-reference-catalog.md`.

## `icd10` — ICD-10 2019-2 master data and coding policy

| Command | Description |
|---------|-------------|
| `icd10 policy-import --path=...` | Full-replacement import of the ICD-10 coding-selectability policy JSON. Global and table-wide: every code absent from the file is reset to not selectable, for every project. |

The 2026 revision's payload is
`docs/icd-causegrp-mappings/migration-artifacts/who-2022-va-icd-cod-2026-revision/who_2022_icd10_2019_2_policy_reviewed.json`
(2,489 items). Policy: [`docs/policy/who-2022-icd10-coding-allowability.md`](../policy/who-2022-icd10-coding-allowability.md).

---

## `cod-buckets` — Cause-of-death reporting buckets

| Command | Description |
|---------|-------------|
| `cod-buckets import-who-2022-va` | Import or re-import the `WHO_2022_VA` COD bucket scheme from its derived workbook (`--path`), then reapply the frozen admin-editor overrides CSV (`--overrides-path` overrides the default). |
| `cod-buckets import-who-2022-va-2026` | Import or re-import the `WHO_2022_VA_2026` COD bucket scheme from its derived workbook (`--path` overrides the default). |

`import-who-2022-va` replaces the scheme from the workbook, then layers in
`WHO_2022_VA_Bucket_Mapping_admin_overrides.csv` (34 ICD codes added through
the admin bucket editor that the WHO derivation missed) so a fresh clone
reaches the same 2,414 mappings a long-lived deployment has, not the
workbook's 2,380. If an administrator has since repointed one of those codes
to a different bucket through the editor, that live choice wins over the
frozen CSV value on re-import; see `_apply_who_2022_va_admin_overrides` in
`app/services/cod_bucket_mapping_service.py`.

`WHO_2022_VA_2026` is the WHO 2026 annex revision of the WHO 2022 VA cause
list. It coexists with `WHO_2022_VA`, which is unchanged: it adds the 109 annex
codes, moves `R95` to `VAs-10.99`, buckets `R10` to `VAs-06.01`, and carries
forward 33 manual bucket overrides from the older scheme (see the policy doc's
"Carried-forward overrides in WHO_2022_VA_2026"). Fresh databases get both this
scheme and the policy import from migration `c5f2a8d1e9b3`; the two commands
above are the manual equivalent.

---

## `odk-sync` — ODK Central schema sync

| Command | Description |
|---------|-------------|
| `odk-sync choices --form-type=... --project-id=N --form-id=...` | Sync choice mappings from ODK Central. Add `--dry-run` to preview. |
| `odk-sync detect-changes --form-type=... --project-id=N --form-id=...` | Detect schema drift between ODK Central and the database. |

---

## `web-intake` — ODK-only death cases

`backfill-odk-cases`

Gives each ODK-only VA of a tree project (`--project` to limit it) without a
death-register case one, as the sync does for new arrivals (policy: Web Intake,
"Cases for ODK-only interviews"). `--dry-run` writes nothing and prints what
would be created. A real run commits every 200 submissions and is idempotent.
Prints `created`, `skipped (identity missing)`, `skipped (already linked)` and
`failed` (a submission whose case could not be written; logged by va_sid, the rest still run).

---

## `odk-mappings` — ODK form mapping audit

An ODK form — `(ODK connection, odk_project_id, odk_form_id)` — may be mapped to at
most one `(project_id, site_id)` pair. The rule is enforced in the service layer
(`app/services/odk_form_mapping_service.py`), not by a database constraint, because
the connection is resolved per project through `map_project_odk`.

| Command | Description |
|---------|-------------|
| `odk-mappings audit` | Dry-run. List every ODK form mapped to more than one project-site, with each target's `va_project_sites` status and submission count. |
| `odk-mappings audit --fix` | Delete stale duplicates only: a mapping on a **deactivated** project-site whose ODK form is still mapped to an **active** pair. Idempotent. |

`--fix` refuses (non-zero exit, nothing deleted) when two conflicting mappings are
both on active project-sites: choosing which one survives is a human decision. Use
the Project Forms admin panel to remove the wrong one.

---

## `analytics` — Materialized view maintenance

| Command | Description |
|---------|-------------|
| `analytics refresh-submission-mv` | Refresh all three submission analytics MVs. |
| `analytics refresh-submission-mv --concurrently` | Refresh without blocking reads (recommended for production). |

---

## `ai-catalog` and `ai-search` — AI questions (docs/current-state/ai-analytics-questions.md)

| Command | Description |
|---------|-------------|
| `ai-catalog generate [--provider anthropic\|gemini] [--count 60] [--as <admin email>]` | Ask an enabled model for catalog questions; keep those that pass the SQL parser and `EXPLAIN` as `digitva_ai_reader`; write `app/data/ai_question_catalog.json` and `docs/kb/ai-question-catalog.md`. |
| `ai-search reindex` | Rebuild the Typesense suggestions index (help, definitions, catalog, saved queries). |

---

## `payload-backfill` — Enrichment and workflow repair

| Command | Description |
|---------|-------------|
| `payload-backfill status` | Show unenriched vs enriched payload version counts per form. |
| `payload-backfill enrich` | Target active payloads missing enrichment metadata, then run the shared current-payload repair engine per submission: payload revalidation, attachment repair/migration, and current-payload SmartVA follow-through. |

### `enrich` options

| Option | Default | Description |
|--------|---------|-------------|
| `--form-id=ID` | all | Restrict to a single form. |
| `--batch-size=N` | 10 | Submissions per commit. |
| `--max-forms=N` | all | Stop after N forms. |
| `--max-per-form=N` | all | Cap submissions per form. |
| `--dry-run` | off | Run stage checks only (metadata/attachment/SmartVA counts) but write nothing. |

`payload-backfill enrich` now emits a run-scoped log path at start/end:

- `logs/payload_backfill_enrich_<UTC_TIMESTAMP>_<RUN_ID>.log`
- this file contains full per-stage logs for that specific CLI invocation

`payload-backfill enrich` now shares the same per-submission repair engine used
by coding-route on-demand repair, but it still chooses candidates using the CLI
backfill scope rather than the admin form backfill scheduler.

---

## `repair` — Targeted administrative repairs

| Command | Description |
|---------|-------------|
| `repair reactivate-step1-after-final` | Dry-run the historical Step 1 reactivation repair for active coder-final chains. |
| `repair reactivate-step1-after-final --apply` | Reactivate the linked Step 1 row when it was deactivated by the old final-COD behavior and no conflicting active Step 1 exists for the same SID/author. |
| `repair age-and-smartva --sids-file <csv>` | Dry run (default) for the sids in a CSV with columns `va_sid` and `set` (`age`, `smartva` or `both`); unknown sids and other `set` values are skipped. Age recomputes the four stored age columns from the active payload (never writes null or NaN over a stored value). SmartVA lists the active result that would be regenerated, with the workflow state and whether the case is a confirmed duplicate (duplicates and consent-refused cases are excluded by rule even with force). Reports the age group and whether the active final ICD-11 COD is still allowed. |
| `repair age-and-smartva ... --apply --actor <admin email> --backup-out <csv>` | Needs an active admin actor and a before-values CSV (ids and numbers). Writes the age columns per sid (audit `va_age_normalization_repaired`, old and new normalized days only), force-regenerates SmartVA through `generate_for_submission` (old result deactivated and audited, final COD and workflow state untouched; a failed run keeps the old result), refreshes the analytics MV once, and prints per-sid lines and a count summary. A sid that errors does not roll back the others. A repaired submission's `va_updated_at` also moves, so it sorts to the top of "updated" case lists. |

Optional filters:

- `--sid=...` to restrict to one submission
- `--limit=N` to cap inspected candidates

---

## `attachments` — Attachment lifecycle

Every command here is a thin wrapper over
[`app/services/attachment_service.py`](../../app/services/attachment_service.py);
the CLI parses options and prints, and the service decides.

| Command | Description |
|---------|-------------|
| `attachments overview [--project-id X]` | Print the same figures as the admin Attachment Management panel: per-form counts by `source_state`, `derivative_state`, `store_state` and `local_fallback_state`, retired-submission attachment rows, rows still awaiting S3 upload, this process's delivery outcome counters, and source error categories. Bulk aggregates only — no filesystem, store or Central access, and no paths, keys or submission identifiers in the output. |
| `attachments central-fetch <PROJECT_ID>` | Report whether store misses may be self-healed from ODK Central for this project (default action). |
| `attachments central-fetch <PROJECT_ID> --enable` | Allow a store miss on a live submission to be fetched from the project's ODK Central connection, streamed to the browser, and written into DigitVA's store. |
| `attachments central-fetch <PROJECT_ID> --disable` | Return the project to store-only delivery: a store miss is a `404`, as before. |

The flag is `va_project_master.attachment_central_fetch_enabled` and defaults to
off. Delivery always reads DigitVA's own store first, so disabling is a complete
rollback with no data change. The same switch is exposed at
`PUT /admin/api/projects/<project_id>/attachment-central-fetch` and as a toggle
in the admin Projects panel. See
[the attachment storage policy](../policy/attachment-storage.md).

### Local -> S3 cutover

Both commands require `ATTACHMENT_STORE=s3` and refuse to run otherwise.
Neither ever deletes an attachment.

| Command | Description |
|---------|-------------|
| `attachments s3-upload [--form-id X] [--dry-run] [--limit N] [--workers N] [--as-task]` | Copy every local attachment blob that is not yet recorded as S3-stored into the bucket, verify it (size, and ETag against the local MD5 for single-part uploads), then set `store_state='s3'` and `local_path=NULL`. Streams from the file, reads rows in keyset pages, idempotent and resumable, and exits non-zero if any row failed. Local files are left in place. `--as-task` queues the `run_attachment_s3_upload` Celery sweep instead of uploading in this shell and prints the task id; the counts then land on a `va_sync_runs` row and on the admin panel, and the same sweep runs on a schedule anyway (`ATTACHMENT_S3_UPLOAD_SWEEP_MINUTES`). It cannot be combined with `--dry-run`. |
| `attachments local-quarantine [--form-id X] [--dry-run] [--include-retained]` | Move the local file of each verified `store_state='s3'` row into `APP_DATA/<form_id>/media/.s3-uploaded/` and mark it `local_fallback_state='quarantined'`. A row whose object is not in the bucket is left alone. Archival copies of submissions retired from ODK (`local_fallback_state='retained'`) are skipped unless `--include-retained` is given. |

```
docker compose exec minerva_app_service uv run flask attachments s3-upload --dry-run
docker compose exec minerva_app_service uv run flask attachments s3-upload --workers 8
docker compose exec minerva_app_service uv run flask attachments s3-upload --as-task
docker compose exec minerva_app_service uv run flask attachments local-quarantine --dry-run
docker compose exec minerva_app_service uv run flask attachments local-quarantine
```

Verify what landed with the integrity check, which reports and never deletes:

```
docker compose exec minerva_app_service uv run python scripts/check_attachment_integrity.py --store s3
```

It compares only attachment media keys (`<form_id>/media/<name>`) and prints:

- the rows recorded as `s3` with no object;
- the orphan media keys, which neither a submission row nor a web intake
  upload references;
- the other keys it skipped (SmartVA run archive, backups);
- the rows still awaiting the cutover;
- the legacy rows with no storage name (the legacy repair backlog).

The exit code is 0 only when nothing is missing and nothing is orphaned;
legacy rows do not affect it. `--max-report 0` prints counts only.

Removing the quarantined files after the retention window is a deliberate
manual step — see
[the cutover runbook](runtime-and-operations.md#attachment-delivery).

## `smartva` — SmartVA run archive and scrub

Thin wrappers over
[`app/services/smartva_run_archive_service.py`](../../app/services/smartva_run_archive_service.py).
A SmartVA run directory is a working area the SmartVA CLI needs while it runs;
nothing in the app reads it afterwards, so it is archived to the DigitVA bucket
under `smartva_runs/{project_id}/{form_id}/{form_run_id}/` and removed from the
VM. Both commands do nothing on `ATTACHMENT_STORE=local`.

| Command | Description |
|---------|-------------|
| `smartva archive-runs [--form-id X] [--dry-run] [--limit N] [--delete-local]` | Archive every run directory not yet verified in the bucket, plus any archived run whose local copy is still waiting out `SMARTVA_RUNS_KEEP_LOCAL_DAYS`. Uploads with a content type per extension, verifies the whole prefix with one listing, and — with `--delete-local`, off by default — removes the directory and NULLs `disk_path` once verified and once the keep-days window has elapsed. Keyset-paginated, idempotent and resumable; exits non-zero if any run failed. Never deletes on any failure. |
| `smartva scrub-runs [--apply --confirm-backup KEY_OR_SHA256 [--allow-old-backup]] [--s3 [--versioning-noted]]` | Blank personal-data cells in existing run CSVs (PII slice 1a): the sealed WHO fields in `smartva_input.csv`, SmartVA's renamed copies (`gen_6_7`, `gen_5_0`, `gen_5_0a`, `gen_2_3a`) in the intermediates and `national_id`, `name*`, `surname*`, `geography1-5` in `*-predictions.csv` and `individual-cause-of-death.csv`. Headers and every other cell stay. Dry run by default: counts per file kind, never a path or value. `--apply` needs the sha256 of a verified archive of the run files; local runs only under `APP_SMARTVA_RUNS`, never through a symlink. `--s3` scrubs the `smartva_runs/` archive (download, blank, re-upload to the same key, size verified) and with `--apply` also needs `--versioning-noted`: earlier object versions are never deleted here and must be expired by the bucket's lifecycle. Idempotent; exits non-zero on any file error. `--apply` takes the recorded backup gate (`confirm_db_backup`, as `pii sweep-national-id`). Local first: `--s3 --apply` refuses while a local run file still has a cell to blank (the archive sweep would re-upload it). |
| `smartva archive-status [--form-id X]` | Print run counts by `archive_state`, the number of run directories and bytes still on this VM, the configured key prefix and keep-days, and the most recent failure category. Counts only — no paths, keys or submission identifiers. |

```
docker compose exec minerva_app_service uv run flask smartva archive-status
docker compose exec minerva_app_service uv run flask smartva archive-runs --dry-run
docker compose exec minerva_app_service uv run flask smartva archive-runs --delete-local
docker compose exec minerva_app_service uv run flask smartva scrub-runs
docker compose exec minerva_app_service uv run flask smartva scrub-runs --s3
```

The admin equivalent is *Archive pending runs* in the Attachment Management
panel, which queues a bounded `run_smartva_run_archive` Celery task. Archived
objects are never presigned and never served. Baseline:
[SmartVA Generation Policy](../policy/smartva-generation-policy.md).

## `backups` — Database backups

Thin wrappers over
[`app/services/db_backup_service.py`](../../app/services/db_backup_service.py).
A `pg_dump -Fc` of the application database goes to the DigitVA bucket under
`db-backups/{db_name}/` and the VM keeps no dump history; on
`ATTACHMENT_STORE=local` the same dump lands in `DB_BACKUP_LOCAL_DIR` and is
pruned there the same way. The database password reaches `pg_dump` through
`PGPASSWORD` and never appears in an argument vector or in any output below.

| Command | Description |
|---------|-------------|
| `backups db-dump [--no-prune]` | Dump the database, verify it in the store, then apply `DB_BACKUP_KEEP_DAILY`. Prints status, size, object key and sha256. Exits non-zero if the dump failed. `--no-prune` keeps every existing dump. |
| `backups db-prune [--dry-run]` | Delete every dump beyond the newest `DB_BACKUP_KEEP_DAILY`, ordered by the UTC timestamp in each dump's name. Never deletes the newest; skips entirely if the store listing fails. `--dry-run` reports the settings and deletes nothing. |
| `backups db-list [--limit N]` | Recent backups from `va_db_backups`: time, status, store, size and object key, plus the store, prefix, retention and scheduled time. |
| `backups db-download <object_key> <dest_path>` | Stream one dump out of the store to a local path and verify its sha256 against the value recorded when it was made. Refuses a key with no recorded checksum; removes the file on a mismatch. |

```
docker compose exec minerva_app_service uv run flask backups db-list
docker compose exec minerva_app_service uv run flask backups db-dump
docker compose exec minerva_app_service uv run flask backups db-prune --dry-run
docker compose exec minerva_app_service uv run flask backups db-download \
  db-backups/minerva/pg_dump_minerva_20260917T013000Z.dump /tmp/restore.dump
```

The admin equivalent is *Back up now* in the Database backups block of the
Attachment Management panel, which queues the `run_db_backup` Celery task — the
same task the daily beat entry runs. Backup objects are never presigned and
never served. Runbook: [Backup And Restore](backup.md).

## `schema` — Live-database drift against the migration chain

digitva-88e: `tests/migrations/test_schema_drift.py` and `flask db check`
both validate the migration chain against the models, on a throwaway
database built from nothing but the chain. Neither ever looks at a database
anyone actually runs, so a live database (dev, prod) can drift from its own
migration history — by an out-of-band `ALTER`, a hand-run fix, anything —
and nothing notices. Alembic's autogenerate also does not compare CHECK
constraint text at all, so it would not catch this class of drift either.

| Command | Description |
|---------|-------------|
| `schema drift-check` | Builds a scratch database with `flask db upgrade` alone, diffs it against this process's own live database (`DATABASE_URL`) on CHECK constraint names and text, column defaults, and enum member lists — the categories autogenerate silently ignores — then drops the scratch database. Prints every difference and exits non-zero if there is at least one. Read-only on the target: it only ever `SELECT`s there. |

```
docker compose exec minerva_app_service uv run flask schema drift-check
```

Deliberately not compared: table/column/index presence and types (already
covered by `flask db check`), row data, and celery's or Flask-Session's own
tables. See [Migration Chaining Policy](../policy/migration-chaining.md#8-a-valid-boot-tested-chain-can-still-be-wrong-on-the-database-you-run)
for why the two checks answer different questions and when to run this one.

## `pii` — Personal-data maintenance

| Command | Description |
| --- | --- |
| `pii rewrap [--batch-size N]` | Re-wraps every `map_death_identifier` and `map_payload_version_pii` data key (one per record for the side table) not on the current KEM key id onto the current public key (unwrap with the old private key, wrap with the new public key); `value_ciphertext` is untouched. Keyset batches by primary key, one commit per batch, idempotent and resumable. The per-row update is conditional on the wrapped key still being the one read, so a row edited during the run is counted as `skipped` (the next run picks it up). Logs counts and failed row ids only; prints `rewrapped= failed= skipped=` (totals over both tables; the log names the table); exits non-zero if any row could not be unwrapped. Needs the old private key (`PII_KEM_PREVIOUS_PRIVATE_KEY_FILES`) in this process. |

| `pii sweep-national-id [--apply --confirm-backup KEY_OR_SHA256] [--table T ...] [--batch-size N]` | PII slice 1a. Finds national IDs stored before ingest reduced them, in every payload version (every `version_status`), upstream-change copies, draft sections, draft prefill and meta, and register `remarks`/`place_of_death`: `Id10073` to `XXXXXXXXX` plus its last 3 digits, 12/16-digit runs in free text masked, `Id10070` flagged only. Dry run by default; prints counts by `table.column.field`, never a value or row id. `--apply` needs the object key or sha256 of a successful `flask backups db-dump` (checked against `va_db_backups`), rewrites in keyset batches with one commit each, only where the stored value is still the one read (else `skipped`), recomputes `payload_fingerprint`, and logs one audit line with counts and the backup key. Idempotent and resumable. Run `pii flush-cache` after. |
| `pii split-payloads [--apply \| --verify \| --restore \| --recompute-digests [--apply]] [--confirm-backup KEY_OR_SHA256 [--allow-old-backup]] [--sample N] [--batch-size N]` | PII slice 1b part II-A. Moves the form type's sealed set of every payload version (every `version_status`) out of `payload_data` into `map_payload_version_pii` and recomputes every `payload_fingerprint` under the new rule (also for versions with no sealed field). Dry run by default: counts per status (`versions`, `with_sealed_fields`, `side_rows`, `to_strip`, `to_recompute`, `already_split`), never a value. `--apply` needs a verified dump (as `sweep-national-id`), runs keyset batches by `payload_version_id` with the rows locked, one commit per batch, checks every written version right after its batch commit (joined payload equals the reduced pre-split payload; fingerprint rule), stops on a mismatch, flushes the section cache and logs one audit line (backup key, counts). Idempotent and resumable: a split version is skipped without a decrypt. `--verify`: counts over every version (no side row, sealed key left, fingerprint mismatch) and an opened sample; exits non-zero on any problem. `--restore` (backup gate too; refused with `PAYLOAD_PII_SPLIT_ENABLED` on): joins the sealed fields back into `payload_data` as **plaintext**, writes the old-rule fingerprint, deletes the side rows. Run only in the sync-paused release window ([pii-slice-1b.md](../kb/pii-slice-1b.md), "Release procedure"). `--recompute-digests` (blind-key rotation): dry run, or with `--apply` recomputes `pii_digest`, both ABHA indexes, `blind_key_id` and `payload_fingerprint` of every side row not on the current blind key, from the opened fields, without a re-seal. `--verify` also counts `sealed_set_changed` and `blind_key_stale`. Every write needs a dump at most `PII_BACKUP_MAX_AGE_HOURS` old or `--allow-old-backup`. |
| `pii strip-upstream-copies [--apply --confirm-backup KEY_OR_SHA256 [--allow-old-backup]] [--batch-size N]` | PII slice 1b. Strips the sealed set and reduces national IDs in `va_submission_upstream_changes.previous_va_data` and `incoming_va_data` written before the split, whatever `PAYLOAD_PII_SPLIT_ENABLED` says. Lossless (the referenced versions hold the sealed fields). Dry run by default (`scanned`, `changed`, `written`, `skipped`), keyset batches, compare-and-set, idempotent. |
| `pii flush-cache` | Delete every cached rendered case section (`form_data3:*`, SCAN in batches); prints the count. Run after a sweep, backfill or strip. |

```
docker compose exec minerva_app_service uv run flask pii rewrap
docker compose exec minerva_app_service uv run flask pii sweep-national-id
docker compose exec minerva_app_service uv run flask backups db-dump --no-prune
docker compose exec minerva_app_service uv run flask pii sweep-national-id --apply --confirm-backup <key or sha256>
docker compose exec minerva_app_service uv run flask pii flush-cache
docker compose exec minerva_app_service uv run flask pii split-payloads
docker compose exec minerva_app_service uv run flask pii split-payloads --apply --confirm-backup <key or sha256>
docker compose exec minerva_app_service uv run flask pii split-payloads --verify
docker compose exec minerva_app_service uv run flask pii strip-upstream-copies
docker compose exec minerva_app_service uv run flask pii split-payloads --recompute-digests
```

Key generation is `scripts/generate_pii_keys.py` (no Flask app needed; see
[Runtime and Operations](runtime-and-operations.md#registration-identifier-keys)).
