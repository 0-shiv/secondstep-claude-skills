# Contributing to SaaS Metrics Claude

Thank you for your interest in contributing. This guide covers the process for submitting changes.

## Getting Started

1. **Fork** the repository on GitHub.
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/<your-username>/saas-metrics-claude.git
   cd saas-metrics-claude
   ```
3. **Create a branch** for your change:
   ```bash
   git checkout -b feature/your-feature-name
   ```

## Development Workflow

1. Read `CLAUDE.md` for architecture and dev rules.
2. Make your changes. Follow the existing patterns in `skills/` and `scripts/`.
3. If adding a new sub-skill:
   - Create `skills/saas-<name>/SKILL.md`
   - Add the command to the routing table in `saas/SKILL.md`
   - Add the command to `README.md`
   - Update `CHANGELOG.md`
4. If modifying Python scripts:
   - Ensure compatibility with Python 3.8+
   - Install dependencies: `pip install -r requirements.txt`
   - Test your script: `python3 scripts/<script>.py`

## Testing

- Run all Python scripts to verify they execute without errors.
- Install locally with `./install.sh` and verify the skills load in Claude Code.
- Uninstall with `./uninstall.sh` to confirm clean removal.

## Submitting a Pull Request

1. **Commit** your changes with a clear message:
   ```bash
   git commit -m "Add <description of change>"
   ```
2. **Push** to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
3. **Open a Pull Request** against the `main` branch.
4. In your PR description, include:
   - What you changed and why
   - How you tested it
   - Any new dependencies added

## Code Style

- SKILL.md files: Use the existing format (Trigger, Inputs, Outputs, Formula, Benchmarks).
- Python: Follow PEP 8. Use type hints where practical.
- Shell scripts: Use `set -e`. Quote variables. Test on both macOS and Linux.

## Reporting Issues

Open an issue on GitHub with:
- A clear title describing the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version, Claude Code version)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
