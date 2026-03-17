# Local SEO & Google Business Profile Audit

> **46% of Google searches have local intent. This skill audits your Google Business Profile, NAP consistency, reviews, citations & local schema.**

---

## Why Local SEO Matters

| Stat | Source |
|------|--------|
| **46%** of all Google searches have local intent | Google |
| **88%** of local mobile searches result in a call or visit within 24 hours | Nectafy |
| **2.7x** more likely to be considered reputable with a complete GBP | Google |
| **76%** of people who search for something nearby visit a business within a day | Google |
| **28%** of local searches result in a purchase | Google |

If you serve customers in a specific geography — a city, a neighborhood, a service area — local SEO is not optional. It is the single highest-ROI channel for local businesses.

---

## Commands

| Command | What It Does |
|---------|-------------|
| `/local audit` | Run a full local SEO audit (all checks) |
| `/local gbp` | Audit Google Business Profile completeness |
| `/local nap` | Check NAP consistency across directories |
| `/local reviews` | Analyze review profile & sentiment |
| `/local citations` | Audit structured & unstructured citations |
| `/local schema` | Validate LocalBusiness schema markup |
| `/local content` | Evaluate local content strategy |
| `/local geo` | Audit geo-targeting & Google Ads local setup |
| `/local report` | Generate a comprehensive local SEO report |

---

## Quick Start

```bash
# Full audit
/local audit "Business Name" "City, State"

# Individual checks
/local gbp "Business Name"
/local reviews "Business Name" --competitors "Comp1, Comp2, Comp3"
/local nap "Business Name" "123 Main St" "(555) 123-4567"
/local schema https://example.com
```

---

## Skill Structure

```
local-seo-claude/
  local/                    # Main skill entry point
    SKILL.md
  skills/
    local-gbp-audit/        # GBP completeness audit
    local-nap-consistency/  # NAP consistency checker
    local-reviews/          # Review analysis & strategy
    local-citations/        # Citation audit & scoring
    local-schema/           # LocalBusiness schema validation
    local-content/          # Local content strategy
    local-geo-targeting/    # Geo-targeting & local ads
    local-report/           # Report generation
  agents/                   # Autonomous audit agents
  scripts/                  # Python automation scripts
  docs/                     # Reference documentation
  assets/                   # Templates & checklists
```

---

## Scoring System

Every audit produces a **Local SEO Score** (0-100):

| Component | Weight | Max Points |
|-----------|--------|------------|
| GBP Completeness | 25% | 25 |
| NAP Consistency | 20% | 20 |
| Reviews | 20% | 20 |
| Citations | 15% | 15 |
| Schema Markup | 10% | 10 |
| Local Content | 10% | 10 |

**Score Interpretation:**
- **90-100**: Excellent — maintaining competitive advantage
- **70-89**: Good — minor optimizations needed
- **50-69**: Fair — significant gaps to address
- **Below 50**: Poor — major local SEO overhaul required

---

## Author

**Shivendra Rawat** ([@0-shiv](https://github.com/0-shiv)) | [Second Step](https://getsecondstep.com)

---

## License

MIT
