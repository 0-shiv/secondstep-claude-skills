# Landing Page Audit for Claude Code

> Your ads are only as good as your landing pages. 100+ CRO checks to maximize every click you're paying for.

A comprehensive landing page CRO (Conversion Rate Optimization) audit skill for Claude Code, purpose-built for paid advertising professionals. Analyze any landing page across 8 dimensions and get actionable fixes that directly impact your ROAS.

---

## Why This Exists

The numbers don't lie:

| Stat | Source |
|------|--------|
| The **average landing page converts at 2.35%** | WordStream |
| The **top 10% of landing pages convert at 11.45%** | WordStream |
| A **1-second delay in page load = 7% fewer conversions** | Aberdeen Group |
| **53% of mobile users abandon pages** that take longer than 3 seconds to load | Google |
| **Increasing landing page speed by 1 second** can boost conversions by up to 27% | Portent |
| Pages with **a single CTA** convert 266% more than pages with multiple competing actions | Unbounce |

You're spending money on every click. A bad landing page burns that budget. This skill finds every leak.

---

## Commands

| Command | What It Does |
|---------|-------------|
| `/lp audit` | Full 100+ point CRO audit across all 8 dimensions |
| `/lp message-match` | Score ad-to-page headline alignment (0-100) |
| `/lp speed` | Core Web Vitals + performance audit |
| `/lp mobile` | Mobile responsiveness + usability audit |
| `/lp form` | Form field analysis + completion optimization |
| `/lp cta` | CTA visibility, copy, placement scoring |
| `/lp trust` | Trust signals inventory + gap analysis |
| `/lp fold` | Above-the-fold hero section analysis |
| `/lp copy` | Landing page copy effectiveness audit |
| `/lp visual` | Visual hierarchy + eye flow analysis |
| `/lp report` | Generate full CRO audit report with scores |

---

## Landing Page Score (0-100)

Every audit produces a composite Landing Page Score across 8 weighted dimensions:

```
LANDING PAGE SCORE BREAKDOWN
========================================
Message Match      (15%)  ██████████████░░  88/100
Page Speed         (15%)  ████████░░░░░░░░  52/100
Mobile Experience  (15%)  ██████████████░░  90/100
Form Optimization  (10%)  ██████████░░░░░░  65/100
CTA Effectiveness  (15%)  ████████████████  95/100
Trust Signals      (10%)  ████████████░░░░  78/100
Above-the-Fold     (10%)  ██████████████░░  85/100
Copy Quality       (10%)  ██████████░░░░░░  70/100
========================================
COMPOSITE SCORE:                  79/100
GRADE:                            B+
```

### Score Interpretation

| Score | Grade | Verdict |
|-------|-------|---------|
| 90-100 | A+ | Elite — you're in the top 10% |
| 80-89 | A/B+ | Strong — minor optimizations needed |
| 70-79 | B | Good foundation — clear improvement areas |
| 60-69 | C+ | Below average — significant fixes needed |
| 50-59 | C | Underperforming — major CRO overhaul required |
| Below 50 | D/F | Critical — you're burning ad spend |

---

## Industry Benchmarks

| Industry | Avg CVR | Top 10% CVR |
|----------|---------|-------------|
| E-commerce | 1.84% | 6.25% |
| B2B | 2.23% | 11.70% |
| Legal | 2.07% | 6.46% |
| Finance | 5.01% | 11.19% |
| Healthcare | 2.31% | 9.30% |
| Education | 2.60% | 5.13% |
| Real Estate | 2.47% | 11.73% |
| Travel & Hospitality | 2.18% | 11.60% |
| SaaS | 3.00% | 11.45% |
| Agency / Services | 2.33% | 9.80% |

---

## Installation

### From GitHub
```bash
git clone https://github.com/0-shiv/landing-page-audit-claude.git
```

### Add to Claude Code
Reference this skill in your Claude Code project by adding the path to your `.claude/settings.json`:

```json
{
  "skills": [
    "/path/to/landing-page-audit-claude/lp-audit/SKILL.md"
  ]
}
```

---

## Project Structure

```
landing-page-audit-claude/
├── README.md
├── CLAUDE.md
├── LICENSE
├── .gitignore
├── lp-audit/
│   └── SKILL.md              # Main orchestrator skill
├── skills/
│   ├── lp-message-match/
│   │   └── SKILL.md          # Ad-to-page alignment scoring
│   ├── lp-page-speed/
│   │   └── SKILL.md          # Core Web Vitals audit
│   ├── lp-mobile-audit/
│   │   └── SKILL.md          # Mobile responsiveness checks
│   ├── lp-form-analysis/
│   │   └── SKILL.md          # Form optimization audit
│   ├── lp-cta-scoring/
│   │   └── SKILL.md          # CTA effectiveness scoring
│   ├── lp-trust-signals/
│   │   └── SKILL.md          # Trust element inventory
│   ├── lp-above-fold/
│   │   └── SKILL.md          # Hero section analysis
│   ├── lp-copy-analysis/
│   │   └── SKILL.md          # Copy quality audit
│   ├── lp-visual-hierarchy/
│   │   └── SKILL.md          # Visual flow analysis
│   └── lp-report/
│       └── SKILL.md          # Report generation
├── agents/
│   ├── page-fetcher.md       # Page content extraction agent
│   ├── competitor-scanner.md  # Competitor LP comparison agent
│   ├── ab-test-designer.md   # A/B test hypothesis agent
│   └── fix-prioritizer.md    # Fix priority & impact agent
├── scripts/
│   ├── page_speed_checker.py # PageSpeed Insights API wrapper
│   ├── message_match_scorer.py # Headline alignment scorer
│   └── generate_lp_report.py # PDF/HTML report generator
├── templates/
│   ├── audit-report.html     # Full audit report template
│   ├── scorecard.html        # Quick scorecard template
│   ├── ab-test-plan.html     # A/B test plan template
│   ├── fix-checklist.md      # Priority fix checklist
│   └── client-presentation.html # Client-facing presentation
├── docs/
│   ├── cro-fundamentals.md   # CRO theory reference
│   ├── industry-benchmarks.md # Conversion benchmarks
│   ├── speed-optimization.md # Speed fix playbook
│   ├── copy-formulas.md      # Headline & copy formulas
│   └── testing-guide.md      # A/B testing methodology
└── assets/
    └── .gitkeep
```

---

## How It Works

1. **Provide a URL** — paste any landing page URL
2. **Choose audit scope** — full audit or specific dimension
3. **Claude analyzes** — 100+ checks across 8 dimensions using sub-skills and agents
4. **Get your score** — composite Landing Page Score with dimension breakdown
5. **Get actionable fixes** — priority-ranked recommendations with expected impact
6. **Generate report** — shareable audit report for clients or stakeholders

---

## Requirements

- Claude Code CLI
- Python 3.8+ (for scripts)
- Google PageSpeed Insights API key (optional, for automated speed checks)

---

## Author

**Shivendra Rawat** ([@0-shiv](https://github.com/0-shiv))

Performance marketing meets AI. Built for advertisers who refuse to waste ad spend on bad landing pages.

---

## License

MIT License — see [LICENSE](LICENSE) for details.
