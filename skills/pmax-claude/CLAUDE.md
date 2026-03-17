# PMax Claude

Performance Max campaign optimization skill for Claude Code.

## Architecture

- `pmax/SKILL.md` — Main orchestrator, routes all `/pmax` commands
- `skills/pmax-*/SKILL.md` — 8 specialized sub-skills
- `agents/pmax-*.md` — 4 parallel subagents
- `scripts/*.py` — Python utilities for data analysis

## Commands

| Command | Sub-Skill |
|---------|-----------|
| `/pmax audit` | Full audit with parallel agents |
| `/pmax assets` | Asset group completeness |
| `/pmax signals` | Audience signal quality |
| `/pmax urls` | URL expansion analysis |
| `/pmax cannibalize` | PMax vs Search overlap |
| `/pmax budget` | Budget split recommendation |
| `/pmax listings` | Product feed & listing groups |
| `/pmax creative` | Creative diversity scoring |
| `/pmax report` | Generate audit report |

## Development Rules

- Keep SKILL.md files under 500 lines
- Use kebab-case for directory names
- Agents run via Task tool with `context: fork`
- All output files go to current working directory
