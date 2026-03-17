# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2026-03-13

### Added

- Initial release of Google Ads Audit skill for Claude Code
- Five specialized audit agents:
  - Campaign Health (structure, settings, geo, schedules, devices)
  - Keyword Intelligence (QS, match types, search terms, cannibalization, negatives)
  - Conversion Pipeline (tags, attribution, Enhanced Conversions, values)
  - Creative Quality (RSA copy, extensions, landing pages, testing velocity)
  - Budget Efficiency (pacing, bidding, impression share, wasted spend, CPA/ROAS)
- Python data processing pipeline:
  - CSV export parser with Google Ads column normalization
  - Quality Score analyzer with CPC impact estimation
  - Wasted spend calculator across 5 waste categories
  - Keyword conflict detector (duplicates, cannibalization, negative conflicts)
  - PDF/Markdown report generator with charts and branded styling
- Weighted scoring system (0-100) with letter grades (A+ to F)
- Automated installer and uninstaller scripts
- Markdown report templates (full audit, executive summary, action plan)
- Comprehensive documentation (installation, commands, architecture, scoring, troubleshooting)
