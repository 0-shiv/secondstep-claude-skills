#!/usr/bin/env bash
set -euo pipefail

echo "Uninstalling Meta Ads Audit Claude..."

rm -rf ~/.claude/skills/meta-audit
rm -rf ~/.claude/skills/meta-pixel-health
rm -rf ~/.claude/skills/meta-capi-check
rm -rf ~/.claude/skills/meta-creative-fatigue
rm -rf ~/.claude/skills/meta-audience-overlap
rm -rf ~/.claude/skills/meta-budget-optimization
rm -rf ~/.claude/skills/meta-advantage-plus
rm -rf ~/.claude/skills/meta-ad-copy
rm -rf ~/.claude/skills/meta-placements
rm -rf ~/.claude/skills/meta-report
rm -f ~/.claude/agents/tracking-agent.md
rm -f ~/.claude/agents/creative-agent.md
rm -f ~/.claude/agents/audience-agent.md
rm -f ~/.claude/agents/budget-agent.md
rm -f ~/.claude/agents/reporting-agent.md
rm -f ~/.claude/agents/meta-tracking.md
rm -f ~/.claude/agents/meta-creative.md
rm -f ~/.claude/agents/meta-audiences.md
rm -f ~/.claude/agents/meta-performance.md
rm -f ~/.claude/agents/meta-compliance.md

echo "✓ Meta Ads Audit Claude uninstalled successfully"
