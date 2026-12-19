#!/usr/bin/env bash
# Polis one-step installer:
# 1. Installs the `polis` master router and all 29 skills via `npx skills add r1lyyyy/polis -y`
# 2. Idempotently adds the Polis router boot line to AGENTS.md (and CLAUDE.md / GEMINI.md if present)
#
# Usage:
#   curl -fsSL https://raw.githubusercontent.com/r1lyyyy/polis/main/scripts/install.sh | bash
#   bash scripts/install.sh [--dir PATH] [--global] [--skip-skills]

set -euo pipefail

REPO_SLUG="r1lyyyy/polis"
TARGET_DIR="."
GLOBAL_INSTALL=0
SKIP_SKILLS=0

BOOT_LINE='For any political or geopolitical roleplaying simulation task—including starting a new campaign, resuming a save, advancing days, running commands, querying world state, negotiating, campaigning, or using sandbox cheats—load the `polis` skill first and follow the skills it points to.'
MARKER='load the `polis` skill first'

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dir)
      TARGET_DIR="${2:?--dir requires a path}"
      shift 2
      ;;
    --global|-g)
      GLOBAL_INSTALL=1
      shift
      ;;
    --skip-skills)
      SKIP_SKILLS=1
      shift
      ;;
    --help|-h)
      sed -n '2,9p' "$0" | sed 's/^# \{0,1\}//'
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      exit 2
      ;;
  esac
done

append_boot_line() {
  local file="$1"
  mkdir -p "$(dirname "$file")"
  if [[ -f "$file" ]] && grep -Fq "$MARKER" "$file"; then
    echo "  [ok] Already present in $file"
    return 0
  fi
  if [[ -f "$file" && -s "$file" ]]; then
    printf '\n%s\n' "$BOOT_LINE" >> "$file"
    echo "  [added] Appended Polis router boot line to $file"
  else
    printf '%s\n' "$BOOT_LINE" > "$file"
    echo "  [created] Wrote Polis router boot line to $file"
  fi
}

if [[ "$SKIP_SKILLS" -eq 0 ]]; then
  if ! command -v npx >/dev/null 2>&1; then
    echo "ERROR: npx not found (Node.js required). Install Node.js or follow manual copy instructions in docs/INSTALLATION.md." >&2
    exit 1
  fi
  echo "Installing Polis skills ($REPO_SLUG)..."
  if [[ "$GLOBAL_INSTALL" -eq 1 ]]; then
    npx skills add "$REPO_SLUG" -g -y
  else
    (cd "$TARGET_DIR" && npx skills add "$REPO_SLUG" -y)
  fi
fi

echo "Configuring agent instruction file(s)..."
if [[ "$GLOBAL_INSTALL" -eq 1 ]]; then
  wired=0
  for candidate in "$HOME/.claude/CLAUDE.md" "$HOME/.codex/AGENTS.md" "$HOME/.gemini/GEMINI.md"; do
    parent="$(dirname "$candidate")"
    if [[ -d "$parent" ]]; then
      append_boot_line "$candidate"
      wired=1
    fi
  done
  if [[ "$wired" -eq 0 ]]; then
    append_boot_line "$HOME/.agents/AGENTS.md"
  fi
else
  mkdir -p "$TARGET_DIR"
  [[ -f "$TARGET_DIR/CLAUDE.md" ]] && append_boot_line "$TARGET_DIR/CLAUDE.md"
  [[ -f "$TARGET_DIR/GEMINI.md" ]] && append_boot_line "$TARGET_DIR/GEMINI.md"
  append_boot_line "$TARGET_DIR/AGENTS.md"
fi

echo "Done. Start a new chat and ask to begin a Polis political simulation."
