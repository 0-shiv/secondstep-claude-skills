#!/bin/bash
# uninstall.sh — SaaS Metrics Claude Skill Uninstaller
# Author: Shivendra Rawat (@0-shiv)
# License: MIT

set -e

SKILL_DIR="${HOME}/.claude/skills"
AGENTS_DIR="${HOME}/.claude/agents"
SCRIPTS_DIR="${HOME}/.claude/scripts/saas-metrics"
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo ""
echo "================================================"
echo "  SaaS Metrics Claude — Uninstaller"
echo "  Removing all installed skill files."
echo "================================================"
echo ""

# Skills to remove
SKILLS=(
    "saas"
    "saas-mrr"
    "saas-churn"
    "saas-ltv-cac"
    "saas-nrr"
    "saas-cohort"
    "saas-unit-economics"
    "saas-benchmarks"
    "saas-forecast"
    "saas-report"
)

# Remove skill directories
echo "Removing skills..."
for skill in "${SKILLS[@]}"; do
    if [ -d "${SKILL_DIR}/${skill}" ]; then
        rm -rf "${SKILL_DIR}/${skill}"
        echo -e "  ${RED}Removed${NC} ${SKILL_DIR}/${skill}"
    fi
done

# Remove agents
AGENTS=(
    "metrics-analyst.md"
    "benchmark-advisor.md"
    "forecast-modeler.md"
)

echo "Removing agents..."
for agent in "${AGENTS[@]}"; do
    if [ -f "${AGENTS_DIR}/${agent}" ]; then
        rm -f "${AGENTS_DIR}/${agent}"
        echo -e "  ${RED}Removed${NC} ${AGENTS_DIR}/${agent}"
    fi
done

# Remove Python scripts
if [ -d "${SCRIPTS_DIR}" ]; then
    echo "Removing Python scripts..."
    rm -rf "${SCRIPTS_DIR}"
    echo -e "  ${RED}Removed${NC} ${SCRIPTS_DIR}"
fi

# Remove .clauderc backup
CLAUDERC="${HOME}/.claude/.clauderc.saas-metrics"
if [ -f "${CLAUDERC}" ]; then
    rm -f "${CLAUDERC}"
    echo -e "  ${RED}Removed${NC} ${CLAUDERC}"
fi

echo ""
echo -e "${GREEN}Uninstall complete!${NC}"
echo "All SaaS Metrics Claude files have been removed."
echo ""
