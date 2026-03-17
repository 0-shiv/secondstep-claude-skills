# Google Ads Audit Skill for Claude Code

## What This Project Is

This is a Claude Code skill that performs comprehensive Google Ads account audits using a multi-agent architecture. It parses Google Ads CSV exports, runs five specialized analysis agents, and produces a scored audit report with actionable recommendations.

## Project Structure

```
google-ads-audit-claude/
├── agents/          # 5 specialized audit agents (markdown)
├── scripts/         # Python data processing scripts
├── skills/          # Claude Code skill definitions
├── templates/       # Report templates (markdown)
├── docs/            # Documentation
└── install.sh       # Installer script
```

## How to Work With This Codebase

### Key Files
- `skills/ads-audit.md` - Main skill entry point (the `/audit` command)
- `agents/*.md` - Agent definitions with scoring criteria and output formats
- `scripts/*.py` - Python scripts for data parsing and analysis

### When Modifying Agents
- Each agent in `agents/` follows a strict format: YAML frontmatter + execution steps + scoring criteria + output format
- Agent scores must produce a 0-100 value
- Output must be valid JSON matching the documented schema
- Always include `estimated_monthly_waste` where applicable

### When Modifying Scripts
- All scripts read from `account_data.json` (output of `fetch_account_data.py`)
- Scripts must handle missing data gracefully (Google Ads exports are inconsistent)
- Use the `clean_numeric()` and `clean_currency()` helpers for Google Ads formatted values
- Test with the sample data in `tests/` before committing

### When Modifying Scoring
- See `docs/SCORING.md` for the full scoring methodology
- Agent weights must sum to 1.0
- Sub-category weights within each agent must sum to 1.0
- Grade scale is fixed (A+ to F) - do not modify thresholds

## Conventions
- Python scripts use `argparse`-style CLI with positional args
- All file paths should be resolved to absolute paths internally
- JSON output uses 2-space indentation
- Error messages should be user-friendly, not stack traces
- All monetary values are in USD unless explicitly stated

## Testing
- Run `python scripts/fetch_account_data.py --help` to verify scripts work
- Each script can be run independently for debugging
- The full pipeline can be tested with: parse CSV -> run scripts -> check JSON output
