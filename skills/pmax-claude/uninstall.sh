#!/usr/bin/env bash
set -euo pipefail

echo "Uninstalling PMax Claude..."

rm -rf ~/.claude/skills/pmax
rm -rf ~/.claude/skills/pmax-*
rm -f ~/.claude/agents/pmax-*.md

echo "✓ PMax Claude uninstalled successfully"
