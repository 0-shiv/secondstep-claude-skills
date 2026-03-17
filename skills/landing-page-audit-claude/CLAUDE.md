# Landing Page CRO Audit — Claude Code Skill

Comprehensive landing page CRO (Conversion Rate Optimization) audit skill for Claude Code. 100+ checks across 8 weighted dimensions, purpose-built for paid advertising professionals.

## Architecture

- `lp-audit/SKILL.md` — Main orchestrator, routes all `/lp` commands
- `skills/lp-*/SKILL.md` — 10 specialized sub-skills (one per audit dimension + report)
- `agents/*.md` — 4 parallel subagents (page-fetcher, competitor-scanner, ab-test-designer, fix-prioritizer)
- `scripts/*.py` — Python utilities (PageSpeed API, message match scoring, report generation)
- `templates/` — HTML/Markdown report and presentation templates
- `docs/` — CRO reference documentation and benchmarks

## Commands

| Command | Sub-Skill |
|---------|-----------|
| `/lp audit` | Full 100+ point CRO audit across all 8 dimensions |
| `/lp message-match` | Ad-to-page headline alignment scoring (0-100) |
| `/lp speed` | Core Web Vitals + performance audit |
| `/lp mobile` | Mobile responsiveness + usability audit |
| `/lp form` | Form field analysis + completion optimization |
| `/lp cta` | CTA visibility, copy, placement scoring |
| `/lp trust` | Trust signals inventory + gap analysis |
| `/lp fold` | Above-the-fold hero section analysis |
| `/lp copy` | Landing page copy effectiveness audit |
| `/lp visual` | Visual hierarchy + eye flow analysis |
| `/lp report` | Generate full CRO audit report with scores |

## Scoring Dimensions (Weighted)

| Dimension | Weight |
|-----------|--------|
| Message Match | 15% |
| Page Speed | 15% |
| Mobile Experience | 15% |
| CTA Effectiveness | 15% |
| Form Optimization | 10% |
| Trust Signals | 10% |
| Above-the-Fold | 10% |
| Copy Quality | 10% |

## Development Rules

- Keep SKILL.md files under 500 lines
- Use kebab-case for directory names (e.g., `lp-message-match`)
- Agents run via Task tool with `context: fork`
- All output files go to current working directory
- Every recommendation must be actionable with specific before/after examples
- Always quantify expected conversion impact using benchmark data
- Frame major changes as A/B test hypotheses, not mandates
- Score every dimension on a 0-100 scale

## Testing

Test commands locally by running Claude Code and invoking `/lp audit <url>` with a known landing page URL. Verify all 8 dimension scores appear and the composite score calculates correctly.

## Dependencies

- Python 3.8+ (for scripts)
- Google PageSpeed Insights API key (optional, for automated speed checks)
