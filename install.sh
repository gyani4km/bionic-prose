#!/usr/bin/env bash
# Installs the bionic-reading skill and output style for Claude Code.
# Works from a clone (./install.sh) or piped from GitHub (curl ... | bash).
set -euo pipefail

REPO="${BIONIC_REPO:-gyani4km/bionic-reading}"
BRANCH="${BIONIC_BRANCH:-main}"
RAW="https://raw.githubusercontent.com/${REPO}/${BRANCH}"
CLAUDE_DIR="${CLAUDE_HOME:-$HOME/.claude}"

SKILL_DEST="$CLAUDE_DIR/skills/bionic-reading"
STYLE_DEST="$CLAUDE_DIR/output-styles"
SKILL_REL="skills/bionic-reading/SKILL.md"
STYLE_REL=".claude/output-styles/bionic-reading.md"

SRC_DIR=""
if [ -n "${BASH_SOURCE[0]:-}" ] && [ -f "${BASH_SOURCE[0]}" ]; then
  SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

mkdir -p "$SKILL_DEST" "$STYLE_DEST"

fetch() { # fetch <relative path> <destination file>
  if [ -n "$SRC_DIR" ] && [ -f "$SRC_DIR/$1" ]; then
    cp "$SRC_DIR/$1" "$2"
  else
    curl -fsSL "$RAW/$1" -o "$2"
  fi
}

fetch "$SKILL_REL" "$SKILL_DEST/SKILL.md"
fetch "$STYLE_REL" "$STYLE_DEST/bionic-reading.md"

echo "Installed:"
echo "  $SKILL_DEST/SKILL.md"
echo "  $STYLE_DEST/bionic-reading.md"
echo "Restart Claude Code, then run /output-style and pick \"Bionic Reading\"."
