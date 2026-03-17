# CLAUDE.md — Email Marketing Audit & Optimization Skill

## Architecture

This is a Claude Code skill that turns Claude into a senior email marketing consultant. It performs 120+ checks across deliverability, sequences, segmentation, and automation.

### Directory Layout

```
email-marketing-claude/
├── email/SKILL.md              # Main skill — command routing & fundamentals
├── skills/                     # 10 sub-skills, one per audit dimension
│   ├── email-deliverability/   # SPF, DKIM, DMARC, reputation
│   ├── email-subject-lines/    # Subject line scoring & spam triggers
│   ├── email-sequences/        # Welcome, nurture, cart, win-back
│   ├── email-segmentation/     # RFM, behavioral, lifecycle
│   ├── email-ab-testing/       # Sample size, significance, winner criteria
│   ├── email-templates/        # Responsive, dark mode, accessibility
│   ├── email-automation/       # Triggers, workflows, branching logic
│   ├── email-analytics/        # Open rate, CTOR, RPE, cohort analysis
│   ├── email-compliance/       # CAN-SPAM, GDPR, CCPA
│   └── email-report/           # Comprehensive audit report generation
├── agents/                     # 4 specialized agents
│   ├── deliverability-agent.md
│   ├── sequence-optimizer-agent.md
│   ├── segmentation-agent.md
│   └── compliance-agent.md
├── scripts/                    # Python utilities
│   ├── dns_checker.py          # SPF/DKIM/DMARC DNS validation
│   ├── subject_line_scorer.py  # Subject line analysis & scoring
│   └── email_health_calculator.py
├── templates/                  # Markdown report templates
├── docs/                       # Reference docs (benchmarks, spam words)
├── install.sh                  # Copies skill files to ~/.claude/skills/
└── uninstall.sh                # Removes installed skill files
```

### How It Works

1. User invokes `/email <command>` in Claude Code.
2. `email/SKILL.md` routes to the matching sub-skill in `skills/`.
3. Sub-skills contain audit criteria, scoring rubrics, and industry benchmarks.
4. Python scripts in `scripts/` handle DNS lookups and subject line analysis.
5. Agents in `agents/` provide deeper autonomous analysis for specific domains.
6. The Email Health Score (0-100) aggregates 10 weighted dimensions.

## Commands

| Command | Description |
|---------|-------------|
| `/email audit` | Full audit across all 10 dimensions |
| `/email deliverability` | SPF, DKIM, DMARC + sender reputation |
| `/email subjects` | Subject line scoring & spam trigger detection |
| `/email sequences` | Welcome, nurture, cart, win-back sequence audit |
| `/email segments` | RFM analysis & behavioral segmentation |
| `/email test` | A/B testing framework & statistical rigor |
| `/email templates` | HTML email responsive/accessibility audit |
| `/email automation` | Trigger mapping & workflow review |
| `/email analytics` | Metrics deep dive (open rate, CTOR, RPE) |
| `/email compliance` | CAN-SPAM, GDPR, CCPA compliance check |
| `/email report` | Generate scored audit report with action items |

## Scripts

| Script | Usage | Dependencies |
|--------|-------|-------------|
| `dns_checker.py` | `python3 dns_checker.py example.com` | `dnspython` |
| `subject_line_scorer.py` | `python3 subject_line_scorer.py "Subject"` | stdlib only |

Both scripts support `--json` flag for machine-readable output.

## Dev Rules

- All skill files are Markdown (SKILL.md) — no code in skill definitions.
- Python scripts must degrade gracefully when optional packages are missing.
- Scripts must support both human-readable and `--json` output modes.
- Industry benchmarks live in `email/SKILL.md` as the single source of truth.
- Each sub-skill scores its dimension 0-100; weights are defined in the main SKILL.md.
- Never hardcode API keys or credentials in any file.
- Keep templates in `templates/` as standalone Markdown files.
- Test scripts with: `python3 scripts/dns_checker.py example.com --json`
- Test subject scorer with: `python3 scripts/subject_line_scorer.py "Test subject" --json`
