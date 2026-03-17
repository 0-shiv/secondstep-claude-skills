# Smart Bidding Claude

Google Ads Smart Bidding audit and optimization skill for Claude Code.

## Architecture

- `bidding/SKILL.md` -- Main orchestrator, routes all `/bid` commands
- `skills/bid-*/SKILL.md` -- 9 specialized sub-skills (strategy audit, tCPA, tROAS, max conversions, portfolio, learning phase, auction insights, adjustments, report)
- `agents/bid-*.md` -- 3 parallel subagents (strategy, performance, competitive)
- `scripts/*.py` -- Python utilities for bid analysis and data parsing

## Commands

| Command | Sub-Skill |
|---------|-----------|
| `/bid audit` | Full bidding health audit across all dimensions |
| `/bid strategy` | Strategy fit analysis per campaign |
| `/bid tcpa` | Target CPA deep dive |
| `/bid troas` | Target ROAS deep dive |
| `/bid max-conv` | Max Conversions / Max Conv Value analysis |
| `/bid portfolio` | Portfolio bidding analysis |
| `/bid learning` | Learning phase detection & recommendations |
| `/bid auction` | Auction Insights competitive analysis |
| `/bid adjustments` | Bid adjustment conflict detection |
| `/bid report` | Generate full bidding audit report |

## Development Rules

- Keep SKILL.md files under 500 lines
- Use kebab-case for directory names
- Agents run via Task tool with `context: fork`
- All output files go to current working directory
- Never recommend changing bid strategy and target simultaneously
- Always account for learning phase (2-week budget per change)
- Test with sample CSV data in `scripts/` before modifying analysis logic
