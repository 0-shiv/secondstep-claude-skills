#!/usr/bin/env bash
set -euo pipefail

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
MAGENTA='\033[0;35m'
NC='\033[0m'

echo ""
echo -e "${MAGENTA}╔══════════════════════════════════════════════════╗${NC}"
echo -e "${MAGENTA}║                                                  ║${NC}"
echo -e "${MAGENTA}║${NC}     ${GREEN}TikTok Ads Claude${NC} — Installer                ${MAGENTA}║${NC}"
echo -e "${MAGENTA}║${NC}     TikTok Ads Management Skill                 ${MAGENTA}║${NC}"
echo -e "${MAGENTA}║${NC}     for Claude Code                              ${MAGENTA}║${NC}"
echo -e "${MAGENTA}║                                                  ║${NC}"
echo -e "${MAGENTA}╚══════════════════════════════════════════════════╝${NC}"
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
echo -e "${BLUE}Installing TikTok Ads Claude...${NC}"

# Create directories
SKILLS_DIR="$HOME/.claude/skills"
AGENTS_DIR="$HOME/.claude/agents"
mkdir -p "$SKILLS_DIR" "$AGENTS_DIR"

# Clone to temp directory
TEMP_DIR=$(mktemp -d)
trap "rm -rf $TEMP_DIR" EXIT

if [ ! -t 0 ]; then
    # Piped installation (curl | bash)
    git clone --depth 1 https://github.com/0-shiv/tiktok-ads-claude.git "$TEMP_DIR/tiktok-ads-claude" 2>/dev/null
    REPO_DIR="$TEMP_DIR/tiktok-ads-claude"
else
    # Running from cloned repo
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    REPO_DIR="$SCRIPT_DIR"
fi

# Copy main skill
echo -e "${BLUE}  Installing main skill...${NC}"
cp -r "$REPO_DIR/tiktok" "$SKILLS_DIR/tiktok"

# Copy sub-skills
echo -e "${BLUE}  Installing sub-skills...${NC}"
for skill_dir in "$REPO_DIR/skills/"*/; do
    skill_name=$(basename "$skill_dir")
    cp -r "$skill_dir" "$SKILLS_DIR/$skill_name"
done

# Copy agents
echo -e "${BLUE}  Installing agents...${NC}"
for agent_file in "$REPO_DIR/agents/"*.md; do
    [ -f "$agent_file" ] && cp "$agent_file" "$AGENTS_DIR/"
done

# Copy scripts
echo -e "${BLUE}  Installing scripts...${NC}"
SCRIPTS_DIR="$SKILLS_DIR/tiktok/scripts"
mkdir -p "$SCRIPTS_DIR"
cp "$REPO_DIR/scripts/"*.py "$SCRIPTS_DIR/" 2>/dev/null || true

# Install Python dependencies
echo -e "${BLUE}  Installing Python dependencies...${NC}"
if python3 -m venv "$SKILLS_DIR/tiktok/.venv" 2>/dev/null; then
    source "$SKILLS_DIR/tiktok/.venv/bin/activate"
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

for check in "$SKILLS_DIR/tiktok/SKILL.md" \
             "$SKILLS_DIR/tt-campaign-audit/SKILL.md" \
             "$SKILLS_DIR/tt-creative-scoring/SKILL.md" \
             "$SKILLS_DIR/tt-spark-ads/SKILL.md" \
             "$SKILLS_DIR/tt-shop-campaigns/SKILL.md" \
             "$SKILLS_DIR/tt-targeting/SKILL.md" \
             "$SKILLS_DIR/tt-bidding/SKILL.md" \
             "$SKILLS_DIR/tt-pixel-events/SKILL.md" \
             "$SKILLS_DIR/tt-report/SKILL.md"; do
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
echo "  /tt audit              Full campaign structure audit"
echo "  /tt creative           Creative quality scoring"
echo "  /tt spark              Spark Ads analysis"
echo "  /tt shop               TikTok Shop & GMV Max campaigns"
echo "  /tt targeting          Audience targeting review"
echo "  /tt bidding            Bid strategy & learning phase"
echo "  /tt pixel              Pixel & Events API validation"
echo "  /tt report             Generate performance report"
echo ""
echo -e "${BLUE}Get started:${NC} Open Claude Code and type ${GREEN}/tt audit${NC}"
echo ""
