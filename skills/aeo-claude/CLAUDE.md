# AEO Claude

AI Engine Optimization skill for Claude Code. Optimizes content to be cited by ChatGPT, Perplexity, Gemini, and Claude.

## Architecture

- `aeo/SKILL.md` -- Main orchestrator, routes all `/aeo` commands
- `skills/aeo-*/SKILL.md` -- 9 specialized sub-skills (citability, crawlers, llmstxt, brand-mentions, entity-recognition, content-structure, faq-optimization, knowledge-graph, report)
- `agents/*.md` -- Subagents for parallel audit execution
- `scripts/*.py` -- Python utilities for standalone analysis
- `templates/*.md` -- Report and output templates
- `docs/*.md` -- Reference documentation on AEO concepts

## Commands

| Command | Sub-Skill |
|---------|-----------|
| `/aeo audit` | Full audit across all 7 dimensions |
| `/aeo citability` | Content citability scoring |
| `/aeo crawlers` | AI crawler access checks |
| `/aeo llmstxt` | Generate llms.txt file |
| `/aeo brands` | Brand mention scanning |
| `/aeo entity` | Entity recognition optimization |
| `/aeo structure` | Content structure analysis |
| `/aeo faq` | FAQ optimization for AI citation |
| `/aeo knowledge` | Knowledge Graph positioning |
| `/aeo report` | Full audit report generation |

## Development Rules

- Keep SKILL.md files under 500 lines
- Use kebab-case for directory names
- Agents run via Task tool with `context: fork`
- All output files go to current working directory
- AEO Visibility Score is a 0-100 composite across 7 weighted dimensions
- Citability (25%), Brand Authority (20%), Content Structure (20%), Technical Access (15%), Entity Recognition (10%), Knowledge Graph (10%)
- Python scripts must work standalone (no Claude Code dependency)
- Templates use markdown with placeholder tokens (e.g., `{{SCORE}}`)
