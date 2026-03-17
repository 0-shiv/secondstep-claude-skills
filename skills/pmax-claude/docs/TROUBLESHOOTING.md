# Troubleshooting

## Common Issues

### "Skill not found" after installation
Restart Claude Code. Skills are loaded at startup.

### CSV parsing errors
Ensure your export is from Google Ads (not Google Analytics). Required columns: Campaign, Asset Group, Asset Type.

### Python script errors
Run `pip install -r requirements.txt` to ensure all dependencies are installed.

### Low scores despite good performance
Scores measure setup quality, not performance. A well-performing campaign with incomplete assets will still score low on completeness.

### Agent timeout on large accounts
For accounts with 20+ asset groups, use individual commands (`/pmax assets`, `/pmax signals`) instead of full audit.

## Getting Help

Open an issue on GitHub: https://github.com/0-shiv/pmax-claude/issues
