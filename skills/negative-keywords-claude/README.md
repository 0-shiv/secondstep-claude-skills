# Negative Keywords Claude

> **The average Google Ads account wastes 20-30% of budget on irrelevant search terms. This skill finds and eliminates every dollar of waste.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blue)](https://github.com/0-shiv/negative-keywords-claude)

## The Problem

- **76%** of Google Ads accounts have insufficient negative keyword coverage
- **23%** average search term waste across all accounts audited
- **$37B** wasted globally on irrelevant clicks every year
- Most advertisers add negatives reactively — after money is already burned

## What This Skill Does

A complete negative keyword intelligence system for Claude Code. It mines search term data, runs N-gram analysis, detects conflicts, provides pre-built industry lists, calculates waste, and generates actionable audit reports — all from your terminal.

## Commands

| Command | Description |
|---------|-------------|
| `/negatives mine` | Parse search term reports. Classify every term as Relevant, Irrelevant, or Ambiguous. Flag job-seekers, DIY, competitors, freebie-hunters. |
| `/negatives ngram` | Extract 1-gram, 2-gram, 3-gram patterns from search terms. Surface high-spend zero-conversion N-grams hiding across hundreds of queries. |
| `/negatives conflicts` | Find where your negative keywords are blocking profitable search terms. Prioritized by conversion value at risk. |
| `/negatives lists` | Pre-built negative keyword lists for 15 industries. 50-200 terms each, battle-tested across thousands of accounts. |
| `/negatives cross-campaign` | Prevent your own campaigns from cannibalizing each other. Branded vs non-branded, geo isolation, funnel-stage separation. |
| `/negatives match-types` | Decision engine for broad negative vs phrase negative vs exact negative. Get the right match type for every negative keyword. |
| `/negatives waste` | Calculate total monthly waste: irrelevant terms, competitor clicks, informational queries, geographic leakage. Dollar amounts + projected annual savings. |
| `/negatives report` | Full negative keyword audit report: coverage score, top 50 recommendations, conflict list, industry suggestions, estimated savings. |

## Negative Keyword Coverage Score

Every audit produces a **Negative Keyword Coverage Score (0-100)**:

| Score | Rating | Interpretation |
|-------|--------|----------------|
| 90-100 | Excellent | Tight coverage, minimal waste. Maintenance mode. |
| 70-89 | Good | Solid foundation. Fine-tuning opportunities exist. |
| 50-69 | Fair | Significant waste likely. Immediate action needed on top N-grams. |
| 30-49 | Poor | Major budget leakage. Expect 20-30% waste reduction from optimization. |
| 0-29 | Critical | Account is hemorrhaging money. Emergency negative keyword intervention required. |

## Quick Start

```bash
# Clone the skill
git clone https://github.com/0-shiv/negative-keywords-claude.git

# Install
cd negative-keywords-claude
chmod +x install.sh && ./install.sh

# Run your first audit
claude "/negatives mine"
```

## Installation

```bash
git clone https://github.com/0-shiv/negative-keywords-claude.git ~/.claude/skills/negative-keywords-claude
```

Or add to your project's `.claude/skills/` directory for project-scoped usage.

## File Structure

```
negative-keywords-claude/
├── README.md
├── CLAUDE.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── install.sh
├── uninstall.sh
├── requirements.txt
├── .gitignore
├── negatives/
│   └── SKILL.md              # Main skill router
├── skills/
│   ├── neg-ngram-analysis/    # N-gram extraction & analysis
│   ├── neg-search-term-mining/# Search term classification
│   ├── neg-conflict-detector/ # Negative-positive conflict finder
│   ├── neg-industry-lists/    # Pre-built industry negatives
│   ├── neg-cross-campaign/    # Cross-campaign negative strategy
│   ├── neg-match-types/       # Match type decision engine
│   ├── neg-waste-calculator/  # Waste quantification
│   └── neg-report/            # Audit report generator
├── agents/
│   ├── mining-agent.md        # Search term mining agent
│   ├── analysis-agent.md      # N-gram & pattern analysis agent
│   └── audit-agent.md         # Report & scoring agent
├── scripts/
│   ├── ngram_analyzer.py      # N-gram extraction script
│   ├── conflict_detector.py   # Conflict detection script
│   └── waste_calculator.py    # Waste calculation script
├── templates/
│   ├── search-term-template.csv
│   ├── negative-list-template.csv
│   ├── audit-report-template.md
│   ├── conflict-report-template.md
│   └── waste-report-template.md
├── lists/
│   ├── universal-negatives.txt
│   ├── ecommerce-negatives.txt
│   ├── legal-negatives.txt
│   ├── healthcare-negatives.txt
│   ├── saas-negatives.txt
│   ├── real-estate-negatives.txt
│   └── home-services-negatives.txt
├── docs/
│   ├── negative-keyword-fundamentals.md
│   ├── ngram-methodology.md
│   ├── match-type-guide.md
│   ├── cross-campaign-strategy.md
│   └── waste-calculation-methodology.md
└── assets/
```

## How It Works

1. **Mine** — Feed in search term report data (CSV or paste). The mining agent classifies every term by intent and relevance.
2. **Analyze** — N-gram analysis surfaces the root patterns causing waste. One bad N-gram can hide across hundreds of search terms.
3. **Detect** — Conflict detector ensures your negatives aren't blocking profitable traffic. This is the step most advertisers skip.
4. **Recommend** — Industry lists + custom mining = comprehensive negative list with match types assigned.
5. **Score** — Coverage score quantifies your negative keyword hygiene on a 0-100 scale.
6. **Report** — Everything packaged into an actionable audit report with dollar amounts.

## Requirements

- Claude Code CLI
- Python 3.8+ (for scripts)
- pandas (for CSV processing)

## Author

**Shivendra Rawat** ([@0-shiv](https://github.com/0-shiv))

## License

MIT License - see [LICENSE](LICENSE) for details.
