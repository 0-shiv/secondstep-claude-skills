#!/bin/bash
set -e

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
CYAN='\033[0;36m'
BOLD='\033[1m'
NC='\033[0m'

# ASCII Header
echo -e "${CYAN}"
echo "  ╔═══════════════════════════════════════════════════════╗"
echo "  ║                                                       ║"
echo "  ║   Google Ads Audit Skill for Claude Code              ║"
echo "  ║   ──────────────────────────────────────              ║"
echo "  ║   Multi-agent account auditing toolkit                ║"
echo "  ║                                                       ║"
echo "  ╚═══════════════════════════════════════════════════════╝"
echo -e "${NC}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# ─── Check Prerequisites ───────────────────────────────────────

echo -e "${BOLD}Checking prerequisites...${NC}"

# Check Git
if command -v git &> /dev/null; then
    echo -e "  ${GREEN}✓${NC} Git $(git --version | cut -d' ' -f3)"
else
    echo -e "  ${RED}✗${NC} Git not found. Install: https://git-scm.com/"
    exit 1
fi

# Check Python
if command -v python3 &> /dev/null; then
    PY_VERSION=$(python3 --version | cut -d' ' -f2)
    PY_MAJOR=$(echo "$PY_VERSION" | cut -d. -f1)
    PY_MINOR=$(echo "$PY_VERSION" | cut -d. -f2)
    if [ "$PY_MAJOR" -ge 3 ] && [ "$PY_MINOR" -ge 8 ]; then
        echo -e "  ${GREEN}✓${NC} Python $PY_VERSION"
    else
        echo -e "  ${RED}✗${NC} Python 3.8+ required (found $PY_VERSION)"
        exit 1
    fi
else
    echo -e "  ${RED}✗${NC} Python 3 not found. Install: https://python.org/"
    exit 1
fi

# Check Claude Code CLI
if command -v claude &> /dev/null; then
    echo -e "  ${GREEN}✓${NC} Claude Code CLI found"
else
    echo -e "  ${YELLOW}!${NC} Claude Code CLI not found (optional, install: npm i -g @anthropic-ai/claude-code)"
fi

echo ""

# ─── Create Directories ────────────────────────────────────────

echo -e "${BOLD}Creating directories...${NC}"

mkdir -p ~/.claude/skills/ads-audit
mkdir -p ~/.claude/skills/audit-campaign
mkdir -p ~/.claude/skills/audit-keywords
mkdir -p ~/.claude/skills/audit-conversions
mkdir -p ~/.claude/skills/audit-creative
mkdir -p ~/.claude/skills/audit-budget
mkdir -p ~/.claude/agents

echo -e "  ${GREEN}✓${NC} Skill directories created"
echo -e "  ${GREEN}✓${NC} Agent directory created"

# ─── Copy Skill Files ──────────────────────────────────────────

echo -e "${BOLD}Installing skill files...${NC}"

if [ -d "$SCRIPT_DIR/skills" ]; then
    cp "$SCRIPT_DIR/skills/"*.md ~/.claude/skills/ads-audit/ 2>/dev/null || true
    echo -e "  ${GREEN}✓${NC} Skill files copied to ~/.claude/skills/ads-audit/"
else
    echo -e "  ${YELLOW}!${NC} No skills/ directory found, skipping skill files"
fi

# ─── Copy Agent Files ──────────────────────────────────────────

echo -e "${BOLD}Installing agent files...${NC}"

if [ -d "$SCRIPT_DIR/agents" ]; then
    cp "$SCRIPT_DIR/agents/"*.md ~/.claude/agents/ 2>/dev/null || true
    echo -e "  ${GREEN}✓${NC} Agent files copied to ~/.claude/agents/"
else
    echo -e "  ${YELLOW}!${NC} No agents/ directory found, skipping agent files"
fi

# ─── Python Virtual Environment ────────────────────────────────

echo -e "${BOLD}Setting up Python environment...${NC}"

cd "$SCRIPT_DIR"

if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    echo -e "  ${GREEN}✓${NC} Virtual environment created"
else
    echo -e "  ${GREEN}✓${NC} Virtual environment already exists"
fi

source .venv/bin/activate

pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt

echo -e "  ${GREEN}✓${NC} Python dependencies installed"

deactivate

# ─── Verify Installation ───────────────────────────────────────

echo ""
echo -e "${BOLD}Verifying installation...${NC}"

ERRORS=0

# Check skill files
if ls ~/.claude/skills/ads-audit/*.md &> /dev/null; then
    SKILL_COUNT=$(ls ~/.claude/skills/ads-audit/*.md | wc -l | tr -d ' ')
    echo -e "  ${GREEN}✓${NC} $SKILL_COUNT skill file(s) installed"
else
    echo -e "  ${YELLOW}!${NC} No skill files found (create skills/*.md files first)"
fi

# Check agent files
if ls ~/.claude/agents/*.md &> /dev/null; then
    AGENT_COUNT=$(ls ~/.claude/agents/*.md | wc -l | tr -d ' ')
    echo -e "  ${GREEN}✓${NC} $AGENT_COUNT agent file(s) installed"
else
    echo -e "  ${YELLOW}!${NC} No agent files found"
    ERRORS=$((ERRORS + 1))
fi

# Check Python scripts
if [ -f "$SCRIPT_DIR/scripts/fetch_account_data.py" ]; then
    echo -e "  ${GREEN}✓${NC} Python scripts present"
else
    echo -e "  ${RED}✗${NC} Python scripts missing"
    ERRORS=$((ERRORS + 1))
fi

# Check venv
if [ -f "$SCRIPT_DIR/.venv/bin/python" ]; then
    echo -e "  ${GREEN}✓${NC} Python venv ready"
else
    echo -e "  ${RED}✗${NC} Python venv not created"
    ERRORS=$((ERRORS + 1))
fi

echo ""

if [ $ERRORS -eq 0 ]; then
    echo -e "${GREEN}${BOLD}Installation complete!${NC}"
else
    echo -e "${YELLOW}${BOLD}Installation completed with $ERRORS warning(s).${NC}"
fi

echo ""
echo -e "${BOLD}Available commands:${NC}"
echo -e "  ${CYAN}/audit${NC}              Full account audit"
echo -e "  ${CYAN}/audit-campaign${NC}     Campaign structure audit"
echo -e "  ${CYAN}/audit-keywords${NC}     Keyword & QS analysis"
echo -e "  ${CYAN}/audit-conversions${NC}  Conversion tracking audit"
echo -e "  ${CYAN}/audit-creative${NC}     Ad creative & LP audit"
echo -e "  ${CYAN}/audit-budget${NC}       Budget efficiency audit"
echo ""
echo -e "Run ${CYAN}claude${NC} and use any command above to start auditing."
echo ""
