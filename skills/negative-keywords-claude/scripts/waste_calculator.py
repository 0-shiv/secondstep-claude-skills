#!/usr/bin/env python3
"""
Negative Keyword Waste Calculator
Quantifies budget waste from irrelevant search terms, competitor clicks,
informational queries, geographic leakage, and job seeker clicks.
Outputs dollar amounts with projected annual savings.
"""

import csv
import sys
import re
import argparse
from typing import Dict, List, Set

# Pattern definitions for waste categories
JOB_PATTERNS = {
    "job", "jobs", "career", "careers", "hiring", "salary", "salaries",
    "resume", "interview", "internship", "intern", "employment", "employer",
    "recruit", "recruitment", "glassdoor", "indeed", "linkedin", "vacancy",
    "vacancies", "position", "work from home", "remote job", "part time",
    "full time", "apply", "application",
}

FREE_PATTERNS = {
    "free", "freeware", "open source", "opensource", "no cost", "gratis",
    "complimentary", "free download", "free online", "free app",
}

INFORMATIONAL_PATTERNS = {
    "how to", "what is", "what are", "why does", "why do", "guide",
    "tutorial", "tips", "examples", "definition", "meaning", "history of",
    "origin of", "explain", "difference between", "introduction to",
    "learn", "course", "class", "training",
}

DIY_PATTERNS = {
    "diy", "yourself", "homemade", "self", "template", "free template",
    "how to make", "how to build", "how to create", "how to fix",
}

COMPLAINT_PATTERNS = {
    "scam", "fraud", "lawsuit", "complaint", "ripoff", "rip off",
    "bbb", "better business bureau", "problem", "issue", "broken",
    "refund", "return", "cancel", "cancellation",
}

ACADEMIC_PATTERNS = {
    "essay", "thesis", "dissertation", "research paper", "pdf",
    "scholarly", "academic", "university", "college", "school", "student",
    "wiki", "wikipedia",
}


def parse_csv(filepath: str) -> List[Dict]:
    """Parse search term report CSV."""
    rows = []
    with open(filepath, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            normalized = {k.strip().lower().replace(" ", "_"): v for k, v in row.items()}
            search_term = normalized.get("search_term", normalized.get("search_terms", ""))
            if not search_term:
                continue
            try:
                rows.append({
                    "search_term": search_term.strip().lower(),
                    "impressions": int(normalized.get("impressions", "0").replace(",", "")),
                    "clicks": int(normalized.get("clicks", "0").replace(",", "")),
                    "cost": float(normalized.get("cost", "0").replace(",", "").replace("$", "")),
                    "conversions": float(normalized.get("conversions", "0").replace(",", "")),
                    "conv_value": float(normalized.get("conversion_value", normalized.get("conv._value", "0")).replace(",", "").replace("$", "")),
                    "campaign": normalized.get("campaign", ""),
                })
            except (ValueError, AttributeError):
                continue
    return rows


def matches_pattern(term: str, patterns: Set[str]) -> bool:
    """Check if a search term matches any pattern in the set."""
    for pattern in patterns:
        if " " in pattern:
            if pattern in term:
                return True
        else:
            if pattern in term.split():
                return True
    return False


def classify_waste(rows: List[Dict], competitors: List[str] = None) -> Dict:
    """Classify each search term into waste categories."""
    categories = {
        "irrelevant": [],
        "competitor": [],
        "informational": [],
        "job_seeker": [],
        "freebie": [],
        "diy": [],
        "complaint": [],
        "academic": [],
        "relevant": [],
    }

    competitor_set = set(c.lower() for c in (competitors or []))

    for row in rows:
        term = row["search_term"]
        classified = False

        # Job seeker check
        if matches_pattern(term, JOB_PATTERNS):
            categories["job_seeker"].append(row)
            classified = True

        # Free/freebie check
        if matches_pattern(term, FREE_PATTERNS):
            categories["freebie"].append(row)
            classified = True

        # Informational check
        if matches_pattern(term, INFORMATIONAL_PATTERNS):
            categories["informational"].append(row)
            classified = True

        # DIY check
        if matches_pattern(term, DIY_PATTERNS):
            categories["diy"].append(row)
            classified = True

        # Competitor check
        if competitor_set:
            for comp in competitor_set:
                if comp in term:
                    categories["competitor"].append(row)
                    classified = True
                    break

        # Complaint check
        if matches_pattern(term, COMPLAINT_PATTERNS):
            categories["complaint"].append(row)
            classified = True

        # Academic check
        if matches_pattern(term, ACADEMIC_PATTERNS):
            categories["academic"].append(row)
            classified = True

        # High cost, zero conversion check
        if not classified and row["conversions"] == 0 and row["cost"] > 10:
            categories["irrelevant"].append(row)
            classified = True

        if not classified:
            categories["relevant"].append(row)

    return categories


def calculate_category_waste(rows: List[Dict], account_conv_rate: float) -> Dict:
    """Calculate waste for a category of search terms."""
    total_cost = sum(r["cost"] for r in rows)
    total_clicks = sum(r["clicks"] for r in rows)
    total_conversions = sum(r["conversions"] for r in rows)
    total_impressions = sum(r["impressions"] for r in rows)

    if total_clicks > 0:
        category_conv_rate = total_conversions / total_clicks
    else:
        category_conv_rate = 0

    # Waste = cost * (1 - category_performance / account_performance)
    if account_conv_rate > 0 and category_conv_rate < account_conv_rate:
        waste_ratio = 1 - (category_conv_rate / account_conv_rate)
    elif total_conversions == 0:
        waste_ratio = 1.0
    else:
        waste_ratio = 0

    waste_amount = total_cost * waste_ratio

    return {
        "terms": len(rows),
        "cost": total_cost,
        "clicks": total_clicks,
        "conversions": total_conversions,
        "conv_rate": category_conv_rate,
        "waste_ratio": waste_ratio,
        "waste_amount": waste_amount,
    }


def run_calculator(filepath: str, competitors: List[str] = None, cpa: float = None, roas: float = None):
    """Run full waste calculation."""
    rows = parse_csv(filepath)
    if not rows:
        print("ERROR: No valid rows found.")
        sys.exit(1)

    # Account totals
    total_cost = sum(r["cost"] for r in rows)
    total_clicks = sum(r["clicks"] for r in rows)
    total_conversions = sum(r["conversions"] for r in rows)
    total_conv_value = sum(r["conv_value"] for r in rows)
    total_impressions = sum(r["impressions"] for r in rows)
    account_conv_rate = total_conversions / max(total_clicks, 1)
    account_cpa = total_cost / max(total_conversions, 1) if total_conversions > 0 else (cpa or 0)
    account_roas = total_conv_value / max(total_cost, 1) if total_cost > 0 else (roas or 0)

    if cpa:
        account_cpa = cpa
    if roas:
        account_roas = roas

    # Classify
    categories = classify_waste(rows, competitors)

    # Calculate waste per category
    waste_results = {}
    waste_categories = {
        "job_seeker": "Job Seeker Clicks",
        "freebie": "Freebie Hunter Clicks",
        "informational": "Informational Queries",
        "diy": "DIY/Self-Service",
        "competitor": "Competitor Clicks",
        "complaint": "Complaint/Review Clicks",
        "academic": "Academic/Research Clicks",
        "irrelevant": "Other Irrelevant Terms",
    }

    for key, label in waste_categories.items():
        if categories[key]:
            waste_results[label] = calculate_category_waste(categories[key], account_conv_rate)

    # Total waste
    total_waste = sum(w["waste_amount"] for w in waste_results.values())
    waste_pct = (total_waste / max(total_cost, 1)) * 100
    recovery_rate = 0.80

    # Output
    print(f"\n{'='*70}")
    print("NEGATIVE KEYWORD WASTE CALCULATOR REPORT")
    print(f"{'='*70}")
    print(f"\nAccount Summary:")
    print(f"  Total Spend:        ${total_cost:>12,.2f}")
    print(f"  Total Clicks:       {total_clicks:>12,}")
    print(f"  Total Conversions:  {total_conversions:>12,.1f}")
    print(f"  Conv. Rate:         {account_conv_rate*100:>11.2f}%")
    print(f"  CPA:                ${account_cpa:>12,.2f}")
    if account_roas > 0:
        print(f"  ROAS:               {account_roas:>12,.2f}x")

    print(f"\n{'='*70}")
    print("WASTE BREAKDOWN")
    print(f"{'='*70}")
    print(f"\n{'Category':<30} {'Terms':>6} {'Cost':>12} {'Waste':>12} {'% Budget':>9}")
    print(f"{'-'*70}")

    for label, data in sorted(waste_results.items(), key=lambda x: x[1]["waste_amount"], reverse=True):
        pct = (data["waste_amount"] / max(total_cost, 1)) * 100
        print(f"{label:<30} {data['terms']:>6} ${data['cost']:>10,.2f} ${data['waste_amount']:>10,.2f} {pct:>8.1f}%")

    print(f"{'-'*70}")
    print(f"{'TOTAL WASTE':<30} {'':>6} {'':>12} ${total_waste:>10,.2f} {waste_pct:>8.1f}%")

    print(f"\n{'='*70}")
    print("SAVINGS PROJECTION")
    print(f"{'='*70}")
    monthly_savings = total_waste * recovery_rate
    annual_savings = monthly_savings * 12

    print(f"\n  Recovery Rate (estimated):     {recovery_rate*100:.0f}%")
    print(f"  Monthly Savings:               ${monthly_savings:>12,.2f}")
    print(f"  Annual Savings:                ${annual_savings:>12,.2f}")

    if account_cpa > 0:
        additional_conv_mo = monthly_savings / account_cpa
        additional_conv_yr = annual_savings / account_cpa
        print(f"\n  Additional conversions/mo:     {additional_conv_mo:>12,.1f}")
        print(f"  Additional conversions/yr:     {additional_conv_yr:>12,.1f}")

    if account_roas > 0:
        additional_rev_mo = monthly_savings * account_roas
        additional_rev_yr = annual_savings * account_roas
        print(f"\n  Additional revenue/mo:         ${additional_rev_mo:>12,.2f}")
        print(f"  Additional revenue/yr:         ${additional_rev_yr:>12,.2f}")

    print(f"\n{'='*70}")
    print("END OF WASTE REPORT")
    print(f"{'='*70}\n")


def main():
    parser = argparse.ArgumentParser(description="Negative Keyword Waste Calculator")
    parser.add_argument("filepath", help="Path to search term CSV")
    parser.add_argument("--competitors", nargs="*", help="Competitor brand names")
    parser.add_argument("--cpa", type=float, help="Override CPA for savings calculation")
    parser.add_argument("--roas", type=float, help="Override ROAS for revenue calculation")
    args = parser.parse_args()

    run_calculator(args.filepath, args.competitors, args.cpa, args.roas)


if __name__ == "__main__":
    main()
