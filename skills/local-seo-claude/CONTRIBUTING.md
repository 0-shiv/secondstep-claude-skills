# Contributing to local-seo-claude

Thank you for your interest in contributing. This guide explains how to add new sub-skills, improve scoring criteria, or fix issues.

## How to Contribute

### Reporting Issues

Open an issue on GitHub with:
- The command you ran
- What you expected
- What actually happened
- Business type/industry (if relevant)

### Adding a New Sub-Skill

1. Create a new directory: `skills/local-<name>/SKILL.md`
2. Follow the existing sub-skill format:
   - Description section explaining what is audited and why
   - Command section with usage examples
   - Scoring table with point allocations
   - Output format section with example output
   - Common issues section
   - Author attribution
3. Register the sub-skill in `local/SKILL.md` under the Commands section
4. Update `docs/COMMANDS.md` with the new command
5. If adding points, update the weights in `docs/SCORING.md` and `scripts/local_seo_scorer.py`

### Updating Scoring Criteria

- Scoring changes should be backed by industry data or ranking factor studies
- Update all three locations: the sub-skill SKILL.md, `docs/SCORING.md`, and `scripts/local_seo_scorer.py`
- Add a CHANGELOG entry

### Improving Best Practices

Local SEO best practices evolve. When updating recommendations:
- Cite sources (Google documentation, industry studies, ranking factor surveys)
- Note the date the recommendation was verified
- If a recommendation is industry-specific, note which industries it applies to

## Style Guide

### SKILL.md Files

- Use ATX headers (`#`, `##`, `###`)
- Use tables for scoring criteria
- Use code blocks for output format examples
- Include "Common Issues" or "Common Mistakes" section
- End with Author section
- Target 100-200 lines per sub-skill

### Python Scripts

- Use type hints
- Use dataclasses for data structures
- Include docstrings with usage examples
- Support both CLI and library usage
- Handle missing dependencies gracefully

### Commit Messages

- `feat: add local-reviews sub-skill`
- `fix: correct GBP photo scoring threshold`
- `docs: update geo-targeting best practices`
- `refactor: simplify scoring engine`

## Pull Request Process

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/new-sub-skill`
3. Make your changes
4. Test by running the relevant `/local` commands
5. Update CHANGELOG.md
6. Submit a pull request with a clear description

## Code of Conduct

Be respectful, constructive, and focused on improving the tool for everyone.
