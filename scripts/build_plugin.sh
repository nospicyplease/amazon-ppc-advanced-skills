#!/usr/bin/env bash
# Copy every production skill into the Claude plugin folder, so the plugin
# (Claude directory, Claude Code /plugin) installs all skills at once.
# Only files tracked by git are copied.
# Usage: scripts/build_plugin.sh          rebuild plugins/<name>/skills/
#        scripts/build_plugin.sh --check  fail if the plugin copy is out of date
set -euo pipefail
repo_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo_root"
mode="${1:-build}"
plugin_dir="plugins/amazon-ppc-advanced-skills"

stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
mkdir -p "$stage/skills"
for skill in $(make --no-print-directory list-skills); do
  if test -f "$skill/SKILL.md"; then parent="."; else parent="skills"; fi
  (cd "$parent" && git ls-files -z -- "$skill" | xargs -0 -I{} cp --parents {} "$stage/skills/")
done
cp LICENSE "$stage/LICENSE"

if test "$mode" = "--check"; then
  if ! diff -r "$stage/skills" "$plugin_dir/skills" >/dev/null || ! cmp -s "$stage/LICENSE" "$plugin_dir/LICENSE"; then
    echo "plugin copy out of date: run make build-plugin" >&2
    exit 1
  fi
  echo "Plugin copy in sync."
else
  rm -rf "$plugin_dir/skills"
  mkdir -p "$plugin_dir"
  cp -R "$stage/skills" "$plugin_dir/skills"
  cp "$stage/LICENSE" "$plugin_dir/LICENSE"
  echo "Built $plugin_dir/skills"
fi
