# Installation Guide

## Quick Install

```bash
curl -fsSL https://raw.githubusercontent.com/0-shiv/pmax-claude/main/install.sh | bash
```

## Manual Install

```bash
git clone https://github.com/0-shiv/pmax-claude.git
cd pmax-claude
./install.sh
```

## Prerequisites

- **Python 3.8+** — For data analysis scripts
- **Claude Code CLI** — The AI coding assistant
- **Git** — For cloning the repository

## What Gets Installed

| Component | Location |
|-----------|----------|
| Main skill | `~/.claude/skills/pmax/` |
| Sub-skills (8) | `~/.claude/skills/pmax-*/` |
| Agents (4) | `~/.claude/agents/pmax-*.md` |
| Scripts | `~/.claude/skills/pmax/scripts/` |

## Verification

After installation, open Claude Code and type `/pmax audit`. The skill should activate and prompt for account data.

## Troubleshooting

- **Permission denied**: Run `chmod +x install.sh`
- **Python venv fails**: Installer falls back to `pip install --user`
- **Claude doesn't recognize commands**: Restart Claude Code after installation
