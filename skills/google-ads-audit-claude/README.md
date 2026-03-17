<p align="center">
  <img src="assets/banner.svg" alt="Google Ads Audit Claude" width="900"/>
</p>

<p align="center">
  <strong>The most comprehensive Google Ads audit skill for Claude Code.</strong>
</p>

<p align="center">
  200+ checks across campaigns, keywords, Quality Score, bidding, extensions, conversion tracking & more.<br/>
  What agencies charge $3,000–$8,000 for — automated in minutes.
</p>

---

[![Claude Code Skill](https://img.shields.io/badge/Claude%20Code-Skill-blue)](https://claude.ai/claude-code)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Google Ads](https://img.shields.io/badge/Google%20Ads-Expert-green)](https://ads.google.com)
[![Stars](https://img.shields.io/github/stars/0-shiv/google-ads-audit-claude?style=social)](https://github.com/0-shiv/google-ads-audit-claude)

## Why This Exists

| Stat | Reality |
|------|---------|
| **$123 billion** | Spent on Google Ads globally in 2025 |
| **76%** | Of Google Ads accounts have critical misconfigurations |
| **$0.25 of every $1** | Wasted on poorly managed search campaigns |
| **12-18 hours** | Time for a manual audit by a senior PPC specialist |
| **< 15 minutes** | Time for this tool to run 200+ checks |

Most advertisers are bleeding money through misconfigured campaigns, broad match keywords without negatives, broken conversion tracking, and bloated budgets on underperforming ad groups. This tool catches everything.

## What This Does

→ **Campaign Structure Audit** — Hierarchy, naming conventions, settings, network targeting, geo configuration
→ **Keyword Health Analysis** — Match types, search term mining, cannibalization, Quality Score distribution
→ **Quality Score Deep Dive** — Component-level scoring (Expected CTR, Ad Relevance, Landing Page Experience)
→ **Bidding Strategy Review** — tCPA, tROAS, Max Conversions, portfolio analysis, learning phase health
→ **Budget Efficiency** — Impression share analysis, pacing, budget capping, opportunity sizing
→ **Ad Copy Scoring** — RSA pin strategy, headline diversity, Ad Strength optimization, CTR benchmarks
→ **Extensions/Assets Audit** — Coverage scoring per campaign: sitelinks, callouts, structured snippets, images
→ **Conversion Tracking** — Tag health, Enhanced Conversions, attribution models, conversion action settings
→ **Negative Keywords** — N-gram analysis, conflict detection, missing negatives, cross-campaign strategy
→ **Performance Max** — Asset group scoring, audience signals, URL expansion, cannibalization detection
→ **Landing Page Analysis** — Message match, load speed, mobile experience, CTA visibility, form quality
→ **Audience Strategy** — Observation vs targeting, RLSA, in-market, custom segments, exclusions
→ **Executive Report** — Color-coded scorecards, prioritized action plans, client-ready output

## Quick Comparison

| | Manual Audit | This Tool |
|---|---|---|
| Time | 12-18 hours | < 15 minutes |
| Checks | 40-60 (typical) | 200+ |
| Consistency | Varies by analyst | Standardized scoring |
| Cost | $3,000-$8,000 | Free (open source) |
| Scoring | Subjective | Weighted 0-100 scale |
| Report | Custom deck | Automated markdown + PDF |
| Frequency | Quarterly | On-demand, any time |

## Quick Start

**One-command install:**

```bash
curl -fsSL https://raw.githubusercontent.com/0-shiv/google-ads-audit-claude/main/install.sh | bash
```

**Manual install:**

```bash
git clone https://github.com/0-shiv/google-ads-audit-claude.git
cd google-ads-audit-claude
./install.sh
```

**Requirements:** Python 3.8+ · Claude Code CLI · Git

## Commands

| Command | What It Does |
|---------|-------------|
| `/ads audit` | Full 200+ point account audit with parallel agents |
| `/ads quick` | Rapid 5-minute health check (top 20 critical issues) |
| `/ads keywords` | Keyword health: match types, search terms, cannibalization |
| `/ads quality-score` | Quality Score deep dive with component analysis |
| `/ads bidding` | Bid strategy review with learning phase health check |
| `/ads budget` | Budget allocation with impression share & pacing |
| `/ads extensions` | Ad assets/extensions coverage audit per campaign |
| `/ads conversions` | Conversion tracking health: tags, EC, attribution |
| `/ads negatives` | Negative keyword analysis with N-gram mining |
| `/ads copy` | Ad copy scoring: RSA pins, headline diversity, Ad Strength |
| `/ads landing-pages` | Landing page analysis: speed, message match, CRO |
| `/ads pmax` | Performance Max campaign audit with asset scoring |
| `/ads audiences` | Audience strategy review: RLSA, in-market, exclusions |
| `/ads report` | Generate executive audit report (markdown) |
| `/ads report-pdf` | Generate client-ready PDF with charts & scorecards |

## Scoring Methodology

### Overall Ads Health Score (0-100)

| Dimension | Weight | What's Measured |
|-----------|--------|----------------|
| Keyword Health | 20% | Match types, search term relevance, cannibalization, gaps |
| Campaign Structure | 15% | Hierarchy, naming, settings, network targeting, geo |
| Quality Score | 15% | QS distribution, component scores, trend direction |
| Conversion Tracking | 15% | Tag health, EC setup, attribution model, conversion actions |
| Bidding & Budget | 15% | Strategy fit, learning phase, impression share, pacing |
| Ad Copy Quality | 10% | RSA completeness, headline variety, Ad Strength, CTR |
| Extensions/Assets | 5% | Sitelinks, callouts, snippets, images, coverage % |
| Negative Keywords | 5% | Coverage, conflicts, N-gram gaps, cross-campaign strategy |

### Score Ranges

| Score | Rating | Meaning |
|-------|--------|---------|
| 90-100 | Excellent | Top-tier management, minor optimizations only |
| 75-89 | Good | Solid foundation, specific areas need attention |
| 60-74 | Average | Multiple issues impacting performance & spend efficiency |
| 40-59 | Below Average | Significant problems, likely wasting 25%+ of budget |
| 0-39 | Critical | Major structural issues, immediate intervention needed |

## Architecture

```
google-ads-audit-claude/
├── ads-audit/
│   └── SKILL.md                          # Main orchestrator
├── skills/
│   ├── audit-campaign-structure/SKILL.md  # Campaign hierarchy & settings
│   ├── audit-keywords/SKILL.md            # Keyword health analysis
│   ├── audit-quality-score/SKILL.md       # Quality Score deep dive
│   ├── audit-bidding/SKILL.md             # Bid strategy review
│   ├── audit-extensions/SKILL.md          # Ad assets coverage
│   ├── audit-conversion-tracking/SKILL.md # Conversion tag health
│   ├── audit-negative-keywords/SKILL.md   # Negative keyword gaps
│   ├── audit-budget/SKILL.md              # Budget & impression share
│   ├── audit-ad-copy/SKILL.md             # RSA & copy scoring
│   ├── audit-landing-pages/SKILL.md       # CRO & page analysis
│   ├── audit-pmax/SKILL.md                # Performance Max audit
│   ├── audit-audience/SKILL.md            # Audience strategy
│   └── audit-report/SKILL.md              # Report generation
├── agents/
│   ├── campaign-health.md                 # Structure & settings agent
│   ├── keyword-intelligence.md            # Keywords & search terms agent
│   ├── conversion-pipeline.md             # Tracking & attribution agent
│   ├── creative-quality.md                # Copy, extensions & landing pages
│   └── budget-efficiency.md               # Bidding, budget & pacing
├── scripts/
│   ├── fetch_account_data.py              # Parse Google Ads CSV exports
│   ├── quality_score_analyzer.py          # QS distribution calculator
│   ├── wasted_spend_calculator.py         # Identify wasted ad spend
│   ├── keyword_conflict_detector.py       # Find keyword cannibalization
│   └── generate_audit_report.py           # PDF report generator
├── templates/
│   ├── audit-report.md                    # Full audit report template
│   ├── executive-summary.md               # C-suite summary template
│   └── action-plan.md                     # Prioritized fix template
├── docs/
│   ├── INSTALLATION.md
│   ├── COMMANDS.md
│   ├── ARCHITECTURE.md
│   ├── SCORING.md
│   └── TROUBLESHOOTING.md
├── install.sh
├── uninstall.sh
├── requirements.txt
├── CLAUDE.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
└── .gitignore
```

## How It Works

### Full Audit Flow

1. **Input** — User provides account data (CSV export, Google Ads Editor file, or manual description)
2. **Detection** — Skill identifies account type (e-commerce, lead gen, SaaS, local service, brand)
3. **Delegation** — 5 parallel agents analyze simultaneously:
   - Campaign Health Agent → structure, settings, geo, networks
   - Keyword Intelligence Agent → match types, search terms, QS, cannibalization
   - Conversion Pipeline Agent → tracking, attribution, EC, offline imports
   - Creative Quality Agent → ad copy, extensions, landing pages
   - Budget Efficiency Agent → bidding, budget, impression share, pacing
4. **Scoring** — Each dimension scored 0-100 with weighted composite
5. **Recommendations** — Prioritized by impact (High/Medium/Low) with estimated savings
6. **Output** — Markdown report + optional PDF with charts

### Industry Benchmarks Used

| Industry | Avg CTR | Avg CPC | Avg Conv Rate | Avg CPA |
|----------|---------|---------|---------------|---------|
| E-commerce | 2.69% | $1.16 | 2.81% | $45.27 |
| Legal | 1.35% | $6.75 | 6.98% | $86.02 |
| Real Estate | 3.71% | $2.37 | 2.47% | $116.61 |
| Healthcare | 3.27% | $2.62 | 3.36% | $78.09 |
| SaaS/Tech | 2.09% | $3.80 | 2.92% | $133.52 |
| Finance | 2.91% | $3.44 | 5.10% | $81.93 |
| Education | 3.78% | $2.40 | 3.39% | $72.70 |
| Home Services | 2.93% | $6.40 | 4.80% | $66.02 |
| Automotive | 4.00% | $2.46 | 6.03% | $33.52 |
| B2B | 2.41% | $3.33 | 3.04% | $116.13 |

*Benchmarks from Google Ads industry reports 2024-2025. Used for comparative scoring only.*

## Key Features

### Parallel Subagent Processing
Five specialized agents run simultaneously, cutting audit time by 5x. Each agent focuses on its domain expertise and contributes to the composite score independently.

### Wasted Spend Detection
Identifies the top revenue leaks: broad match without negatives, display network on search campaigns, all-country targeting for local businesses, paying for irrelevant search terms, budget limited on top performers.

### Quality Score Economics
Calculates the actual dollar impact of Quality Score on your CPCs. A QS of 5 vs 10 can mean 50% higher CPCs. This tool quantifies exactly how much poor QS is costing you per month.

### Conversion Tracking Integrity
Validates your entire conversion pipeline: Google Tag, Enhanced Conversions (web + leads), offline import setup, conversion action configuration (counting, value, window), and attribution model alignment.

### Performance Max Intelligence
PMax is a black box. This tool scores your asset groups, evaluates audience signals, checks URL expansion settings, identifies potential cannibalization with Search campaigns, and reviews asset performance ratings.

### Actionable Fix Prioritization
Every finding includes: severity (Critical/High/Medium/Low), estimated monthly impact ($), implementation effort (Quick Win/Medium/Complex), and step-by-step fix instructions.

## Use Cases

- **PPC Agencies** — Standardize audits across all client accounts in minutes
- **In-House Marketers** — Monthly health checks without agency dependency
- **Freelancers** — Impress prospects with comprehensive audit proposals
- **Business Owners** — Understand if your agency is doing a good job
- **New Account Takeovers** — Instantly identify issues when onboarding a new client
- **Training** — Learn Google Ads best practices through audit findings

## Uninstall

```bash
./uninstall.sh
```

Or manually:

```bash
rm -rf ~/.claude/skills/ads-audit
rm -rf ~/.claude/skills/audit-*
rm -rf ~/.claude/agents/campaign-health.md
rm -rf ~/.claude/agents/keyword-intelligence.md
rm -rf ~/.claude/agents/conversion-pipeline.md
rm -rf ~/.claude/agents/creative-quality.md
rm -rf ~/.claude/agents/budget-efficiency.md
```

## Documentation

- [Installation Guide](docs/INSTALLATION.md)
- [Command Reference](docs/COMMANDS.md)
- [Architecture Overview](docs/ARCHITECTURE.md)
- [Scoring Methodology](docs/SCORING.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)

## Contributing

Contributions welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## License

MIT License — see [LICENSE](LICENSE) for details.

---

<p align="center">
  <strong>Built for the PPC professionals who refuse to waste a single dollar.</strong><br/>
  <a href="https://getsecondstep.com">Second Step</a> · <a href="https://github.com/0-shiv">@0-shiv</a>
</p>
