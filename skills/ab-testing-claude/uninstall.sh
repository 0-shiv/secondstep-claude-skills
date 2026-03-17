#!/usr/bin/env bash
set -euo pipefail

echo "Uninstalling AB Testing Claude..."

rm -rf ~/.claude/skills/abtest
rm -rf ~/.claude/skills/ab-hypothesis
rm -rf ~/.claude/skills/ab-sample-size
rm -rf ~/.claude/skills/ab-design
rm -rf ~/.claude/skills/ab-statistical-analysis
rm -rf ~/.claude/skills/ab-bayesian
rm -rf ~/.claude/skills/ab-multivariate
rm -rf ~/.claude/skills/ab-segmentation
rm -rf ~/.claude/skills/ab-report
rm -f ~/.claude/agents/test-designer.md
rm -f ~/.claude/agents/statistical-analyzer.md
rm -f ~/.claude/agents/results-interpreter.md

echo "✓ AB Testing Claude uninstalled successfully"
