# Contributing to AB Testing Claude

Thanks for your interest in contributing!

## How to Contribute

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Test the skill in Claude Code
5. Submit a pull request

## Guidelines

- Keep SKILL.md files focused and under 500 lines
- Include real statistical formulas and cite sources
- Test all commands before submitting
- Follow existing naming conventions (kebab-case directories, `ab-` prefix)
- Python scripts must handle missing dependencies gracefully
- Add yourself to contributors in your PR

## Adding a New Sub-Skill

1. Create `skills/ab-your-skill/SKILL.md`
2. Add the command to the routing table in `abtest/SKILL.md`
3. Update the README command table
4. Test the full flow end to end

## Reporting Issues

Open an issue on GitHub with:
- Command that failed
- Expected behavior
- Actual behavior
- Any error messages

## Code of Conduct

Be respectful, constructive, and helpful. We're all here to make experimentation better.
