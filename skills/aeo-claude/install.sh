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
echo -e "${CYAN}║${NC}        ${GREEN}AEO Claude${NC} — Installer                   ${CYAN}║${NC}"
echo -e "${CYAN}║${NC}        AI Engine Optimization Skill               ${CYAN}║${NC}"
echo -e "${CYAN}║${NC}        for Claude Code                            ${CYAN}║${NC}"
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
if python3 -c 'import sys; exit(0 if sys.version_info >= (3, 9) else 1)'; then
    echo -e "${GREEN}✓ Python ${PYTHON_VERSION} found${NC}"
else
    echo -e "${RED}✗ Python ${PYTHON_VERSION} found — requires 3.9+${NC}"
    exit 1
fi

if ! command -v claude &> /dev/null; then
    echo -e "${YELLOW}⚠ Claude Code CLI not found (optional but recommended)${NC}"
else
    echo -e "${GREEN}✓ Claude Code CLI found${NC}"
fi

echo ""
echo -e "${BLUE}Installing AEO Claude...${NC}"

# Create directories
SKILLS_DIR="$HOME/.claude/skills"
AGENTS_DIR="$HOME/.claude/agents"
mkdir -p "$SKILLS_DIR" "$AGENTS_DIR"

# Determine source — piped install vs running from cloned repo
if [ ! -t 0 ]; then
    # Piped installation (curl | bash)
    TEMP_DIR=$(mktemp -d)
    trap "rm -rf $TEMP_DIR" EXIT
    git clone --depth 1 https://github.com/0-shiv/aeo-claude.git "$TEMP_DIR/aeo-claude" 2>/dev/null
    REPO_DIR="$TEMP_DIR/aeo-claude"
else
    # Running from cloned repo
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    REPO_DIR="$SCRIPT_DIR"
fi

# Copy main skill
echo -e "${BLUE}  Installing main skill...${NC}"
cp -r "$REPO_DIR/aeo" "$SKILLS_DIR/aeo"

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
SCRIPTS_DIR="$SKILLS_DIR/aeo/scripts"
mkdir -p "$SCRIPTS_DIR"
cp "$REPO_DIR/scripts/"*.py "$SCRIPTS_DIR/" 2>/dev/null || true

# Copy templates
echo -e "${BLUE}  Installing templates...${NC}"
TEMPLATES_DIR="$SKILLS_DIR/aeo/templates"
mkdir -p "$TEMPLATES_DIR"
cp "$REPO_DIR/templates/"* "$TEMPLATES_DIR/" 2>/dev/null || true

# Install Python dependencies
if [ -f "$REPO_DIR/requirements.txt" ]; then
    echo -e "${BLUE}  Installing Python dependencies...${NC}"
    if python3 -m venv "$SKILLS_DIR/aeo/.venv" 2>/dev/null; then
        source "$SKILLS_DIR/aeo/.venv/bin/activate"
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

for check in "$SKILLS_DIR/aeo/SKILL.md" \
             "$SKILLS_DIR/aeo-citability/SKILL.md" \
             "$SKILLS_DIR/aeo-crawlers/SKILL.md" \
             "$SKILLS_DIR/aeo-llmstxt/SKILL.md" \
             "$SKILLS_DIR/aeo-brand-mentions/SKILL.md" \
             "$SKILLS_DIR/aeo-entity-recognition/SKILL.md" \
             "$SKILLS_DIR/aeo-content-structure/SKILL.md" \
             "$SKILLS_DIR/aeo-faq-optimization/SKILL.md" \
             "$SKILLS_DIR/aeo-knowledge-graph/SKILL.md" \
             "$SKILLS_DIR/aeo-report/SKILL.md" \
             "$AGENTS_DIR/citability-agent.md"; do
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
echo "  /aeo audit               Full AEO audit (all 7 dimensions)"
echo "  /aeo citability          Score content citability"
echo "  /aeo crawlers            Check AI crawler access"
echo "  /aeo llmstxt             Generate llms.txt file"
echo "  /aeo brands              Scan brand mentions"
echo "  /aeo entity              Entity recognition optimization"
echo "  /aeo structure           Content structure analysis"
echo "  /aeo faq                 FAQ optimization"
echo "  /aeo knowledge           Knowledge Graph optimization"
echo "  /aeo report              Generate full audit report"
echo ""
echo -e "${BLUE}Get started:${NC} Open Claude Code and type ${GREEN}/aeo audit https://example.com${NC}"
echo ""
