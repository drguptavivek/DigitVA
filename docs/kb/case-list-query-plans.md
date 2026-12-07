---
title: Case list query plans
doc_type: kb
status: active
owner: engineering
last_updated: 2026-12-07
---

# Case list query plans

Merge gate of [Case List Views](../policy/case-list-views.md) (digitva-pt0s):
`EXPLAIN (ANALYZE, BUFFERS)` of the statements behind `GET /api/v1/cases`.

```
docker compose exec -T minerva_app_service uv run --no-sync \
    python scripts/explain_case_list.py [--email testadmin@digitva.com] [--preset deaths] [--synthetic-rows 200000] [--jit-off] [--outside-rows N] [--try-sql 'CREATE INDEX ...']
```

The script runs `list_cases` and `case_list_counts` once, captures the SELECTs
exactly as issued, and prints each plan (page, counts, supervision tiles).
`--synthetic-rows N` copies one in-scope case N times inside the transaction,
runs `ANALYZE`, explains, and rolls back (verified: `va_death_register` keeps
its 14 rows). **Staging data was not available**; the dev dataset has 14 case
rows, whose plans (sequential scans over 14 rows) say nothing about scale.

## Result on dev, testadmin, synthetic 200 000 rows (2026-10-20)

All copies sit in one project where testadmin holds a data_manager grant, so
nearly every row is in scope.

| Statement | Plan | Time |
| --- | --- | --- |
| Page (`deaths`, limit 50) | `Index Scan Backward using ix_va_death_register_created`, scope and status as filters, joins by primary key; stops at the limit | 3.8 ms |
| Counts (one aggregate) | `Seq Scan on va_death_register` over all 200 006 rows, scope OR filter | 290 ms |
| Tiles (`supervision_tiles`, as before) | `Seq Scan on va_death_register`, same scope | 303 ms |

Reading: the page walks the `created_at` index and stops early; that is the
best case, since the scope matched nearly every row. A narrow scope (an
interviewer at one unit among many projects) filters most index entries away
before it fills a page, so staging must be checked with a narrow user as well.
The API therefore computes counts and tiles on the first page only (a request with a `cursor` omits both), so paging past page one never pays them.
The counts and tiles aggregates are sequential scans by construction: the scope
is an OR of five or six rules (project/site/org-unit grants, project-wide
grants, a `va_sid` subquery) and a status `CASE`, so no single index applies.

## Composite index experiment (2026-10-21, digitva-kzyp)

Question: would `(project_id, created_at, death_id)` or `(project_id,
updated_at, death_id)` help the page or the counts? Method: the script's
`--try-sql` runs `CREATE INDEX` inside the rolled-back transaction, then
explains; `--outside-rows` copies a case of an out-of-scope project
(`DEMO01`) so the user's scope is a minority (20 000 in scope, 180 000 not).
`--jit-off` is shown separately because JIT dominates the counts statement
(its estimated cost is in the millions, so PostgreSQL compiles it: 466 ms of
the 704 ms below). Times in ms, `EXPLAIN (ANALYZE, BUFFERS)`, dev database.

| Scenario | Index | Page | Counts | Tiles |
| --- | --- | --- | --- | --- |
| 200 000 in scope, JIT on (default) | none | 3.8 | 703.7 | 304.1 |
| 200 000 in scope, JIT off | none | 3.9 | 246.6 | 70.0 |
| 200 000 in scope, JIT off | `(project_id, created_at, death_id)` | 3.9 | 247.3 | 69.2 |
| 20 000 in scope of 200 000, JIT off | none | 5.0 | 61.5 | 25.4 |
| 20 000 in scope of 200 000, JIT off | `(project_id, created_at, death_id)` | 4.4 | 80.9 | 49.3 |
| same, `enable_seqscan = off`, JIT off | `(project_id, created_at, death_id)` | 2.1 | 96.0 | 61.2 |

Result: **the planner never used the new index, even with sequential scans
disabled.** The page already stops early on `ix_va_death_register_created`
(3 to 5 ms) and the scope OR cannot be answered by a project-prefixed index
(its `va_sid` and hashed-subquery branches force a full read), so the counts
and tiles still scan the whole table: about 1.2 ms per 1 000 rows with JIT off,
which grows linearly. The `updated_at` variant is the same shape and was not
tried separately. **No migration was added**: an index the plans do not use
only slows writes. Head stays `c7e3a9d1f5b2`.

Applied (digitva-kzyp stage 5): `case_list_counts` runs the counts and tiles
statements under `SET LOCAL jit = off` and puts the caller's `jit` value back
afterwards (703 to 247 ms for counts, 304 to 70 ms for tiles, no schema
change). What would help next: cache the counts per scope (short TTL) if the table
reaches the low hundreds of thousands of cases in one scope.

## Keys first, display columns for the page (2026-12-07)

Staging (9 129 submissions, 492 register rows) spent 215-245 ms in the
`unregistered=1` page statement: both union branches joined user names, unit
and site names and the final-COD authority to every candidate row before the
sort and limit, and the register branch, misestimated (9-12 rows estimated,
326 actual on staging), rescanned two `Materialize` copies of `va_users` per
row (on dev the active project-site EXISTS is estimated at 1 row of 20 and
drives a nested loop that repeats the whole branch 20 times). `_page_statement` and `_with_unregistered_rows` now
order and limit the keys first (`register_page`: death ids joined to the
workflow and the case submission only; `submission_page`: submission ids joined
to `va_forms` and the workflow), then join the display tables for those rows.
Same rows and order: the sort key is unique and every display join is on a
unique key. `test_page_keys_are_limited_before_the_display_joins` pins the
shape.

Dev (8 673 submissions), SQL ms per first page (main statement), before -> after:
testadmin 98 (73) -> 51 (26) for `interview`, 67 (43) -> 46 (23) for `deaths`,
98 (73) -> 51 (27) for `coding`; test.coder.nc01 41 (33) -> 36 (28, mostly
planning of the authz predicate); demo.interviewer (one unit-scope reviewer
grant) 26-34 (23-32) -> 12 (10). Statement counts unchanged. Not re-measured:
the 200 000-row register result above predates this shape (the script inserts
and analyzes, which was out of scope for a read-only run).

Still linear: the `submission_page` scan reads every in-scope submission
(bitmap on `va_form_id`, workflow join, anti-join on the register, then a
top-N sort; about 17 ms for 7 830 rows on dev). Walking
`ix_va_submissions_va_updated_at` backwards and stopping at the limit takes
under 1 ms for testadmin when the planner is forced to (`enable_bitmapscan`,
`enable_seqscan`, `enable_sort` off), so no new index is needed. Observed: the
planner estimates 20 matching rows instead of 7 863, and `va_forms` and
`va_project_sites` have no `pg_stats` rows (tables this small rarely reach
the autoanalyze threshold). Unverified: that `ANALYZE` on them would make
it choose the walk, for any preset (the status `IN` over a `CASE` keeps a
default selectivity). Forcing the walk with planner settings would hurt sparse
scopes, such as a coder with a handful of rows, which would read the whole
index. The counts statement's cost is the same scan, not the status `CASE`
(about 4 of 21 ms in the aggregate), so it is unchanged.

