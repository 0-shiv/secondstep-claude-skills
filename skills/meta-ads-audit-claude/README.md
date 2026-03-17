# Meta Ads Audit for Claude Code

> **150+ point Meta Ads audit for Claude Code. Pixel health, CAPI validation, creative fatigue, audience overlap, Advantage+ optimization & more.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blue)](https://claude.ai/claude-code)

---

## Why This Exists

- **$113B** — Meta's annual ad revenue (2023). The platform dominates digital advertising.
- **37%** of advertisers have broken Pixel events leaking data and wasting budget.
- **23%** average performance drop when creative fatigue goes undetected.
- **68%** of accounts have audience overlap above 30%, cannibalizing their own delivery.

Most Meta Ads audits are surface-level — impressions, clicks, spend. This skill goes deep: Pixel event integrity, Conversions API matching, creative fatigue curves, audience overlap matrices, Advantage+ configuration, and budget allocation health.

---

## Commands

| Command | What It Does |
|---------|-------------|
| `/meta audit` | Full 150+ point audit across all dimensions |
| `/meta pixel` | Pixel installation, standard events, custom events, deduplication |
| `/meta capi` | Conversions API validation, Event Match Quality scoring |
| `/meta creative` | Creative fatigue detection, frequency analysis, format diversity |
| `/meta audiences` | Audience overlap analysis, exclusion strategy, lookalike quality |
| `/meta budget` | CBO vs ABO analysis, learning phase health, budget thresholds |
| `/meta advantage` | Advantage+ Shopping/App setup, audience expansion, dynamic creative |
| `/meta copy` | Ad copy analysis, headline scoring, CTA selection, platform-specific copy |
| `/meta placements` | Placement performance, Advantage+ Placements vs manual, creative fit |
| `/meta report` | Generate branded audit report with scores, findings, and action plan |

---

## Meta Ads Health Score (0-100)

The audit produces a composite health score across **7 dimensions**:

| Dimension | Weight | What It Measures |
|-----------|--------|-----------------|
| Pixel & Tracking | 20% | Event firing, deduplication, data quality |
| Conversions API | 15% | Server-side tracking, EMQ score, parameter completeness |
| Creative Health | 20% | Fatigue signals, format diversity, A/B testing coverage |
| Audience Strategy | 15% | Overlap, exclusions, funnel segmentation, lookalike quality |
| Budget & Bidding | 10% | CBO/ABO setup, learning phase, minimum thresholds |
| Advantage+ Config | 10% | Automation features, expansion settings, dynamic creative |
| Ad Copy & Placements | 10% | Copy quality, CTA usage, placement optimization |

**Score Ranges:**

| Score | Grade | Meaning |
|-------|-------|---------|
| 90-100 | A+ | Elite — top 5% of accounts |
| 80-89 | A | Excellent — minor optimizations available |
| 70-79 | B | Good — clear improvement opportunities |
| 60-69 | C | Fair — significant issues need attention |
| 40-59 | D | Poor — major problems hurting performance |
| 0-39 | F | Critical — immediate intervention required |

---

## Installation

```bash
# Clone into your Claude Code skills directory
cd ~/.claude/skills
git clone https://github.com/0-shiv/meta-ads-audit-claude.git

# Or install via script
curl -sL https://raw.githubusercontent.com/0-shiv/meta-ads-audit-claude/main/install.sh | bash
```

### Requirements

- Claude Code CLI
- Python 3.9+ (for analysis scripts)
- Access to Meta Ads Manager export data (CSV/JSON)
- Meta Business Manager API access (optional, for live audits)

---

## Quick Start

```bash
# Run full audit on exported account data
claude "/meta audit" --data ./meta-export/

# Check Pixel health only
claude "/meta pixel" --data ./pixel-events.json

# Generate report
claude "/meta report" --format pdf
```

---

## Project Structure

```
meta-ads-audit-claude/
├── README.md
├── CLAUDE.md
├── LICENSE
├── install.sh
├── uninstall.sh
├── requirements.txt
├── .gitignore
├── CONTRIBUTING.md
├── CHANGELOG.md
├── meta-audit/
│   └── SKILL.md              # Main orchestrator
├── skills/
│   ├── meta-pixel-health/
│   │   └── SKILL.md          # Pixel & event validation
│   ├── meta-capi-check/
│   │   └── SKILL.md          # Conversions API audit
│   ├── meta-creative-fatigue/
│   │   └── SKILL.md          # Creative fatigue detection
│   ├── meta-audience-overlap/
│   │   └── SKILL.md          # Audience overlap analysis
│   ├── meta-budget-optimization/
│   │   └── SKILL.md          # Budget & bidding health
│   ├── meta-advantage-plus/
│   │   └── SKILL.md          # Advantage+ configuration
│   ├── meta-ad-copy/
│   │   └── SKILL.md          # Ad copy quality scoring
│   ├── meta-placements/
│   │   └── SKILL.md          # Placement analysis
│   └── meta-report/
│       └── SKILL.md          # Report generation
├── agents/
│   ├── tracking-agent.md     # Pixel + CAPI agent
│   ├── creative-agent.md     # Creative + copy agent
│   ├── audience-agent.md     # Audience + targeting agent
│   ├── budget-agent.md       # Budget + bidding agent
│   └── reporting-agent.md    # Report compilation agent
├── scripts/
│   ├── parse_meta_export.py  # Parse Meta Ads Manager exports
│   ├── pixel_event_validator.py  # Validate Pixel events
│   ├── overlap_calculator.py # Calculate audience overlap
│   └── score_calculator.py   # Calculate health scores
├── templates/
│   ├── audit-report.md       # Report template
│   ├── executive-summary.md  # Executive summary template
│   ├── findings-template.md  # Individual finding template
│   ├── action-plan.md        # Action plan template
│   └── benchmark-comparison.md # Benchmark comparison template
├── docs/
│   ├── meta-pixel-guide.md   # Pixel implementation guide
│   ├── capi-setup-guide.md   # CAPI setup reference
│   ├── creative-best-practices.md  # Creative guidelines
│   ├── audience-strategy.md  # Audience strategy playbook
│   └── advantage-plus-guide.md    # Advantage+ reference
└── assets/
    └── .gitkeep
```

---

## Industry Benchmarks

| Industry | CPM | CTR | CPC | Conv Rate |
|----------|-----|-----|-----|-----------|
| E-commerce | $11.20 | 1.32% | $0.85 | 3.26% |
| Real Estate | $8.35 | 0.98% | $0.85 | 2.88% |
| Finance | $13.50 | 0.56% | $2.41 | 4.11% |
| Healthcare | $7.86 | 0.83% | $0.95 | 3.54% |
| Education | $6.73 | 1.05% | $0.64 | 5.62% |
| SaaS/Tech | $15.20 | 0.78% | $1.95 | 2.31% |

---

## Author

**Shivendra Rawat** ([@0-shiv](https://github.com/0-shiv))
Founder, [Second Step](https://getsecondstep.com) — Performance Marketing Agency

---

## License

MIT License. See [LICENSE](LICENSE) for details.
