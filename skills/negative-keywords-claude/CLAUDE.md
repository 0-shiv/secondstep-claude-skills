# CLAUDE.md — Negative Keywords Claude Skill

## Overview
This is a Claude Code skill for Google Ads negative keyword intelligence. It provides search term mining, N-gram analysis, conflict detection, pre-built industry lists, cross-campaign strategy, match type selection, waste calculation, and audit reporting.

## Skill Entry Point
The main skill file is at `negatives/SKILL.md`. It routes `/negatives` commands to the appropriate sub-skill.

## Commands
- `/negatives mine` — Search term mining and classification
- `/negatives ngram` — N-gram pattern extraction
- `/negatives conflicts` — Negative-positive conflict detection
- `/negatives lists` — Pre-built industry negative lists
- `/negatives cross-campaign` — Cross-campaign negative strategy
- `/negatives match-types` — Match type decision engine
- `/negatives waste` — Budget waste calculator
- `/negatives report` — Full audit report

## Architecture
- 3 agents (mining, analysis, audit) orchestrate the workflow
- 8 sub-skills provide specialized capabilities
- 3 Python scripts handle heavy computation (ngram_analyzer.py, conflict_detector.py, waste_calculator.py)
- 7 pre-built negative keyword list files in `lists/`

## Key Conventions
- Negative match types: broad (no punctuation), phrase ("quotes"), exact ([brackets])
- Waste Score: 0-100 scale, higher = more waste
- Coverage Score: 0-100 scale, higher = better coverage
- Confidence levels: HIGH, MEDIUM, LOW
- All dollar amounts are monthly unless specified

## Python Scripts
Scripts require Python 3.8+ and pandas. Run from the `scripts/` directory:
```bash
python scripts/ngram_analyzer.py path/to/search-terms.csv
python scripts/conflict_detector.py path/to/keywords.csv path/to/negatives.csv
python scripts/waste_calculator.py path/to/search-terms.csv --competitors "brand1" "brand2"
```

## File Organization
- `negatives/SKILL.md` — Main router
- `skills/neg-*/SKILL.md` — Sub-skill definitions
- `agents/*.md` — Agent role definitions
- `scripts/*.py` — Python computation scripts
- `lists/*.txt` — Pre-built negative keyword lists
- `templates/*.csv|md` — Report and data templates
- `docs/*.md` — Reference documentation
