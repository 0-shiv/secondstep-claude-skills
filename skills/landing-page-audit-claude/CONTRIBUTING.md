# Contributing to Landing Page Audit Claude

Thanks for your interest in contributing!

## How to Contribute

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes
4. Test the skill in Claude Code
5. Submit a pull request

## Guidelines

- Keep SKILL.md files focused and under 500 lines
- Include real CRO benchmarks and conversion rate data with sources
- Test all `/lp` commands before submitting
- Follow existing naming conventions (kebab-case directories, e.g., `lp-message-match`)
- Score dimensions on a 0-100 scale consistent with the scoring matrix
- Every recommendation must be actionable (specific before/after, not vague advice)
- Frame major changes as A/B test hypotheses
- Add yourself to contributors in your PR

## Adding a New Sub-Skill

1. Create a directory under `skills/` with the `lp-` prefix (e.g., `skills/lp-new-dimension/`)
2. Add a `SKILL.md` file following the existing sub-skill format
3. Register the command in `lp-audit/SKILL.md` command routing table
4. Update the scoring matrix if adding a new weighted dimension
5. Update `README.md` and `CLAUDE.md` with the new command

## Adding an Agent

1. Create a markdown file under `agents/` (e.g., `agents/new-agent.md`)
2. Define the agent's role, inputs, outputs, and orchestration instructions
3. Reference the agent in `lp-audit/SKILL.md` orchestration flow

## Reporting Issues

Open an issue on GitHub with:
- Command that failed (e.g., `/lp speed https://example.com`)
- Expected behavior
- Actual behavior
- Any error messages

## Code of Conduct

Be respectful, constructive, and helpful. We're all here to maximize landing page conversions.
