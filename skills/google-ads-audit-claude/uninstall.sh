#!/bin/bash
set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BOLD='\033[1m'
NC='\033[0m'

echo -e "${BOLD}Google Ads Audit Skill - Uninstaller${NC}"
echo "======================================"
echo ""

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Confirm
read -p "This will remove all installed skill and agent files. Continue? (y/N) " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Cancelled."
    exit 0
fi

echo ""

# Remove skill files
echo -e "${BOLD}Removing skill files...${NC}"
if [ -d ~/.claude/skills/ads-audit ]; then
    rm -rf ~/.claude/skills/ads-audit
    echo -e "  ${GREEN}✓${NC} Removed ~/.claude/skills/ads-audit/"
fi

for dir in audit-campaign audit-keywords audit-conversions audit-creative audit-budget; do
    if [ -d ~/.claude/skills/$dir ]; then
        rm -rf ~/.claude/skills/$dir
        echo -e "  ${GREEN}✓${NC} Removed ~/.claude/skills/$dir/"
    fi
done

# Remove agent files
echo -e "${BOLD}Removing agent files...${NC}"
for agent in campaign-health keyword-intelligence conversion-pipeline creative-quality budget-efficiency; do
    if [ -f ~/.claude/agents/$agent.md ]; then
        rm ~/.claude/agents/$agent.md
        echo -e "  ${GREEN}✓${NC} Removed ~/.claude/agents/$agent.md"
    fi
done

# Remove Python venv
echo -e "${BOLD}Removing Python virtual environment...${NC}"
if [ -d "$SCRIPT_DIR/.venv" ]; then
    rm -rf "$SCRIPT_DIR/.venv"
    echo -e "  ${GREEN}✓${NC} Removed .venv/"
fi

# Remove generated output
if [ -d "$SCRIPT_DIR/audit-output" ]; then
    rm -rf "$SCRIPT_DIR/audit-output"
    echo -e "  ${GREEN}✓${NC} Removed audit-output/"
fi

echo ""
echo -e "${GREEN}${BOLD}Uninstall complete.${NC}"
echo -e "The repository folder has been kept at: ${SCRIPT_DIR}"
echo -e "To fully remove, run: ${YELLOW}rm -rf ${SCRIPT_DIR}${NC}"
