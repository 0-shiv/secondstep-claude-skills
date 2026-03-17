# Installation Guide

## Prerequisites

Before installing the Google Ads Audit skill, ensure you have:

- **Git** (v2.30+) - for cloning the repository
- **Python 3.8+** - for data analysis scripts
- **Claude Code CLI** - the Anthropic CLI tool (`claude` command available in PATH)
- **pip** - Python package manager (usually bundled with Python)

### Verify Prerequisites

```bash
git --version          # Should output git version 2.30+
python3 --version      # Should output Python 3.8+
claude --version       # Should output Claude Code version
pip3 --version         # Should output pip version
```

## Quick Install

Run the automated installer:

```bash
git clone https://github.com/0-shiv/google-ads-audit-claude.git
cd google-ads-audit-claude
chmod +x install.sh
./install.sh
```

The installer will handle everything: skill file placement, agent registration, Python virtual environment creation, and dependency installation.

## Manual Install

If you prefer manual setup or the installer fails:

### Step 1: Clone the Repository

```bash
git clone https://github.com/0-shiv/google-ads-audit-claude.git
cd google-ads-audit-claude
```

### Step 2: Create Skill Directories

```bash
mkdir -p ~/.claude/skills/ads-audit
mkdir -p ~/.claude/skills/audit-campaign
mkdir -p ~/.claude/skills/audit-keywords
mkdir -p ~/.claude/skills/audit-conversions
mkdir -p ~/.claude/skills/audit-creative
mkdir -p ~/.claude/skills/audit-budget
mkdir -p ~/.claude/agents
```

### Step 3: Copy Skill and Agent Files

```bash
cp skills/*.md ~/.claude/skills/ads-audit/
cp agents/*.md ~/.claude/agents/
```

### Step 4: Set Up Python Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Step 5: Verify Installation

```bash
# Check skill files exist
ls ~/.claude/skills/ads-audit/
ls ~/.claude/agents/

# Test Python scripts
python scripts/fetch_account_data.py --help
```

## Updating

To update to the latest version:

```bash
cd google-ads-audit-claude
git pull origin main
./install.sh
```

The installer is idempotent and safe to re-run.

## Uninstalling

Run the uninstall script to cleanly remove all installed files:

```bash
./uninstall.sh
```

This removes skill files, agent files, and the Python virtual environment. It does not remove the cloned repository.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `claude: command not found` | Install Claude Code CLI: `npm install -g @anthropic-ai/claude-code` |
| `python3: command not found` | Install Python 3.8+ from python.org or via Homebrew: `brew install python` |
| `pip install fails` | Try: `python3 -m pip install -r requirements.txt` |
| `Permission denied on install.sh` | Run: `chmod +x install.sh` |
| ReportLab import error | Ensure you activated the venv: `source .venv/bin/activate` |
| Skills not showing in Claude | Restart Claude Code CLI after installation |

## Platform Notes

- **macOS**: Fully supported. Homebrew recommended for dependencies.
- **Linux**: Fully supported. Use your distro's package manager for Python.
- **Windows (WSL)**: Supported via Windows Subsystem for Linux. Native Windows is not tested.
