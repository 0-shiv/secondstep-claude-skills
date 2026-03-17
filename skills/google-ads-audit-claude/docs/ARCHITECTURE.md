# Architecture

## System Overview

The Google Ads Audit skill uses a multi-agent orchestration pattern where specialized AI agents analyze different aspects of a Google Ads account, and their findings are combined into a unified audit report.

```
                    ┌─────────────────┐
                    │   /audit CLI    │
                    │   (entry point) │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │  CSV Parser     │
                    │  (Python)       │
                    └────────┬────────┘
                             │
              ┌──────────────┼──────────────┐
              │              │              │
     ┌────────▼──┐  ┌───────▼───┐  ┌───────▼───┐
     │ Campaign  │  │ Keyword   │  │ Conversion│   ... (5 agents)
     │ Health    │  │ Intel     │  │ Pipeline  │
     └────────┬──┘  └───────┬───┘  └───────┬───┘
              │              │              │
              └──────────────┼──────────────┘
                             │
                    ┌────────▼────────┐
                    │  Score Combiner │
                    │  & Report Gen   │
                    └────────┬────────┘
                             │
                    ┌────────▼────────┐
                    │  PDF/Markdown   │
                    │  Audit Report   │
                    └─────────────────┘
```

## Components

### 1. Skill File (Entry Point)

The main skill file at `skills/ads-audit.md` defines the `/audit` slash command. When invoked, it orchestrates the entire audit pipeline:

1. Validates input (CSV files or directory)
2. Runs Python parsers to extract structured data
3. Dispatches to each specialized agent
4. Collects and combines scores
5. Generates the final report

### 2. Python Data Pipeline

Five Python scripts handle data processing:

- **fetch_account_data.py** - Parses Google Ads CSV exports into normalized JSON. Handles Google's inconsistent column naming, currency formatting, and metadata rows.
- **quality_score_analyzer.py** - Calculates QS distribution, weighted averages, and CPC impact estimates.
- **wasted_spend_calculator.py** - Identifies waste across five categories: search term irrelevancy, network leakage, geo waste, low QS premium, and zero-conversion keywords.
- **keyword_conflict_detector.py** - Finds duplicates, match type conflicts, semantic cannibalization, and negative keyword conflicts.
- **generate_audit_report.py** - Produces the final PDF (via ReportLab) or Markdown report with charts and tables.

### 3. Specialized Agents

Five agent files in `agents/` define the analysis logic:

| Agent | Focus Area | Key Metrics |
|-------|-----------|-------------|
| campaign-health | Structure & settings | Naming, networks, geo, schedules, devices |
| keyword-intelligence | Keyword strategy | QS, match types, search terms, negatives |
| conversion-pipeline | Tracking & measurement | Tags, attribution, EC4L, values |
| creative-quality | Ads & landing pages | RSA copy, extensions, LP quality, testing |
| budget-efficiency | Spend optimization | Pacing, bidding, IS, waste, CPA/ROAS |

### 4. Scoring Pipeline

Each agent produces a 0-100 score for its domain. The orchestrator combines these using weighted averaging (see `docs/SCORING.md`) into a final account health score.

### 5. Report Generation

The final report can be generated as:
- **PDF** (requires ReportLab) - Branded report with charts, color-coded tables, and executive summary
- **Markdown** (fallback) - Plain text report suitable for sharing or further processing

## Data Flow

1. **Input**: Google Ads CSV exports (campaign, keyword, search term, ad reports)
2. **Parse**: Python scripts normalize CSVs into structured JSON
3. **Analyze**: Each agent reads the JSON and produces findings + scores
4. **Combine**: Scores are weighted and combined into an overall score
5. **Report**: PDF/Markdown generated with findings, charts, and action plan
6. **Output**: Report file + JSON results for programmatic consumption
