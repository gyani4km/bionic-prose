#!/usr/bin/env bash
# Installs bionic-prose (skill + output style + CLI) for Claude Code.
# Works from a clone (./install.sh) or piped from GitHub (curl ... | bash).
#
#   ./install.sh            skill + output style + bionic.py
#   ./install.sh --hook     also copies the opt-in Stop hook and PRINTS the settings.json snippet.
#                           It never edits your settings.json.
#
# Env: CLAUDE_HOME (default ~/.claude), BIONIC_REPO (default gyani4km/bionic-prose), BIONIC_BRANCH (default main)
set -euo pipefail

REPO="${BIONIC_REPO:-gyani4km/bionic-prose}"
BRANCH="${BIONIC_BRANCH:-main}"
RAW="https://raw.githubusercontent.com/${REPO}/${BRANCH}"
CLAUDE_DIR="${CLAUDE_HOME:-$HOME/.claude}"
WITH_HOOK=0
for arg in "$@"; do
  case "$arg" in
    --hook) WITH_HOOK=1 ;;
    -h|--help) sed -n '2,10p' "$0" 2>/dev/null || true; exit 0 ;;
    *) echo "Unknown option: $arg" >&2; exit 2 ;;
  esac
done

SKILL_DEST="$CLAUDE_DIR/skills/bionic-prose"
STYLE_DEST="$CLAUDE_DIR/output-styles"
TOOL_DEST="$CLAUDE_DIR/bionic-prose"

SRC_DIR=""
if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
  SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

fetch() { # fetch <relative path> <destination file>
  mkdir -p "$(dirname "$2")"
  if [ -n "$SRC_DIR" ] && [ -f "$SRC_DIR/$1" ]; then
    cp "$SRC_DIR/$1" "$2"
  else
    curl -fsSL "$RAW/$1" -o "$2"
  fi
}

fetch "skills/bionic-prose/SKILL.md" "$SKILL_DEST/SKILL.md"
fetch ".claude/output-styles/bionic-prose.md" "$STYLE_DEST/bionic-prose.md"
fetch "bionic.py" "$TOOL_DEST/bionic.py"

echo "Installed:"
echo "  $SKILL_DEST/SKILL.md"
echo "  $STYLE_DEST/bionic-prose.md"
echo "  $TOOL_DEST/bionic.py   (CLI: echo 'text' | python3 bionic.py)"

if [ "$WITH_HOOK" = "1" ]; then
  fetch "hooks/bionic_stop_hook.py" "$TOOL_DEST/hooks/bionic_stop_hook.py"
  PY="python"                                  # pick the first interpreter that really runs (skips Windows Store stubs)
  for cand in python3 python py; do
    if command -v "$cand" >/dev/null 2>&1 && "$cand" -c "import sys" >/dev/null 2>&1; then PY="$cand"; break; fi
  done
  HOOK_PATH="$TOOL_DEST/hooks/bionic_stop_hook.py"
  if command -v cygpath >/dev/null 2>&1; then HOOK_PATH="$(cygpath -m "$HOOK_PATH")"; fi   # Windows-style path for settings.json
  echo "  $TOOL_DEST/hooks/bionic_stop_hook.py"
  echo
  echo "Hook files copied. Nothing in your settings.json was changed."
  echo "To turn the hook on, add this to $CLAUDE_DIR/settings.json (merge into an existing \"hooks\" key):"
  echo
  cat <<EOF
{
  "hooks": {
    "Stop": [
      { "hooks": [ { "type": "command", "command": "$PY \"$HOOK_PATH\"" } ] }
    ]
  }
}
EOF
  echo
  echo "Turn it off any time: remove that entry, or set BIONIC_HOOK=off."
fi

echo
echo "Restart Claude Code, then run /output-style and pick \"Bionic Prose\"."
