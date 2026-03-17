# Contributing to Second Step Claude Skills

Thanks for your interest in contributing!

## How to Contribute

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Test the skill in Claude Code
5. Submit a pull request

## Adding a New Skill

1. Create a new directory under `skills/` using kebab-case: `skills/your-skill-name/`
2. Include at minimum: `README.md`, `SKILL.md` (or a subdirectory with it), `install.sh`, `uninstall.sh`, `LICENSE`
3. Follow the existing skill structure (sub-skills, agents, scripts, docs)
4. Add your skill to the main README.md table

## Guidelines

- Keep SKILL.md files focused and under 500 lines
- Include real industry benchmarks and best practices
- Test all commands before submitting
- Follow existing naming conventions (kebab-case directories)
- Use 0-100 scoring systems where applicable
- Add yourself to contributors in your PR

## Reporting Issues

Open an issue on GitHub with:
- Skill name and command that failed
- Expected behavior
- Actual behavior
- Any error messages

## Code of Conduct

Be respectful, constructive, and helpful. We're all here to make marketing better.
