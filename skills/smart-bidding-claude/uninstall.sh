#!/usr/bin/env bash
set -euo pipefail

echo "Uninstalling Smart Bidding Claude..."

rm -rf ~/.claude/skills/bidding
rm -rf ~/.claude/skills/bid-*
rm -f ~/.claude/agents/bid-*.md

echo "✓ Smart Bidding Claude uninstalled successfully"
