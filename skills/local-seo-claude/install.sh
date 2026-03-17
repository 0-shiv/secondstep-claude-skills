#!/usr/bin/env bash
set -euo pipefail

# ============================================================
#   _                 _   _____ _____ ___
#  | |   ___  ___ __ _| | / ____|  ___/ _ \
#  | |  / _ \/ __/ _` | | \___ \| |_ | | | |
#  | |_| (_) | (_| (_| | |  ___) |  _|| |_| |
#  |____\___/ \___\__,_|_| |____/|___| \___/
#
#  local-seo-claude installer
#  https://github.com/0-shiv/local-seo-claude
# ============================================================

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DIR="${HOME}/.claude/skills"
PYTHON_MIN="3.9"

echo ""
echo "==========================================="
echo "  local-seo-claude installer"
echo "==========================================="
echo ""

# --- Check prerequisites ---

echo "[1/4] Checking prerequisites..."

# Check Python
if command -v python3 &>/dev/null; then
    PYTHON_VERSION=$(python3 -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")
    echo "  Python ${PYTHON_VERSION} found"
    PYTHON_MAJOR=$(echo "$PYTHON_VERSION" | cut -d. -f1)
    PYTHON_MINOR=$(echo "$PYTHON_VERSION" | cut -d. -f2)
    MIN_MAJOR=$(echo "$PYTHON_MIN" | cut -d. -f1)
    MIN_MINOR=$(echo "$PYTHON_MIN" | cut -d. -f2)
    if [ "$PYTHON_MAJOR" -lt "$MIN_MAJOR" ] || { [ "$PYTHON_MAJOR" -eq "$MIN_MAJOR" ] && [ "$PYTHON_MINOR" -lt "$MIN_MINOR" ]; }; then
        echo "  ERROR: Python ${PYTHON_MIN}+ required (found ${PYTHON_VERSION})"
        exit 1
    fi
else
    echo "  ERROR: Python 3 not found. Install Python ${PYTHON_MIN}+"
    exit 1
fi

# Check Claude Code (optional — warn but don't block)
if command -v claude &>/dev/null; then
    echo "  Claude Code CLI found"
else
    echo "  WARNING: Claude Code CLI not found in PATH"
    echo "  Skills will be installed but you need Claude Code to use them"
    echo "  Install: https://docs.anthropic.com/en/docs/claude-code"
fi

echo ""

# --- Install Python dependencies ---

echo "[2/4] Installing Python dependencies..."
if [ -f "${REPO_DIR}/requirements.txt" ]; then
    pip3 install -q -r "${REPO_DIR}/requirements.txt" 2>/dev/null || {
        echo "  WARNING: Could not install Python packages globally"
        echo "  Try: pip3 install --user -r requirements.txt"
    }
    echo "  Dependencies installed"
else
    echo "  No requirements.txt found, skipping"
fi

echo ""

# --- Copy skill files ---

echo "[3/4] Installing skill files..."

# Create skills directory
mkdir -p "${SKILLS_DIR}/local"
mkdir -p "${SKILLS_DIR}/local-seo"

# Copy main skill
cp "${REPO_DIR}/local/SKILL.md" "${SKILLS_DIR}/local/SKILL.md"
echo "  Installed: local/SKILL.md"

# Copy sub-skills
for skill_dir in "${REPO_DIR}"/skills/*/; do
    if [ -d "$skill_dir" ]; then
        skill_name=$(basename "$skill_dir")
        mkdir -p "${SKILLS_DIR}/local-seo/${skill_name}"
        cp "${skill_dir}SKILL.md" "${SKILLS_DIR}/local-seo/${skill_name}/SKILL.md"
        echo "  Installed: local-seo/${skill_name}/SKILL.md"
    fi
done

echo ""

# --- Verify ---

echo "[4/4] Verifying installation..."

EXPECTED_SKILLS=(
    "local/SKILL.md"
    "local-seo/local-gbp-audit/SKILL.md"
    "local-seo/local-nap-consistency/SKILL.md"
    "local-seo/local-reviews/SKILL.md"
    "local-seo/local-citations/SKILL.md"
    "local-seo/local-schema/SKILL.md"
    "local-seo/local-content/SKILL.md"
    "local-seo/local-geo-targeting/SKILL.md"
    "local-seo/local-report/SKILL.md"
)

ALL_OK=true
for skill in "${EXPECTED_SKILLS[@]}"; do
    if [ -f "${SKILLS_DIR}/${skill}" ]; then
        echo "  OK: ${skill}"
    else
        echo "  MISSING: ${skill}"
        ALL_OK=false
    fi
done

echo ""

if $ALL_OK; then
    echo "==========================================="
    echo "  Installation complete!"
    echo ""
    echo "  Try it:"
    echo "    /local audit \"Business Name\" \"City, State\""
    echo ""
    echo "  All commands:"
    echo "    /local audit | gbp | nap | reviews"
    echo "    /local citations | schema | content"
    echo "    /local geo | report"
    echo "==========================================="
else
    echo "  WARNING: Some files were not installed correctly"
    echo "  Check permissions and try again"
    exit 1
fi
