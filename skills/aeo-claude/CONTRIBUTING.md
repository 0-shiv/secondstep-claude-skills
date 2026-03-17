# Contributing to AEO Claude

Thanks for your interest in contributing to AEO Claude. This guide covers everything you need to get started.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/aeo-claude.git`
3. Create a feature branch: `git checkout -b feature/your-feature`
4. Make your changes
5. Test your changes
6. Push and open a Pull Request

## Project Structure

- `aeo/SKILL.md` -- Main skill definition (orchestrator)
- `skills/aeo-*/SKILL.md` -- Sub-skills for individual AEO dimensions
- `agents/*.md` -- Subagent definitions for parallel execution
- `scripts/*.py` -- Standalone Python utilities
- `templates/*.md` -- Report and output templates
- `docs/*.md` -- Reference documentation

## Guidelines

### SKILL.md Files

- Keep under 500 lines
- Start with `# Skill Name` and `## Description`
- Include a `## Commands` section listing all slash commands
- Document input/output formats clearly

### Sub-Skills

- One sub-skill per directory under `skills/`
- Directory names use kebab-case: `aeo-citability`, `aeo-crawlers`
- Each sub-skill directory contains exactly one `SKILL.md`

### Python Scripts

- Must work standalone without Claude Code
- Include `--help` documentation via argparse
- Target Python 3.9+ compatibility
- Add dependencies to `requirements.txt`

### Agents

- One markdown file per agent under `agents/`
- Define clear scope and output format
- Agents run via Task tool with `context: fork`

## Code Style

- Markdown: ATX-style headers, fenced code blocks
- Python: Follow PEP 8, use type hints
- Shell: Use `set -euo pipefail`, quote variables

## Pull Request Process

1. Update `CHANGELOG.md` with your changes under an `## [Unreleased]` section
2. Ensure all scripts run without errors
3. Test any new slash commands in Claude Code
4. Keep PRs focused -- one feature or fix per PR
5. Write a clear description of what changed and why

## Reporting Issues

Open a GitHub issue with:
- Clear title describing the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version, Claude Code version)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
