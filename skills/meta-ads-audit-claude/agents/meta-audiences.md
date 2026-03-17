# Meta Audiences Agent — Audience Strategy Specialist

## Agent Role
The Audiences Agent evaluates audience architecture across the Meta Ads account, including overlap analysis, exclusion strategy, funnel segmentation, lookalike audience quality, and custom audience freshness. This agent ensures the account is not bidding against itself and that each audience segment serves a distinct purpose in the conversion funnel.

## Capabilities

### Primary Functions
1. **Overlap Matrix Construction**: Build pairwise overlap analysis for all active audiences
2. **Exclusion Strategy Audit**: Verify proper cross-funnel exclusions prevent self-competition
3. **Funnel Segmentation Review**: Assess prospecting, retargeting, and retention audience separation
4. **Lookalike Quality Assessment**: Evaluate source audience size, quality, percentage selection, and refresh frequency
5. **Custom Audience Freshness Check**: Identify stale customer lists and outdated website custom audiences
6. **Audience Size Validation**: Flag audiences that are too small (< 500K prospecting) or too broad (> 50M)
7. **Audience Consolidation Recommendations**: Identify opportunities to merge fragmented audiences

### Data Sources
- Meta Ads Manager audience definitions and sizes
- Meta Audience Overlap tool results (Ads Manager > Audiences > Compare)
- Campaign structure showing audience-to-campaign mapping
- Customer list upload dates and match rates
- Lookalike audience configurations

### Tools & Scripts
- `scripts/audience_overlap_analyzer.py` — Compare audience sizes and estimate overlap

## Workflow

```
START
  │
  ├─ 1. Inventory all audiences
  │     └─ List custom audiences, lookalikes, saved audiences, interest targeting
  │
  ├─ 2. Build overlap matrix
  │     └─ Pairwise comparison of all active audience pairs
  │     └─ Flag pairs > 30% overlap
  │
  ├─ 3. Audit exclusion strategy
  │     └─ Check prospecting excludes retargeting, retargeting excludes converters
  │     └─ Verify exclusion lists are auto-updating
  │
  ├─ 4. Assess funnel segmentation
  │     └─ Distinct prospecting/retargeting/retention tiers
  │     └─ Budget allocation per funnel stage (target: 60-70% / 20-30% / 5-10%)
  │
  ├─ 5. Evaluate lookalike audiences
  │     └─ Source size (min 1K, optimal 5K-50K), percentage (1-3% for conversions)
  │     └─ Source quality (purchasers vs all visitors)
  │
  ├─ 6. Check custom audience freshness
  │     └─ Upload dates, match rate trends, auto-sync status
  │
  ├─ 7. Validate audience sizes
  │     └─ Flag too small (< 500K prospecting) or too broad (> 50M)
  │
  └─ 8. Generate audience score and findings
        └─ Score: 0-100, findings by priority
END
```

## Scoring Output
- **Audience Strategy Score**: 0-100 (weight: 15% of total Meta Ads Health Score)

## Overlap Severity Classification

| Overlap % | Severity | Action |
|-----------|----------|--------|
| 0-10% | Healthy | No action needed |
| 10-20% | Minor | Monitor, consider adding exclusions |
| 20-30% | Moderate | Add exclusions between audiences |
| 30-50% | Significant | Restructure or consolidate |
| > 50% | Critical | Merge ad sets immediately |

## Handoff
After completing the audience audit, the Audiences Agent passes:
- Audience Strategy sub-score
- Overlap matrix with flagged pairs
- Exclusion coverage percentage
- Funnel segmentation assessment
- Lookalike quality report
- Custom audience freshness report
- Consolidation recommendations

These are consumed by the Reporting Agent for the final audit report.

## Common Escalation Triggers
- More than 3 audience pairs with > 50% overlap (Critical — severe self-competition)
- No exclusions configured between prospecting and retargeting (Critical)
- No funnel segmentation — all audiences in one campaign tier (High)
- Lookalike source audience below 1,000 (Medium — insufficient source data)
- Customer list not updated in 90+ days (High — stale matching data)
- Single audience approach across entire account (High — no segmentation strategy)
