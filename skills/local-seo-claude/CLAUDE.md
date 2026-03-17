# local-seo-claude — Architecture Overview

## What This Is

A Claude Code skill that provides comprehensive local SEO auditing for businesses. It evaluates Google Business Profile completeness, NAP consistency, reviews, citations, schema markup, local content, and geo-targeting setup.

## Architecture

```
local-seo-claude/
  local/SKILL.md              # Main orchestrator — routes /local commands
  skills/                     # Sub-skills (one per audit component)
    local-gbp-audit/          # GBP completeness (25 pts)
    local-nap-consistency/    # NAP consistency (20 pts)
    local-reviews/            # Review analysis (20 pts)
    local-citations/          # Citation audit (15 pts)
    local-schema/             # Schema validation (10 pts)
    local-content/            # Content strategy (10 pts)
    local-geo-targeting/      # Geo-targeting audit (scored separately)
    local-report/             # Report generation
  agents/                     # Agent personas for autonomous audits
    local-presence.md         # GBP + NAP + Citations specialist
    local-reputation.md       # Reviews + Content + Schema specialist
  scripts/                    # Python automation
    local_seo_scorer.py       # Scoring engine (all components)
    nap_checker.py            # Website NAP extraction + validation
  docs/                       # Reference documentation
    INSTALLATION.md
    COMMANDS.md
    SCORING.md
```

## Command Routing

The main skill at `local/SKILL.md` receives all `/local` commands and delegates:

| Command | Delegates To |
|---------|-------------|
| `/local audit` | Runs all sub-skills sequentially |
| `/local gbp` | `skills/local-gbp-audit/SKILL.md` |
| `/local nap` | `skills/local-nap-consistency/SKILL.md` |
| `/local reviews` | `skills/local-reviews/SKILL.md` |
| `/local citations` | `skills/local-citations/SKILL.md` |
| `/local schema` | `skills/local-schema/SKILL.md` |
| `/local content` | `skills/local-content/SKILL.md` |
| `/local geo` | `skills/local-geo-targeting/SKILL.md` |
| `/local report` | `skills/local-report/SKILL.md` |

## Scoring System

- Total: 100 points across 6 components
- Each sub-skill defines its own scoring criteria
- `scripts/local_seo_scorer.py` aggregates all scores
- Grades: A+ (95-100) to F (below 50)

## Agents

Two specialist agents split the audit surface:
- **local-presence** handles GBP, NAP, and citations (foundational presence)
- **local-reputation** handles reviews, content, and schema (trust and authority)

## Key Design Decisions

1. **Each sub-skill is self-contained** — can be run independently or as part of a full audit
2. **Scoring is additive, not multiplicative** — a perfect score in one area cannot compensate for zero in another
3. **Geo-targeting is scored separately** — it relates to paid ads, not organic local SEO, so it does not feed into the 0-100 organic score
4. **Output format is consistent** — every sub-skill uses the same PASS/FAIL/WARN pattern with priority actions
