# AB Testing Claude

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Claude Code](https://img.shields.io/badge/Claude-Code-blueviolet)](https://claude.ai)
[![Skills](https://img.shields.io/badge/Skills-8-green)](./COMMANDS.md)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://python.org)

**Stop guessing. Design statistically rigorous A/B tests, calculate sample sizes, and interpret results — all inside Claude Code.**

---

## The Problem

Most A/B testing is broken:

- **Only 1 in 8 A/B tests produce actionable results.** The rest are inconclusive, underpowered, or misinterpreted.
- **70% of tests are underpowered** — they never had enough traffic to detect meaningful differences in the first place.
- **Companies that test rigorously see a 25% average lift** in conversion rates year over year.

The gap is not in tools. It is in methodology. Teams launch tests without proper hypotheses, run them without adequate sample sizes, and interpret results without statistical literacy.

AB Testing Claude fixes this by embedding statistical rigor directly into your development workflow.

## What This Does

AB Testing Claude is a skill pack for [Claude Code](https://claude.ai) that gives you an expert statistician and testing strategist on demand. It provides **8 commands** covering the full A/B testing lifecycle:

| Command | Description |
|---------|-------------|
| `/abtest hypothesis` | Formulate SMART hypotheses with ICE scoring |
| `/abtest sample-size` | Calculate required sample sizes with real statistical formulas |
| `/abtest design` | Design proper test architecture (splits, randomization, holdouts) |
| `/abtest analyze` | Run frequentist statistical analysis (z-test, t-test, chi-square) |
| `/abtest bayesian` | Run Bayesian analysis with beta distributions and credible intervals |
| `/abtest multivariate` | Design and analyze multivariate (MVT) tests |
| `/abtest segment` | Perform post-hoc segmentation analysis |
| `/abtest report` | Generate comprehensive test reports with recommendations |

## Quick Start

### Installation

```bash
# Clone the repo
git clone https://github.com/0-shiv/ab-testing-claude.git ~/.claude/skills/ab-testing-claude

# Install Python dependencies (for calculators)
pip install -r ~/.claude/skills/ab-testing-claude/requirements.txt

# Or use the install script
bash ~/.claude/skills/ab-testing-claude/install.sh
```

### Usage

Once installed, open Claude Code and use the `/abtest` command:

```
/abtest hypothesis
> I want to test changing the CTA button color from blue to orange on our pricing page.

/abtest sample-size
> Baseline conversion: 3.2%, MDE: 15% relative, daily traffic: 5000

/abtest analyze
> Control: 1250 visitors, 41 conversions. Variant: 1250 visitors, 58 conversions.

/abtest report
> Generate a full report for the pricing page CTA test.
```

## Architecture

```
ab-testing-claude/
├── abtest/
│   └── SKILL.md              # Main orchestrator
├── skills/
│   ├── ab-hypothesis/SKILL.md
│   ├── ab-sample-size/SKILL.md
│   ├── ab-design/SKILL.md
│   ├── ab-statistical-analysis/SKILL.md
│   ├── ab-bayesian/SKILL.md
│   ├── ab-multivariate/SKILL.md
│   ├── ab-segmentation/SKILL.md
│   └── ab-report/SKILL.md
├── agents/
│   ├── test-designer.md
│   ├── statistical-analyzer.md
│   └── results-interpreter.md
├── scripts/
│   ├── sample_size_calculator.py
│   ├── statistical_analyzer.py
│   └── bayesian_analyzer.py
└── docs/
    ├── INSTALLATION.md
    ├── COMMANDS.md
    ├── ARCHITECTURE.md
    └── TROUBLESHOOTING.md
```

## Requirements

- Claude Code (latest version)
- Python 3.8+ (for statistical calculators)
- scipy, numpy, matplotlib (installed via `requirements.txt`)

## Who Is This For?

- **Growth Engineers** designing experiments in production
- **Product Managers** who need to validate feature decisions with data
- **Data Scientists** who want quick statistical calculations without spinning up notebooks
- **Marketing Teams** running landing page and email tests
- **Anyone** tired of "we think this works" instead of "we proved this works"

## Author

**Shivendra Rawat** ([@0-shiv](https://github.com/0-shiv))
[Second Step](https://getsecondstep.com) — Performance Marketing & AI Automation

## License

This project is licensed under the MIT License. See [LICENSE](./LICENSE) for details.
