# CLAUDE.md — SaaS Metrics Claude

## Architecture

This is a **Claude Code skill** that provides 9 SaaS metric calculators accessible via `/saas <command>`. It follows the standard Claude Code skill structure: a root `SKILL.md` routes to sub-skills, each in its own directory under `skills/`.

```
saas/SKILL.md          → Root skill (command router)
skills/saas-*/SKILL.md → 9 sub-skills (mrr, churn, ltv-cac, nrr, cohort, unit-economics, benchmarks, forecast, report)
agents/*.md            → 3 specialized agents (metrics-analyst, benchmark-advisor, forecast-modeler)
scripts/*.py           → 3 Python calculators (mrr, churn, ltv-cac)
docs/*.md              → Reference docs (formulas, glossary, benchmarks, examples)
```

## Commands

| Command | Skill Directory | Description |
|---|---|---|
| `/saas mrr` | `skills/saas-mrr/` | MRR movements waterfall, ARR, growth rate |
| `/saas churn` | `skills/saas-churn/` | Customer & revenue churn with benchmarks |
| `/saas ltv-cac` | `skills/saas-ltv-cac/` | LTV:CAC ratio, payback period |
| `/saas nrr` | `skills/saas-nrr/` | Net & Gross Revenue Retention |
| `/saas cohort` | `skills/saas-cohort/` | Cohort retention curves & heatmaps |
| `/saas unit-economics` | `skills/saas-unit-economics/` | ARPU, margins, Rule of 40 |
| `/saas benchmarks` | `skills/saas-benchmarks/` | Stage-specific industry benchmarks |
| `/saas forecast` | `skills/saas-forecast/` | Revenue forecasting & scenarios |
| `/saas report` | `skills/saas-report/` | Full dashboard report |

## Installation

```bash
./install.sh    # Copies skills, agents, and scripts to ~/.claude/
./uninstall.sh  # Removes all installed files
```

Installed locations:
- Skills: `~/.claude/skills/saas*`
- Agents: `~/.claude/agents/`
- Scripts: `~/.claude/scripts/saas-metrics/`

## Dev Rules

- Every sub-skill MUST have a `SKILL.md` in its own directory under `skills/`.
- All formulas must match industry-standard SaaS accounting (see `docs/FORMULAS.md`).
- Python scripts require Python 3.8+ with pandas and numpy. Keep dependencies minimal.
- Benchmarks must cite the stage (Seed, Series A, Series B, Growth) and be sourced from recognized datasets (OpenView, Bessemer, KeyBanc).
- When adding a new sub-skill: add the directory under `skills/`, update the routing table in `saas/SKILL.md`, update `install.sh` (no changes needed if using wildcard copy), and add an entry to `README.md`.
- Test all Python scripts with `python3 scripts/<script>.py` before committing.
- Keep SKILL.md files focused: trigger, inputs, outputs, formula, benchmarks. No filler.
