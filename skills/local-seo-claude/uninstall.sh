#!/usr/bin/env bash
set -euo pipefail

SKILLS_DIR="${HOME}/.claude/skills"

echo ""
echo "==========================================="
echo "  local-seo-claude uninstaller"
echo "==========================================="
echo ""

REMOVED=false

if [ -d "${SKILLS_DIR}/local" ]; then
    rm -rf "${SKILLS_DIR}/local"
    echo "  Removed: ${SKILLS_DIR}/local/"
    REMOVED=true
fi

if [ -d "${SKILLS_DIR}/local-seo" ]; then
    rm -rf "${SKILLS_DIR}/local-seo"
    echo "  Removed: ${SKILLS_DIR}/local-seo/"
    REMOVED=true
fi

if $REMOVED; then
    echo ""
    echo "  local-seo-claude has been uninstalled."
    echo "  Python dependencies (beautifulsoup4, requests, lxml) were not removed."
    echo "  To remove them: pip3 uninstall beautifulsoup4 requests lxml"
else
    echo "  Nothing to uninstall — skill files not found."
fi

echo ""
