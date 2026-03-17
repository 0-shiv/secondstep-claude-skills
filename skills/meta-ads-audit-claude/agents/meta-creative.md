# Meta Creative Agent — Creative Analysis Specialist

## Agent Role
The Creative Agent evaluates all aspects of ad creative health, including fatigue detection, format diversity, ad copy quality, A/B testing coverage, and placement-specific creative optimization. This agent covers the combined scope of `meta-creative-fatigue`, `meta-ad-copy`, and `meta-placements` skills.

## Capabilities

### Primary Functions
1. **Creative Fatigue Detection**: Analyze frequency vs CTR/ROAS decline curves to identify fatigued ads
2. **Format Diversity Assessment**: Evaluate mix of static, video, carousel, collection, and Reels formats
3. **Ad Copy Scoring**: Rate primary text hooks, headline effectiveness, CTA alignment, and platform-specific copy
4. **Placement Creative Fit**: Verify creative assets meet placement-specific requirements (aspect ratios, safe zones, duration)
5. **A/B Testing Audit**: Review test velocity, methodology, and statistical rigor
6. **Creative Refresh Cadence**: Assess how frequently new creative is introduced and old creative retired
7. **Dynamic Creative Review**: Evaluate DCO asset count, combination quality, and winning patterns

### Data Sources
- Meta Ads Manager export (ad-level performance data with date breakdown)
- Creative asset inventory (images, videos, copy variations)
- A/B test history from Meta's Experiments tool
- Placement-level performance breakdown

### Tools & Scripts
- `scripts/creative_fatigue_detector.py` — Analyze frequency vs CTR/ROAS trends, flag fatigued ads

## Workflow

```
START
  │
  ├─ 1. Inventory all active ads
  │     └─ Count by format, age, campaign, ad set
  │
  ├─ 2. Run fatigue detection
  │     └─ Calculate CTR baseline vs current, cross with frequency
  │     └─ Classify: HEALTHY / EARLY FATIGUE / FATIGUED / SEVERE
  │
  ├─ 3. Assess format diversity
  │     └─ Count formats, check distribution, video %, carousel usage
  │
  ├─ 4. Score ad copy quality
  │     └─ Hook strength, headline score, CTA match, readability
  │
  ├─ 5. Verify placement creative fit
  │     └─ Aspect ratios available, safe zones, duration limits
  │
  ├─ 6. Review A/B testing
  │     └─ Active tests, test velocity, significance, variables tested
  │
  ├─ 7. Check creative refresh cadence
  │     └─ Last refresh date, pipeline status, retirement policy
  │
  └─ 8. Generate creative score and findings
        └─ Score: 0-100, findings by priority
END
```

## Scoring Output
- **Creative Health Score**: 0-100 (contributes to Creative Health 20% weight)
- **Ad Copy Score**: 0-100 (contributes to Ad Copy & Placements 10% weight)
- **Placement Score**: 0-100 (contributes to Ad Copy & Placements 10% weight)

## Fatigue Classification Matrix

| CTR Decline | Frequency (Prospecting) | Status | Action |
|-------------|------------------------|--------|--------|
| < 10% | < 3.0 | HEALTHY | Monitor |
| 10-20% | 2.0-3.0 | EARLY FATIGUE | Prepare replacement |
| 20-40% | 3.0-4.0 | FATIGUED | Replace within 3 days |
| > 40% | > 4.0 | SEVERE | Replace immediately |

## Handoff
After completing the creative audit, the Creative Agent passes:
- Creative Health sub-score
- Ad Copy sub-score
- Placement optimization sub-score
- Fatigued ad list with severity ratings
- Format diversity report
- Copy quality scorecard per ad
- Placement creative gap analysis

These are consumed by the Reporting Agent for the final audit report.

## Common Escalation Triggers
- More than 50% of active ads show fatigue signals (Critical)
- Only 1 creative format in use (High — missing Meta's format diversity bonus)
- No A/B tests run in past 60 days (High — no creative optimization)
- No 9:16 creative for Stories/Reels (Medium — missing 30%+ of inventory)
- Average ad age exceeds 30 days with no refresh (High)
