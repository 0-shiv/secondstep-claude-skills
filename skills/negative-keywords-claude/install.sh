#!/bin/bash
# Install Negative Keywords Claude Skill
# Copies skill to Claude Code skills directory

set -e

SKILL_NAME="negative-keywords-claude"
INSTALL_DIR="$HOME/.claude/skills/$SKILL_NAME"

echo "Installing $SKILL_NAME..."

# Create skills directory if it doesn't exist
mkdir -p "$HOME/.claude/skills"

# Check if already installed
if [ -d "$INSTALL_DIR" ]; then
    echo "Skill already installed at $INSTALL_DIR"
    echo "Updating..."
    rm -rf "$INSTALL_DIR"
fi

# Copy skill files
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cp -r "$SCRIPT_DIR" "$INSTALL_DIR"

# Install Python dependencies
if command -v pip3 &> /dev/null; then
    echo "Installing Python dependencies..."
    pip3 install -r "$INSTALL_DIR/requirements.txt" --quiet
else
    echo "WARNING: pip3 not found. Python scripts require: pandas"
    echo "Install manually: pip3 install pandas"
fi

echo ""
echo "Installation complete!"
echo "Skill installed to: $INSTALL_DIR"
echo ""
echo "Usage:"
echo "  claude \"/negatives mine\""
echo "  claude \"/negatives ngram\""
echo "  claude \"/negatives conflicts\""
echo "  claude \"/negatives lists\""
echo "  claude \"/negatives report\""
echo ""
