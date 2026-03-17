# Commands Reference

## Overview

All commands are invoked through Claude Code using the `/meta` prefix. Each command routes to a specialized sub-skill for deep analysis.

## Command List

### `/meta audit`
**Full 150+ point audit across all dimensions.**

Runs all sub-skills in sequence, calculates composite Meta Ads Health Score, and produces a unified report.

```bash
claude "/meta audit" --data ./meta-export/
claude "/meta audit"  # Interactive mode — prompts for data
```

**Output**: Complete audit report with scores, findings, and action plan.

---

### `/meta pixel`
**Pixel installation, standard events, custom events, deduplication.**

Validates Meta Pixel base code, checks all 9 standard events for parameter completeness, reviews custom events, and verifies deduplication setup.

```bash
claude "/meta pixel" --data ./pixel-events.json
claude "/meta pixel"  # Manual data entry mode
```

**Key Metrics**: EMQ Score, Events Tracked (X/9), Dedup Rate

---

### `/meta capi`
**Conversions API validation, Event Match Quality scoring.**

Deep validation of server-side tracking including implementation method, EMQ parameter coverage, deduplication with browser Pixel, and API error rates.

```bash
claude "/meta capi" --data ./capi-logs.json
```

**Key Metrics**: EMQ Score (0-10), API Error Rate, CAPI Event Coverage

---

### `/meta creative`
**Creative fatigue detection, frequency analysis, format diversity.**

Analyzes frequency vs CTR decline curves, classifies ads by fatigue status (Healthy/Early/Fatigued/Severe), assesses format diversity and A/B testing coverage.

```bash
claude "/meta creative" --data ./ad-performance.csv
```

**Key Metrics**: Fatigued Ads %, Format Count, Average Frequency

---

### `/meta audiences`
**Audience overlap analysis, exclusion strategy, lookalike quality.**

Builds pairwise overlap matrix, evaluates exclusion strategy, reviews funnel segmentation, and assesses lookalike audience quality.

```bash
claude "/meta audiences" --data ./audiences.json
```

**Key Metrics**: Overlap Pairs > 30%, Exclusion Coverage, Funnel Segmentation

---

### `/meta budget`
**CBO vs ABO analysis, learning phase health, budget thresholds.**

Evaluates budget strategy, identifies Learning Limited ad sets, validates minimum budget thresholds, and reviews delivery optimization settings.

```bash
claude "/meta budget" --data ./campaign-data.csv
```

**Key Metrics**: Learning Limited Count, Budget Utilization %, CBO/ABO Split

---

### `/meta advantage`
**Advantage+ Shopping/App setup, audience expansion, dynamic creative.**

Reviews Advantage+ Shopping campaign configuration (existing customer cap, catalog quality), audience expansion guardrails, and dynamic creative asset coverage.

```bash
claude "/meta advantage" --data ./campaign-settings.json
```

**Key Metrics**: ASC Status, Customer Budget Cap, DCO Asset Count

---

### `/meta copy`
**Ad copy analysis, headline scoring, CTA selection, platform-specific copy.**

Scores primary text hooks, headline effectiveness, description usage, CTA button alignment, emoji strategy, and platform-specific copy optimization.

```bash
claude "/meta copy" --data ./ad-copy.csv
```

**Key Metrics**: Average Copy Score (1-5), Hook Score, CTA Variety

---

### `/meta placements`
**Placement performance, Advantage+ Placements vs manual, creative fit.**

Analyzes per-placement performance (CPM, CTR, CPA), evaluates Advantage+ vs manual placement strategy, and verifies placement-specific creative requirements.

```bash
claude "/meta placements" --data ./placement-data.csv
```

**Key Metrics**: Active Placements, Creative Format Coverage, Placement CPA Variance

---

### `/meta report`
**Generate branded audit report with scores, findings, and action plan.**

Compiles all sub-skill results into a structured report with health score, dimension breakdown, prioritized findings, and action plan. Can output as Markdown, HTML, or PDF.

```bash
claude "/meta report" --format pdf
claude "/meta report" --format markdown
```

**Output Formats**: Markdown (default), PDF (via ReportLab), HTML

## Data Input Options

All commands accept data in these formats:
1. **CSV file** — Meta Ads Manager export
2. **JSON file** — Meta Marketing API response or structured data
3. **Manual entry** — Interactive prompts in Claude Code conversation
4. **No data** — Generates a checklist-based self-audit guide

## Common Flags

| Flag | Description |
|------|-------------|
| `--data <path>` | Path to data file or directory |
| `--format <type>` | Output format (markdown, pdf, html) |
| `--industry <name>` | Industry for benchmark comparison |
| `--output <path>` | Save results to file |
