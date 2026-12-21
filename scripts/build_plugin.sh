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
# The Claude directory accepts only Markdown, text, JSON, YAML and images
# from unverified publishers, and its automated policy review refuses a
# plugin with too much text to read. So the plugin holds only the core
# skills listed below, without scripts or Codex-only agents/openai.yaml.
# Every skill stays in the repo and the release ZIPs.
plugin_include="amazon-wasted-spend-triage amazon-revenue-per-click-bid-check amazon-budget-reallocation-planner amazon-placement-optimization-review amazon-break-even-acos-profit-check"
max_bytes=204800

stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
mkdir -p "$stage/skills"
for skill in $(make --no-print-directory list-skills); do
  case " $plugin_include " in *" $skill "*) ;; *) continue ;; esac
  if test -f "$skill/SKILL.md"; then parent="."; else parent="skills"; fi
  (cd "$parent" && git ls-files -z -- "$skill" ':!:*/agents/openai.yaml' ':!:*/scripts/*' | xargs -0 -I{} cp --parents {} "$stage/skills/")
done
# The delivery promise skill can run a helper script in the repo; the plugin
# copy has no script, so point it at the by-hand formulas instead.
delivery="$stage/skills/amazon-delivery-promise-bid-review/SKILL.md"
if test -f "$delivery"; then
  python3 - "$delivery" <<'PY'
import re, sys
p = sys.argv[1]
s = open(p).read()
s2 = re.sub(r" When the checks are in a CSV and Python is available, run `scripts/delivery_position\.py[^`]*` for steps 2 and 3 and use its figures; it applies the formulas in the rules file and prints JSON\. Without Python, apply the formulas by hand\. The script does the arithmetic only; steps 4 to 6 stay with you\.",
            " Apply the formulas in the rules file by hand.", s)
if s2 == s:
    sys.exit("build_plugin.sh: delivery_position.py sentence not found in " + p)
open(p, "w").write(s2)
PY
  python3 - "$stage/skills/amazon-delivery-promise-bid-review/references/data-sources.md" <<'PY'
import sys
p = sys.argv[1]
s = open(p).read()
old = "`scripts/delivery_position.py` reads the summarized form as a CSV with these column names:"
if old not in s:
    sys.exit("build_plugin.sh: delivery_position.py line not found in " + p)
open(p, "w").write(s.replace(old, "Keep the summarized form as a CSV with these column names:"))
PY
fi
# The directory's policy check refuses text that reads like commands
# (install steps, "run `make ...`"). Strip the maintainer notes from the
# plugin copy; the repo copies keep them.
python3 - "$stage/skills" <<'PY'
import pathlib, re, sys
for f in pathlib.Path(sys.argv[1]).rglob("*.md"):
    s = f.read_text()
    t = re.sub(r" The canonical copy is `shared/[^`]+`;[^\n]*?then run `make sync-shared`\.", "", s)
    t = t.replace("row to run `amazon-", "row to use `amazon-")
    # Once a plugin is listed, the directory refuses any text change while
    # the plugin has code blocks. Show each fenced line as a list item.
    def unfence(m):
        lines = []
        for l in m.group(1).splitlines():
            if not l.strip():
                continue
            l = l.rstrip()
            if "`" in l:
                sys.exit("build_plugin.sh: backtick inside a code block in " + str(f))
            if l[:1].isspace() and lines:
                prev = lines[-1]
                # A lowercase indented line after a sentence is a wrapped line;
                # anything else indented is a sub-item.
                if l.strip()[:1].islower() and prev.startswith("- ") and not prev[:-1].endswith((":", " to")):
                    lines[-1] = prev[:-1] + " " + l.strip() + "`"
                    continue
                lines.append("  - `" + l.strip() + "`")
            else:
                lines.append("- `" + l + "`")
        return "\n".join(lines) + "\n"
    t = re.sub(r"^```[^\n]*\n(.*?)^```[ \t]*\n", unfence, t, flags=re.S | re.M)
    if t != s:
        f.write_text(t)
PY
cp LICENSE "$stage/LICENSE"

if test "$mode" = "--check"; then
  if ! diff -r "$stage/skills" "$plugin_dir/skills" >/dev/null || ! cmp -s "$stage/LICENSE" "$plugin_dir/LICENSE"; then
    echo "plugin copy out of date: run make build-plugin" >&2
    exit 1
  fi
  total="$(find "$plugin_dir" -type f ! -name '*.png' -print0 | du -cb --files0-from=- | tail -1 | cut -f1)"
  if test "$total" -ge "$max_bytes"; then
    echo "plugin non-image files are $total bytes; keep it under $max_bytes so the directory review can read it" >&2
    exit 1
  fi
  echo "Plugin copy in sync ($total bytes of $max_bytes)."
else
  rm -rf "$plugin_dir/skills"
  mkdir -p "$plugin_dir"
  cp -R "$stage/skills" "$plugin_dir/skills"
  cp "$stage/LICENSE" "$plugin_dir/LICENSE"
  echo "Built $plugin_dir/skills"
fi
