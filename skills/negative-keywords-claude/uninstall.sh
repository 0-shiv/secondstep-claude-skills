#!/bin/bash
# Uninstall Negative Keywords Claude Skill

set -e

SKILL_NAME="negative-keywords-claude"
INSTALL_DIR="$HOME/.claude/skills/$SKILL_NAME"

echo "Uninstalling $SKILL_NAME..."

if [ -d "$INSTALL_DIR" ]; then
    rm -rf "$INSTALL_DIR"
    echo "Skill removed from: $INSTALL_DIR"
else
    echo "Skill not found at $INSTALL_DIR. Nothing to uninstall."
fi

echo "Done."
