# 2026-12-16 session: training fixes (vif1l, 8jhxc, m3ony, k0fty)

- Status: handed to landing (Committer run on 31c3dea45); staging deploy and backfill wait for wc76f
- Priority: P1 (vif1l), P2 (8jhxc, k0fty), P3 (m3ony)
- Created: 2026-12-16
- Role: Fixer, in worktree `.claude/worktrees/training-trio` (removed after landing handover)

## Goal

Fix three training bugs from the 2026-12-16 feedback, each as its own change,
plus one owner request (k0fty). No commits, pushes, deploys or staging writes
from this session.

## Work done

### digitva-vif1l (P1): View case bounced to the training queue

- Cause: the training case routes forced `mode=coding`, so `mode=view` from
  My coded cases was dropped and the case bounced back. The server already
  allowed the view.
- Fix: `src/web/WorkspaceScreen.tsx` (`currentPathMode` lets `view` win when a
  case id is present; exit returns to the training queue; the area gate uses
  the route's area), `src/nativeRoutes/plusWorkspace.tsx` (Collect Plus
  training route honours `mode=view`; owner approved shipping it).
- Tests: `__tests__/workspace-routes.test.tsx`,
  `__tests__/plus-training-view-case.test.tsx` (new),
  `tests/test_training_scope.py` (view with and without `training=1` returns
  the same read-only view; a slot-2 case is 403 either way).
- Finding: the server gives a trainee the same view with or without
  `training=1`, so the bug was purely client routing.
- Policy line: `docs/policy/training-demo-project.md` ("Onboarding and the
  public page").

### digitva-8jhxc (P2): training copies had no SmartVA

- Staging (read-only check): all 480 copies' sources had a result; only 11
  copies did, all from the coding page's automatic run when a case is opened.
  Nothing else creates results, so copying at creation cannot double-run.
- Fix: `app/services/training_demo_service.py` copies the source's active
  successful result onto each new copy (no run row, audit
  `va_smartva_copied_for_training`).
- Backfill: `flask training-demo backfill-smartva [--session] [--apply]
  [--revert] --by` (`app/commands/training_demo.py`): dry run by default, active
  sessions only, idempotent; `--revert` deactivates only its own rows (audited).
- Tests: `tests/services/test_training_smartva_copy.py` (new).
- Docs: `docs/policy/training-demo-project.md` (SmartVA decision),
  `docs/current-state/cli-reference.md`.
- Staging backfill: owner approved; runs after the deploy, which waits for wc76f.

### digitva-m3ony (P3): "You hold coder slot N" line

- Owner: the line is not needed. Removed from the Flask welcome page and the
  Expo training home and checklist; `trainingCoderSlot` removed from all 10
  string packs. The server's `coder_slot` field stays (the app and older
  clients read it).
- Docs: `docs/policy/training-demo-project.md`,
  `docs/help-corpus/training-and-demo.md` (hdi-training-004).
- Tests: `tests/test_training_demo_routes.py`,
  `__tests__/training-screen.test.tsx`.

### digitva-k0fty (P2): Run SmartVA inside the SmartVA card

- Owner request: while there is no result, the web coding page's "SmartVA
  Analysis" card shows "No SmartVA result yet", the status and Run SmartVA;
  the result fills the same card when the run ends.
- Fix: `src/workspace/CaseWorkspaceScreen.tsx`,
  `src/workspace/SmartvaStatusPanel.tsx` (`placeholder` prop). Coding mode,
  browser only; never in a masked project before the result is served.
- Tests: `__tests__/workspace-smartva-placeholder.test.tsx` (new; masked DORIS
  and masked simple at Step 1 fail when the guard is removed).
- Docs: `docs/current-state/expo-client.md`.

## Review and verification

- Independent Reviewer: first pass BLOCKed k0fty (the masked test never ran at
  Step 1); after the fix round, all four LAND.
- Targeted tests (last runs): Jest 240 in 8 suites + 17 string tests, tsc
  clean, backend 67 (scope 41 after the cross-slot test).
- Browser check on a one-off worktree server (port 8071, dev DB): no slot
  line; View case stays read-only and exits to the queue; the empty SmartVA
  card showed for about 3 s, then the result replaced it in place (Run SmartVA
  not seen: the automatic run had already started); masked TST001 Step 1 shows
  no card (status was done, so the masked guard itself was not exercised).

## Dev data left

- Allocations opened and released through the app: trn-S001-4, -5, -6, -7
  (test coder NC01) and one TST001 case (test.mo.dh01); all back to
  `ready_for_coding`.
- Three SmartVA results from the automatic runs: trn-S001-4, -5, -7.

## Caveats for later sessions

- A worktree web export built with `node_modules` symlinked to the main
  checkout has no routes ("No routes found") yet still exits 0, so
  `make check-web` in such a worktree only proves it bundles. Use an APFS
  clone (`cp -cR`) or the main checkout.
- The built-in browser shares one "localhost" cookie across ports; another
  session's sign-in on `localhost:8051` replaced this session's on
  `localhost:8071`. Use `127.0.0.1` or `[::1]` for a separate session.
- A one-off worktree server needs `EXPO_CLIENT_DIST` pointed at the worktree
  dist, or it serves the main checkout's build.

## Next

- Committer lands five commits (1bfhj, vif1l, 8jhxc, m3ony, k0fty) once the
  full suite passes; `training-demo-project.md` is split by hunk.
- Owner decision 2026-12-16: the staging deploy and the SmartVA backfill wait
  for wc76f (code uncommitted in `.claude/worktrees/wc76f`). Then deploy, then
  run `backfill-smartva` on staging (dry run first).
- Remove or mark this file done once the deploy and backfill are complete.
