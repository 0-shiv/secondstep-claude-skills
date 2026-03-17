# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2026-03-15

### Added
- Main orchestrator skill (`local/SKILL.md`) with 9 commands
- Sub-skill: `local-gbp-audit` — Google Business Profile completeness audit (25 pts)
- Sub-skill: `local-nap-consistency` — NAP consistency checker (20 pts)
- Sub-skill: `local-reviews` — Review profile analysis with sentiment and competitive benchmarks (20 pts)
- Sub-skill: `local-citations` — Structured and unstructured citation audit (15 pts)
- Sub-skill: `local-schema` — LocalBusiness JSON-LD schema validation (10 pts)
- Sub-skill: `local-content` — Location pages, service area pages, and local blog evaluation (10 pts)
- Sub-skill: `local-geo-targeting` — Google Ads geo-targeting and local keyword audit
- Sub-skill: `local-report` — Comprehensive client-ready report generation
- Agent: `local-presence` — GBP, NAP, and citations specialist
- Agent: `local-reputation` — Reviews, content, and schema specialist
- Script: `local_seo_scorer.py` — Python scoring engine with component aggregation
- Script: `nap_checker.py` — Website NAP extraction and consistency validation
- Documentation: INSTALLATION.md, COMMANDS.md, SCORING.md
- Installer (`install.sh`) and uninstaller (`uninstall.sh`)
- Scoring system: 0-100 scale with A+ to F grading
- Industry-specific benchmarks for reviews, citations, and directories
- USPS address standardization rules for NAP normalization
- Competitive benchmarking support across all review and citation checks
