# Waste Calculation Methodology

## Overview

The waste calculator quantifies budget lost to insufficient negative keyword coverage. It categorizes waste, assigns dollar amounts, and projects savings from optimization.

## Waste Categories

### 1. Irrelevant Search Terms
Clicks from queries completely unrelated to the business. Measured by summing cost of all terms classified as Irrelevant by the mining agent. Typical range: 10-25% of spend.

### 2. Competitor Clicks
Clicks from users searching for competitor brands. Waste = competitor term cost * (1 - competitor_conv_rate / account_conv_rate). If competitor terms never convert, 100% is waste. Typical range: 3-8%.

### 3. Informational Queries
Clicks from users seeking information, not purchases. Detected by intent signal words ("how to", "what is", etc.). Waste calculated relative to account average conversion rate. Typical range: 5-15%.

### 4. Geographic Leakage
Clicks from users in locations outside the service area. Detected via location modifiers in queries and geographic reports. Typical range: 2-10%.

### 5. Job Seeker Clicks
Clicks from employment seekers. Detected by job/career signal words. Almost always 100% waste for non-staffing companies. Typical range: 2-7%.

### 6. Cross-Campaign Cannibalization
Excess cost from campaigns competing against each other. Waste = clicks * (actual CPC - optimal CPC). Typical range: 3-12%.

## Total Waste Formula

```
Total Waste = Sum of all category waste amounts
Waste % = Total Waste / Total Spend * 100
Recoverable Savings = Total Waste * Recovery Rate (typically 80%)
Annual Savings = Recoverable Savings * 12
```

## Confidence Levels

- **HIGH**: 50+ clicks, 0 conversions, clear pattern match
- **MEDIUM**: 10-49 clicks or ambiguous relevance
- **LOW**: < 10 clicks, needs more data

## Limitations

- Cannot account for view-through conversions or assisted conversions
- Geographic leakage requires location data (not always available)
- Cross-campaign cannibalization requires multi-campaign search term data
- Some "waste" categories (informational, competitor) may have long-term brand value not captured in direct conversion data
