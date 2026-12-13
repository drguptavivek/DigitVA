#!/usr/bin/env bash
# Re-sync instrument translations on dev from the snapshot files in resource/.
#
#   scripts/merge_instrument_translations.sh            dry run (writes nothing)
#   scripts/merge_instrument_translations.sh --apply --actor <email|id>   write
#   ... --accept-human   also apply human rows (imported/edited) from files whose
#                        header names taken_from; never added automatically
#
# The dry run shows what --accept-human would apply (skipped_human_unconfirmed
# is what it would still hold back).
#
# Safe to run again: human text beats machine drafts, a stored human row is
# never overwritten, and rows already present are reported as "already".
# It reads only files in the repo and never contacts staging. Snapshots of
# staging or dev are made once with `flask instrument-translations export-rows`
# and committed as resource/instrument_translations_*.json.
set -euo pipefail
cd "$(dirname "$0")/.."

instrument="${INSTRUMENT_CODE:-WHO_2022_VA}"
files=()
for f in resource/instrument_translations_*.json; do [ -e "$f" ] && files+=("$f"); done
if [ "${#files[@]}" -eq 0 ]; then
  echo "No snapshot files (resource/instrument_translations_*.json)." >&2
  exit 1
fi
echo "Snapshots: ${files[*]}"
exec docker compose exec -T minerva_app_service uv run --no-sync \
  flask instrument-translations merge-rows "$instrument" "${files[@]}" "$@"
