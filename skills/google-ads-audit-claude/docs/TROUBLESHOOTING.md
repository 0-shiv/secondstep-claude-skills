# Troubleshooting

## Common Issues

### CSV Parsing Errors

**Problem:** `UnicodeDecodeError` when parsing CSV files.

**Solution:** Google Ads exports may use different encodings. The parser tries UTF-8 with BOM (utf-8-sig) by default. If your export uses a different encoding, convert it first:
```bash
iconv -f ISO-8859-1 -t UTF-8 report.csv > report_utf8.csv
```

**Problem:** `No CSV files found in directory`

**Solution:** Ensure your CSV files have the `.csv` extension and are not inside subdirectories. The parser looks for `*.csv` in the specified directory only (not recursively).

### Quality Score Data Missing

**Problem:** QS analysis shows 0 keywords with Quality Score.

**Solution:** Google Ads only provides Quality Score for Search keywords with sufficient impression history. Ensure your keyword report export includes the "Quality Score" column. Keywords with status "Removed" or very low impressions may not have QS data.

### Report Generation Fails

**Problem:** `ModuleNotFoundError: No module named 'reportlab'`

**Solution:** Activate the virtual environment and install dependencies:
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

If ReportLab installation fails (common on some Linux systems), the report generator will automatically fall back to Markdown output.

**Problem:** PDF output is blank or malformed.

**Solution:** Ensure the audit results JSON file has the expected structure. Run a quick validation:
```bash
python -c "import json; json.load(open('audit_results.json')); print('Valid JSON')"
```

### Skill Not Recognized

**Problem:** Claude Code doesn't recognize `/audit` command.

**Solution:**
1. Verify skill files are in the correct location: `ls ~/.claude/skills/ads-audit/`
2. Restart Claude Code CLI completely (exit and re-open)
3. Check that the skill markdown files have valid YAML frontmatter

### Agent Errors

**Problem:** An agent returns incomplete results or errors.

**Solution:**
1. Check that the input JSON file contains the expected report type (campaigns, keywords, search_terms)
2. Verify the CSV export includes all required columns (see `docs/COMMANDS.md` for column requirements)
3. Run the Python parser independently to ensure data is correctly structured:
   ```bash
   python scripts/fetch_account_data.py your_export.csv test_output.json
   cat test_output.json | python -m json.tool | head -50
   ```

### Performance Issues

**Problem:** Audit takes too long on large accounts.

**Solution:** For accounts with 10,000+ keywords or 100,000+ search terms:
1. Filter exports to the last 30 days instead of 90
2. Run individual agent audits instead of the full `/audit`
3. Remove paused/removed entities from exports before parsing

### Wasted Spend Calculations Seem Wrong

**Problem:** Wasted spend numbers are unrealistically high or low.

**Solution:** The calculator uses estimates and heuristics. Key assumptions:
- Display network leakage on Search campaigns is estimated at 15% of campaign spend
- Geographic waste from "Presence or Interest" targeting is estimated at 10%
- QS CPC premium is based on industry-standard multiplier tables

These are directional estimates. For exact numbers, cross-reference with Google Ads UI data. The tool flags where to look, not precise dollar amounts.

### Python Version Issues

**Problem:** `SyntaxError` or `TypeError` when running scripts.

**Solution:** The scripts require Python 3.8+. Check your version:
```bash
python3 --version
```

If you have multiple Python versions, use the specific version:
```bash
python3.10 scripts/fetch_account_data.py ...
```

## Getting Help

If you encounter an issue not listed here:

1. Check the [GitHub Issues](https://github.com/0-shiv/google-ads-audit-claude/issues) page
2. Include your Python version, OS, and the full error message when reporting issues
3. Attach a sanitized sample of your CSV export if the issue is data-related
