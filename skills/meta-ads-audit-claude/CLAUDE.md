# Meta Ads Audit Claude

150+ point Meta (Facebook/Instagram) Ads audit skill for Claude Code.

## Architecture

- `meta-audit/SKILL.md` — Main orchestrator, routes all `/meta` commands
- `skills/meta-*/SKILL.md` — 9 specialized sub-skills (pixel, capi, creative, audiences, budget, advantage+, ad copy, placements, report)
- `agents/*.md` — 5 parallel subagents (tracking, creative, audience, budget, reporting)
- `scripts/*.py` — Python utilities for data parsing, validation, and scoring

## Commands

| Command | Sub-Skill |
|---------|-----------|
| `/meta audit` | Full 150+ point audit with parallel agents |
| `/meta pixel` | Pixel & event tracking validation |
| `/meta capi` | Conversions API & EMQ scoring |
| `/meta creative` | Creative fatigue & format diversity |
| `/meta audiences` | Audience overlap & exclusion strategy |
| `/meta budget` | CBO/ABO analysis & learning phase health |
| `/meta advantage` | Advantage+ Shopping/App configuration |
| `/meta copy` | Ad copy quality & CTA scoring |
| `/meta placements` | Placement performance analysis |
| `/meta report` | Generate branded audit report |

## Development Rules

- Keep SKILL.md files under 500 lines
- Use kebab-case for directory names
- Agents run via Task tool with `context: fork`
- All output files go to current working directory
- Health score uses weighted composite across 7 dimensions (0-100 scale)
