[![Claude Skill](https://img.shields.io/badge/Claude-Skill-blueviolet?logo=anthropic&logoColor=white)](https://github.com/0-shiv/tiktok-ads-claude)
[![TikTok Ads](https://img.shields.io/badge/TikTok_Ads-Expert-ff0050?logo=tiktok&logoColor=white)](https://ads.tiktok.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-TikTok_Ads_Manager-000000?logo=tiktok)](https://ads.tiktok.com)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

# TikTok Ads Claude Skill

> **TikTok Ads CPM is 50-70% cheaper than Meta. This skill audits campaigns, creative quality, Spark Ads, Shop & tracking.**

A comprehensive Claude Code skill for managing, auditing, and optimizing TikTok advertising campaigns. Built for performance marketers who want AI-powered analysis of their TikTok Ads Manager accounts.

---

## Why TikTok Ads?

| Metric | Value |
|--------|-------|
| Monthly Active Users | **1.5 Billion** |
| Average CPM | **$4 - $7** (vs Meta $10-$15) |
| Mobile-shot vs Studio | Mobile-shot creatives outperform studio by **63%** |
| Spark Ads Engagement | **+142%** engagement vs standard ads |
| Top Spark Ads Use Creators | **87%** of top-performing Spark Ads feature real creators |

## Platform Benchmarks

| Metric | Range | Good | Excellent |
|--------|-------|------|-----------|
| **CPM** | $4 - $7 | < $5 | < $3.50 |
| **CPC** | $0.20 - $2.00 | < $0.80 | < $0.40 |
| **CTR** | 0.5% - 1.5% | > 1.0% | > 1.5% |
| **CVR** | 0.46% - 1.34% | > 0.8% | > 1.2% |

---

## Commands

This skill provides **8 commands** for complete TikTok Ads management:

| Command | Description |
|---------|-------------|
| `/tt audit` | Full campaign structure audit -- objectives, budget distribution, ad group health |
| `/tt creative` | Creative scoring -- hook quality, body engagement, CTA strength, format compliance |
| `/tt spark` | Spark Ads analysis -- creator content performance, auth codes, organic vs paid lift |
| `/tt shop` | TikTok Shop campaigns -- GMV Max, Video Shopping Ads, product feed optimization |
| `/tt targeting` | Audience targeting review -- demographics, interests, custom & lookalike audiences |
| `/tt bidding` | Bid strategy analysis -- Cost Cap, Bid Cap, Lowest Cost, learning phase diagnostics |
| `/tt pixel` | Pixel & Events API validation -- installation, event firing, advanced matching |
| `/tt report` | Generate performance report -- weekly/monthly with benchmarks and recommendations |

## Quick Start

```bash
# Clone the skill into your Claude Code skills directory
git clone https://github.com/0-shiv/tiktok-ads-claude.git ~/.claude/skills/tiktok-ads-claude

# Or run the install script
curl -sSL https://raw.githubusercontent.com/0-shiv/tiktok-ads-claude/main/install.sh | bash
```

Then in Claude Code:

```
/tt audit
# Paste your campaign data or describe your account structure

/tt creative
# Share your ad creative details for scoring

/tt report
# Generate a performance summary with actionable recommendations
```

## Architecture

```
tiktok-ads-claude/
├── tiktok/SKILL.md              # Main orchestrator & command router
├── skills/                       # 8 sub-skills
│   ├── tt-campaign-audit/        # Campaign structure analysis
│   ├── tt-creative-scoring/      # Creative quality scoring
│   ├── tt-spark-ads/             # Spark Ads optimization
│   ├── tt-shop-campaigns/        # TikTok Shop & GMV Max
│   ├── tt-targeting/             # Audience targeting
│   ├── tt-bidding/               # Bid strategy & learning phase
│   ├── tt-pixel-events/          # Pixel & Events API
│   └── tt-report/                # Report generation
├── agents/                       # 3 specialized agents
│   ├── tt-creative.md            # Creative analysis agent
│   ├── tt-performance.md         # Performance optimization agent
│   └── tt-tracking.md            # Tracking & attribution agent
├── scripts/                      # Python utilities
│   ├── creative_scorer.py        # Creative quality scoring engine
│   ├── pixel_validator.py        # Pixel health checker
│   └── generate_tt_report.py     # Report generator
└── docs/                         # Documentation
    ├── INSTALLATION.md
    ├── COMMANDS.md
    ├── ARCHITECTURE.md
    └── TROUBLESHOOTING.md
```

## Requirements

- Claude Code CLI (latest version)
- Python 3.8+ (for scripts)
- TikTok Ads Manager access
- TikTok Pixel installed (for `/tt pixel` command)

## Documentation

- [Installation Guide](docs/INSTALLATION.md) -- Setup and configuration
- [Command Reference](docs/COMMANDS.md) -- Detailed command documentation
- [Architecture](docs/ARCHITECTURE.md) -- System design and data flow
- [Troubleshooting](docs/TROUBLESHOOTING.md) -- Common issues and fixes
- [Contributing](CONTRIBUTING.md) -- How to contribute
- [Changelog](CHANGELOG.md) -- Version history

## Author

**Shivendra Rawat** ([@0-shiv](https://github.com/0-shiv))
[Second Step](https://getsecondstep.com) -- Performance Marketing Agency

## License

MIT License. See [LICENSE](LICENSE) for details.
