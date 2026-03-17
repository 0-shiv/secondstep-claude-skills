#!/usr/bin/env bash
set -euo pipefail

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
NC='\033[0m'

echo ""
echo -e "${CYAN}╔══════════════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║                                                          ║${NC}"
echo -e "${CYAN}║${NC}   ${YELLOW}Second Step Claude Skills${NC}                              ${CYAN}║${NC}"
echo -e "${CYAN}║${NC}   ${GREEN}23 Skills for Performance Marketing${NC}                     ${CYAN}║${NC}"
echo -e "${CYAN}║${NC}                                                          ${CYAN}║${NC}"
echo -e "${CYAN}╚══════════════════════════════════════════════════════════╝${NC}"
echo ""

# Check prerequisites
echo -e "${BLUE}Checking prerequisites...${NC}"

if ! command -v claude &> /dev/null; then
    echo -e "${RED}ERROR: Claude Code CLI not found.${NC}"
    echo "Install from: https://docs.anthropic.com/en/docs/claude-code"
    exit 1
fi
echo -e "  ${GREEN}✓${NC} Claude Code CLI"

if ! command -v python3 &> /dev/null; then
    echo -e "${YELLOW}WARNING: Python 3 not found. Scoring scripts won't work.${NC}"
else
    echo -e "  ${GREEN}✓${NC} Python $(python3 --version | cut -d' ' -f2)"
fi

# Create directories
mkdir -p ~/.claude/skills
mkdir -p ~/.claude/agents

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DIR="$SCRIPT_DIR/skills"
INSTALLED=0
FAILED=0

echo ""
echo -e "${BLUE}Installing skills...${NC}"
echo ""

for skill_dir in "$SKILLS_DIR"/*/; do
    skill_name=$(basename "$skill_dir")

    if [ -f "$skill_dir/install.sh" ]; then
        echo -e "  ${CYAN}Installing${NC} $skill_name..."
        if (cd "$skill_dir" && bash install.sh 2>/dev/null); then
            echo -e "  ${GREEN}✓${NC} $skill_name"
            INSTALLED=$((INSTALLED + 1))
        else
            echo -e "  ${YELLOW}⚠${NC} $skill_name (install.sh failed, copying manually)"
            # Fallback: copy skill files directly
            for sub in "$skill_dir"/skills/*/; do
                [ -d "$sub" ] && cp -r "$sub" ~/.claude/skills/ 2>/dev/null || true
            done
            for agent in "$skill_dir"/agents/*.md; do
                [ -f "$agent" ] && cp "$agent" ~/.claude/agents/ 2>/dev/null || true
            done
            INSTALLED=$((INSTALLED + 1))
        fi
    else
        echo -e "  ${RED}✗${NC} $skill_name (no install.sh)"
        FAILED=$((FAILED + 1))
    fi
done

echo ""
echo -e "${GREEN}══════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}  Installation complete!${NC}"
echo -e "  ${GREEN}✓ $INSTALLED skills installed${NC}"
[ $FAILED -gt 0 ] && echo -e "  ${RED}✗ $FAILED skills failed${NC}"
echo -e "${GREEN}══════════════════════════════════════════════════════════${NC}"
echo ""
echo -e "  Open Claude Code and try:"
echo -e "  ${CYAN}/pmax audit${NC}          — Performance Max audit"
echo -e "  ${CYAN}/ads audit${NC}           — Full Google Ads audit"
echo -e "  ${CYAN}/meta audit${NC}          — Meta Ads audit"
echo -e "  ${CYAN}/local audit${NC}         — Local SEO audit"
echo -e "  ${CYAN}/feed audit${NC}          — Product feed audit"
echo ""
