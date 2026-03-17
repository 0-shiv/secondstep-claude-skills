#!/bin/bash
# install.sh — SaaS Metrics Claude Skill Installer
# Author: Shivendra Rawat (@0-shiv)
# License: MIT

set -e

SKILL_DIR="${HOME}/.claude/skills"
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo ""
echo "================================================"
echo "  SaaS Metrics Claude — Skill Installer"
echo "  Every SaaS metric, calculated and benchmarked."
echo "================================================"
echo ""

# Check for Python 3
if ! command -v python3 &> /dev/null; then
    echo -e "${YELLOW}Warning: Python 3 not found. Scripts require Python 3.8+${NC}"
    echo "Install Python 3: https://python.org/downloads/"
fi

# Create skills directory if needed
mkdir -p "${SKILL_DIR}"

# Copy skill files
echo "Installing skills..."
cp -r "${SCRIPT_DIR}/saas" "${SKILL_DIR}/"
cp -r "${SCRIPT_DIR}/skills/"* "${SKILL_DIR}/"

echo -e "${GREEN}Skills installed to ${SKILL_DIR}${NC}"

# Copy agents
if [ -d "${SKILL_DIR}/../agents" ] || mkdir -p "${SKILL_DIR}/../agents"; then
    cp -r "${SCRIPT_DIR}/agents/"* "${SKILL_DIR}/../agents/"
    echo -e "${GREEN}Agents installed${NC}"
fi

# Copy scripts
SCRIPTS_DEST="${SKILL_DIR}/../scripts/saas-metrics"
mkdir -p "${SCRIPTS_DEST}"
cp "${SCRIPT_DIR}/scripts/"*.py "${SCRIPTS_DEST}/"
echo -e "${GREEN}Python scripts installed to ${SCRIPTS_DEST}${NC}"

# Copy .clauderc
cp "${SCRIPT_DIR}/.clauderc" "${SKILL_DIR}/../.clauderc.saas-metrics" 2>/dev/null || true

echo ""
echo -e "${GREEN}Installation complete!${NC}"
echo ""
echo "Available commands:"
echo "  /saas mrr            — MRR calculator & waterfall"
echo "  /saas churn          — Churn analysis & benchmarks"
echo "  /saas ltv-cac        — LTV:CAC ratio & payback period"
echo "  /saas nrr            — Net Revenue Retention"
echo "  /saas cohort         — Cohort retention analysis"
echo "  /saas unit-economics — Unit economics & Rule of 40"
echo "  /saas benchmarks     — Stage-specific SaaS benchmarks"
echo "  /saas forecast       — Revenue forecasting & scenarios"
echo "  /saas report         — Full dashboard report"
echo ""
