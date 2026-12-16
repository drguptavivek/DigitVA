#!/usr/bin/env bash
# Run one test or check kind, keep its full output in logs/test-runs/ (gitignored)
# and print a report of at most 12 lines, so a session reads the result without
# the raw output. Called by the Makefile check-* targets.
#
# Usage: scripts/run-check.sh <pytest|jest|tsc|vitest|e2e|cargo|ruff|check-web> [args]
#   pytest needs TEST_DB=<test db>. With no args it runs the whole suite under
#   xdist (`tests -n $PYTEST_WORKERS`, default 8) and fails the run if a worker died or
#   fewer tests ran than were collected (the silent drop of digitva-rd0u);
#   `make test-parallel` stays the serial-migrations path. Args run a targeted
#   pytest instead. For other kinds, args replace or extend the default.
set -uo pipefail
cd "$(git rev-parse --show-toplevel)"
kind="${1:?usage: scripts/run-check.sh <kind> [args]}"; shift
export CI=1 NO_COLOR=1 FORCE_COLOR=0
sha=$(git rev-parse --short HEAD)
[ -n "$(git status --porcelain --untracked-files=no)" ] && sha+="+dirty"
mkdir -p logs/test-runs
log="logs/test-runs/$(date -u +%Y%m%d-%H%M%S)-${kind}-${sha}.log"
dir=.
ctx=""

pytest_busy() { docker compose exec -T minerva_app_service pgrep -f pytest >/dev/null 2>&1; }
block() { echo "Result: BLOCKED · $kind · $1"; echo "Log: none"; exit 2; }

case "$kind" in
  pytest)
    db="${TEST_DB:?set TEST_DB=<your test db>}"
    pytest_busy && block "pytest already running in minerva_app_service"
    n=$(docker compose exec -T minerva_db_service psql -U minerva -Atc \
      "select count(*) from pg_stat_activity where datname like 'minerva_test%'") \
      || block "preflight query on minerva_db_service failed"
    [ "$n" != "0" ] && block "$n open minerva_test% DB sessions"
    url="postgresql://minerva:minerva@minerva_db_service:5432/$db"
    [ $# -eq 0 ] && set -- tests -n "${PYTEST_WORKERS:-8}"
    # The container mounts the main checkout at /app. From a worktree, run in
    # its copy under /app and use the main venv (uv run there makes an empty one).
    main=$(cd "$(git rev-parse --git-common-dir)/.." && pwd -P)
    here=$(pwd -P)
    if [ "$here" = "$main" ]; then
      py=(-w /app minerva_app_service uv run --no-sync python)
    elif [ "${here#"$main"/}" != "$here" ]; then
      py=(-w "/app/${here#"$main"/}" minerva_app_service /app/.venv/bin/python)
    else
      block "worktree $here is outside $main, so the container cannot see it"
    fi
    cmd=(docker compose exec -T -e TEST_DATABASE_URL="$url" "${py[@]}"
         -m pytest "$@" -q -p no:cacheprovider -o console_output_style=count)
    fail_re='^(FAILED|ERROR) '; ctx="DB: $db" ;;
  jest)
    cmd=(npx jest "$@"); dir=mobile/digitva-collect; fail_re='^\s+● ' ;;
  tsc)
    cmd=(npx tsc --noEmit "$@"); dir=mobile/digitva-collect; fail_re='error TS' ;;
  vitest)
    pytest_busy && block "backend pytest running (vitest UI tests are load-sensitive)"
    cmd=(npx vitest run "$@"); dir=vendor/who-va-2022; fail_re='^ ?(FAIL|×) ' ;;
  e2e)
    pytest_busy && block "backend pytest running"
    cmd=(npx playwright test --reporter=line "$@"); dir=vendor/who-va-2022; fail_re='^\s+[0-9]+\) ' ;;
  cargo)
    cmd=(cargo test --workspace "$@"); dir=desktop; fail_re='^test .* FAILED$' ;;
  ruff)
    # Default: Python files changed against origin/main (committed or not); the
    # whole tree has about 2,200 older findings. ARGS=. checks everything.
    if [ $# -eq 0 ]; then
      while IFS= read -r f; do [ -f "$f" ] && set -- "$@" "$f"; done \
        < <(git diff --name-only origin/main -- '*.py'; git ls-files --others --exclude-standard -- '*.py')
      [ $# -eq 0 ] && { echo "Result: PASS · ruff · no changed Python files · 0s"; echo "Log: none"; exit 0; }
    fi
    cmd=(docker compose exec -T minerva_app_service uv run --no-sync ruff check --output-format concise "$@")
    fail_re='^[^ ]+:[0-9]+:[0-9]+: ' ;;
  check-web)
    cmd=(make check-web); fail_re='rror|Unable to resolve' ;;
  *)
    echo "unknown kind: $kind"; exit 64 ;;
esac

start=$(date +%s)
( cd "$dir" && "${cmd[@]}" ) >"$log" 2>&1
rc=$?
dur=$(( $(date +%s) - start ))
perl -pi -e 's/\e\[[0-9;]*[A-Za-z]//g' "$log"

case "$kind" in
  pytest) sum=$(grep -E '[0-9]+ (passed|failed|errors?)\b.* in [0-9.]+s' "$log" | tr -d '=' | paste -sd'+' -) ;;
  jest)   sum=$(grep -E '^Tests:' "$log" | tail -1) ;;
  vitest) sum=$(grep -E '^\s*Tests\s' "$log" | tail -1) ;;
  e2e)    sum=$(grep -E '^\s+[0-9]+ (passed|failed|flaky|skipped)' "$log" | paste -sd' ' -) ;;
  cargo)  sum=$(awk '/^test result:/{p+=$4; f+=$6} END{if (NR) print p" passed; "f" failed"}' "$log") ;;
  tsc)    sum="$(grep -c 'error TS' "$log") errors" ;;
  ruff)   sum=$(grep -E '^(Found [0-9]+ errors?|All checks passed)' "$log" | tail -1) ;;
  *)      sum="" ;;
esac
sum=$(echo "$sum" | tr -s ' ' | sed 's/^ //; s/ $//')

# xdist guard: a dead worker's queued tests never run and pytest can still exit 0.
if [ "$kind" = pytest ]; then
  if grep -qE 'node down|worker .* crashed|Not properly terminated|replacing crashed worker' "$log"; then
    rc=${rc/#0/1}; sum="$sum · xdist worker died"
  fi
  collected=$(grep -oE '\[ *[0-9]+/[0-9]+\]$' "$log" | tail -1 | grep -oE '/[0-9]+' | tr -d /)
  ran=$(grep -E ' in [0-9.]+s' "$log" | tail -1 | grep -oE '[0-9]+ (passed|failed|skipped|errors?|xfailed|xpassed)' \
        | awk '{n+=$1} END{print n+0}')
  if [ -n "$collected" ] && [ "$ran" -lt "$collected" ]; then
    rc=${rc/#0/1}; sum="$sum · ran $ran of $collected collected"
  fi
fi

[ $rc -eq 0 ] && res=PASS || res=FAIL
echo "Result: $res · $kind · ${sum:-rc=$rc} · ${dur}s"
echo "Tree: $sha${ctx:+ · $ctx}"
[ $rc -ne 0 ] && grep -E "$fail_re" "$log" | head -10 | cut -c1-200
echo "Log: $log"
exit $rc
