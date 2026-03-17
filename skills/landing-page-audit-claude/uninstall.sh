#!/usr/bin/env bash
set -euo pipefail

echo "Uninstalling Landing Page Audit Claude..."

# Remove main skill and sub-skills
rm -rf ~/.claude/skills/lp-audit
rm -rf ~/.claude/skills/lp-message-match
rm -rf ~/.claude/skills/lp-page-speed
rm -rf ~/.claude/skills/lp-mobile-audit
rm -rf ~/.claude/skills/lp-form-analysis
rm -rf ~/.claude/skills/lp-cta-scoring
rm -rf ~/.claude/skills/lp-trust-signals
rm -rf ~/.claude/skills/lp-above-fold
rm -rf ~/.claude/skills/lp-copy-analysis
rm -rf ~/.claude/skills/lp-visual-hierarchy
rm -rf ~/.claude/skills/lp-report

# Remove agents
rm -f ~/.claude/agents/page-fetcher.md
rm -f ~/.claude/agents/competitor-scanner.md
rm -f ~/.claude/agents/ab-test-designer.md
rm -f ~/.claude/agents/fix-prioritizer.md

echo "✓ Landing Page Audit Claude uninstalled successfully"
