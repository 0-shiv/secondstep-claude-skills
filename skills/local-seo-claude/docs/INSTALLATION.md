# Installation

## Prerequisites

- **Claude Code CLI** — [Install from Anthropic](https://docs.anthropic.com/en/docs/claude-code)
- **Python 3.9+** — Required for automation scripts
- **Git** — For cloning the repository

## Quick Install

```bash
# Clone the repository
git clone https://github.com/0-shiv/local-seo-claude.git
cd local-seo-claude

# Run the installer
chmod +x install.sh
./install.sh
```

The installer will:
1. Verify prerequisites (Python 3.9+, Claude Code CLI)
2. Install Python dependencies (`beautifulsoup4`, `requests`, `lxml`)
3. Copy skill files to `~/.claude/skills/`
4. Verify the installation

## Manual Install

If you prefer to install manually:

### Step 1: Clone the Repository

```bash
git clone https://github.com/0-shiv/local-seo-claude.git
cd local-seo-claude
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Copy Skills to Claude

Copy the skill directories to your Claude Code skills folder:

```bash
mkdir -p ~/.claude/skills

# Copy the main skill
cp -r local/ ~/.claude/skills/local

# Copy sub-skills
cp -r skills/ ~/.claude/skills/local-seo/
```

### Step 4: Verify Installation

Test that the skill loads:

```bash
# In Claude Code
/local audit "Test Business" "Test City, ST"
```

## Uninstall

```bash
chmod +x uninstall.sh
./uninstall.sh
```

Or manually remove:

```bash
rm -rf ~/.claude/skills/local
rm -rf ~/.claude/skills/local-seo
```

## Updating

```bash
cd local-seo-claude
git pull origin main
./install.sh
```

The installer is idempotent and will overwrite existing skill files with the latest version.

## Troubleshooting

### "Command not found: claude"

Claude Code CLI is not installed or not in your PATH. Follow the [official installation guide](https://docs.anthropic.com/en/docs/claude-code).

### Python dependency errors

```bash
# Use pip3 if pip points to Python 2
pip3 install -r requirements.txt

# Or use a virtual environment
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Permission denied on install.sh

```bash
chmod +x install.sh
./install.sh
```

### Skills not loading

Verify the skill files are in the correct location:

```bash
ls ~/.claude/skills/local/SKILL.md
ls ~/.claude/skills/local-seo/
```

## File Structure After Install

```
~/.claude/skills/
  local/
    SKILL.md                    # Main orchestrator
  local-seo/
    local-gbp-audit/SKILL.md
    local-nap-consistency/SKILL.md
    local-reviews/SKILL.md
    local-citations/SKILL.md
    local-schema/SKILL.md
    local-content/SKILL.md
    local-geo-targeting/SKILL.md
    local-report/SKILL.md
```
