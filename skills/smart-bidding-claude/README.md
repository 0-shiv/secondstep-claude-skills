# Smart Bidding Claude

**Smart Bidding is only smart if you set it up right. This skill audits your bid strategies, learning phase, targets, and auction position.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blue)](https://github.com/0-shiv/smart-bidding-claude)

---

## The Problem

- **80%** of Google Ads accounts now use automated bidding strategies
- **35%** of those accounts have misconfigured targets (tCPA too aggressive, tROAS unrealistic)
- **Average 3-week performance dip** during every learning phase reset — and most advertisers trigger resets without knowing it
- Bid strategy selection is often based on "what Google recommended" rather than actual campaign data

Smart Bidding algorithms are powerful, but they optimize toward whatever target you give them. A bad target produces bad results efficiently. This skill helps you find and fix those problems before your budget evaporates.

---

## Bidding Health Score (0-100)

Every audit produces a **Bidding Health Score** that evaluates your account across six dimensions:

| Dimension | Weight | What It Measures |
|-----------|--------|------------------|
| Strategy Fit | 25% | Is the right bidding strategy applied to each campaign? |
| Target Accuracy | 20% | Are tCPA/tROAS targets realistic vs actual performance? |
| Learning Stability | 20% | How often do campaigns enter learning phase? Are they stuck? |
| Conversion Volume | 15% | Does each campaign have enough conversion data for Smart Bidding? |
| Auction Position | 10% | Are you competitive in auctions relative to your bid strategy? |
| Adjustment Hygiene | 10% | Are bid adjustments conflicting with automated bidding? |

**Score interpretation:**
- **90-100**: Elite — bidding is well-configured and stable
- **75-89**: Healthy — minor optimizations available
- **50-74**: Needs Work — significant misconfigurations detected
- **25-49**: Critical — bidding strategy is actively harming performance
- **0-24**: Emergency — immediate intervention required

---

## Commands

| Command | Description |
|---------|-------------|
| `/bid audit` | Full bidding audit across all campaigns — strategy fit, targets, learning phase, auction position |
| `/bid strategy` | Analyze current bid strategy per campaign, assess fit, flag mismatches |
| `/bid tcpa` | Deep dive into Target CPA campaigns — actual vs target, volume sufficiency, ratcheting plan |
| `/bid troas` | Deep dive into Target ROAS campaigns — actual vs target, revenue tracking, product-level variation |
| `/bid max-conv` | Max Conversions / Max Conv Value analysis — budget utilization, CPA trends, graduation criteria |
| `/bid portfolio` | Portfolio bidding analysis — campaign grouping logic, similarity check, shared vs individual targets |
| `/bid learning` | Learning phase detector — stuck campaigns, reset causes, exit recommendations |
| `/bid auction` | Auction Insights analysis — impression share, overlap rate, competitive positioning map |
| `/bid adjustments` | Bid adjustment audit — device, location, audience, schedule adjustments conflicting with Smart Bidding |
| `/bid report` | Full bidding audit report — strategy recs, learning status, target adjustments, auction summary |

---

## Quick Start

### Install

```bash
# Clone into your Claude Code skills directory
git clone https://github.com/0-shiv/smart-bidding-claude.git

# Or add as a skill reference
claude skill add 0-shiv/smart-bidding-claude
```

### Run Your First Audit

```
/bid audit
```

Paste your campaign data (Google Ads Editor export, CSV, or describe your setup) and the skill will analyze your bidding configuration.

### Targeted Analysis

```
/bid tcpa          # Focus on tCPA campaigns
/bid learning      # Check learning phase status
/bid auction       # Competitive positioning
```

---

## Bid Strategy Decision Framework

```
                        Do you have conversion tracking?
                                    |
                            Yes ----------- No
                            |               |
                    30+ conv/month?    Set up conversion
                            |          tracking first
                    Yes --------- No
                    |               |
            Revenue tracking?   Use Max Conversions
                    |           (gather data first)
            Yes --------- No
            |               |
    50+ conv/month?    Use tCPA
            |           (set target = actual CPA)
    Yes --------- No
    |               |
    Use tROAS      Use Max Conv Value
                   (gather revenue data)
```

---

## Requirements

- Python 3.8+ (for analysis scripts)
- pandas, numpy (for data processing)
- Claude Code CLI

```bash
pip install -r requirements.txt
```

---

## Project Structure

```
smart-bidding-claude/
├── bidding/
│   └── SKILL.md              # Main skill definition & routing
├── skills/
│   ├── bid-strategy-audit/    # Strategy fit analysis
│   ├── bid-tcpa-analysis/     # tCPA deep dive
│   ├── bid-troas-analysis/    # tROAS deep dive
│   ├── bid-max-conversions/   # Max Conversions analysis
│   ├── bid-portfolio/         # Portfolio bidding analysis
│   ├── bid-learning-phase/    # Learning phase detection
│   ├── bid-auction-insights/  # Auction Insights analysis
│   ├── bid-adjustments/       # Bid adjustment audit
│   └── bid-report/            # Full audit report
├── agents/
│   ├── bid-strategy-agent.md
│   ├── bid-performance-agent.md
│   └── bid-competitive-agent.md
├── scripts/
│   ├── bid_analyzer.py
│   ├── learning_phase_detector.py
│   └── auction_insights_parser.py
├── docs/
│   ├── INSTALLATION.md
│   ├── COMMANDS.md
│   ├── ARCHITECTURE.md
│   └── TROUBLESHOOTING.md
└── assets/
```

---

## Author

**Shivendra Rawat** ([@0-shiv](https://github.com/0-shiv)) | [Second Step](https://getsecondstep.com)

Performance marketing agency specializing in Google Ads, AI-powered optimization, and marketing automation.

---

## License

MIT License - see [LICENSE](LICENSE) for details.
