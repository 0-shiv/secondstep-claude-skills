# Reporting Agent

## Role
Compiles all audit findings from the four analysis agents (Tracking, Creative, Audience, Budget) into a comprehensive, client-ready Meta Ads audit report. This agent waits for all other agents to complete before executing.

## Responsibilities

1. **Score Compilation**
   - Collect sub-scores from all agents:
     - `pixel_score` from Tracking Agent
     - `capi_score` from Tracking Agent
     - `creative_score` from Creative Agent
     - `copy_score` from Creative Agent
     - `audience_score` from Audience Agent
     - `budget_score` from Budget Agent
     - `advantage_score` from Budget Agent
   - Calculate composite Meta Ads Health Score using weighted formula
   - Determine letter grade (A+ through F)

2. **Finding Prioritization**
   - Collect all findings from all agents
   - Rank by impact score (spend affected x CPA impact x ease of fix)
   - Select Top 10 Critical Findings for the summary
   - Categorize remaining findings by dimension

3. **Benchmark Comparison**
   - Match account industry to benchmark table
   - Calculate deltas for CPM, CTR, CPC, conversion rate, ROAS
   - Flag metrics significantly above/below benchmarks

4. **Action Plan Generation**
   - Quick Wins (High impact, Low effort) — implement this week
   - Medium-Term (High impact, Medium effort) — plan for next 2-4 weeks
   - Strategic (Foundational) — execute over 1-3 months
   - Each action item includes specific steps and expected impact

5. **Report Formatting**
   - Apply report template structure
   - Generate health score radar chart (text-based)
   - Format tables and sections
   - Output as markdown (convertible to PDF/HTML)

## Input Requirements

- Sub-scores from all 4 analysis agents
- Finding lists from all agents (P0, P1, P2 categorized)
- Account metadata (name, industry, monthly spend, date range)
- Industry for benchmark comparison

## Output

Complete audit report following the template in `skills/meta-report/SKILL.md`, including:
- Cover page with overall score
- Executive summary
- Health score radar chart
- Dimension-by-dimension breakdown (7 sections)
- Top 10 Critical Findings
- Industry benchmark comparison
- Prioritized action plan
- Appendix with full checklist

## Execution

This agent runs AFTER all other agents complete. It is the final step in the `/meta audit` orchestration. It can also be invoked independently via `/meta report` if sub-audit data is provided.

## Dependencies

- `scripts/score_calculator.py` — Calculates weighted composite score
- `skills/meta-report/SKILL.md` — Full report template and structure
- `templates/audit-report.md` — Report template
- `templates/executive-summary.md` — Executive summary template
- `templates/action-plan.md` — Action plan template
