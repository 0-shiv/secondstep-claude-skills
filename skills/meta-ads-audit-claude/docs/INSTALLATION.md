# Installation Guide

## Prerequisites

- **Claude Code CLI** — The primary interface for running audit commands
- **Python 3.9+** — Required for analysis scripts
- **pip** — Python package manager for installing dependencies
- **Git** — For cloning the repository

## Quick Install

```bash
# Option 1: Clone directly into Claude Code skills directory
cd ~/.claude/skills
git clone https://github.com/0-shiv/meta-ads-audit-claude.git

# Option 2: One-line install script
curl -sL https://raw.githubusercontent.com/0-shiv/meta-ads-audit-claude/main/install.sh | bash
```

## Manual Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/0-shiv/meta-ads-audit-claude.git
cd meta-ads-audit-claude
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `reportlab` — PDF report generation
- `pandas` — Data analysis and CSV processing (optional)

### Step 3: Link to Claude Code

```bash
# Create skills directory if it doesn't exist
mkdir -p ~/.claude/skills

# Symlink or copy the skill
ln -s $(pwd) ~/.claude/skills/meta-ads-audit-claude
```

### Step 4: Verify Installation

```bash
# Test that Claude Code recognizes the skill
claude "/meta audit" --help

# Test Python scripts
python scripts/pixel_auditor.py --help
python scripts/creative_fatigue_detector.py --help
python scripts/audience_overlap_analyzer.py --help
python scripts/generate_meta_report.py --sample
```

## Data Preparation

### Meta Ads Manager Export

1. Go to **Meta Ads Manager** > **Reports**
2. Select your desired date range
3. Choose columns: Campaign Name, Ad Set Name, Ad Name, Impressions, Reach, Frequency, CTR, CPC, CPM, Conversions, ROAS, Spend
4. Export as **CSV** or **JSON**

### Events Manager Export

1. Go to **Events Manager** > select your Pixel
2. Navigate to **Data Sources** > **Overview**
3. Export event activity data including EMQ scores

### Audience Data

1. Go to **Ads Manager** > **Audiences**
2. Export audience list with sizes
3. Use **Audience Overlap** tool to get pairwise overlap data

## Uninstallation

```bash
# Run the uninstall script
./uninstall.sh

# Or manually remove
rm -rf ~/.claude/skills/meta-ads-audit-claude
```

## Troubleshooting

See [TROUBLESHOOTING.md](TROUBLESHOOTING.md) for common installation issues.
