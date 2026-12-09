#!/usr/bin/env bash
# Delete imfile offset files that would make digitva-logship skip lines
# (bead digitva-uxpuj, docs/current-state/split-production-deploy.md#container-logs).
# Installed as /usr/local/lib/digitva-logship/sweep-state.sh. Run only while
# digitva-logship is stopped (rsyslogd writes its offsets on shutdown):
#
#   sweep-state.sh [STATE_DIR [LOG_PATH...]]
#
# - Always (ExecStartPre of the unit, inside its sandbox): an offset whose
#   recorded path is gone or now has another inode. rsyslog 8.2312 keeps the
#   offset when Docker removes a container, and keys a log under 512 bytes
#   by inode alone, so a new log on that inode would start at the old offset.
# - LOG_PATH arguments (the deploy, for containers it created): the offset
#   of each of those logs, so the restart reads them again from byte 0. A
#   new log may have been opened at an orphan's offset before this ran; the
#   lines read twice are repeats, never gaps.
# A live file's offset is otherwise never touched. Always exits 0.
set -uo pipefail

STATE_DIR="${1:-/var/lib/digitva-logship}"
[ "$#" -gt 0 ] && shift
declare -A forget=()
for log in "$@"; do forget["$log"]=1; done

removed=0
for state in "$STATE_DIR"/imfile-state:*; do
  [ -f "$state" ] || continue
  name="${state##*/imfile-state:}"
  inode="${name%%:*}"
  # The JSON is written spaced and escapes "/" as "\/".
  path="$(sed -n 's/.*"filename": "\([^"]*\)".*/\1/p' "$state" | sed 's|\\/|/|g')"
  [ -n "$path" ] || continue
  current="$(stat -c %i -- "$path" 2>/dev/null || true)"
  if [ "$current" != "$inode" ] || [ -n "${forget[$path]:-}" ]; then
    rm -f -- "$state" && removed=$((removed + 1))
  fi
done
echo "sweep-state: removed $removed imfile state file(s) from $STATE_DIR"
exit 0
