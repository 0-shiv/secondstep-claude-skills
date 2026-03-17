# CLAUDE.md -- TikTok Ads Claude Skill

## Project Overview

A Claude Code skill for TikTok Ads campaign management. Provides 8 slash commands (`/tt audit`, `/tt creative`, `/tt spark`, `/tt shop`, `/tt targeting`, `/tt bidding`, `/tt pixel`, `/tt report`) that help performance marketers analyze and optimize TikTok advertising campaigns.

TikTok CPM is 50-70% cheaper than Meta. This skill audits campaigns, scores creatives, optimizes Spark Ads & TikTok Shop, and validates pixel tracking.

## Architecture

```
tiktok-ads-claude/
├── tiktok/SKILL.md              # Main orchestrator & command router
├── skills/                       # 8 sub-skills (one per /tt command)
│   ├── tt-campaign-audit/        # /tt audit  -- campaign structure analysis
│   ├── tt-creative-scoring/      # /tt creative -- creative quality scoring
│   ├── tt-spark-ads/             # /tt spark -- Spark Ads optimization
│   ├── tt-shop-campaigns/        # /tt shop -- TikTok Shop & GMV Max
│   ├── tt-targeting/             # /tt targeting -- audience targeting
│   ├── tt-bidding/               # /tt bidding -- bid strategy & learning phase
│   ├── tt-pixel-events/          # /tt pixel -- Pixel & Events API
│   └── tt-report/                # /tt report -- report generation
├── agents/                       # 3 parallel agents
│   ├── tt-creative.md            # Creative analysis agent
│   ├── tt-performance.md         # Performance optimization agent
│   └── tt-tracking.md            # Tracking & attribution agent
├── scripts/                      # Python utilities
│   ├── creative_scorer.py        # Creative quality scoring engine
│   ├── pixel_validator.py        # Pixel health checker
│   └── generate_tt_report.py     # Report generator
├── docs/                         # Documentation
│   ├── INSTALLATION.md
│   ├── COMMANDS.md
│   ├── ARCHITECTURE.md
│   └── TROUBLESHOOTING.md
├── assets/                       # Static assets (images, templates)
├── install.sh                    # One-command installer
├── uninstall.sh                  # Clean uninstaller
└── requirements.txt              # Python dependencies
```

## How It Works

1. User types a `/tt` command in Claude Code
2. `tiktok/SKILL.md` routes to the appropriate sub-skill
3. Sub-skill provides domain-specific prompts, benchmarks, and analysis framework
4. For complex audits, parallel agents handle creative, performance, and tracking analysis
5. Python scripts provide quantitative scoring and validation

## Key Commands

```bash
# Run Python scripts
python3 scripts/creative_scorer.py
python3 scripts/pixel_validator.py
python3 scripts/generate_tt_report.py

# Run tests
pytest

# Install the skill
bash install.sh

# Uninstall
bash uninstall.sh
```

## Development Rules

- Each sub-skill SKILL.md must have YAML frontmatter with `name`, `description`, `allowed-tools`
- Keep SKILL.md files focused and under 500 lines
- Use ATX-style headers (`#` not `===`)
- Tables use pipe syntax with alignment
- Python scripts follow PEP 8 with type hints and docstrings
- Directory names use kebab-case (e.g., `tt-campaign-audit`)
- Always reference TikTok platform benchmarks when analyzing performance
- Use traffic light system in outputs: GREEN (good), YELLOW (needs attention), RED (urgent fix)

## Key Benchmarks

| Metric | Average | Good | Excellent |
|--------|---------|------|-----------|
| CPM | $5.00 | < $5 | < $3.50 |
| CPC | $0.80 | < $0.80 | < $0.40 |
| CTR | 0.80% | > 1.0% | > 1.5% |
| CVR | 0.70% | > 0.8% | > 1.2% |

## Adding a New Command

1. Create a new directory under `skills/` (e.g., `skills/tt-newcommand/`)
2. Add `SKILL.md` with proper YAML frontmatter
3. Update the routing table in `tiktok/SKILL.md`
4. Update `README.md` command table
5. Update `install.sh` verification list
