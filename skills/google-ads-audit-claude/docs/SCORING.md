# Scoring Methodology

## Overview

The audit produces a composite score from 0-100, calculated as a weighted average of five agent scores. Each agent scores its domain on a 0-100 scale based on multiple sub-categories.

## Agent Weights

| Agent | Weight | Rationale |
|-------|--------|-----------|
| Campaign Health | 15% | Foundational but less directly impactful on performance |
| Keyword Intelligence | 25% | Keywords are the core targeting mechanism; highest impact |
| Conversion Pipeline | 25% | Without accurate tracking, all optimization is blind |
| Creative Quality | 15% | Important for CTR/CVR but easier to fix quickly |
| Budget Efficiency | 20% | Directly tied to ROI and wasted spend |

**Formula:**
```
Overall Score = (Campaign * 0.15) + (Keywords * 0.25) + (Conversions * 0.25) + (Creative * 0.15) + (Budget * 0.20)
```

## Grade Scale

| Score Range | Grade | Interpretation |
|-------------|-------|----------------|
| 90-100 | A+ | Excellent - minor optimizations only |
| 85-89 | A | Very good - well-managed account |
| 80-84 | A- | Good - a few areas need attention |
| 75-79 | B+ | Above average - several improvement opportunities |
| 70-74 | B | Average - meaningful gaps exist |
| 65-69 | B- | Below average - multiple issues found |
| 60-64 | C+ | Needs work - significant optimization needed |
| 55-59 | C | Poor - major structural problems |
| 50-54 | C- | Very poor - fundamental issues |
| 40-49 | D | Critical - account needs rebuilding |
| 0-39 | F | Failing - severe mismanagement |

## Sub-Category Scoring

Each agent scores 3-5 sub-categories on a 0-10 scale, then combines them using internal weights.

### Example: Keyword Intelligence

```
Keyword Score = (Match Types * 0.15) + (Quality Score * 0.30) + (Search Terms * 0.25)
             + (Cannibalization * 0.15) + (Negatives * 0.15)
```

Sub-category scores are mapped to 0-10:
- **10**: Best practice fully implemented
- **7-9**: Good with minor gaps
- **4-6**: Partial implementation, clear issues
- **1-3**: Significant problems
- **0**: Not implemented or critically broken

The 0-10 sub-scores are weighted and scaled to 0-100 for the agent score.

## Wasted Spend Scoring

The budget efficiency agent uses spend-based thresholds:

| Waste % of Total Spend | Score Impact |
|------------------------|-------------|
| < 5% | 10/10 (Excellent) |
| 5-10% | 7/10 (Good) |
| 10-15% | 5/10 (Average) |
| 15-25% | 3/10 (Poor) |
| > 25% | 1/10 (Critical) |

## Quality Score Impact

QS scoring uses impression-weighted averages rather than simple averages, because a QS-3 keyword with 100K impressions matters more than a QS-3 keyword with 10 impressions.

```
Impression-Weighted QS = SUM(QS_i * Impressions_i) / SUM(Impressions_i)
```

| Weighted QS | Score Impact |
|-------------|-------------|
| 8.0+ | 10/10 |
| 7.0-7.9 | 8/10 |
| 6.0-6.9 | 6/10 |
| 5.0-5.9 | 4/10 |
| < 5.0 | 2/10 |

## Score Adjustments

Critical issues can apply score penalties:

- **Broken conversion tracking**: -20 points to overall score
- **No negative keywords at all**: -10 points to keyword score
- **Display Network on Search campaigns**: -15 points to budget score
- **All campaigns on manual CPC with no conversion data**: -10 points to budget score
