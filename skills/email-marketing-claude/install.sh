#!/bin/bash
# Email Marketing Audit & Optimization Skill — Installer
# MIT License — Shivendra Rawat 2026

set -e

SKILL_NAME="email-marketing-claude"
CLAUDE_DIR="$HOME/.claude"
SKILL_DIR="$CLAUDE_DIR/skills/$SKILL_NAME"

echo "============================================"
echo "  Email Marketing Skill for Claude Code"
echo "  120+ checks across deliverability,"
echo "  sequences, segmentation & automation"
echo "============================================"
echo ""

# Check Python
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1)
    echo "[OK] $PYTHON_VERSION found"
else
    echo "[WARN] Python 3 not found. Scripts will not work."
    echo "       Install Python 3.8+ for full functionality."
fi

# Install Python dependencies
if command -v pip3 &> /dev/null; then
    echo "[INFO] Installing Python dependencies..."
    pip3 install dnspython requests 2>/dev/null || echo "[WARN] Could not install Python packages. Run: pip3 install dnspython requests"
else
    echo "[WARN] pip3 not found. Install manually: pip3 install dnspython requests"
fi

# Create Claude skill directory
echo "[INFO] Installing skill to $SKILL_DIR..."
mkdir -p "$SKILL_DIR"

# Copy all skill files
cp -r email/ "$SKILL_DIR/"
cp -r skills/ "$SKILL_DIR/"
cp -r agents/ "$SKILL_DIR/"
cp -r scripts/ "$SKILL_DIR/"
cp -r templates/ "$SKILL_DIR/"
cp -r docs/ "$SKILL_DIR/"

# Copy config
if [ -d ".claude" ]; then
    cp -r .claude/ "$SKILL_DIR/.claude/"
fi

# Make scripts executable
chmod +x "$SKILL_DIR/scripts/"*.py 2>/dev/null || true

echo ""
echo "[SUCCESS] Email Marketing Skill installed!"
echo ""
echo "Available commands:"
echo "  /email audit          Full email marketing audit"
echo "  /email deliverability SPF, DKIM, DMARC check"
echo "  /email subjects       Subject line optimization"
echo "  /email sequences      Email sequence audit"
echo "  /email segments       Segmentation analysis"
echo "  /email test           A/B testing framework"
echo "  /email templates      HTML email template audit"
echo "  /email automation     Workflow & trigger audit"
echo "  /email analytics      Metrics deep dive"
echo "  /email compliance     CAN-SPAM, GDPR, CCPA check"
echo "  /email report         Generate audit report"
echo ""
echo "Start with: /email audit"
