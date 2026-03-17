# Contributing to Email Marketing Claude

Thanks for your interest in improving the Email Marketing Audit & Optimization Skill.

## Getting Started

1. **Fork** the repository on GitHub.
2. **Clone** your fork locally:
   ```bash
   git clone https://github.com/<your-username>/email-marketing-claude.git
   cd email-marketing-claude
   ```
3. **Create a branch** for your change:
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. **Install dependencies** for local testing:
   ```bash
   pip3 install -r requirements.txt
   ```

## Making Changes

### Skill Files (Markdown)

- Sub-skills live in `skills/<skill-name>/SKILL.md`.
- Each SKILL.md must include: audit criteria, scoring rubric (0-100), and actionable recommendations.
- Keep language direct and practitioner-focused. No fluff.

### Python Scripts

- Scripts live in `scripts/`.
- Must work with Python 3.8+.
- Degrade gracefully when optional packages (e.g., `dnspython`) are not installed.
- Support both human-readable and `--json` output.
- Follow PEP 8 style guidelines.

### Agents

- Agent definitions live in `agents/`.
- Each agent Markdown file defines the agent's role, capabilities, and instructions.

### Templates & Docs

- Report templates go in `templates/`.
- Reference documentation goes in `docs/`.

## Testing

Before submitting, verify:

1. **Scripts run without errors:**
   ```bash
   python3 scripts/dns_checker.py example.com --json
   python3 scripts/subject_line_scorer.py "Test subject line here" --json
   ```
2. **Install/uninstall cycle works:**
   ```bash
   ./install.sh
   ./uninstall.sh
   ```
3. **Markdown renders correctly** (no broken tables or links).

## Submitting a Pull Request

1. **Commit** your changes with a clear message:
   ```bash
   git commit -m "Add win-back sequence timing benchmarks"
   ```
2. **Push** to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
3. **Open a Pull Request** against the `main` branch.
4. In the PR description, explain:
   - What changed and why.
   - How you tested it.
   - Which skill/dimension is affected.

## Guidelines

- Keep PRs focused on a single change.
- Update `CHANGELOG.md` with a summary under an `[Unreleased]` section.
- Do not commit `.env` files, API keys, or credentials.
- Respect the existing scoring weights unless proposing a deliberate rebalance (explain in PR).

## Code of Conduct

Be respectful, constructive, and collaborative. We are all here to make email marketing better.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
