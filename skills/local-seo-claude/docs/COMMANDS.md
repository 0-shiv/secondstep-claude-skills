# Commands Reference

## Overview

All commands are prefixed with `/local`. Each command can be run independently or as part of a full audit.

---

## `/local audit` — Full Local SEO Audit

Runs all sub-skills and produces a consolidated score (0-100).

**Usage:**
```
/local audit "Business Name" "City, State"
/local audit "Joe's Plumbing LLC" "Dallas, TX"
```

**Parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| Business Name | Yes | The exact legal business name |
| City, State | Yes | Primary business location |

**Output:** Consolidated report with overall score, component scores, and priority actions.

**Time:** 3-5 minutes (runs all checks sequentially)

---

## `/local gbp` — Google Business Profile Audit

Audits GBP listing completeness against Google best practices.

**Usage:**
```
/local gbp "Business Name"
/local gbp "Business Name" "City, State"
```

**Scores:** 25 points across 5 categories (Business Identity, Contact & Location, Hours & Attributes, Photos & Media, Engagement Features).

**Key checks:** Business name compliance, primary category selection, description completeness, photo count, Google Posts activity, Q&A seeding.

---

## `/local nap` — NAP Consistency Check

Checks Name, Address, Phone consistency across directories.

**Usage:**
```
/local nap "Business Name" "Full Address" "Phone Number"
/local nap "Joe's Plumbing LLC" "123 Main St Ste 100, Dallas, TX 75201" "(214) 555-1234"
```

**Parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| Business Name | Yes | Exact legal business name (canonical) |
| Full Address | Yes | USPS-standardized address |
| Phone Number | Yes | Primary business phone |

**Scores:** 20 points across primary sources (8), major directories (6), and data aggregators (6).

**Key checks:** GBP match, website NAP, Apple Maps, Bing Places, Yelp, Facebook, Yellow Pages, BBB, Data Axle, Neustar Localeze, duplicate detection.

---

## `/local reviews` — Review Analysis

Analyzes review profile, sentiment, and competitive benchmarks.

**Usage:**
```
/local reviews "Business Name"
/local reviews "Business Name" --competitors "Comp1, Comp2, Comp3"
```

**Parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| Business Name | Yes | Business to analyze |
| --competitors | No | Comma-separated competitor names for benchmarking |

**Scores:** 20 points across volume & rating (5), velocity (4), response rate (4), sentiment (4), competitive comparison (3).

**Key checks:** Review count by platform, average rating, reviews per month, response rate to negative reviews, sentiment distribution, competitor gaps.

---

## `/local citations` — Citation Audit

Audits structured and unstructured citations.

**Usage:**
```
/local citations "Business Name" "City, State"
/local citations "Business Name" "Full Address" "Phone Number"
```

**Scores:** 15 points across core structured (5), industry-specific (4), data aggregators (3), unstructured (2), duplicate detection (1).

**Key checks:** 11 core directories, 5 industry-specific directories, data aggregator submissions, local news/blog mentions, Chamber of Commerce listing, duplicate detection.

---

## `/local schema` — Schema Markup Validation

Validates LocalBusiness JSON-LD structured data.

**Usage:**
```
/local schema https://example.com
/local schema https://example.com/locations/dallas
```

**Parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| URL | Yes | Page to validate schema on |

**Scores:** 10 points across presence & format (3), required properties (4), recommended properties (2), multi-location (1).

**Key checks:** JSON-LD presence, correct @type, NAP properties, geo coordinates, opening hours, sameAs social links, multi-location structure.

---

## `/local content` — Local Content Strategy

Evaluates location pages, service area pages, and local blog content.

**Usage:**
```
/local content https://example.com
/local content https://example.com --locations "Dallas, Fort Worth, Plano"
```

**Parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| URL | Yes | Website to evaluate |
| --locations | No | Comma-separated locations to check for dedicated pages |

**Scores:** 10 points across location pages (3), service area pages (3), local blog content (2), on-page signals (2).

**Key checks:** Dedicated location pages, unique vs duplicate content, service area page depth, local blog frequency, title tags, footer NAP, tel: links.

---

## `/local geo` — Geo-Targeting Audit

Audits Google Ads geo-targeting and local keyword strategy.

**Usage:**
```
/local geo "Business Name" "City, State"
/local geo "Business Name" --radius "25 miles" --services "plumbing, drain cleaning"
```

**Parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| Business Name | Yes | Business being audited |
| City, State | Yes | Primary service location |
| --radius | No | Service radius for targeting recommendations |
| --services | No | Comma-separated services for keyword suggestions |

**Key checks:** Targeting method (Presence only vs Presence or interest), location extensions, local keyword coverage, negative keywords, campaign structure, landing page alignment.

---

## `/local report` — Generate Report

Generates a comprehensive, client-ready local SEO report.

**Usage:**
```
/local report "Business Name" "City, State"
/local report "Business Name" --format pdf
/local report "Business Name" --competitors "Comp1, Comp2, Comp3"
```

**Parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| Business Name | Yes | Business being reported on |
| City, State | Yes | Primary location |
| --format | No | Output format: text (default), pdf, json |
| --competitors | No | Include competitive benchmarks |

**Output:** Full report with executive summary, component details, competitive benchmarks, priority actions, and 90-day roadmap.

---

## Chaining Commands

Run individual checks first, then generate a report:

```
/local gbp "Business Name"
/local nap "Business Name" "Address" "Phone"
/local reviews "Business Name" --competitors "Comp1, Comp2"
/local citations "Business Name" "City, State"
/local schema https://example.com
/local content https://example.com
/local report "Business Name" "City, State"
```

Or run everything at once:

```
/local audit "Business Name" "City, State"
```
