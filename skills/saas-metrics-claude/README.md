# saas-metrics-claude

> Every SaaS metric, calculated and benchmarked. MRR, ARR, churn, LTV, CAC, NRR, payback period, magic number & more — for Claude Code.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai)

---

## Why SaaS Metrics Matter

- **Companies tracking 10+ SaaS metrics grow 2.4x faster** than those flying blind
- **Median B2B SaaS churn is 5-7% annually** — knowing yours precisely is the difference between fundraising and shutting down
- **Top quartile NRR is 120%+** — these companies grow even if they never sign another customer
- The best operators don't just track metrics — they understand the relationships between them. LTV:CAC tells you efficiency. NRR tells you product-market fit. Burn multiple tells you capital efficiency. This skill gives you all of them.

---

## Commands

| Command | Description |
|---|---|
| `/saas mrr` | MRR calculation, movements waterfall, ARR, growth rate |
| `/saas churn` | Customer & revenue churn, cohort churn, benchmarks |
| `/saas ltv-cac` | LTV:CAC ratio, payback period, fully-loaded CAC |
| `/saas nrr` | Net & Gross Revenue Retention with benchmarks |
| `/saas cohort` | Cohort retention curves, revenue by cohort, heatmaps |
| `/saas unit-economics` | ARPU, gross margin, contribution margin, Rule of 40 |
| `/saas benchmarks` | Stage-specific benchmarks (Seed through Growth) |
| `/saas forecast` | Revenue forecasting: bottoms-up, tops-down, scenarios |
| `/saas report` | Full SaaS metrics dashboard report |

---

## Quick Start

```bash
# Clone the repo
git clone https://github.com/0-shiv/saas-metrics-claude.git

# Run the installer
cd saas-metrics-claude
chmod +x install.sh
./install.sh

# Or manually copy to your Claude Code skills directory
cp -r skills/* ~/.claude/skills/
```

---

## Sub-Skills

### 1. MRR Calculator (`/saas mrr`)
Calculate Monthly Recurring Revenue with full movement decomposition: New MRR, Expansion MRR, Churned MRR, Contraction MRR. Includes ARR projection, MRR growth rate, and committed MRR tracking.

### 2. Churn Analysis (`/saas churn`)
Comprehensive churn metrics: customer churn rate, revenue churn rate, gross vs net churn. Cohort-based churn analysis with reason categorization. Benchmarked against industry standards.

### 3. LTV:CAC Ratio (`/saas ltv-cac`)
Full lifetime value and customer acquisition cost analysis. LTV = ARPU x Gross Margin x (1/Churn Rate). Blended vs fully-loaded CAC. Payback period calculation. Target: 3:1 ratio.

### 4. Net Revenue Retention (`/saas nrr`)
NRR and GRR calculation with tier benchmarking. >100% means growing from existing customers. >120% is top quartile. >130% is elite (Snowflake, Twilio territory).

### 5. Cohort Analysis (`/saas cohort`)
Monthly cohort retention curves, revenue retention by cohort, activation rates, and expansion patterns. Outputs cohort heatmap data for visualization.

### 6. Unit Economics (`/saas unit-economics`)
ARPU, ARPPU, gross margin, contribution margin, customer acquisition efficiency. Includes Rule of 40 calculation (growth rate + profit margin > 40%).

### 7. SaaS Benchmarks (`/saas benchmarks`)
Stage-specific benchmarks: Seed (ARR <$1M), Series A ($1-5M), Series B ($5-20M), Growth ($20M+). Covers growth rate, burn multiple, magic number, churn, NRR, and more.

### 8. Revenue Forecast (`/saas forecast`)
Three forecasting methodologies: bottoms-up (pipeline x conversion), tops-down (TAM x capture rate), and hybrid. Scenario modeling with base, bull, and bear cases.

### 9. Dashboard Report (`/saas report`)
Generate a complete SaaS metrics dashboard report with all key metrics, trends, benchmarks, and actionable recommendations.

---

## Python Scripts

| Script | Purpose |
|---|---|
| `scripts/mrr_calculator.py` | MRR waterfall calculations with real formulas |
| `scripts/churn_analyzer.py` | Churn rate analysis across multiple dimensions |
| `scripts/ltv_cac_calculator.py` | LTV, CAC, and payback period computations |

---

## Agents

| Agent | Purpose |
|---|---|
| `agents/metrics-analyst.md` | Analyzes raw data and calculates all SaaS metrics |
| `agents/benchmark-advisor.md` | Compares metrics against industry benchmarks |
| `agents/forecast-modeler.md` | Builds revenue forecasts with scenario analysis |

---

## Documentation

| Doc | Contents |
|---|---|
| `docs/FORMULAS.md` | Complete formula reference for all SaaS metrics |
| `docs/GLOSSARY.md` | SaaS metrics glossary (50+ terms) |
| `docs/BENCHMARKS.md` | Industry benchmark data by stage and vertical |
| `docs/EXAMPLES.md` | Worked examples with sample datasets |

---

## Project Structure

```
saas-metrics-claude/
  saas/                    # Core skill namespace
    SKILL.md               # Root skill definition
  skills/
    saas-mrr/SKILL.md
    saas-churn/SKILL.md
    saas-ltv-cac/SKILL.md
    saas-nrr/SKILL.md
    saas-cohort/SKILL.md
    saas-unit-economics/SKILL.md
    saas-benchmarks/SKILL.md
    saas-forecast/SKILL.md
    saas-report/SKILL.md
  agents/
    metrics-analyst.md
    benchmark-advisor.md
    forecast-modeler.md
  scripts/
    mrr_calculator.py
    churn_analyzer.py
    ltv_cac_calculator.py
  docs/
    FORMULAS.md
    GLOSSARY.md
    BENCHMARKS.md
    EXAMPLES.md
  assets/
    sample-data.json
  install.sh
  LICENSE
  README.md
  .clauderc
```

---

## Author

**Shivendra Rawat** ([@0-shiv](https://github.com/0-shiv))

Built with Claude Code. Every formula validated against industry-standard SaaS accounting practices.

---

## License

MIT License - see [LICENSE](LICENSE) for details.
