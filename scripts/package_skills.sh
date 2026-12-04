#!/usr/bin/env bash
# Build one Claude-installable ZIP per production skill.
#
# Each ZIP holds a single skill folder at its root (for example
# amazon-search-term-harvest-planner/SKILL.md). Only files tracked by git
# are included, so local scratch files, .env files, and private data never
# end up in a ZIP.
#
# Usage: scripts/package_skills.sh [output-dir]   (default: dist)
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo_root"

out_dir="${1:-dist}"
mkdir -p "$out_dir"
out_dir="$(cd "$out_dir" && pwd)"

skills="$(make --no-print-directory list-skills)"
if test -z "$skills"; then
  echo "No skills found by 'make list-skills'." >&2
  exit 1
fi

for skill in $skills; do
  if test -f "$skill/SKILL.md"; then
    parent="."
  else
    parent="skills"
  fi

  zip_path="$out_dir/$skill.zip"
  rm -f "$zip_path"

  files="$(cd "$parent" && git ls-files -- "$skill")"
  if test -z "$files"; then
    echo "No tracked files for $skill." >&2
    exit 1
  fi

  (cd "$parent" && printf '%s\n' "$files" | zip -q -X "$zip_path" -@)

  if ! unzip -Z1 "$zip_path" | grep -qx "$skill/SKILL.md"; then
    echo "$zip_path is missing $skill/SKILL.md at its root." >&2
    exit 1
  fi
  echo "Built $zip_path"
done

(cd "$out_dir" && sha256sum ./*.zip | sed 's# \./# #' > SHA256SUMS.txt)
echo "Wrote $out_dir/SHA256SUMS.txt"
