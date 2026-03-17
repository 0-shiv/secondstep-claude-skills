# AB Testing Claude

A/B testing skill pack for Claude Code — statistical rigor for experiment design, sample sizing, and results analysis.

## Architecture

- `abtest/SKILL.md` — Main orchestrator, routes all `/abtest` commands
- `skills/ab-*/SKILL.md` — 8 specialized sub-skills (hypothesis, sample-size, design, analyze, bayesian, multivariate, segment, report)
- `agents/*.md` — 3 subagents (test-designer, statistical-analyzer, results-interpreter)
- `scripts/*.py` — Python statistical calculators (sample size, frequentist analysis, Bayesian analysis)

## Commands

| Command | Sub-Skill |
|---------|-----------|
| `/abtest hypothesis` | Formulate SMART hypotheses with ICE scoring |
| `/abtest sample-size` | Calculate required sample sizes |
| `/abtest design` | Design test architecture |
| `/abtest analyze` | Frequentist statistical analysis |
| `/abtest bayesian` | Bayesian analysis with beta distributions |
| `/abtest multivariate` | Multivariate test design and analysis |
| `/abtest segment` | Post-hoc segmentation analysis |
| `/abtest report` | Generate comprehensive test reports |

## Dependencies

- Python 3.8+
- scipy, numpy, matplotlib (via `requirements.txt`)

## Development Rules

- Keep SKILL.md files focused and under 500 lines
- Use kebab-case for directory names (e.g., `ab-sample-size`)
- Agents run via Task tool with `context: fork`
- All statistical formulas must cite their source
- Python scripts must handle missing scipy/numpy gracefully with clear error messages
- All output files go to current working directory
