# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2026-03-15

### Added

- Main skill router (`email/SKILL.md`) with command routing for 11 `/email` commands.
- 10 sub-skills covering deliverability, subject lines, sequences, segmentation, A/B testing, templates, automation, analytics, compliance, and report generation.
- Email Health Score system (0-100) with 10 weighted dimensions.
- Industry benchmarks for 10 verticals (e-commerce, SaaS, healthcare, finance, real estate, education, agency, nonprofit, media, travel).
- `dns_checker.py` script for SPF, DKIM, and DMARC validation with JSON output.
- `subject_line_scorer.py` script with spam trigger detection, length analysis, formatting checks, personalization detection, and mobile friendliness scoring.
- 4 specialized agents: deliverability, sequence optimizer, segmentation, and compliance.
- Markdown report templates for audits, deliverability checklists, sequence mapping, segmentation matrices, and A/B test plans.
- Reference docs for benchmarks, spam trigger words, subject line formulas, and compliance checklists.
- `install.sh` installer that copies skill files to `~/.claude/skills/` and installs Python dependencies.
- `uninstall.sh` to cleanly remove installed skill files.
