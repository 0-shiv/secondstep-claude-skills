# Contributing to TikTok Ads Claude

Thanks for your interest in contributing to the TikTok Ads Claude skill!

## How to Contribute

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Test the skill in Claude Code
5. Submit a pull request

## Guidelines

### Skill Files
- Keep SKILL.md files focused and under 500 lines
- Always include YAML frontmatter with `name`, `description`, `allowed-tools`
- Use ATX-style headers (`#` not `===`)
- Include real TikTok Ads benchmarks and best practices
- Reference platform benchmarks from the main orchestrator

### Python Scripts
- Follow PEP 8 style
- Include type hints and docstrings
- Add tests for new functionality
- Keep dependencies minimal

### General
- Test all commands before submitting
- Follow existing naming conventions (kebab-case directories, e.g., `tt-campaign-audit`)
- Update CHANGELOG.md with your changes
- Update README.md if adding new commands

## Adding a New Sub-Skill

1. Create a new directory: `skills/tt-your-skill/`
2. Add `SKILL.md` with proper frontmatter
3. Update the routing table in `tiktok/SKILL.md`
4. Update `README.md` command table
5. Update `install.sh` verification list
6. Add entry to `CHANGELOG.md`

## Reporting Issues

Open an issue on GitHub with:
- Command that failed (e.g., `/tt audit`)
- Expected behavior
- Actual behavior
- Any error messages
- TikTok Ads Manager context (if relevant)

## Code of Conduct

Be respectful, constructive, and helpful. We are all here to make TikTok advertising better.
