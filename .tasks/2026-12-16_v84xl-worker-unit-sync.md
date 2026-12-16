# digitva-v84xl: Worker panel unit sync writes only what the user changed

- Status: ready to land (Reviewer LAND, Security clean). Worktree `hidden-answer-leaks-a03e21`, uncommitted, on main 08ecb1b7a.
- Priority: P2
- Created: 2026-12-16
- Role: Fixer. Ordered by the owner (2026-12-16) via the Team Lead session.

## Goal

Owner rule: an existing unit grant is dropped only when its tick is removed on
screen. Organization > Workers > Edit worker (`sync_worker_unit_scope_grants`)
broke it three ways:

1. coder, reviewer and coding_tester shared one tick list; an unchanged save
   spread every active coding role to every ticked unit and an untick removed all three.
2. Cadreless mentor-institute grants on same-level units were listed, re-cadred
   on save and dropped on untick.
3. A worker with no coding grants got one on the home unit because it was pre-ticked.

## Decisions

- One tick list per role (coder, reviewer, coding_tester, interview_supervisor).
- Cadreless mentor grants are left out of the panel entirely.
- A grant is created only from an explicit tick; dropped only on an explicit untick.
- Owner decision on stale saves (relayed by the Team Lead): the panel sends
  changes only (`add` / `remove` per role, relative to what it loaded), never the
  full list, so a grant added elsewhere after load survives a save.
- On create, an empty change is not sent, so the account's default grants stand
  (confirmed by the Team Lead).
- No migration. Every write still goes through `validate_org_unit_grant` and
  `authz.can_grant` (now also on revoke, which the old path skipped).

## Fix round (after review and security audit)

- Old `coding_unit_ids` / `supervision_unit_ids` keys on create or update: 400 "This page is out of date; reload it."
- Malformed payloads (non-object changes, non-list add/remove): `OrganizationError`, 400.
- Add over an inactive cadreless grant: permission checked first, then refused with
  "A grant without a cadre exists here; manage it in Mentoring institutes or the
  users grid."; row not reactivated or re-cadred.
- Relink or placement in the same save as unit changes: "Change the linked account
  and the placement or unit ticks in separate saves."
- `list_workers` grant query unfiltered again; cadreless rows skipped only for the
  per-role and unit lists, so role badges and the enrolment check still count them.
- Tests added: malformed, inactive mentor row, reactivation with the worker's
  cadre, can_grant refusal on add and remove ("not permitted"), route 400s, old
  keys on create and update, relink guard, project-scope DM 403, `active_roles`
  keeps the mentor grant. Unused `Iterable` import removed; role counts refresh on tick.
- Last run: `test_worker_unit_scope_sync.py` + `test_admin_organization_api.py` = 87 passed,
  25 subtests (earlier five-file run before the last text tweaks: 131 passed).

## Payload

`coding_unit_changes: {role: {add: [unit ids], remove: [unit ids]}}` and
`supervision_unit_changes: {add: [...], remove: [...]}`. Old keys
`coding_unit_ids` / `supervision_unit_ids` are gone. `list_workers` returns
`coding_unit_ids_by_role` (cadred grants only) as the loaded state.

Server rules: add creates only if no active grant; remove revokes only that
role's active cadred grant; units in neither list are untouched; empty or absent
changes write nothing; a unit in both lists, a non-coding role key, or a unit off
the worker's level is refused.

## Files changed

- `app/services/org_workers.py` (sync rewritten; `list_workers` per-role, cadred only)
- `app/routes/admin_organization.py` (worker create and update pass the new keys)
- `app/templates/admin/panels/organization.html` (role buttons, per-role ticks, diff on save, no pre-tick)
- `docs/policy/organization-model.md` (rule baseline, written first)
- `docs/current-state/health-system-organization-model.md`
- `tests/test_worker_unit_scope_sync.py` (new, 9 tests)
- `tests/test_admin_organization_api.py`, `tests/test_admin_project_setup.py` (moved to new keys)

No org_grid files and not `docs/policy/dm-user-grant-management.md`.

## Verification

- Targeted run on `minerva_test_v84xl`: `test_worker_unit_scope_sync.py`,
  `test_admin_organization_api.py`, `test_admin_project_setup.py`,
  `test_worker_placement_grants.py` = 121 passed, 51 subtests passed.
- Old-code repro (HEAD `org_workers.py`, old API): four repro tests all failed.
  Bug 3 reproduced (coder created at home unit from the pre-tick). Bug 2: a
  mentor-member save was refused ("staff of a mentoring institute: a grant with a
  cadre needs their worker record…"); untick dropped the cadreless mentor grant.
  Bug 1: failed, but the failure text was cut from output, so the exact mode (role
  spread or validation error) is not recorded. Fix restored afterwards (byte-identical check).

## Not verified / open

- Bug 1's exact old-code failure mode.
- Nothing recomputed for existing records; no data repair.
- Test DB `minerva_test_v84xl` to drop when done.
- Not committed, stashed or pushed.

## Browser check (2026-12-16, after the Team Lead's go)

Temporary server from the worktree on 127.0.0.1:8071 against a fresh scratch
database (`minerva_v84xl_panel`: migrated, `seed run`, `seed test-project`),
not a copy of dev data (auto mode refused a dev DB clone). Server container and
scratch DB are removed. For the check, MO's allowed roles at PHC were widened to
add reviewer and coding_tester in the scratch DB only.
- Per-role lists and counts: Coder (1) / Reviewer (0) / Coding Tester (0); ticking
  one unit under Reviewer made it Reviewer (1); switching roles kept each list.
- Unchanged save (Test MO PHC01): the PATCH carried no `coding_unit_changes` /
  `supervision_unit_changes`; grants unchanged.
- Tick Reviewer at PHC02: body `{reviewer: {add: [PHC02], remove: []}}` only; one
  reviewer grant created, coder and supervisor grants untouched.
- Untick Reviewer at PHC02 only: body `{reviewer: {add: [], remove: [PHC02]}}`;
  that grant went deactive, coder at PHC01 and interview_supervisor stayed active.
- Create with nothing ticked: POST carried no change keys; the account's default
  grants (site_pi, coder at the home unit) stood. No pre-ticks on the create form.
- Widths: 375 (mobile preset) no horizontal scroll, role buttons fit one row;
  1024 desktop pane checked. 768 and 1366 not checked.
