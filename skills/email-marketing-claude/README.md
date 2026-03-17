# Email Marketing Audit & Optimization Skill for Claude Code

> **Email still delivers 36:1 ROI — but only if your emails actually reach the inbox. 120+ checks across deliverability, sequences, segmentation & automation.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blue)](https://claude.ai/claude-code)

---

## The Problem

| Stat | Reality |
|------|---------|
| Average email ROI | **$36 per $1 spent** |
| Marketing emails never opened | **45%** |
| Emails landing in spam | **21%** |

Most email marketers are leaving money on the table — bad deliverability, weak subject lines, no segmentation, broken automations. This skill turns Claude Code into a senior email marketing consultant who audits everything and tells you exactly what to fix.

---

## Commands

| Command | What It Does |
|---------|-------------|
| `/email audit` | Full email marketing audit — deliverability, sequences, segmentation, templates, compliance |
| `/email deliverability` | SPF, DKIM, DMARC validation + sender reputation + blacklist check |
| `/email subjects` | Subject line analysis, formulas, spam trigger detection, A/B recommendations |
| `/email sequences` | Audit welcome, nurture, abandoned cart, win-back, and onboarding sequences |
| `/email segments` | RFM analysis, behavioral segmentation, engagement scoring |
| `/email test` | A/B testing framework — sample size, significance, winner criteria |
| `/email templates` | HTML email audit — responsive, dark mode, accessibility, CTA |
| `/email automation` | Trigger mapping, workflow audit, branching logic review |
| `/email analytics` | Metrics deep dive — open rate, CTOR, RPE, cohort analysis |
| `/email compliance` | CAN-SPAM, GDPR, CCPA, consent management audit |
| `/email report` | Generate comprehensive email audit report with scores and action items |

---

## Email Health Score (0-100)

The skill generates an **Email Health Score** across 10 dimensions:

| Dimension | Weight | What's Measured |
|-----------|--------|----------------|
| Deliverability | 20% | SPF, DKIM, DMARC, reputation, bounces, spam complaints |
| Subject Lines | 10% | Open rates vs benchmarks, spam triggers, personalization |
| Sequences | 15% | Coverage (welcome, nurture, cart, win-back), timing, CTAs |
| Segmentation | 10% | RFM depth, behavioral segments, lifecycle stages |
| A/B Testing | 5% | Test frequency, statistical rigor, implementation |
| Templates | 10% | Responsive, dark mode, accessibility, image:text ratio |
| Automation | 10% | Trigger coverage, branching logic, workflow completeness |
| Analytics | 5% | Tracking setup, attribution, reporting cadence |
| Compliance | 10% | Legal requirements, consent management, unsubscribe |
| List Health | 5% | Growth rate, churn, engagement distribution |

**Scoring:**
- **90-100** — Elite. Top 5% of email programs.
- **70-89** — Strong. Minor optimizations needed.
- **50-69** — Average. Significant revenue being left on the table.
- **30-49** — Below average. Major fixes required.
- **0-29** — Critical. Emails are likely hurting your brand.

---

## Industry Benchmarks

| Industry | Open Rate | Click Rate | Bounce Rate | Unsub Rate |
|----------|-----------|------------|-------------|------------|
| E-commerce | 15.68% | 2.01% | 0.19% | 0.27% |
| SaaS | 21.29% | 2.45% | 0.40% | 0.35% |
| Healthcare | 21.48% | 2.69% | 0.51% | 0.28% |
| Finance | 21.56% | 2.72% | 0.28% | 0.25% |
| Real Estate | 19.17% | 1.77% | 0.38% | 0.27% |
| Education | 23.42% | 2.90% | 0.31% | 0.21% |
| Agency | 18.56% | 1.89% | 0.45% | 0.35% |

---

## Installation

```bash
# Clone the repo
git clone https://github.com/0-shiv/email-marketing-claude.git

# Run the installer
cd email-marketing-claude
chmod +x install.sh
./install.sh
```

Or manually copy the skill files to your Claude Code configuration directory.

---

## Project Structure

```
email-marketing-claude/
├── README.md
├── LICENSE
├── install.sh
├── .claude/
│   └── settings.json
├── email/
│   └── SKILL.md                    # Main skill — command routing & fundamentals
├── skills/
│   ├── email-deliverability/SKILL.md
│   ├── email-subject-lines/SKILL.md
│   ├── email-sequences/SKILL.md
│   ├── email-segmentation/SKILL.md
│   ├── email-ab-testing/SKILL.md
│   ├── email-templates/SKILL.md
│   ├── email-automation/SKILL.md
│   ├── email-analytics/SKILL.md
│   ├── email-compliance/SKILL.md
│   └── email-report/SKILL.md
├── agents/
│   ├── deliverability-agent.md
│   ├── sequence-optimizer-agent.md
│   ├── segmentation-agent.md
│   └── compliance-agent.md
├── scripts/
│   ├── dns_checker.py
│   ├── subject_line_scorer.py
│   └── email_health_calculator.py
├── templates/
│   ├── audit-report.md
│   ├── deliverability-checklist.md
│   ├── sequence-mapping.md
│   ├── segmentation-matrix.md
│   └── ab-test-plan.md
├── docs/
│   ├── getting-started.md
│   ├── benchmarks.md
│   ├── spam-trigger-words.md
│   ├── subject-line-formulas.md
│   └── compliance-checklist.md
└── assets/
    └── .gitkeep
```

---

## Requirements

- Claude Code CLI
- Python 3.8+ (for scripts)
- `dnspython` package (for DNS checks)

---

## License

MIT License - Shivendra Rawat 2026

---

Built for the [Claude Code Skills](https://github.com/anthropics/claude-code) ecosystem.
