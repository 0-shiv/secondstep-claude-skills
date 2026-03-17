#!/usr/bin/env python3
"""
Wasted Spend Calculator
Identifies wasted spend from: search term irrelevancy, display network on search campaigns,
geographic leakage, and low QS keywords. Calculates total monthly waste.
"""

import json
import sys
import os
from collections import defaultdict
from typing import Dict, List, Any


def load_account_data(filepath: str) -> Dict[str, Any]:
    """Load parsed account data JSON."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def get_report_data(account_data: Dict, report_type: str) -> List[Dict]:
    """Extract specific report data."""
    return account_data.get("account_data", {}).get(report_type, {}).get("data", [])


def calculate_search_term_waste(search_terms: List[Dict], keywords: List[Dict]) -> Dict[str, Any]:
    """Identify wasted spend from irrelevant search terms."""
    wasted_terms = []
    total_st_cost = 0.0
    wasted_cost = 0.0

    for st in search_terms:
        cost = st.get("cost") or 0.0
        conversions = st.get("conversions") or 0
        clicks = st.get("clicks") or 0
        total_st_cost += cost

        # Flag search terms with spend but no conversions
        if cost > 10 and conversions == 0 and clicks >= 3:
            wasted_terms.append({
                "search_term": st.get("search_term", "unknown"),
                "campaign": st.get("campaign_name", "unknown"),
                "cost": round(cost, 2),
                "clicks": clicks,
                "impressions": st.get("impressions", 0),
                "status": st.get("added_excluded", "None")
            })
            wasted_cost += cost

    # Sort by cost descending
    wasted_terms.sort(key=lambda x: x["cost"], reverse=True)

    return {
        "category": "search_term_irrelevancy",
        "total_search_term_cost": round(total_st_cost, 2),
        "wasted_cost": round(wasted_cost, 2),
        "waste_percentage": round(wasted_cost / total_st_cost * 100, 1) if total_st_cost else 0,
        "wasted_term_count": len(wasted_terms),
        "top_20_wasted": wasted_terms[:20],
        "recommendation": "Add these as negative keywords and review match type strategy."
    }


def calculate_network_waste(campaigns: List[Dict]) -> Dict[str, Any]:
    """Identify Display network spend on Search campaigns."""
    network_waste = []
    total_waste = 0.0

    for camp in campaigns:
        campaign_type = (camp.get("campaign_type") or "").lower()
        network = (camp.get("network") or "").lower()
        cost = camp.get("cost") or 0.0

        # Search campaigns spending on Display network
        if "search" in campaign_type and "display" in network:
            waste = cost * 0.15  # Estimate 15% of budget leaks to display
            network_waste.append({
                "campaign": camp.get("campaign_name", "unknown"),
                "campaign_type": camp.get("campaign_type", "unknown"),
                "total_cost": round(cost, 2),
                "estimated_display_waste": round(waste, 2),
                "network": camp.get("network", "unknown")
            })
            total_waste += waste

    return {
        "category": "display_network_leakage",
        "wasted_cost": round(total_waste, 2),
        "affected_campaigns": len(network_waste),
        "campaigns": network_waste,
        "recommendation": "Disable Display Network on all Search campaigns. Use dedicated Display campaigns instead."
    }


def calculate_geo_waste(campaigns: List[Dict]) -> Dict[str, Any]:
    """Identify geographic spend leakage."""
    geo_issues = []
    total_waste = 0.0

    for camp in campaigns:
        location_type = (camp.get("location_type") or "").lower()
        cost = camp.get("cost") or 0.0

        # Flag campaigns using "Presence or Interest" targeting
        if "interest" in location_type or "presence or interest" in location_type:
            # Estimate 5-20% of spend goes to non-local users
            waste = cost * 0.10
            geo_issues.append({
                "campaign": camp.get("campaign_name", "unknown"),
                "location_type": camp.get("location_type", "unknown"),
                "location": camp.get("location", "unknown"),
                "total_cost": round(cost, 2),
                "estimated_waste": round(waste, 2)
            })
            total_waste += waste

    return {
        "category": "geographic_leakage",
        "wasted_cost": round(total_waste, 2),
        "affected_campaigns": len(geo_issues),
        "campaigns": geo_issues,
        "recommendation": "Switch all campaigns to 'Presence: People in your targeted locations' and add geographic exclusions."
    }


def calculate_low_qs_waste(keywords: List[Dict]) -> Dict[str, Any]:
    """Calculate waste from low Quality Score keywords."""
    low_qs_waste = []
    total_waste = 0.0

    # QS premium multipliers relative to QS 7
    qs_premium = {1: 0.75, 2: 0.72, 3: 0.60, 4: 0.43, 5: 0.29, 6: 0.14}

    for kw in keywords:
        qs = kw.get("quality_score")
        cost = kw.get("cost") or 0.0
        if qs is None or cost == 0:
            continue

        qs_int = int(qs)
        if qs_int <= 6:
            premium_pct = qs_premium.get(qs_int, 0)
            waste = cost * premium_pct
            low_qs_waste.append({
                "keyword": kw.get("keyword", "unknown"),
                "campaign": kw.get("campaign_name", "unknown"),
                "quality_score": qs_int,
                "cost": round(cost, 2),
                "cpc_premium_waste": round(waste, 2),
                "expected_ctr": kw.get("expected_ctr", "N/A"),
                "ad_relevance": kw.get("ad_relevance", "N/A"),
                "landing_page_exp": kw.get("landing_page_experience", "N/A")
            })
            total_waste += waste

    low_qs_waste.sort(key=lambda x: x["cpc_premium_waste"], reverse=True)

    return {
        "category": "low_quality_score_premium",
        "wasted_cost": round(total_waste, 2),
        "low_qs_keyword_count": len(low_qs_waste),
        "top_20_wasteful": low_qs_waste[:20],
        "recommendation": "Improve ad relevance, landing pages, and expected CTR for these keywords. Pause keywords with QS 1-3 and >$50 spend with zero conversions."
    }


def calculate_zero_conversion_waste(keywords: List[Dict], lookback_days: int = 90) -> Dict[str, Any]:
    """Find keywords with significant spend but zero conversions."""
    zero_conv = []
    total_waste = 0.0

    for kw in keywords:
        cost = kw.get("cost") or 0.0
        conversions = kw.get("conversions") or 0
        clicks = kw.get("clicks") or 0

        if cost >= 50 and conversions == 0 and clicks >= 10:
            zero_conv.append({
                "keyword": kw.get("keyword", "unknown"),
                "campaign": kw.get("campaign_name", "unknown"),
                "match_type": kw.get("match_type", "unknown"),
                "cost": round(cost, 2),
                "clicks": clicks,
                "impressions": kw.get("impressions", 0)
            })
            total_waste += cost

    zero_conv.sort(key=lambda x: x["cost"], reverse=True)

    return {
        "category": "zero_conversion_keywords",
        "wasted_cost": round(total_waste, 2),
        "keyword_count": len(zero_conv),
        "top_20_wasteful": zero_conv[:20],
        "recommendation": "Pause or restructure these keywords. Consider tighter match types or better landing pages."
    }


def generate_waste_report(account_data: Dict) -> Dict[str, Any]:
    """Generate complete wasted spend report."""
    campaigns = get_report_data(account_data, "campaigns")
    keywords = get_report_data(account_data, "keywords")
    search_terms = get_report_data(account_data, "search_terms")

    waste_categories = []

    if search_terms:
        waste_categories.append(calculate_search_term_waste(search_terms, keywords))
    if campaigns:
        waste_categories.append(calculate_network_waste(campaigns))
        waste_categories.append(calculate_geo_waste(campaigns))
    if keywords:
        waste_categories.append(calculate_low_qs_waste(keywords))
        waste_categories.append(calculate_zero_conversion_waste(keywords))

    total_waste = sum(cat["wasted_cost"] for cat in waste_categories)
    total_account_spend = sum((kw.get("cost") or 0) for kw in keywords) if keywords else 0
    if not total_account_spend and campaigns:
        total_account_spend = sum((c.get("cost") or 0) for c in campaigns)

    return {
        "wasted_spend_analysis": {
            "total_monthly_waste": round(total_waste, 2),
            "total_account_spend": round(total_account_spend, 2),
            "waste_percentage": round(total_waste / total_account_spend * 100, 1) if total_account_spend else 0,
            "categories": waste_categories,
            "executive_summary": f"Estimated ${total_waste:,.2f}/month in wasted spend identified across {len(waste_categories)} categories, representing {round(total_waste / total_account_spend * 100, 1) if total_account_spend else 0}% of total spend."
        }
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python wasted_spend_calculator.py <account_data.json> [output.json]")
        sys.exit(1)

    input_path = os.path.abspath(sys.argv[1])
    output_path = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "wasted_spend.json")

    print("Wasted Spend Calculator")
    print("=" * 40)

    account_data = load_account_data(input_path)
    report = generate_waste_report(account_data)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)

    ws = report["wasted_spend_analysis"]
    print(f"\nTotal Monthly Waste: ${ws['total_monthly_waste']:,.2f}")
    print(f"Total Account Spend: ${ws['total_account_spend']:,.2f}")
    print(f"Waste Percentage: {ws['waste_percentage']}%")
    print(f"\nCategories analyzed: {len(ws['categories'])}")
    for cat in ws['categories']:
        print(f"  - {cat['category']}: ${cat['wasted_cost']:,.2f}")
    print(f"\nOutput written to: {output_path}")


if __name__ == "__main__":
    main()
