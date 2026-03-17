#!/usr/bin/env python3
"""
Calculate audience overlap between Meta ad sets.

Estimates overlap based on audience definitions and targeting parameters.
For exact overlap, use Meta's Audience Overlap Tool in Ads Manager.

Usage:
    python overlap_calculator.py --input audiences.json
    python overlap_calculator.py --input audiences.json --threshold 30
"""

import argparse
import json
import os
import sys
from datetime import datetime
from itertools import combinations
from typing import Any


def estimate_overlap(audience_a: dict, audience_b: dict) -> dict:
    """
    Estimate overlap between two audiences based on targeting parameters.

    This is a heuristic estimation. For exact numbers, use Meta's
    Audience Overlap Tool in Ads Manager.
    """
    overlap_score = 0.0
    overlap_reasons = []

    # Check geographic overlap
    geo_a = set(audience_a.get("locations", []))
    geo_b = set(audience_b.get("locations", []))
    if geo_a and geo_b:
        geo_overlap = len(geo_a & geo_b) / max(len(geo_a | geo_b), 1)
        overlap_score += geo_overlap * 30  # Geography weighted at 30%
        if geo_overlap > 0.5:
            overlap_reasons.append(f"Geographic overlap: {geo_overlap:.0%}")
    elif not geo_a or not geo_b:
        overlap_score += 30  # If either is broad geo, assume full overlap
        overlap_reasons.append("One or both audiences have no geographic restriction")

    # Check age/gender overlap
    age_a = (audience_a.get("age_min", 18), audience_a.get("age_max", 65))
    age_b = (audience_b.get("age_min", 18), audience_b.get("age_max", 65))
    age_overlap_start = max(age_a[0], age_b[0])
    age_overlap_end = min(age_a[1], age_b[1])
    if age_overlap_end > age_overlap_start:
        age_range_a = age_a[1] - age_a[0]
        age_range_b = age_b[1] - age_b[0]
        age_overlap_range = age_overlap_end - age_overlap_start
        age_overlap_pct = age_overlap_range / max(min(age_range_a, age_range_b), 1)
        overlap_score += min(age_overlap_pct, 1.0) * 15
        if age_overlap_pct > 0.7:
            overlap_reasons.append(f"Age overlap: {age_overlap_start}-{age_overlap_end}")

    gender_a = audience_a.get("gender", "all")
    gender_b = audience_b.get("gender", "all")
    if gender_a == gender_b or gender_a == "all" or gender_b == "all":
        overlap_score += 10
    # Different genders = 0 overlap contribution

    # Check interest/behavior overlap
    interests_a = set(audience_a.get("interests", []))
    interests_b = set(audience_b.get("interests", []))
    if interests_a and interests_b:
        interest_overlap = len(interests_a & interests_b) / max(len(interests_a | interests_b), 1)
        overlap_score += interest_overlap * 25
        shared = interests_a & interests_b
        if shared:
            overlap_reasons.append(f"Shared interests: {', '.join(list(shared)[:3])}")
    elif not interests_a or not interests_b:
        overlap_score += 15  # Broad targeting overlaps with everything

    # Check audience type overlap
    type_a = audience_a.get("type", "")
    type_b = audience_b.get("type", "")

    if type_a == type_b == "lookalike":
        source_a = audience_a.get("source", "")
        source_b = audience_b.get("source", "")
        pct_a = audience_a.get("lookalike_pct", 1)
        pct_b = audience_b.get("lookalike_pct", 1)
        if source_a == source_b:
            overlap_score += 20
            overlap_reasons.append(f"Same lookalike source: {source_a}")
        if abs(pct_a - pct_b) <= 2:
            overlap_score += 5
            overlap_reasons.append(f"Similar lookalike %: {pct_a}% vs {pct_b}%")

    # Check custom audience overlap
    custom_a = set(audience_a.get("custom_audiences", []))
    custom_b = set(audience_b.get("custom_audiences", []))
    if custom_a and custom_b:
        custom_overlap = len(custom_a & custom_b) / max(len(custom_a | custom_b), 1)
        overlap_score += custom_overlap * 20
        if custom_overlap > 0:
            overlap_reasons.append("Shared custom audiences")

    # Check exclusion mitigation
    exclusions_a = set(audience_a.get("exclusions", []))
    exclusions_b = set(audience_b.get("exclusions", []))
    # If A excludes B's audience or vice versa, reduce overlap
    name_a = audience_a.get("name", "")
    name_b = audience_b.get("name", "")
    if name_a in exclusions_b or name_b in exclusions_a:
        overlap_score *= 0.3  # Significant reduction
        overlap_reasons.append("Exclusions partially mitigate overlap")

    return {
        "audience_a": audience_a.get("name", "Unknown A"),
        "audience_b": audience_b.get("name", "Unknown B"),
        "estimated_overlap_pct": round(min(overlap_score, 100), 1),
        "reasons": overlap_reasons,
        "recommendation": get_overlap_recommendation(min(overlap_score, 100)),
    }


def get_overlap_recommendation(overlap_pct: float) -> str:
    """Return recommendation based on overlap percentage."""
    if overlap_pct > 50:
        return "CRITICAL: Merge these audiences or add mutual exclusions immediately"
    elif overlap_pct > 30:
        return "HIGH: Add exclusions between these audiences to prevent self-competition"
    elif overlap_pct > 20:
        return "MODERATE: Consider adding exclusions; monitor for delivery issues"
    elif overlap_pct > 10:
        return "LOW: Minor overlap, monitor but no immediate action needed"
    else:
        return "OK: Healthy audience separation"


def calculate_all_overlaps(audiences: list[dict], threshold: float = 0) -> dict:
    """Calculate pairwise overlap for all audience combinations."""
    pairs = list(combinations(range(len(audiences)), 2))
    results = []

    for i, j in pairs:
        result = estimate_overlap(audiences[i], audiences[j])
        if result["estimated_overlap_pct"] >= threshold:
            results.append(result)

    results.sort(key=lambda x: x["estimated_overlap_pct"], reverse=True)

    # Summary stats
    total_pairs = len(pairs)
    overlapping_pairs = len([r for r in results if r["estimated_overlap_pct"] > 30])
    critical_pairs = len([r for r in results if r["estimated_overlap_pct"] > 50])

    return {
        "metadata": {
            "calculated_at": datetime.now().isoformat(),
            "total_audiences": len(audiences),
            "total_pairs_analyzed": total_pairs,
            "threshold_used": threshold,
        },
        "summary": {
            "pairs_above_30pct": overlapping_pairs,
            "pairs_above_50pct": critical_pairs,
            "avg_overlap": round(sum(r["estimated_overlap_pct"] for r in results) / len(results), 1) if results else 0,
            "max_overlap": results[0]["estimated_overlap_pct"] if results else 0,
            "overlap_health": "CRITICAL" if critical_pairs > 0 else "WARNING" if overlapping_pairs > 0 else "HEALTHY",
        },
        "pairs": results,
    }


def main():
    parser = argparse.ArgumentParser(description="Calculate Meta audience overlap")
    parser.add_argument("--input", "-i", required=True, help="Path to audiences JSON file")
    parser.add_argument("--output", "-o", default=None, help="Output report path")
    parser.add_argument("--threshold", "-t", type=float, default=0, help="Minimum overlap % to include (default: 0)")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Error: File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    with open(args.input, "r") as f:
        data = json.load(f)
        audiences = data if isinstance(data, list) else data.get("audiences", [data])

    report = calculate_all_overlaps(audiences, args.threshold)

    if args.output:
        with open(args.output, "w") as f:
            json.dump(report, f, indent=2)
        print(f"Overlap report written to {args.output}")
    else:
        print(json.dumps(report, indent=2))

    # Summary to stderr
    s = report["summary"]
    print(f"\n--- Audience Overlap Summary ---", file=sys.stderr)
    print(f"Health: {s['overlap_health']}", file=sys.stderr)
    print(f"Pairs > 30% overlap: {s['pairs_above_30pct']}", file=sys.stderr)
    print(f"Pairs > 50% overlap: {s['pairs_above_50pct']}", file=sys.stderr)
    print(f"Max overlap: {s['max_overlap']}%", file=sys.stderr)


if __name__ == "__main__":
    main()
