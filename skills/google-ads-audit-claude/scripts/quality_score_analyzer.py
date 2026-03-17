#!/usr/bin/env python3
"""
Quality Score Analyzer
Parses keyword reports, calculates QS distribution, QS-weighted CPC impact,
and outputs histogram data and summary statistics.
"""

import json
import sys
import os
from collections import Counter, defaultdict
from typing import Dict, List, Any, Optional


def load_account_data(filepath: str) -> Dict[str, Any]:
    """Load parsed account data JSON."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def extract_keyword_data(account_data: Dict[str, Any]) -> List[Dict]:
    """Extract keyword-level data from account data."""
    keywords_report = account_data.get("account_data", {}).get("keywords", {})
    if not keywords_report:
        print("Warning: No keyword report found in account data.")
        return []
    return keywords_report.get("data", [])


def calculate_qs_distribution(keywords: List[Dict]) -> Dict[str, Any]:
    """Calculate Quality Score distribution across all keywords."""
    qs_counter = Counter()
    qs_with_impressions = defaultdict(int)
    qs_with_cost = defaultdict(float)
    total_keywords = 0
    keywords_with_qs = 0

    for kw in keywords:
        qs = kw.get("quality_score")
        impressions = kw.get("impressions") or 0
        cost = kw.get("cost") or 0.0
        total_keywords += 1

        if qs is not None:
            qs_int = int(qs)
            qs_counter[qs_int] += 1
            qs_with_impressions[qs_int] += impressions
            qs_with_cost[qs_int] += cost
            keywords_with_qs += 1

    # Build histogram
    histogram = {}
    for score in range(1, 11):
        count = qs_counter.get(score, 0)
        histogram[str(score)] = {
            "keyword_count": count,
            "percentage": round(count / keywords_with_qs * 100, 1) if keywords_with_qs else 0,
            "total_impressions": qs_with_impressions.get(score, 0),
            "total_cost": round(qs_with_cost.get(score, 0), 2)
        }

    return {
        "total_keywords": total_keywords,
        "keywords_with_qs": keywords_with_qs,
        "keywords_without_qs": total_keywords - keywords_with_qs,
        "histogram": histogram
    }


def calculate_weighted_average_qs(keywords: List[Dict]) -> Dict[str, float]:
    """Calculate impression-weighted and cost-weighted average QS."""
    total_impressions = 0
    total_cost = 0.0
    qs_x_impressions = 0
    qs_x_cost = 0.0
    simple_sum = 0
    count = 0

    for kw in keywords:
        qs = kw.get("quality_score")
        if qs is None:
            continue
        qs = int(qs)
        impressions = kw.get("impressions") or 0
        cost = kw.get("cost") or 0.0

        simple_sum += qs
        count += 1
        qs_x_impressions += qs * impressions
        qs_x_cost += qs * cost
        total_impressions += impressions
        total_cost += cost

    return {
        "simple_average": round(simple_sum / count, 2) if count else 0,
        "impression_weighted": round(qs_x_impressions / total_impressions, 2) if total_impressions else 0,
        "cost_weighted": round(qs_x_cost / total_cost, 2) if total_cost else 0,
        "total_keywords_scored": count
    }


def calculate_cpc_impact(keywords: List[Dict]) -> Dict[str, Any]:
    """Estimate CPC premium paid due to low Quality Scores."""
    # Google Ads CPC discount/premium relative to QS 7 (neutral)
    # QS 10 = ~50% discount, QS 1 = ~400% premium
    qs_multipliers = {
        1: 4.0, 2: 2.5, 3: 1.67, 4: 1.25, 5: 1.0,
        6: 0.83, 7: 0.71, 8: 0.59, 9: 0.5, 10: 0.42
    }

    total_actual_cost = 0.0
    total_optimal_cost = 0.0
    low_qs_keywords = []

    for kw in keywords:
        qs = kw.get("quality_score")
        cost = kw.get("cost") or 0.0
        if qs is None or cost == 0:
            continue

        qs_int = int(qs)
        total_actual_cost += cost

        # Estimate what cost would be at QS 7
        current_mult = qs_multipliers.get(qs_int, 1.0)
        neutral_mult = qs_multipliers[7]
        estimated_optimal_cost = cost * (neutral_mult / current_mult) if current_mult else cost
        total_optimal_cost += estimated_optimal_cost

        if qs_int <= 5:
            low_qs_keywords.append({
                "keyword": kw.get("keyword", "unknown"),
                "campaign": kw.get("campaign_name", "unknown"),
                "quality_score": qs_int,
                "cost": round(cost, 2),
                "estimated_premium": round(cost - estimated_optimal_cost, 2),
                "impressions": kw.get("impressions", 0),
                "clicks": kw.get("clicks", 0)
            })

    # Sort by premium paid (highest waste first)
    low_qs_keywords.sort(key=lambda x: x["estimated_premium"], reverse=True)

    return {
        "total_actual_cost": round(total_actual_cost, 2),
        "total_optimal_cost": round(total_optimal_cost, 2),
        "total_qs_premium": round(total_actual_cost - total_optimal_cost, 2),
        "premium_percentage": round((total_actual_cost - total_optimal_cost) / total_actual_cost * 100, 1) if total_actual_cost else 0,
        "low_qs_keywords_count": len(low_qs_keywords),
        "top_10_wasteful": low_qs_keywords[:10]
    }


def analyze_qs_components(keywords: List[Dict]) -> Dict[str, Any]:
    """Analyze Quality Score sub-components."""
    components = {
        "expected_ctr": Counter(),
        "ad_relevance": Counter(),
        "landing_page_experience": Counter()
    }

    for kw in keywords:
        for comp_key, field in [
            ("expected_ctr", "expected_ctr"),
            ("ad_relevance", "ad_relevance"),
            ("landing_page_experience", "landing_page_experience")
        ]:
            value = kw.get(field)
            if value:
                components[comp_key][value] += 1

    return {
        comp: dict(counts) for comp, counts in components.items()
    }


def generate_summary(keywords: List[Dict]) -> Dict[str, Any]:
    """Generate complete QS analysis summary."""
    distribution = calculate_qs_distribution(keywords)
    averages = calculate_weighted_average_qs(keywords)
    cpc_impact = calculate_cpc_impact(keywords)
    components = analyze_qs_components(keywords)

    # Grade the account
    weighted_qs = averages["impression_weighted"]
    if weighted_qs >= 8:
        grade = "A"
    elif weighted_qs >= 7:
        grade = "B"
    elif weighted_qs >= 5:
        grade = "C"
    elif weighted_qs >= 3:
        grade = "D"
    else:
        grade = "F"

    return {
        "quality_score_analysis": {
            "grade": grade,
            "distribution": distribution,
            "averages": averages,
            "cpc_impact": cpc_impact,
            "component_breakdown": components,
            "recommendations": generate_recommendations(averages, cpc_impact, components)
        }
    }


def generate_recommendations(averages: Dict, cpc_impact: Dict, components: Dict) -> List[str]:
    """Generate actionable recommendations based on QS analysis."""
    recs = []
    weighted_qs = averages["impression_weighted"]

    if weighted_qs < 6:
        recs.append(f"CRITICAL: Impression-weighted QS is {weighted_qs}/10. Focus on improving ad relevance and landing pages for high-volume keywords.")

    premium = cpc_impact.get("total_qs_premium", 0)
    if premium > 0:
        recs.append(f"You're paying an estimated ${premium:,.2f} CPC premium due to low Quality Scores. Improving QS on the top 10 wasteful keywords could save ${min(premium, premium * 0.3):,.2f}/month.")

    below_avg_lp = components.get("landing_page_experience", {}).get("Below average", 0)
    if below_avg_lp > 5:
        recs.append(f"{below_avg_lp} keywords have 'Below Average' landing page experience. Audit landing page speed, mobile usability, and content relevance.")

    below_avg_ctr = components.get("expected_ctr", {}).get("Below average", 0)
    if below_avg_ctr > 5:
        recs.append(f"{below_avg_ctr} keywords have 'Below Average' expected CTR. Test new ad copy with stronger headlines and CTAs.")

    if not recs:
        recs.append("Quality Scores are healthy. Continue monitoring and testing ad copy for marginal improvements.")

    return recs


def main():
    if len(sys.argv) < 2:
        print("Usage: python quality_score_analyzer.py <account_data.json> [output.json]")
        print("\nAnalyzes Quality Score distribution and CPC impact from parsed Google Ads data.")
        sys.exit(1)

    input_path = os.path.abspath(sys.argv[1])
    output_path = sys.argv[2] if len(sys.argv) > 2 else "qs_analysis.json"
    output_path = os.path.abspath(output_path)

    print("Quality Score Analyzer")
    print("=" * 40)

    account_data = load_account_data(input_path)
    keywords = extract_keyword_data(account_data)

    if not keywords:
        print("No keyword data found. Ensure the account data includes a keyword report.")
        sys.exit(1)

    print(f"Analyzing {len(keywords)} keywords...")
    summary = generate_summary(keywords)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)

    # Print key stats
    qs = summary["quality_score_analysis"]
    print(f"\nQuality Score Grade: {qs['grade']}")
    print(f"Simple Average QS: {qs['averages']['simple_average']}")
    print(f"Impression-Weighted QS: {qs['averages']['impression_weighted']}")
    print(f"Estimated CPC Premium: ${qs['cpc_impact']['total_qs_premium']:,.2f}")
    print(f"\nOutput written to: {output_path}")


if __name__ == "__main__":
    main()
