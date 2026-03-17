#!/usr/bin/env python3
"""
PMax Cannibalization Detector — Detects Performance Max search cannibalization.

Identifies where PMax campaigns are stealing branded and high-intent search traffic
from dedicated Search campaigns, quantifies the financial impact, and recommends
remediation strategies.

Usage:
    python cannibalization_detector.py --search search_data.csv --pmax pmax_data.csv --brand "BrandName"
    python cannibalization_detector.py --interactive
    python cannibalization_detector.py --search search.csv --pmax pmax.csv --brand "Acme Corp" --output report.json

Input CSV formats:
    Search data: campaign, keyword, match_type, impressions, clicks, conversions, cost, cpa, impression_share
    PMax data:   campaign, search_term, impressions, clicks, conversions, cost, cpa

Author: Shivendra Rawat (@0-shiv) | Second Step
"""

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class SearchTerm:
    """A search term from either PMax or Search campaign."""
    term: str
    campaign: str
    campaign_type: str  # "search" or "pmax"
    impressions: int = 0
    clicks: int = 0
    conversions: float = 0.0
    cost: float = 0.0
    cpa: float = 0.0
    is_branded: bool = False
    match_type: str = ""
    impression_share: float = 0.0


@dataclass
class CannibalizationResult:
    """Result of cannibalization analysis."""
    risk_score: int = 100  # 0-100, higher = lower risk
    risk_level: str = "None"
    brand_terms_in_pmax: int = 0
    branded_is_change: float = 0.0
    overlapping_terms: list = field(default_factory=list)
    estimated_cannibalized_convs: float = 0.0
    monthly_excess_cost: float = 0.0
    annual_excess_cost: float = 0.0
    brand_exclusions_active: bool = False
    critical_issues: list = field(default_factory=list)
    warnings: list = field(default_factory=list)
    remediation: list = field(default_factory=list)


def normalize_term(term: str) -> str:
    """Normalize a search term for comparison."""
    return re.sub(r'\s+', ' ', term.lower().strip())


def is_brand_term(term: str, brand_variants: list[str]) -> bool:
    """Check if a search term contains brand references."""
    normalized = normalize_term(term)
    for variant in brand_variants:
        if variant.lower() in normalized:
            return True
    return False


def generate_brand_variants(brand_name: str) -> list[str]:
    """Generate common brand name variants for matching."""
    variants = [brand_name]
    # Lowercase
    variants.append(brand_name.lower())
    # No spaces
    variants.append(brand_name.replace(" ", ""))
    # With common typos (swap adjacent chars)
    name = brand_name.lower()
    for i in range(len(name) - 1):
        typo = name[:i] + name[i+1] + name[i] + name[i+2:]
        variants.append(typo)
    # Domain variant
    variants.append(brand_name.lower().replace(" ", "") + ".com")
    # Remove duplicates while preserving order
    seen = set()
    unique = []
    for v in variants:
        v_lower = v.lower()
        if v_lower not in seen:
            seen.add(v_lower)
            unique.append(v)
    return unique


def load_search_data(filepath: str) -> list[SearchTerm]:
    """Load Search campaign data from CSV."""
    terms = []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            term = SearchTerm(
                term=row.get("keyword", row.get("search_term", "")),
                campaign=row.get("campaign", ""),
                campaign_type="search",
                impressions=int(float(row.get("impressions", 0))),
                clicks=int(float(row.get("clicks", 0))),
                conversions=float(row.get("conversions", 0)),
                cost=float(row.get("cost", 0)),
                cpa=float(row.get("cpa", 0)),
                match_type=row.get("match_type", ""),
                impression_share=float(row.get("impression_share", "0").replace("%", "")),
            )
            if term.conversions > 0 and term.cpa == 0:
                term.cpa = term.cost / term.conversions
            terms.append(term)
    return terms


def load_pmax_data(filepath: str) -> list[SearchTerm]:
    """Load PMax search terms data from CSV."""
    terms = []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            term = SearchTerm(
                term=row.get("search_term", row.get("keyword", "")),
                campaign=row.get("campaign", ""),
                campaign_type="pmax",
                impressions=int(float(row.get("impressions", 0))),
                clicks=int(float(row.get("clicks", 0))),
                conversions=float(row.get("conversions", 0)),
                cost=float(row.get("cost", 0)),
                cpa=float(row.get("cpa", 0)),
            )
            if term.conversions > 0 and term.cpa == 0:
                term.cpa = term.cost / term.conversions
            terms.append(term)
    return terms


def detect_cannibalization(
    search_terms: list[SearchTerm],
    pmax_terms: list[SearchTerm],
    brand_name: str,
    brand_exclusions_active: bool = False,
    pre_pmax_branded_is: float = 0.0,
    post_pmax_branded_is: float = 0.0,
) -> CannibalizationResult:
    """Run cannibalization detection analysis."""
    result = CannibalizationResult()
    result.brand_exclusions_active = brand_exclusions_active

    # Generate brand variants
    brand_variants = generate_brand_variants(brand_name)

    # Tag branded terms
    for term in search_terms:
        term.is_branded = is_brand_term(term.term, brand_variants)
    for term in pmax_terms:
        term.is_branded = is_brand_term(term.term, brand_variants)

    # Count branded terms in PMax
    branded_pmax = [t for t in pmax_terms if t.is_branded]
    result.brand_terms_in_pmax = len(branded_pmax)

    # Impression share change
    if pre_pmax_branded_is > 0 and post_pmax_branded_is > 0:
        result.branded_is_change = post_pmax_branded_is - pre_pmax_branded_is

    # Find overlapping terms
    search_term_map = {}
    for t in search_terms:
        key = normalize_term(t.term)
        if key not in search_term_map:
            search_term_map[key] = t
        else:
            # Merge data for same term
            existing = search_term_map[key]
            existing.impressions += t.impressions
            existing.clicks += t.clicks
            existing.conversions += t.conversions
            existing.cost += t.cost

    for pmax_term in pmax_terms:
        key = normalize_term(pmax_term.term)
        if key in search_term_map:
            search_match = search_term_map[key]
            overlap = {
                "term": pmax_term.term,
                "is_branded": pmax_term.is_branded,
                "pmax_impressions": pmax_term.impressions,
                "pmax_clicks": pmax_term.clicks,
                "pmax_conversions": pmax_term.conversions,
                "pmax_cost": pmax_term.cost,
                "pmax_cpa": pmax_term.cpa if pmax_term.cpa > 0 else (
                    pmax_term.cost / pmax_term.conversions if pmax_term.conversions > 0 else 0
                ),
                "search_impressions": search_match.impressions,
                "search_clicks": search_match.clicks,
                "search_conversions": search_match.conversions,
                "search_cost": search_match.cost,
                "search_cpa": search_match.cpa if search_match.cpa > 0 else (
                    search_match.cost / search_match.conversions if search_match.conversions > 0 else 0
                ),
            }
            result.overlapping_terms.append(overlap)

    # Calculate financial impact for branded overlaps
    branded_overlaps = [o for o in result.overlapping_terms if o["is_branded"]]
    total_excess_cost = 0.0
    total_cannibalized_convs = 0.0

    for overlap in branded_overlaps:
        if overlap["pmax_conversions"] > 0 and overlap["search_cpa"] > 0:
            pmax_cpa = overlap["pmax_cpa"]
            search_cpa = overlap["search_cpa"]
            if pmax_cpa > search_cpa:
                cpa_diff = pmax_cpa - search_cpa
                excess = cpa_diff * overlap["pmax_conversions"]
                total_excess_cost += excess
                total_cannibalized_convs += overlap["pmax_conversions"]

    result.estimated_cannibalized_convs = total_cannibalized_convs
    result.monthly_excess_cost = total_excess_cost
    result.annual_excess_cost = total_excess_cost * 12

    # Calculate risk score (0-100, higher = lower risk)
    score = 0

    # Brand exclusions (20 pts)
    if brand_exclusions_active:
        score += 20

    # Impression share stability (20 pts)
    if abs(result.branded_is_change) < 5:
        score += 20
    elif abs(result.branded_is_change) < 15:
        score += 10

    # Brand terms in PMax (20 pts)
    if result.brand_terms_in_pmax == 0:
        score += 20
    elif result.brand_terms_in_pmax < 5:
        score += 10

    # CPA comparison for overlapping terms (15 pts)
    if branded_overlaps:
        avg_pmax_cpa = sum(o["pmax_cpa"] for o in branded_overlaps if o["pmax_cpa"] > 0) / max(
            len([o for o in branded_overlaps if o["pmax_cpa"] > 0]), 1
        )
        avg_search_cpa = sum(o["search_cpa"] for o in branded_overlaps if o["search_cpa"] > 0) / max(
            len([o for o in branded_overlaps if o["search_cpa"] > 0]), 1
        )
        if avg_search_cpa > 0:
            if avg_pmax_cpa <= avg_search_cpa:
                score += 15
            elif avg_pmax_cpa <= avg_search_cpa * 1.1:
                score += 8
    else:
        score += 15  # No branded overlaps

    # No test data available, partial credit
    score += 5

    # Total branded volume (10 pts) — simplified assessment
    if result.brand_terms_in_pmax == 0:
        score += 10
    elif result.brand_terms_in_pmax < 3:
        score += 7

    result.risk_score = min(100, max(0, score))

    # Determine risk level
    if result.risk_score >= 86:
        result.risk_level = "None"
    elif result.risk_score >= 71:
        result.risk_level = "Low"
    elif result.risk_score >= 51:
        result.risk_level = "Moderate"
    elif result.risk_score >= 26:
        result.risk_level = "High"
    else:
        result.risk_level = "Critical"

    # Generate issues and recommendations
    if not brand_exclusions_active:
        result.critical_issues.append("No brand exclusions configured in PMax campaign")
        result.remediation.append("Enable campaign-level brand exclusions immediately")

    if result.brand_terms_in_pmax > 5:
        result.critical_issues.append(
            f"{result.brand_terms_in_pmax} brand terms found in PMax search terms"
        )
        result.remediation.append("Add brand name and variations to account-level negative keywords")

    if result.branded_is_change < -15:
        result.critical_issues.append(
            f"Branded Search impression share dropped {abs(result.branded_is_change):.1f}% since PMax launch"
        )
        result.remediation.append("Increase branded Search campaign bids to recapture impression share")

    if result.monthly_excess_cost > 0:
        result.warnings.append(
            f"Estimated monthly excess cost from cannibalization: ${result.monthly_excess_cost:,.2f}"
        )
        result.remediation.append("Consider reducing PMax budget and reallocating to branded Search")

    if result.estimated_cannibalized_convs > 0:
        result.warnings.append(
            f"Estimated {result.estimated_cannibalized_convs:.0f} branded conversions/month "
            f"served by PMax instead of Search"
        )

    if not result.remediation:
        result.remediation.append("Current setup appears healthy — continue monitoring monthly")

    return result


def print_report(result: CannibalizationResult, brand_name: str) -> None:
    """Print formatted cannibalization report."""
    print("\n" + "=" * 60)
    print("  PMax Cannibalization Detection Report")
    print("=" * 60)

    print(f"\n  Brand: {brand_name}")
    print(f"  Risk Score: {result.risk_score}/100 (higher = lower risk)")
    print(f"  Risk Level: {result.risk_level}")

    print(f"\n  Key Metrics:")
    print(f"    Brand terms in PMax: {result.brand_terms_in_pmax}")
    print(f"    Branded IS change: {result.branded_is_change:+.1f}%")
    print(f"    Brand exclusions active: {'Yes' if result.brand_exclusions_active else 'No'}")
    print(f"    Overlapping terms found: {len(result.overlapping_terms)}")

    if result.overlapping_terms:
        branded_overlaps = [o for o in result.overlapping_terms if o["is_branded"]]
        non_branded_overlaps = [o for o in result.overlapping_terms if not o["is_branded"]]

        if branded_overlaps:
            print(f"\n  Branded Overlapping Terms ({len(branded_overlaps)}):")
            print(f"  {'Term':<30} {'PMax CPA':>10} {'Search CPA':>10} {'PMax Conv':>10}")
            print(f"  {'─' * 62}")
            for o in sorted(branded_overlaps, key=lambda x: x["pmax_conversions"], reverse=True)[:15]:
                print(
                    f"  {o['term'][:30]:<30} "
                    f"${o['pmax_cpa']:>8.2f} "
                    f"${o['search_cpa']:>8.2f} "
                    f"{o['pmax_conversions']:>10.1f}"
                )

        if non_branded_overlaps:
            print(f"\n  Non-Branded Overlapping Terms ({len(non_branded_overlaps)}):")
            print(f"  {'Term':<30} {'PMax CPA':>10} {'Search CPA':>10} {'PMax Conv':>10}")
            print(f"  {'─' * 62}")
            for o in sorted(non_branded_overlaps, key=lambda x: x["pmax_conversions"], reverse=True)[:10]:
                print(
                    f"  {o['term'][:30]:<30} "
                    f"${o['pmax_cpa']:>8.2f} "
                    f"${o['search_cpa']:>8.2f} "
                    f"{o['pmax_conversions']:>10.1f}"
                )

    print(f"\n  Financial Impact:")
    print(f"    Estimated cannibalized conversions: {result.estimated_cannibalized_convs:.0f}/month")
    print(f"    Monthly excess cost: ${result.monthly_excess_cost:,.2f}")
    print(f"    Annual excess cost: ${result.annual_excess_cost:,.2f}")

    if result.critical_issues:
        print(f"\n  Critical Issues:")
        for issue in result.critical_issues:
            print(f"    [!] {issue}")

    if result.warnings:
        print(f"\n  Warnings:")
        for warning in result.warnings:
            print(f"    [~] {warning}")

    print(f"\n  Remediation Plan:")
    for i, action in enumerate(result.remediation, 1):
        print(f"    {i}. {action}")

    print("\n" + "=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="PMax Cannibalization Detector — Detect PMax search cannibalization"
    )
    parser.add_argument("--search", "-s", help="Search campaign data CSV")
    parser.add_argument("--pmax", "-p", help="PMax search terms CSV")
    parser.add_argument("--brand", "-b", help="Brand name to check for")
    parser.add_argument("--exclusions", action="store_true",
                        help="Brand exclusions are active")
    parser.add_argument("--pre-is", type=float, default=0,
                        help="Pre-PMax branded impression share (%%)")
    parser.add_argument("--post-is", type=float, default=0,
                        help="Post-PMax branded impression share (%%)")
    parser.add_argument("--output", "-o", help="Output JSON file path")
    parser.add_argument("--interactive", action="store_true",
                        help="Run in interactive mode")

    args = parser.parse_args()

    if args.interactive:
        brand = input("  Brand name: ").strip()
        print(f"  Brand variants: {generate_brand_variants(brand)}")
        print("  (Interactive mode requires CSV files — use --search and --pmax flags)")
        sys.exit(0)

    if not args.search or not args.pmax or not args.brand:
        parser.print_help()
        print("\n  Error: --search, --pmax, and --brand are required")
        sys.exit(1)

    search_terms = load_search_data(args.search)
    pmax_terms = load_pmax_data(args.pmax)

    result = detect_cannibalization(
        search_terms=search_terms,
        pmax_terms=pmax_terms,
        brand_name=args.brand,
        brand_exclusions_active=args.exclusions,
        pre_pmax_branded_is=args.pre_is,
        post_pmax_branded_is=args.post_is,
    )

    print_report(result, args.brand)

    if args.output:
        output = {
            "brand": args.brand,
            "risk_score": result.risk_score,
            "risk_level": result.risk_level,
            "brand_terms_in_pmax": result.brand_terms_in_pmax,
            "branded_is_change": result.branded_is_change,
            "overlapping_terms_count": len(result.overlapping_terms),
            "estimated_cannibalized_convs": result.estimated_cannibalized_convs,
            "monthly_excess_cost": result.monthly_excess_cost,
            "annual_excess_cost": result.annual_excess_cost,
            "critical_issues": result.critical_issues,
            "warnings": result.warnings,
            "remediation": result.remediation,
            "overlapping_terms": result.overlapping_terms,
        }
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(output, f, indent=2)
        print(f"\n  Results saved to: {args.output}")


if __name__ == "__main__":
    main()
