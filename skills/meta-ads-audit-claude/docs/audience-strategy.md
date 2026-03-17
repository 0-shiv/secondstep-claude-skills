# Meta Ads Audience Strategy Playbook

## The Audience Framework

Meta Ads audiences fall into three temperature categories, each requiring different creative, copy, and budget allocation:

### Cold (Prospecting) — 60-70% of Budget
People who have never interacted with your brand.

**Audience Types:**
- Interest-based targeting
- Lookalike audiences (1-3%)
- Broad targeting (no interests, just demographics)
- Advantage+ Audience (Meta's AI targeting)

**Best Practices:**
- Use 1-3% lookalikes from high-value sources (purchasers, high LTV customers)
- Test broad targeting — Meta's algorithm is increasingly good at finding buyers
- Exclude all warm/hot audiences to prevent overlap
- Introduce yourself — creative should explain who you are and why they should care

### Warm (Retargeting) — 20-30% of Budget
People who have shown interest but not converted.

**Audience Types:**
- Website visitors (segmented by recency: 1-3d, 3-7d, 7-30d)
- Video viewers (25%, 50%, 75%, 95% watched)
- Page/profile engagers (Facebook and Instagram)
- Content engagers (liked, commented, shared)
- Add to cart but no purchase (most valuable retargeting segment)

**Best Practices:**
- Segment by recency — recent visitors convert at higher rates
- Address objections in creative (price, trust, urgency)
- Use dynamic product ads (DPA) for e-commerce
- Exclude recent converters (7-30 day window)
- Higher frequency is acceptable (up to 5-7 per week)

### Hot (Retention/Upsell) — 5-10% of Budget
Existing customers and high-intent prospects.

**Audience Types:**
- Customer lists (all purchasers)
- High LTV customer segment
- Recent purchasers (cross-sell/upsell)
- Lapsed customers (win-back)
- Active subscribers

**Best Practices:**
- Show new products, complementary items, or upgrades
- Reward loyalty (exclusive offers, early access)
- Win-back campaigns for lapsed customers (90-180 day window)
- Lower budget — these audiences are small but high-value

## Lookalike Audience Guide

### Source Audience Quality Hierarchy (Best to Worst)
1. Top 25% customers by LTV
2. All purchasers (last 180 days)
3. Repeat purchasers
4. High-value leads (qualified, not just form fills)
5. Add to cart users
6. All website visitors
7. Page/profile engagers

### Lookalike Percentage Guide
| Percentage | US Audience Size | Quality | Best For |
|-----------|-----------------|---------|----------|
| 1% | ~2.3M | Highest | Conversion campaigns |
| 2% | ~4.6M | High | Scaling conversion campaigns |
| 3% | ~6.9M | Good | Balance of quality and reach |
| 5% | ~11.5M | Moderate | Awareness + conversion |
| 10% | ~23M | Lower | Awareness campaigns only |

### Lookalike Best Practices
- Source audience minimum: 1,000 people (optimal: 5,000-50,000)
- Don't create lookalike from an audience larger than 50,000
- Test multiple source audiences (purchasers vs LTV vs leads)
- Stack lookalikes: 1% + 2% + 3% in separate ad sets within CBO
- Refresh source audiences monthly

## Exclusion Strategy

Proper exclusions prevent audience overlap and self-competition:

```
PROSPECTING CAMPAIGNS → Exclude:
├── All website visitors (180 days)
├── All customer lists
├── All page/profile engagers (90 days)
├── All video viewers (30 days)
└── All past purchasers (540 days)

RETARGETING CAMPAIGNS → Exclude:
├── Purchasers (30 days)
├── Active subscribers
└── Leads already in pipeline

RETENTION CAMPAIGNS → Exclude:
├── Non-customers
└── Prospects (handled by prospecting/retargeting)
```

## Audience Overlap Prevention

### What Causes Overlap
- Same interests used in multiple ad sets
- Lookalikes from similar sources
- No exclusions between campaigns
- Retargeting audiences nested (7d inside 30d inside 180d)

### How to Check
1. Ads Manager > Audiences > Select 2+ audiences > Compare
2. Meta shows exact overlap percentage
3. Flag any pair > 30%

### How to Fix
- Add mutual exclusions
- Merge highly overlapping audiences
- Use CBO to let Meta distribute between similar audiences
- Consolidate interest audiences into broader groups

## Audience Size Guidelines

| Objective | Minimum Size | Optimal Size | Too Large |
|-----------|-------------|-------------|-----------|
| Conversions (Prospecting) | 500K | 2M-10M | > 50M |
| Conversions (Retargeting) | 1K | 10K-500K | > 1M |
| Awareness/Reach | 1M | 5M-20M | No limit |
| App Install | 500K | 2M-10M | > 50M |

## Custom Audience Freshness

| Audience Type | Recommended Refresh | Auto-Refresh Available |
|--------------|-------------------|----------------------|
| Customer list | Monthly | Yes (with CRM sync) |
| Website visitors | Automatic | Yes (Pixel-based) |
| App activity | Automatic | Yes (SDK-based) |
| Video viewers | Automatic | Yes (engagement-based) |
| Page engagers | Automatic | Yes (engagement-based) |
| Offline activity | Monthly | Yes (with offline events API) |

## Advanced Strategies

### Value-Based Lookalikes
Instead of lookalike from "all purchasers," create from:
- Top 10% by order value
- Repeat purchasers (2+ orders)
- High LTV customers (predicted or actual)
- Customers with highest AOV

### Funnel-Stage Lookalikes
Create separate lookalikes for each funnel stage:
- Lookalike from leads → For prospecting
- Lookalike from purchasers → For conversion campaigns
- Lookalike from high LTV → For premium product campaigns

### Geo-Specific Audiences
For businesses in multiple markets:
- Create country/region-specific lookalikes
- Different creative per market
- Local language and cultural relevance
- Separate campaigns per major market
