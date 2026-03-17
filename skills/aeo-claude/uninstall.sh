#!/usr/bin/env bash
set -euo pipefail

echo "Uninstalling AEO Claude..."

rm -rf ~/.claude/skills/aeo
rm -rf ~/.claude/skills/aeo-*
rm -f ~/.claude/agents/citability-agent.md
rm -f ~/.claude/agents/crawler-agent.md
rm -f ~/.claude/agents/brand-authority-agent.md
rm -f ~/.claude/agents/full-audit-agent.md

echo "✓ AEO Claude uninstalled successfully"
