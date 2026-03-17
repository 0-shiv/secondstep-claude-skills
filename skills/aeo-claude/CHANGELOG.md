# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-03-15

### Added

- Main AEO skill orchestrator (`aeo/SKILL.md`) with 10 slash commands
- 9 sub-skills: citability, crawlers, llmstxt, brand-mentions, entity-recognition, content-structure, faq-optimization, knowledge-graph, report
- AEO Visibility Score (0-100) composite metric across 7 weighted dimensions
- Citability agent for parallel audit execution
- Python scripts: `citability_scorer.py`, `crawler_checker.py`, `llmstxt_generator.py`, `brand_mention_scanner.py`
- Report templates: audit, citability, crawler, brand-mentions, llms.txt
- Reference documentation: AEO fundamentals, citability science, crawler landscape, entity optimization, content structure playbook
- Install and uninstall scripts
- MIT License
