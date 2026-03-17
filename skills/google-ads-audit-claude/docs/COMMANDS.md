# Command Reference

## Slash Commands

These commands are available in Claude Code after installing the skill.

### `/audit` - Full Account Audit

Runs all five audit agents and generates a comprehensive report.

```
/audit <path-to-csv-exports>
```

**Example:**
```
/audit ~/Downloads/google-ads-exports/
```

**Expected Output:**
- JSON results for each agent in `./audit-output/`
- Combined audit report (PDF or Markdown)
- Executive summary with overall score (0-100)

### `/audit-campaign` - Campaign Health Only

Runs only the campaign structure and settings audit.

```
/audit-campaign <path-to-campaign-report.csv>
```

**Analyzes:** Naming conventions, network targeting, geo settings, ad schedules, device targeting.

### `/audit-keywords` - Keyword Intelligence Only

Runs keyword analysis including Quality Score, match types, and conflicts.

```
/audit-keywords <path-to-keyword-report.csv>
```

**Analyzes:** Match type distribution, QS breakdown, search term relevance, cannibalization, negative keywords.

### `/audit-conversions` - Conversion Pipeline Only

Audits conversion tracking setup and data quality.

```
/audit-conversions <path-to-conversion-data.csv>
```

**Analyzes:** Tag implementation, conversion actions, attribution models, Enhanced Conversions, conversion values.

### `/audit-creative` - Creative Quality Only

Evaluates ad copy, extensions, and landing pages.

```
/audit-creative <path-to-ad-report.csv>
```

**Analyzes:** RSA copy quality, extension coverage, landing page quality, testing velocity, PMax assets.

### `/audit-budget` - Budget Efficiency Only

Analyzes budget allocation, bidding, and wasted spend.

```
/audit-budget <path-to-campaign-report.csv>
```

**Analyzes:** Budget pacing, bid strategies, impression share, wasted spend, CPA/ROAS efficiency.

## Python Scripts (Direct Usage)

### Parse CSV Exports

```bash
python scripts/fetch_account_data.py <csv_file_or_directory> [output.json]
```

**Examples:**
```bash
# Single file
python scripts/fetch_account_data.py campaign_report.csv

# Directory of exports
python scripts/fetch_account_data.py ./exports/ account_data.json
```

### Quality Score Analysis

```bash
python scripts/quality_score_analyzer.py account_data.json [qs_analysis.json]
```

### Wasted Spend Calculation

```bash
python scripts/wasted_spend_calculator.py account_data.json [wasted_spend.json]
```

### Keyword Conflict Detection

```bash
python scripts/keyword_conflict_detector.py account_data.json [conflicts.json]
```

### Generate PDF Report

```bash
python scripts/generate_audit_report.py audit_results.json [output.pdf] [account_name]
```

**Example:**
```bash
python scripts/generate_audit_report.py results.json "Acme Corp Audit.pdf" "Acme Corporation"
```

## Data Export Requirements

For best results, export these reports from Google Ads (Reports > Predefined):

1. **Campaign Report** - All campaigns, last 90 days, include: status, budget, bid strategy, network, impressions, clicks, cost, conversions, impression share columns
2. **Keyword Report** - All keywords, last 90 days, include: Quality Score, QS components, match type, all performance metrics
3. **Search Terms Report** - Last 90 days, include: search term, keyword matched, added/excluded status, all performance metrics
4. **Ad Report** - All ads, last 90 days, include: headlines, descriptions, ad strength, final URL

Export as CSV. Place all files in a single directory and point the audit commands to that directory.
