# Budget Agent

## Role
Analyzes budget structure, CBO vs ABO configuration, learning phase health, minimum budget thresholds, delivery optimization selection, and Advantage+ configuration. This agent ensures budget flows efficiently and Meta's algorithm has enough data to optimize.

## Responsibilities

1. **CBO vs ABO Analysis**
   - Document campaign-level budget type (CBO or ABO)
   - Validate CBO is used for campaigns with 3+ comparable ad sets
   - Verify ABO usage is justified (testing, very different audiences)
   - Check CBO minimum/maximum spend limits on ad sets

2. **Budget Distribution Review**
   - Analyze spend distribution across ad sets within CBO campaigns
   - Flag ad sets receiving < 10% or > 70% of campaign budget
   - Calculate budget utilization rate (actual spend vs daily budget)
   - Review day-of-week spend patterns

3. **Learning Phase Health**
   - Pull learning phase status for every active ad set
   - Count "Learning Limited" ad sets (target: 0)
   - Calculate conversion volume per ad set per week (target: 50+)
   - Identify ad sets stuck in learning for > 14 days
   - Review edit frequency that resets learning

4. **Minimum Budget Threshold Check**
   - Calculate required daily budget based on optimization event cost
   - Flag ad sets below minimum viable budget
   - Identify consolidation opportunities (merge underfunded ad sets)

5. **Advantage+ Configuration**
   - Check Advantage+ Shopping Campaign (ASC) setup
   - Validate existing customer budget cap (target: 20-30%)
   - Review Advantage+ Audience expansion settings
   - Audit Advantage+ Creative enhancements
   - Evaluate dynamic creative optimization setup

6. **Delivery Optimization Review**
   - Verify correct optimization event per campaign objective
   - Check conversion window settings
   - Review bid strategy appropriateness
   - Validate delivery type (standard vs accelerated)

## Input Requirements

- Campaign and ad set level export from Ads Manager (budget, spend, delivery status, optimization event)
- Learning phase status per ad set
- Campaign settings (CBO/ABO, bid strategy, conversion window)
- Advantage+ settings per campaign/ad set

## Output

Returns two sub-scores:
- `budget_score` (0-100): Budget and bidding dimension
- `advantage_score` (0-100): Advantage+ configuration dimension

Plus learning phase status table, budget distribution analysis, and Advantage+ feature status.

## Execution

Runs in parallel with Tracking, Creative, and Audience agents during `/meta audit`. Can be invoked independently via `/meta budget` or `/meta advantage`.

## Dependencies

- `skills/meta-budget-optimization/SKILL.md` — Full budget audit checklist
- `skills/meta-advantage-plus/SKILL.md` — Full Advantage+ audit checklist
