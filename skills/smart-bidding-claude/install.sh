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
echo -e "${CYAN}║${NC}        ${GREEN}Smart Bidding Claude${NC} — Installer         ${CYAN}║${NC}"
echo -e "${CYAN}║${NC}        Google Ads Smart Bidding Audit Skill      ${CYAN}║${NC}"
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
echo -e "${BLUE}Installing Smart Bidding Claude...${NC}"

# Create directories
SKILLS_DIR="$HOME/.claude/skills"
AGENTS_DIR="$HOME/.claude/agents"
mkdir -p "$SKILLS_DIR" "$AGENTS_DIR"

# Clone to temp directory
TEMP_DIR=$(mktemp -d)
trap "rm -rf $TEMP_DIR" EXIT

if [ ! -t 0 ]; then
    # Piped installation (curl | bash)
    git clone --depth 1 https://github.com/0-shiv/smart-bidding-claude.git "$TEMP_DIR/smart-bidding-claude" 2>/dev/null
    REPO_DIR="$TEMP_DIR/smart-bidding-claude"
else
    # Running from cloned repo
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    REPO_DIR="$SCRIPT_DIR"
fi

# Copy main skill
echo -e "${BLUE}  Installing main skill...${NC}"
cp -r "$REPO_DIR/bidding" "$SKILLS_DIR/bidding"

# Copy sub-skills
echo -e "${BLUE}  Installing sub-skills...${NC}"
for skill_dir in "$REPO_DIR/skills/"*/; do
    skill_name=$(basename "$skill_dir")
    cp -r "$skill_dir" "$SKILLS_DIR/$skill_name"
done

# Copy agents
echo -e "${BLUE}  Installing agents...${NC}"
for agent_file in "$REPO_DIR/agents/"*.md; do
    [ -f "$agent_file" ] || continue
    cp "$agent_file" "$AGENTS_DIR/"
done

# Copy scripts
echo -e "${BLUE}  Installing scripts...${NC}"
SCRIPTS_DIR="$SKILLS_DIR/bidding/scripts"
mkdir -p "$SCRIPTS_DIR"
cp "$REPO_DIR/scripts/"*.py "$SCRIPTS_DIR/" 2>/dev/null || true

# Install Python dependencies
echo -e "${BLUE}  Installing Python dependencies...${NC}"
if [ -f "$REPO_DIR/requirements.txt" ]; then
    if python3 -m venv "$SKILLS_DIR/bidding/.venv" 2>/dev/null; then
        source "$SKILLS_DIR/bidding/.venv/bin/activate"
        pip install -q -r "$REPO_DIR/requirements.txt" 2>/dev/null || true
        deactivate
    else
        pip3 install --user -q -r "$REPO_DIR/requirements.txt" 2>/dev/null || true
    fi
else
    echo -e "${YELLOW}  No requirements.txt found, skipping${NC}"
fi

# Verify installation
echo ""
echo -e "${BLUE}Verifying installation...${NC}"

INSTALLED=0
TOTAL=0

for check in "$SKILLS_DIR/bidding/SKILL.md" \
             "$SKILLS_DIR/bid-strategy-audit/SKILL.md" \
             "$SKILLS_DIR/bid-tcpa-analysis/SKILL.md" \
             "$SKILLS_DIR/bid-troas-analysis/SKILL.md" \
             "$SKILLS_DIR/bid-max-conversions/SKILL.md" \
             "$SKILLS_DIR/bid-portfolio/SKILL.md" \
             "$SKILLS_DIR/bid-learning-phase/SKILL.md" \
             "$SKILLS_DIR/bid-auction-insights/SKILL.md" \
             "$SKILLS_DIR/bid-adjustments/SKILL.md" \
             "$SKILLS_DIR/bid-report/SKILL.md" \
             "$AGENTS_DIR/bid-strategy-agent.md" \
             "$AGENTS_DIR/bid-performance-agent.md" \
             "$AGENTS_DIR/bid-competitive-agent.md"; do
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
echo "  /bid audit              Full bidding health audit"
echo "  /bid strategy           Strategy fit analysis per campaign"
echo "  /bid tcpa               Target CPA deep dive"
echo "  /bid troas              Target ROAS deep dive"
echo "  /bid max-conv           Max Conversions analysis"
echo "  /bid portfolio          Portfolio bidding analysis"
echo "  /bid learning           Learning phase detection"
echo "  /bid auction            Auction Insights analysis"
echo "  /bid adjustments        Bid adjustment conflict detection"
echo "  /bid report             Generate full audit report"
echo ""
echo -e "${BLUE}Get started:${NC} Open Claude Code and type ${GREEN}/bid audit${NC}"
echo ""
