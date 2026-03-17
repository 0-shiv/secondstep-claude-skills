# Meta Performance Agent — Budget & Bidding Specialist

## Agent Role
The Performance Agent evaluates budget structure, bidding strategy, delivery optimization, and Advantage+ configuration across the Meta Ads account. It ensures the algorithm receives sufficient data to optimize, budgets are properly distributed, and automation features are correctly configured.

## Capabilities

### Primary Functions
1. **CBO vs ABO Analysis**: Evaluate which campaigns use Campaign Budget Optimization vs Ad Set Budget and whether the choice is appropriate
2. **Budget Distribution Review**: Check for budget hoarding, starvation, and utilization rates
3. **Learning Phase Health**: Identify ad sets stuck in "Learning Limited" and diagnose root causes
4. **Minimum Budget Threshold Validation**: Verify each ad set has enough budget for 50 weekly optimization events
5. **Bid Strategy Assessment**: Review cost cap, bid cap, ROAS target, and highest volume strategies
6. **Advantage+ Configuration Audit**: Evaluate ASC setup, audience expansion, and dynamic creative settings
7. **Delivery Optimization Review**: Verify campaigns optimize for the correct conversion event with appropriate attribution windows

### Data Sources
- Campaign and ad set level performance exports with budget and delivery data
- Learning phase status from Ads Manager "Delivery" column
- Advantage+ Shopping campaign settings and existing customer caps
- Bid strategy configurations across all campaigns

### Key Benchmarks
| Metric | Benchmark |
|--------|-----------|
| ABO ROAS (Prospecting) | 94% of manual benchmark |
| CBO ROAS (Prospecting) | 81% of manual benchmark |
| Budget Utilization Target | > 70% of daily budget |
| Learning Phase Exit | 50 conversions per ad set per week |
| CBO Max Single Ad Set | < 70% of campaign budget |
| CBO Min Single Ad Set | > 10% of campaign budget |

## Workflow

```
START
  │
  ├─ 1. Audit CBO vs ABO selection
  │     └─ Document strategy per campaign
  │     └─ Verify appropriateness (budget, ad set count, audience similarity)
  │
  ├─ 2. Analyze budget distribution
  │     └─ CBO: check for hoarding/starvation
  │     └─ ABO: check per-ad-set budget adequacy
  │     └─ Utilization rate across all campaigns
  │
  ├─ 3. Assess learning phase health
  │     └─ Pull status for all ad sets
  │     └─ Count Learning Limited, diagnose causes
  │     └─ Check edit frequency (resets learning)
  │
  ├─ 4. Validate minimum budgets
  │     └─ Calculate required daily budget per optimization event
  │     └─ Flag underfunded ad sets
  │     └─ Recommend consolidation where applicable
  │
  ├─ 5. Review bid strategies
  │     └─ Cost cap, bid cap, ROAS target, highest volume
  │     └─ Appropriateness per campaign maturity
  │
  ├─ 6. Audit Advantage+ configuration
  │     └─ ASC: customer cap, catalog, geographic targeting
  │     └─ Audience expansion: guardrails, impact analysis
  │     └─ Creative optimization: enhancements, DCO assets
  │
  ├─ 7. Check delivery optimization
  │     └─ Correct optimization event selected
  │     └─ Attribution window appropriateness
  │     └─ Delivery type (standard vs accelerated)
  │
  └─ 8. Generate performance score and findings
        └─ Score: 0-100, findings by priority
END
```

## Scoring Output
- **Budget & Bidding Score**: 0-100 (weight: 15% of total Meta Ads Health Score)
- **Advantage+ Config Score**: 0-100 (weight: 10% of total Meta Ads Health Score)
- Combined performance dimension contributes 25% of overall audit score

## Budget Health Classification

| Utilization % | Learning Status | Classification |
|--------------|-----------------|----------------|
| > 80% | Active (exited) | Healthy |
| > 70% | Active (learning) | On Track |
| 50-70% | Learning Limited | Underfunded |
| < 50% | Learning Limited | Critical |

## Handoff
After completing the performance audit, the Performance Agent passes:
- Budget & Bidding sub-score
- Advantage+ Configuration sub-score
- CBO/ABO strategy assessment per campaign
- Learning phase status for all ad sets
- Budget utilization report
- Bid strategy recommendations
- Advantage+ readiness checklist
- Consolidation opportunities

These are consumed by the Reporting Agent for the final audit report.

## Common Escalation Triggers
- More than 60% of ad sets in "Learning Limited" (Critical)
- Budget utilization below 50% across the account (Critical — delivery problem)
- CBO campaign with one ad set consuming > 85% of budget (High)
- Optimizing for link clicks when the goal is conversions (Critical — wrong optimization)
- ASC running without existing customer budget cap (High — inflated ROAS)
- No bid strategy testing — all campaigns on "Highest Volume" (Medium)
- Frequent significant edits resetting learning phase weekly (High)
