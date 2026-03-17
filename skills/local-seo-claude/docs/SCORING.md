# Scoring System

## Overview

The Local SEO Score is a 0-100 point scale that measures a business's local search readiness across six weighted components. The scoring system is designed to reflect the real-world impact of each factor on local search rankings and conversions.

## Component Weights

| Component | Max Points | Weight | Rationale |
|-----------|-----------|--------|-----------|
| GBP Completeness | 25 | 25% | GBP signals are 32% of local ranking algorithm |
| NAP Consistency | 20 | 20% | Foundation of local trust; errors actively harm rankings |
| Reviews | 20 | 20% | 16% of algorithm + primary conversion factor |
| Citations | 15 | 15% | 7% of algorithm but amplifies NAP and authority signals |
| Schema Markup | 10 | 10% | Part of 17% on-page signals; enables rich results |
| Local Content | 10 | 10% | Part of 17% on-page signals; builds relevance |
| **Total** | **100** | **100%** | |

## Grading Scale

| Grade | Score Range | Description | Action Level |
|-------|-----------|-------------|-------------|
| A+ | 95-100 | Elite local presence | Maintain and defend |
| A | 90-94 | Excellent | Minor polish |
| B+ | 85-89 | Strong | A few gaps to close |
| B | 80-84 | Good | Clear improvement opportunities |
| C+ | 70-79 | Fair | Multiple areas need attention |
| C | 60-69 | Below average | Significant work required |
| D | 50-59 | Poor | Major overhaul needed |
| F | Below 50 | Critical | Local presence severely lacking |

## Component Scoring Details

### GBP Completeness (25 points)

| Sub-component | Points | What Earns Full Marks |
|---------------|--------|----------------------|
| Business Identity | 5 | Legal name, specific primary category, 2-5 secondary categories, 750-char description |
| Contact & Location | 5 | Local phone, correct URL, complete address, service area defined, appointment URL |
| Hours & Attributes | 5 | 7-day hours, holiday hours, attributes, highlights |
| Photos & Media | 5 | Cover, logo, 3+ exterior, 3+ interior, 2+ team, 5+ product photos |
| Engagement | 5 | Weekly posts, products listed, Q&A seeded, booking button, verified |

### NAP Consistency (20 points)

| Sub-component | Points | What Earns Full Marks |
|---------------|--------|----------------------|
| Primary Sources | 8 | GBP (3), Website (3), Apple Maps (1), Bing Places (1) — all exact match |
| Major Directories | 6 | Yelp, Facebook, YP, BBB, 2 industry-specific — all exact match |
| Data Aggregators | 6 | Data Axle (2), Neustar (2), Foursquare (1), Factual (1) — all submitted |

**Deduction Rules:**
| Issue | Deduction |
|-------|-----------|
| Minor variation (formatting only) | -0.5 per source |
| Major variation (wrong data) | -1.0 per source |
| Missing listing | -1.0 per source |
| Duplicate listing | -1.5 per source |

### Reviews (20 points)

| Sub-component | Points | What Earns Full Marks |
|---------------|--------|----------------------|
| Volume & Rating | 5 | 50+ Google reviews, 4.2+ stars, 3+ platforms, consistent ratings |
| Velocity | 4 | 4+ reviews/month, stable or increasing trend, review in last 7 days |
| Response Rate | 4 | 100% negative responded, 50%+ positive responded, within 24-48h |
| Sentiment | 4 | 80%+ positive, no recurring unresolved complaints, keyword presence |
| Competitive | 3 | At or above median vs top 3 competitors (count, rating, velocity) |

### Citations (15 points)

| Sub-component | Points | What Earns Full Marks |
|---------------|--------|----------------------|
| Core Structured | 5 | Present + accurate on 11 core directories |
| Industry-Specific | 4 | 5+ industry-relevant directories with accurate NAP |
| Data Aggregators | 3 | Submitted to Data Axle, Neustar, Foursquare, Factual |
| Unstructured | 2 | Local news, blogs, Chamber of Commerce, sponsorship mentions |
| Duplicates & Errors | 1 | No duplicate listings, no stale/closed listings |

### Schema Markup (10 points)

| Sub-component | Points | What Earns Full Marks |
|---------------|--------|----------------------|
| Presence & Format | 3 | JSON-LD LocalBusiness (or subtype) found, valid syntax |
| Required Properties | 4 | @type, name, address, telephone, url, image, hours, geo |
| Recommended Properties | 2 | description, priceRange, areaServed, sameAs, aggregateRating |
| Multi-Location | 1 | Organization + child LocalBusiness entities (if applicable) |

### Local Content (10 points)

| Sub-component | Points | What Earns Full Marks |
|---------------|--------|----------------------|
| Location Pages | 3 | Dedicated page per location, unique 500+ word content, map + schema |
| Service Area Pages | 3 | Pages for top 3-5 service areas, 800+ words, local proof |
| Local Blog | 2 | 5+ local posts, 2+ per month, 800+ words, internal links |
| On-Page Signals | 2 | City in titles/headers, footer NAP, tel: links, image alt text |

## Score Interpretation Guide

### For Agency Teams

| Score | Client Conversation | Recommended Engagement |
|-------|-------------------|----------------------|
| 90+ | "Your local presence is strong. Here are a few optimizations." | Monthly maintenance retainer |
| 70-89 | "Good foundation with clear gaps. 90-day plan to reach 90+." | 3-month optimization project |
| 50-69 | "Significant issues are holding back your local visibility." | 6-month remediation + ongoing |
| Below 50 | "Your local presence needs a full rebuild." | 6-12 month engagement |

### For Business Owners

| Score | What It Means |
|-------|--------------|
| 90+ | You are outperforming most local competitors |
| 70-89 | You are visible but leaving opportunities on the table |
| 50-69 | Competitors with better scores are likely outranking you |
| Below 50 | Many potential customers cannot find you in local search |

## Competitive Context

Scores are most meaningful when compared to local competitors. A score of 72 might be excellent if the top competitor is at 68, or concerning if competitors are at 90+. Always run the audit with `--competitors` to add context.

## Score Progression Tracking

Re-run the full audit monthly to track progress:

```
Month 1: 54/100 (D) — Baseline
Month 2: 67/100 (C+) — Foundation fixed (NAP, GBP)
Month 3: 78/100 (C+) — Citations built, reviews growing
Month 4: 85/100 (B+) — Schema added, content published
Month 5: 91/100 (A) — All components optimized
```

Typical trajectory: 30-40 point improvement in 90 days with focused execution.
