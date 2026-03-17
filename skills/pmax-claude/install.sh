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
echo -e "${CYAN}║${NC}        ${GREEN}PMax Claude${NC} — Installer                  ${CYAN}║${NC}"
echo -e "${CYAN}║${NC}        Performance Max Optimization Skill        ${CYAN}║${NC}"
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
echo -e "${BLUE}Installing PMax Claude...${NC}"

# Create directories
SKILLS_DIR="$HOME/.claude/skills"
AGENTS_DIR="$HOME/.claude/agents"
mkdir -p "$SKILLS_DIR" "$AGENTS_DIR"

# Clone to temp directory
TEMP_DIR=$(mktemp -d)
trap "rm -rf $TEMP_DIR" EXIT

if [ ! -t 0 ]; then
    # Piped installation (curl | bash)
    git clone --depth 1 https://github.com/0-shiv/pmax-claude.git "$TEMP_DIR/pmax-claude" 2>/dev/null
    REPO_DIR="$TEMP_DIR/pmax-claude"
else
    # Running from cloned repo
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    REPO_DIR="$SCRIPT_DIR"
fi

# Copy main skill
echo -e "${BLUE}  Installing main skill...${NC}"
cp -r "$REPO_DIR/pmax" "$SKILLS_DIR/pmax"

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
SCRIPTS_DIR="$SKILLS_DIR/pmax/scripts"
mkdir -p "$SCRIPTS_DIR"
cp "$REPO_DIR/scripts/"*.py "$SCRIPTS_DIR/" 2>/dev/null || true

# Install Python dependencies
echo -e "${BLUE}  Installing Python dependencies...${NC}"
if python3 -m venv "$SKILLS_DIR/pmax/.venv" 2>/dev/null; then
    source "$SKILLS_DIR/pmax/.venv/bin/activate"
    pip install -q -r "$REPO_DIR/requirements.txt" 2>/dev/null || true
    deactivate
else
    pip3 install --user -q -r "$REPO_DIR/requirements.txt" 2>/dev/null || true
fi

# Verify installation
echo ""
echo -e "${BLUE}Verifying installation...${NC}"

INSTALLED=0
TOTAL=0

for check in "$SKILLS_DIR/pmax/SKILL.md" \
             "$SKILLS_DIR/pmax-asset-audit/SKILL.md" \
             "$SKILLS_DIR/pmax-audience-signals/SKILL.md" \
             "$SKILLS_DIR/pmax-search-cannibalization/SKILL.md" \
             "$AGENTS_DIR/pmax-assets.md" \
             "$AGENTS_DIR/pmax-signals.md"; do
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
echo "  /pmax audit              Full PMax campaign audit"
echo "  /pmax assets             Asset group completeness scoring"
echo "  /pmax signals            Audience signal quality review"
echo "  /pmax urls               URL expansion analysis"
echo "  /pmax cannibalize        PMax vs Search cannibalization check"
echo "  /pmax budget             Budget split recommendation"
echo "  /pmax listings           Product feed & listing groups"
echo "  /pmax creative           Creative diversity scoring"
echo "  /pmax report             Generate audit report"
echo ""
echo -e "${BLUE}Get started:${NC} Open Claude Code and type ${GREEN}/pmax audit${NC}"
echo ""
