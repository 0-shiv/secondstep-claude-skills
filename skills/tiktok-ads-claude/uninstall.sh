#!/usr/bin/env bash
set -euo pipefail

echo "Uninstalling TikTok Ads Claude..."

rm -rf ~/.claude/skills/tiktok
rm -rf ~/.claude/skills/tt-*
rm -f ~/.claude/agents/tt-*.md

echo "✓ TikTok Ads Claude uninstalled successfully"
