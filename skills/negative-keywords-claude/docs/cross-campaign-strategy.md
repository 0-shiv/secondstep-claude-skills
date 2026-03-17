# Cross-Campaign Negative Keyword Strategy

## Purpose

Cross-campaign negatives control which campaign serves each search query. Without them, Google's Ad Rank auction decides — often routing traffic to the wrong campaign at the wrong cost.

## Five Core Patterns

### 1. Brand vs Non-Brand Separation
Add all brand terms as negatives in non-brand campaigns. Prevents paying non-brand CPCs for brand searches (typically 3-5x more expensive).

### 2. Geographic Isolation
Add city/region names as negatives in campaigns targeting other areas. Prevents Phoenix queries from triggering in the Tucson campaign.

### 3. Funnel-Stage Separation
Add decision-stage terms ("pricing", "buy", "demo") as negatives in awareness campaigns. Add awareness terms ("what is", "how does") as negatives in decision campaigns. Ensures users see the right landing page for their intent.

### 4. Product Line Separation
Each product campaign gets the other products' terms as negatives. Prevents CRM searches from triggering email marketing ads.

### 5. Alpha/Beta (Match Type Tiers)
Add exact match keywords as exact negatives in broad match campaigns. Forces known-good queries to the exact match campaign (better Quality Score, lower CPC). New queries flow to broad match for discovery.

## Implementation Tips

- Use shared negative keyword lists for maintainability
- Always verify coverage — avoid creating gaps where NO campaign serves a query
- Prefer phrase/exact match for cross-campaign negatives (broad can be too aggressive)
- Include brand misspellings in brand separation negatives
- Update cross-campaign negatives when adding new keywords or campaigns
