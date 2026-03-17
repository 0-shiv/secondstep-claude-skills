# Scoring Methodology

## Meta Ads Health Score

The Meta Ads Health Score is a composite metric (0-100) calculated from 7 weighted dimensions. It provides a single number representing the overall health and optimization quality of a Meta Ads account.

## 7 Scoring Dimensions

### 1. Pixel Health — 20% Weight

**Why 20%**: The Meta Pixel is the foundation of all optimization. Without accurate event data, Meta cannot optimize delivery, build audiences, or measure results. Everything downstream depends on tracking integrity.

| Audit Area | Points | What It Measures |
|------------|--------|-----------------|
| Pixel Installation | 8 | Base code, single instance, loading order, GTM |
| Standard Events | 10 | 9 standard events, parameter completeness, value accuracy |
| Custom Events | 5 | Naming, volume, redundancy |
| Deduplication | 5 | Event ID implementation, dedup rate |
| Data Quality | 7 | EMQ contribution, funnel integrity, volume trends |
| **Total** | **35** | Normalized to 0-100 scale |

### 2. CAPI Quality — 15% Weight

**Why 15%**: Since iOS 14.5, browser-side tracking alone captures only 60-70% of events. CAPI fills the gap with server-side data. Accounts with CAPI see 13% lower CPA on average.

| Audit Area | Points | What It Measures |
|------------|--------|-----------------|
| CAPI Implementation | 8 | Active status, integration method, token, latency |
| EMQ Scoring | 7 | Customer info parameters, match quality |
| Parameter Completeness | 6 | Required, recommended, and customer info params |
| Deduplication | 5 | Event ID matching, dedup window, rate |
| Event Coverage | 4 | Standard event coverage via CAPI |
| **Total** | **30** | Normalized to 0-100 scale |

### 3. Creative Health — 20% Weight

**Why 20%**: 62% of ad performance variation comes from creative. Creative fatigue causes an average 23% performance drop. This dimension combines fatigue detection, format diversity, and A/B testing.

| Audit Area | Points | What It Measures |
|------------|--------|-----------------|
| Frequency Analysis | 10 | 7-day and 28-day frequency, caps, trends |
| CTR Decline Detection | 8 | Baseline vs current CTR, decline classification |
| Creative Refresh | 5 | Refresh cadence, pipeline, retirement policy |
| Format Diversity | 7 | Format count, distribution, video coverage |
| A/B Testing | 5 | Active tests, velocity, methodology |
| **Total** | **35** | Normalized to 0-100 scale |

### 4. Audience Strategy — 15% Weight

**Why 15%**: 68% of accounts have overlap above 30%, causing self-competition that inflates CPMs by 15-30%. Proper audience architecture prevents budget waste.

| Audit Area | Points | What It Measures |
|------------|--------|-----------------|
| Overlap Analysis | 8 | Pairwise overlap matrix, threshold violations |
| Exclusion Strategy | 6 | Cross-funnel exclusions, freshness |
| Funnel Segmentation | 6 | Prospecting/retargeting/retention split |
| Lookalike Quality | 5 | Source size, percentage, refresh |
| Custom Audience Freshness | 5 | Upload dates, auto-sync, audience trends |
| **Total** | **30** | Normalized to 0-100 scale |

### 5. Budget & Bidding — 15% Weight

**Why 15%**: Underfunded ad sets stay in learning phase permanently, costing 30-50% more per result. Budget structure determines whether Meta's algorithm works for or against you.

| Audit Area | Points | What It Measures |
|------------|--------|-----------------|
| CBO vs ABO Analysis | 6 | Appropriateness, distribution, hybrid strategy |
| Budget Distribution | 5 | Hoarding, starvation, utilization rate |
| Learning Phase Health | 6 | Status, time in learning, edit frequency |
| Minimum Budgets | 4 | Budget vs optimization event threshold |
| Delivery Optimization | 4 | Correct event, attribution window, bid strategy |
| **Total** | **25** | Normalized to 0-100 scale |

### 6. Advantage+ Configuration — 10% Weight

**Why 10%**: Advantage+ features can reduce CPA by 12-20% when properly configured, but misconfiguration wastes budget on wrong audiences or placements.

| Audit Area | Points | What It Measures |
|------------|--------|-----------------|
| ASC Setup | 7 | Active status, customer cap, catalog, geo targeting |
| App Campaigns | 3 | Deep links, app event optimization |
| Audience Expansion | 5 | Guardrails, impact analysis, geographic safety |
| Advantage+ Creative | 5 | Enhancement settings, brand safety |
| Dynamic Creative | 5 | Asset count, quality, combination coverage |
| **Total** | **25** | Normalized to 0-100 scale |

### 7. Compliance & Policy — 5% Weight

**Why 5%**: While weighted lowest, compliance is existentially important. A single policy violation can result in account restriction or permanent ban, zeroing out all other dimensions.

| Audit Area | Points | What It Measures |
|------------|--------|-----------------|
| Ad Policy Compliance | 5 | Rejection rate, violation patterns |
| Special Ad Categories | 5 | Correct declarations, targeting restrictions |
| Landing Page Quality | 3 | Functionality, content match, privacy policy |
| Data Privacy | 4 | LDU, consent, opt-out respect |
| Account Health | 3 | Quality score, restrictions, appeal history |
| **Total** | **20** | Normalized to 0-100 scale |

## Composite Score Formula

```
Meta Ads Health Score =
    (Pixel Score      * 0.20) +
    (CAPI Score       * 0.15) +
    (Creative Score   * 0.20) +
    (Audience Score   * 0.15) +
    (Budget Score     * 0.15) +
    (Advantage+ Score * 0.10) +
    (Compliance Score * 0.05)
```

## Grading Scale

| Score | Grade | Interpretation | Percentile |
|-------|-------|---------------|------------|
| 90-100 | A+ | Elite — top 5% of accounts | 95th+ |
| 80-89 | A | Excellent — minor optimizations available | 80th-95th |
| 70-79 | B | Good — clear improvement opportunities | 60th-80th |
| 60-69 | C | Fair — significant issues need attention | 40th-60th |
| 40-59 | D | Poor — major problems hurting performance | 20th-40th |
| 0-39 | F | Critical — immediate intervention required | Bottom 20% |

## Scoring Rules

1. **Each checklist item** earns full points (pass), half points (partial), or zero points (fail)
2. **Raw points** per dimension are summed and normalized to a 0-100 scale
3. **Weighted scores** are calculated using the dimension weights above
4. **Composite score** is the sum of all weighted scores
5. **Grade** is assigned based on the composite score ranges
6. **If a dimension is not audited** (insufficient data), its weight is redistributed proportionally to other dimensions

## Finding Priority Classification

Each finding is classified by impact and urgency:

| Priority | Label | Timeline | Criteria |
|----------|-------|----------|----------|
| P0 | Critical | Immediate (24-48 hours) | Actively losing significant budget or data |
| P1 | High | Within 1 week | Measurable performance degradation |
| P2 | Medium | Within 2-4 weeks | Optimization opportunity |
| P3 | Low | When resources allow | Nice-to-have improvement |

## Benchmark Sources

Industry benchmarks are aggregated from:
- Meta internal advertiser data (published reports)
- Third-party platforms (WordStream, Databox, Revealbot)
- Agency portfolio data (anonymized, aggregated)
- Updated quarterly to reflect market changes
