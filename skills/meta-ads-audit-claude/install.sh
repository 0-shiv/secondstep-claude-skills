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
echo -e "${CYAN}╔══════════════════════════════════════════════════╗${NC}"
echo -e "${CYAN}║                                                  ║${NC}"
echo -e "${CYAN}║${NC}        ${GREEN}Meta Ads Audit Claude${NC} — Installer        ${CYAN}║${NC}"
echo -e "${CYAN}║${NC}        150+ Point Meta Ads Audit Skill           ${CYAN}║${NC}"
echo -e "${CYAN}║${NC}        for Claude Code                           ${CYAN}║${NC}"
echo -e "${CYAN}║                                                  ║${NC}"
echo -e "${CYAN}╚══════════════════════════════════════════════════╝${NC}"
echo ""

# Check prerequisites
echo -e "${BLUE}Checking prerequisites...${NC}"

if ! command -v git &> /dev/null; then
    echo -e "${RED}✗ Git is not installed${NC}"
    echo "  Install: https://git-scm.com/downloads"
    exit 1
fi
echo -e "${GREEN}✓ Git found${NC}"

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}✗ Python 3 is not installed${NC}"
    echo "  Install: https://www.python.org/downloads/"
    exit 1
fi

PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
echo -e "${GREEN}✓ Python ${PYTHON_VERSION} found${NC}"

if ! command -v claude &> /dev/null; then
    echo -e "${YELLOW}⚠ Claude Code CLI not found (optional but recommended)${NC}"
else
    echo -e "${GREEN}✓ Claude Code CLI found${NC}"
fi

echo ""
echo -e "${BLUE}Installing Meta Ads Audit Claude...${NC}"

# Create directories
SKILLS_DIR="$HOME/.claude/skills"
AGENTS_DIR="$HOME/.claude/agents"
mkdir -p "$SKILLS_DIR" "$AGENTS_DIR"

# Clone to temp directory
TEMP_DIR=$(mktemp -d)
trap "rm -rf $TEMP_DIR" EXIT

if [ ! -t 0 ]; then
    # Piped installation (curl | bash)
    git clone --depth 1 https://github.com/0-shiv/meta-ads-audit-claude.git "$TEMP_DIR/meta-ads-audit-claude" 2>/dev/null
    REPO_DIR="$TEMP_DIR/meta-ads-audit-claude"
else
    # Running from cloned repo
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    REPO_DIR="$SCRIPT_DIR"
fi

# Copy main skill
echo -e "${BLUE}  Installing main skill...${NC}"
cp -r "$REPO_DIR/meta-audit" "$SKILLS_DIR/meta-audit"

# Copy sub-skills
echo -e "${BLUE}  Installing sub-skills...${NC}"
for skill_dir in "$REPO_DIR/skills/"*/; do
    skill_name=$(basename "$skill_dir")
    cp -r "$skill_dir" "$SKILLS_DIR/$skill_name"
done

# Copy agents
echo -e "${BLUE}  Installing agents...${NC}"
for agent_file in "$REPO_DIR/agents/"*.md; do
    cp "$agent_file" "$AGENTS_DIR/"
done

# Copy scripts
echo -e "${BLUE}  Installing scripts...${NC}"
SCRIPTS_DIR="$SKILLS_DIR/meta-audit/scripts"
mkdir -p "$SCRIPTS_DIR"
cp "$REPO_DIR/scripts/"*.py "$SCRIPTS_DIR/" 2>/dev/null || true

# Install Python dependencies if requirements.txt exists
if [ -f "$REPO_DIR/requirements.txt" ]; then
    echo -e "${BLUE}  Installing Python dependencies...${NC}"
    if python3 -m venv "$SKILLS_DIR/meta-audit/.venv" 2>/dev/null; then
        source "$SKILLS_DIR/meta-audit/.venv/bin/activate"
        pip install -q -r "$REPO_DIR/requirements.txt" 2>/dev/null || true
        deactivate
    else
        pip3 install --user -q -r "$REPO_DIR/requirements.txt" 2>/dev/null || true
    fi
fi

# Verify installation
echo ""
echo -e "${BLUE}Verifying installation...${NC}"

INSTALLED=0
TOTAL=0

for check in "$SKILLS_DIR/meta-audit/SKILL.md" \
             "$SKILLS_DIR/meta-pixel-health/SKILL.md" \
             "$SKILLS_DIR/meta-capi-check/SKILL.md" \
             "$SKILLS_DIR/meta-creative-fatigue/SKILL.md" \
             "$SKILLS_DIR/meta-audience-overlap/SKILL.md" \
             "$SKILLS_DIR/meta-budget-optimization/SKILL.md" \
             "$SKILLS_DIR/meta-advantage-plus/SKILL.md" \
             "$SKILLS_DIR/meta-ad-copy/SKILL.md" \
             "$SKILLS_DIR/meta-placements/SKILL.md" \
             "$SKILLS_DIR/meta-report/SKILL.md" \
             "$AGENTS_DIR/tracking-agent.md" \
             "$AGENTS_DIR/creative-agent.md" \
             "$AGENTS_DIR/audience-agent.md" \
             "$AGENTS_DIR/budget-agent.md" \
             "$AGENTS_DIR/reporting-agent.md"; do
    TOTAL=$((TOTAL + 1))
    if [ -f "$check" ]; then
        INSTALLED=$((INSTALLED + 1))
    fi
done

if [ "$INSTALLED" -eq "$TOTAL" ]; then
    echo -e "${GREEN}✓ All $TOTAL components installed successfully${NC}"
else
    echo -e "${YELLOW}⚠ $INSTALLED/$TOTAL components installed${NC}"
fi

echo ""
echo -e "${GREEN}╔══════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║  Installation complete!                          ║${NC}"
echo -e "${GREEN}╚══════════════════════════════════════════════════╝${NC}"
echo ""
echo -e "${CYAN}Available commands:${NC}"
echo ""
echo "  /meta audit              Full 150+ point Meta Ads audit"
echo "  /meta pixel              Pixel & event tracking validation"
echo "  /meta capi               Conversions API & EMQ scoring"
echo "  /meta creative           Creative fatigue detection"
echo "  /meta audiences          Audience overlap analysis"
echo "  /meta budget             Budget & bidding health"
echo "  /meta advantage          Advantage+ configuration audit"
echo "  /meta copy               Ad copy quality scoring"
echo "  /meta placements         Placement performance analysis"
echo "  /meta report             Generate branded audit report"
echo ""
echo -e "${BLUE}Get started:${NC} Open Claude Code and type ${GREEN}/meta audit${NC}"
echo ""
