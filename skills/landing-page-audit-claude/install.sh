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
echo -e "${CYAN}║${NC}    ${GREEN}Landing Page Audit Claude${NC} — Installer        ${CYAN}║${NC}"
echo -e "${CYAN}║${NC}    100+ CRO Checks for Paid Advertising          ${CYAN}║${NC}"
echo -e "${CYAN}║${NC}    Landing Pages — Claude Code Skill              ${CYAN}║${NC}"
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
echo -e "${BLUE}Installing Landing Page Audit Claude...${NC}"

# Create directories
SKILLS_DIR="$HOME/.claude/skills"
AGENTS_DIR="$HOME/.claude/agents"
mkdir -p "$SKILLS_DIR" "$AGENTS_DIR"

# Clone to temp directory
TEMP_DIR=$(mktemp -d)
trap "rm -rf $TEMP_DIR" EXIT

if [ ! -t 0 ]; then
    # Piped installation (curl | bash)
    git clone --depth 1 https://github.com/0-shiv/landing-page-audit-claude.git "$TEMP_DIR/landing-page-audit-claude" 2>/dev/null
    REPO_DIR="$TEMP_DIR/landing-page-audit-claude"
else
    # Running from cloned repo
    SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
    REPO_DIR="$SCRIPT_DIR"
fi

# Copy main skill
echo -e "${BLUE}  Installing main skill...${NC}"
cp -r "$REPO_DIR/lp-audit" "$SKILLS_DIR/lp-audit"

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
SCRIPTS_DIR="$SKILLS_DIR/lp-audit/scripts"
mkdir -p "$SCRIPTS_DIR"
cp "$REPO_DIR/scripts/"*.py "$SCRIPTS_DIR/" 2>/dev/null || true

# Copy templates
echo -e "${BLUE}  Installing templates...${NC}"
TEMPLATES_DIR="$SKILLS_DIR/lp-audit/templates"
mkdir -p "$TEMPLATES_DIR"
cp "$REPO_DIR/templates/"* "$TEMPLATES_DIR/" 2>/dev/null || true

# Copy docs
echo -e "${BLUE}  Installing docs...${NC}"
DOCS_DIR="$SKILLS_DIR/lp-audit/docs"
mkdir -p "$DOCS_DIR"
cp "$REPO_DIR/docs/"* "$DOCS_DIR/" 2>/dev/null || true

# Verify installation
echo ""
echo -e "${BLUE}Verifying installation...${NC}"

INSTALLED=0
TOTAL=0

for check in "$SKILLS_DIR/lp-audit/SKILL.md" \
             "$SKILLS_DIR/lp-message-match/SKILL.md" \
             "$SKILLS_DIR/lp-page-speed/SKILL.md" \
             "$SKILLS_DIR/lp-mobile-audit/SKILL.md" \
             "$SKILLS_DIR/lp-form-analysis/SKILL.md" \
             "$SKILLS_DIR/lp-cta-scoring/SKILL.md" \
             "$SKILLS_DIR/lp-trust-signals/SKILL.md" \
             "$SKILLS_DIR/lp-above-fold/SKILL.md" \
             "$SKILLS_DIR/lp-copy-analysis/SKILL.md" \
             "$SKILLS_DIR/lp-visual-hierarchy/SKILL.md" \
             "$SKILLS_DIR/lp-report/SKILL.md" \
             "$AGENTS_DIR/page-fetcher.md" \
             "$AGENTS_DIR/competitor-scanner.md" \
             "$AGENTS_DIR/ab-test-designer.md" \
             "$AGENTS_DIR/fix-prioritizer.md"; do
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
echo "  /lp audit              Full 100+ point CRO audit"
echo "  /lp message-match      Ad-to-page headline alignment"
echo "  /lp speed              Core Web Vitals + performance"
echo "  /lp mobile             Mobile responsiveness audit"
echo "  /lp form               Form field optimization"
echo "  /lp cta                CTA effectiveness scoring"
echo "  /lp trust              Trust signals inventory"
echo "  /lp fold               Above-the-fold analysis"
echo "  /lp copy               Copy quality audit"
echo "  /lp visual             Visual hierarchy analysis"
echo "  /lp report             Generate full audit report"
echo ""
echo -e "${BLUE}Get started:${NC} Open Claude Code and type ${GREEN}/lp audit <url>${NC}"
echo ""
