#!/bin/bash
# Email Marketing Audit & Optimization Skill — Uninstaller
# MIT License — Shivendra Rawat 2026

set -e

SKILL_NAME="email-marketing-claude"
CLAUDE_DIR="$HOME/.claude"
SKILL_DIR="$CLAUDE_DIR/skills/$SKILL_NAME"

echo "============================================"
echo "  Uninstall Email Marketing Skill"
echo "============================================"
echo ""

# Check if skill is installed
if [ ! -d "$SKILL_DIR" ]; then
    echo "[INFO] Skill directory not found at $SKILL_DIR"
    echo "[INFO] Nothing to uninstall."
    exit 0
fi

# Confirm removal
echo "This will remove the following:"
echo "  $SKILL_DIR/"
echo ""
read -p "Continue? (y/N) " confirm
if [[ "$confirm" != "y" && "$confirm" != "Y" ]]; then
    echo "[ABORT] Uninstall cancelled."
    exit 0
fi

# Remove skill directory
echo "[INFO] Removing $SKILL_DIR..."
rm -rf "$SKILL_DIR"

# Clean up empty parent directory if no other skills remain
if [ -d "$CLAUDE_DIR/skills" ] && [ -z "$(ls -A "$CLAUDE_DIR/skills" 2>/dev/null)" ]; then
    echo "[INFO] Removing empty skills directory..."
    rmdir "$CLAUDE_DIR/skills"
fi

echo ""
echo "[SUCCESS] Email Marketing Skill uninstalled."
echo ""
echo "Python packages (dnspython, requests) were NOT removed."
echo "To remove them manually: pip3 uninstall dnspython requests"
