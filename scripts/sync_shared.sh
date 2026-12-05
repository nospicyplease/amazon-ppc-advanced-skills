#!/usr/bin/env bash
# Copy shared references into every skill so each skill works when installed alone.
# Usage: scripts/sync_shared.sh          copy shared files into each skill
#        scripts/sync_shared.sh --check  fail if any copy differs from shared/
set -euo pipefail
repo_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo_root"
mode="${1:-sync}"
status=0
skills="$(make --no-print-directory list-skills)"
for skill in $skills; do
  if test -f "$skill/SKILL.md"; then dir="$skill"; else dir="skills/$skill"; fi
  for src in shared/*.md; do
    dest="$dir/references/$(basename "$src")"
    if test "$mode" = "--check"; then
      if ! cmp -s "$src" "$dest"; then
        echo "out of sync: $dest (run make sync-shared)" >&2
        status=1
      fi
    else
      mkdir -p "$dir/references"
      cp "$src" "$dest"
    fi
  done
done
if test "$mode" = "--check" && test "$status" -eq 0; then echo "Shared references in sync."; fi
exit "$status"
