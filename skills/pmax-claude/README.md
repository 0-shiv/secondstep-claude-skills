<p align="center">
  <img src="assets/pmax-claude-banner.png" alt="PMax Claude Banner" width="800"/>
</p>

<p align="center">
  <a href="#installation"><img src="https://img.shields.io/badge/Claude_Code-Skill-blue?style=for-the-badge&logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0id2hpdGUiIGQ9Ik0xMiAyQzYuNDggMiAyIDYuNDggMiAxMnM0LjQ4IDEwIDEwIDEwIDEwLTQuNDggMTAtMTBTMTcuNTIgMiAxMiAyem0wIDE4Yy00LjQxIDAtOC0zLjU5LTgtOHMzLjU5LTggOC04IDggMy41OSA4IDgtMy41OSA4LTggNHoiLz48L3N2Zz4=" alt="Claude Code Skill"/></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" alt="MIT License"/></a>
  <a href="https://ads.google.com/"><img src="https://img.shields.io/badge/Google_Ads-PMax-4285F4?style=for-the-badge&logo=google-ads&logoColor=white" alt="Google Ads PMax"/></a>
  <a href="#scoring"><img src="https://img.shields.io/badge/Health_Score-0--100-orange?style=for-the-badge" alt="PMax Health Score"/></a>
</p>

<h1 align="center">pmax-claude</h1>

<p align="center">
  <strong>Performance Max is a black box. This skill cracks it open.</strong><br/>
  Deep PMax auditing & optimization for Claude Code.
</p>

<p align="center">
  <em>Audit asset groups, detect search cannibalization, optimize audience signals, and score PMax health — all from your terminal.</em>
</p>

---

## Why PMax Needs Auditing

Google's Performance Max campaigns promise AI-driven optimization across all Google inventory. In practice, they're opaque, wasteful, and frequently misaligned with advertiser intent. Most accounts are running PMax wrong and don't know it.

| Problem | Stat | Source |
|---|---|---|
| Advertisers using PMax suboptimally | **70%+** | Google Ads internal benchmarks, 2025 |
| Average budget wasted on non-converting placements | **30%** | WordStream PMax analysis |
| Branded search traffic cannibalized by PMax | **40-60%** | Optmyzr research |
| Accounts with insufficient asset diversity | **65%** | Search Engine Journal audit data |
| PMax campaigns lacking video assets (auto-generated used) | **58%** | Google Ads Help Community surveys |
| Advertisers not using URL expansion controls | **72%** | PPCsurvey.com 2025 |

**pmax-claude** gives you a systematic framework to audit, score, and fix every dimension of a Performance Max campaign.

---

## Commands

| Command | Description | What It Does |
|---|---|---|
| `/pmax audit` | Full PMax health audit | Runs all 6 scoring dimensions, produces composite 0-100 score |
| `/pmax assets` | Asset group audit | Checks text, image, video, logo assets against Google's specs and best practices |
| `/pmax signals` | Audience signal review | Evaluates custom segments, your data signals, demographics targeting |
| `/pmax urls` | URL expansion analysis | Reviews final URL expansion settings, exclusions, page feeds, search themes |
| `/pmax cannibalize` | Search cannibalization check | Detects PMax stealing branded/high-intent search traffic from Search campaigns |
| `/pmax budget` | Budget split optimizer | Recommends PMax vs Search budget ratios based on account type and performance |
| `/pmax listings` | Listing group audit | Reviews product feed health, listing group structure, exclusions, custom labels |
| `/pmax report` | Generate audit report | Produces comprehensive PMax audit report with scores, findings, and action items |

---

## Scoring

### PMax Health Score (0-100)

Every audit produces a composite **PMax Health Score** calculated across 6 weighted dimensions:

| Dimension | Weight | What It Measures |
|---|---|---|
| **Asset Completeness** | 25% | Text/image/video asset count vs. Google recommendations, format compliance |
| **Asset Performance** | 20% | Distribution of Best/Good/Low/Unrated ratings across all assets |
| **Audience Signal Quality** | 20% | Signal diversity, freshness, custom segment specificity, data signal utilization |
| **URL & Search Theme Config** | 10% | Final URL expansion settings, exclusion rules, page feed setup |
| **Cannibalization Risk** | 15% | Branded search overlap, impression share displacement, converting term theft |
| **Budget Efficiency** | 10% | PMax/Search budget ratio alignment, incremental lift indicators |

**Score Ranges:**

| Score | Rating | Interpretation |
|---|---|---|
| 90-100 | Excellent | PMax is well-configured and performing optimally |
| 75-89 | Good | Minor optimizations needed, fundamentals are solid |
| 60-74 | Fair | Several issues found, performance likely impacted |
| 40-59 | Poor | Significant problems, likely wasting substantial budget |
| 0-39 | Critical | PMax is misconfigured, immediate action required |

---

## Architecture

```
pmax-claude/
├── CLAUDE.md                          # Project-level Claude Code config
├── README.md                          # This file
├── LICENSE                            # MIT License
├── install.sh                         # One-line installer
├── uninstall.sh                       # Clean uninstaller
├── requirements.txt                   # Python dependencies
├── CONTRIBUTING.md                    # Contribution guidelines
├── CHANGELOG.md                       # Version history
├── .gitignore                         # Git ignore rules
│
├── pmax/
│   └── SKILL.md                       # Main skill orchestrator
│
├── skills/
│   ├── pmax-asset-audit/
│   │   └── SKILL.md                   # Asset completeness & performance audit
│   ├── pmax-audience-signals/
│   │   └── SKILL.md                   # Audience signal quality review
│   ├── pmax-url-expansion/
│   │   └── SKILL.md                   # URL expansion & search themes
│   ├── pmax-search-cannibalization/
│   │   └── SKILL.md                   # Brand/search cannibalization detection
│   ├── pmax-budget-split/
│   │   └── SKILL.md                   # PMax vs Search budget optimization
│   ├── pmax-listing-groups/
│   │   └── SKILL.md                   # Listing group & feed health
│   ├── pmax-creative-scoring/
│   │   └── SKILL.md                   # Creative diversity & combination scoring
│   └── pmax-report/
│       └── SKILL.md                   # Audit report generation
│
├── agents/
│   ├── pmax-assets.md                 # Asset analysis agent
│   ├── pmax-signals.md                # Audience signal agent
│   ├── pmax-performance.md            # Performance analysis agent
│   └── pmax-cannibalization.md        # Cannibalization detection agent
│
├── scripts/
│   ├── asset_scorer.py                # Asset scoring engine
│   ├── cannibalization_detector.py    # Search overlap detection
│   └── generate_pmax_report.py        # Report generator
│
├── templates/
│   └── (report templates)
│
├── docs/
│   ├── INSTALLATION.md                # Detailed install guide
│   ├── COMMANDS.md                    # Full command reference
│   ├── ARCHITECTURE.md                # System design docs
│   ├── SCORING.md                     # Scoring methodology
│   └── TROUBLESHOOTING.md            # Common issues & fixes
│
└── assets/
    └── (banner images, diagrams)
```

---

## How It Works

```
┌─────────────────────────────────────────────────────────────┐
│                     /pmax audit                             │
│                         │                                   │
│              ┌──────────┴──────────┐                        │
│              │   SKILL.md Router   │                        │
│              └──────────┬──────────┘                        │
│                         │                                   │
│         ┌───────┬───────┼───────┬───────┐                   │
│         ▼       ▼       ▼       ▼       ▼                   │
│    ┌────────┐┌────────┐┌────────┐┌────────┐┌────────┐       │
│    │ Assets ││Signals ││  URLs  ││ Canib. ││Budget  │       │
│    │ Agent  ││ Agent  ││ Check  ││Detector││ Split  │       │
│    └───┬────┘└───┬────┘└───┬────┘└───┬────┘└───┬────┘       │
│        │         │         │         │         │            │
│        ▼         ▼         ▼         ▼         ▼            │
│    ┌────────────────────────────────────────────────┐       │
│    │           Score Aggregation Engine             │       │
│    │         (6 dimensions → 0-100 score)           │       │
│    └───────────────────┬────────────────────────────┘       │
│                        │                                    │
│                        ▼                                    │
│    ┌────────────────────────────────────────────────┐       │
│    │              PMax Audit Report                  │       │
│    │    Health Score + Findings + Action Items       │       │
│    └────────────────────────────────────────────────┘       │
└─────────────────────────────────────────────────────────────┘
```

**Parallel Agent Execution:**
1. **Asset Agent** — Inventories all text, image, video, and logo assets. Checks counts, dimensions, character limits, and performance ratings.
2. **Signal Agent** — Evaluates audience signal composition: custom segments, customer lists, website visitor lists, demographics.
3. **Performance Agent** — Analyzes conversion data, channel breakdown estimates, budget allocation efficiency.
4. **Cannibalization Agent** — Cross-references PMax and Search campaign data to detect branded traffic theft and converting term overlap.

All agents run in parallel when possible, then their outputs feed into the scoring engine for composite health score calculation.

---

## Installation

### Quick Install (Recommended)

```bash
curl -sL https://raw.githubusercontent.com/0-shiv/pmax-claude/main/install.sh | bash
```

### Manual Install

```bash
git clone https://github.com/0-shiv/pmax-claude.git ~/.claude/skills/pmax-claude
pip install -r ~/.claude/skills/pmax-claude/requirements.txt
```

### Verify Installation

```bash
# In Claude Code, run:
/pmax audit
```

---

## Usage Examples

### Full PMax Audit

```
> /pmax audit

Give me my Google Ads export CSV and I'll analyze:
- Asset completeness across all asset groups
- Audience signal quality and diversity
- URL expansion configuration risks
- Search cannibalization probability
- Budget split recommendations

Output: PMax Health Score with dimensional breakdown and prioritized action items.
```

### Asset-Only Audit

```
> /pmax assets

Paste your asset group data (from Google Ads UI export or API).
I'll check every asset against Google's specifications:
- Headlines: 30 char max, need 3-15
- Long headlines: 90 char max, need 1-5
- Descriptions: 90 char max, need 2-5
- Images: landscape (1200x628), square (1200x1200), portrait (960x1200)
- Videos: horizontal (16:9), vertical (9:16), square (1:1)
- Logos: landscape (1200x300), square (1200x1200)
```

### Cannibalization Detection

```
> /pmax cannibalize

Provide Search campaign and PMax campaign data.
I'll identify:
- Branded terms PMax is stealing from Search
- Impression share shifts after PMax launch
- Converting search terms appearing in both campaigns
- Recommended brand exclusion list
```

---

## Requirements

- Claude Code CLI
- Python 3.8+ (for scoring scripts)
- Google Ads data export (CSV, API, or manual paste)

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

## Author

**Shivendra Rawat** ([@0-shiv](https://github.com/0-shiv))
[Second Step](https://getsecondstep.com) — Performance Marketing & AI Automation

---

<p align="center">
  <em>Stop guessing what PMax is doing. Start knowing.</em>
</p>
