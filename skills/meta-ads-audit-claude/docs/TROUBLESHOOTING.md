# Troubleshooting

## Installation Issues

### Claude Code does not recognize `/meta` commands

**Symptom**: Running `/meta audit` produces "unknown command" or no response.

**Possible Causes**:
1. Skill not installed in the correct directory
2. Symlink broken or pointing to wrong path

**Fix**:
```bash
# Verify the skill directory exists
ls ~/.claude/skills/meta-ads-audit-claude/

# If missing, reinstall
cd ~/.claude/skills
git clone https://github.com/0-shiv/meta-ads-audit-claude.git

# Verify SKILL.md files are present
ls ~/.claude/skills/meta-ads-audit-claude/meta-audit/SKILL.md
ls ~/.claude/skills/meta-ads-audit-claude/skills/*/SKILL.md
```

### Python scripts fail to run

**Symptom**: `ModuleNotFoundError` or `ImportError` when running scripts.

**Fix**:
```bash
# Install dependencies
pip install -r requirements.txt

# If using a virtual environment
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### ReportLab not found (PDF generation)

**Symptom**: `ImportError: No module named 'reportlab'` when generating PDF reports.

**Fix**:
```bash
pip install reportlab
```

---

## Data Issues

### CSV export not parsing correctly

**Symptom**: Script loads 0 events or shows incorrect data.

**Possible Causes**:
1. CSV encoding issue (UTF-8 BOM from Excel)
2. Different column headers than expected
3. Delimiter mismatch (comma vs semicolon)

**Fix**:
- Re-export from Meta Ads Manager using standard CSV format
- Open in a text editor to verify the delimiter and encoding
- If using Excel, save as "CSV UTF-8 (Comma delimited)"

### JSON data structure not recognized

**Symptom**: Script throws `KeyError` or reports "No events loaded."

**Fix**: Ensure JSON follows one of these structures:
```json
// Option 1: Array of events
[{"event_name": "Purchase", "value": 49.99, ...}]

// Option 2: Wrapped in "events" key
{"events": [{"event_name": "Purchase", ...}]}

// Option 3: Wrapped in "data" key
{"data": [{"event_name": "Purchase", ...}]}
```

### Missing columns in CSV

**Symptom**: Script runs but reports "N/A" for most metrics.

**Fix**: Ensure your Meta Ads Manager export includes these columns:
- Campaign Name, Ad Set Name, Ad Name
- Impressions, Reach, Frequency
- CTR (Link Click-Through Rate)
- CPC (Cost per Link Click)
- CPM (Cost per 1,000 Impressions)
- Results (Conversions)
- Cost per Result
- ROAS (Purchase ROAS)
- Amount Spent

---

## Analysis Issues

### All ads showing as "HEALTHY" despite poor performance

**Symptom**: Creative fatigue detector shows no fatigued ads.

**Possible Causes**:
1. `baseline_ctr` column missing — cannot calculate decline
2. Only recent data provided (no historical baseline)
3. Frequency data not included

**Fix**:
- Export data with at least 14-day date range
- Include a `baseline_ctr` or `initial_ctr` column (first 3 days average)
- Ensure `frequency` column is present

### Audience overlap estimates seem inaccurate

**Symptom**: Overlap percentages do not match Meta's Audience Overlap tool.

**Explanation**: Without direct access to Meta's API, the analyzer uses heuristic estimation based on audience sizes, types, and characteristics. For precise overlap data:

1. Use Meta's built-in Audience Overlap tool in Ads Manager
2. Export those results and provide them as input
3. Add `overlap_pct` field to your audience data JSON

### EMQ estimation differs from Events Manager

**Symptom**: Estimated EMQ does not match the actual EMQ in Events Manager.

**Explanation**: The pixel auditor estimates EMQ based on which parameters are present in the data. Actual EMQ depends on match rates (how many events Meta can match to users). The estimation shows parameter coverage, not actual match rate.

**For accurate EMQ**: Pull the actual EMQ score from Events Manager and provide it in the audit data.

---

## Report Issues

### PDF report has formatting problems

**Symptom**: Tables overflow, text is cut off, or fonts look wrong.

**Fix**:
```bash
# Ensure latest ReportLab version
pip install --upgrade reportlab

# Test with sample data first
python scripts/generate_meta_report.py --sample --output test.pdf
```

### Report shows "Not Audited" for dimensions

**Symptom**: Some dimensions show as not audited in the report.

**Explanation**: Each dimension requires its sub-skill audit to be run first. The report can only compile data that exists.

**Fix**: Run all sub-audits before generating the report:
```bash
# Run all sub-audits
claude "/meta pixel"
claude "/meta capi"
claude "/meta creative"
claude "/meta audiences"
claude "/meta budget"
claude "/meta advantage"
claude "/meta copy"
claude "/meta placements"

# Then generate report
claude "/meta report"
```

---

## Common Error Messages

| Error | Cause | Fix |
|-------|-------|-----|
| `No events loaded` | Input file empty or wrong format | Check file path and format |
| `Invalid currency code` | Currency not in ISO 4217 list | Use standard codes (USD, EUR, etc.) |
| `Permission denied` | File permissions issue | `chmod +r <file>` |
| `JSONDecodeError` | Malformed JSON input | Validate JSON at jsonlint.com |
| `No module named 'reportlab'` | Missing dependency | `pip install reportlab` |

---

## Getting Help

If your issue is not listed here:

1. Check the [GitHub Issues](https://github.com/0-shiv/meta-ads-audit-claude/issues)
2. Open a new issue with:
   - Command you ran
   - Error message (full traceback)
   - Python version (`python --version`)
   - OS and Claude Code version
3. Contact: [getsecondstep.com](https://getsecondstep.com)
