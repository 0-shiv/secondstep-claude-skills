# Changelog

All notable changes to Smart Bidding Claude will be documented in this file.

## [1.0.0] - 2026-03-15

### Added
- Main bidding orchestrator (`bidding/SKILL.md`) with command routing
- Bidding Health Score (0-100) across 6 dimensions: Strategy Fit, Target Accuracy, Learning Stability, Conversion Volume, Auction Position, Adjustment Hygiene
- 9 specialized sub-skills: strategy audit, tCPA analysis, tROAS analysis, max conversions, portfolio bidding, learning phase detection, auction insights, bid adjustments, full report
- 3 parallel subagents: strategy agent, performance agent, competitive agent
- Bid Strategy Decision Framework (tCPA, tROAS, Max Conv, Max Conv Value, Manual CPC, eCPC migration, Portfolio)
- Python analysis scripts: `bid_analyzer.py`, `learning_phase_detector.py`, `auction_insights_parser.py`
- Install and uninstall scripts
- Full documentation: installation guide, command reference, architecture overview, troubleshooting
