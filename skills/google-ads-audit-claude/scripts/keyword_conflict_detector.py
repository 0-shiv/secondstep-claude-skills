#!/usr/bin/env python3
"""
Keyword Conflict Detector
Detects keyword cannibalization across campaigns, negative keyword conflicts,
duplicate keywords, and match type conflicts.
"""

import json
import sys
import os
import re
from collections import defaultdict
from typing import Dict, List, Any, Set, Tuple


def load_account_data(filepath: str) -> Dict[str, Any]:
    """Load parsed account data JSON."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def normalize_keyword(keyword: str) -> str:
    """Normalize a keyword for comparison (lowercase, strip modifiers, collapse spaces)."""
    kw = keyword.lower().strip()
    # Remove match type indicators if present
    kw = re.sub(r'^[\[\]"+]|[\[\]"+]$', '', kw)
    kw = re.sub(r'\+', '', kw)
    # Collapse whitespace
    kw = re.sub(r'\s+', ' ', kw).strip()
    return kw


def get_keyword_tokens(keyword: str) -> Set[str]:
    """Get word tokens from a keyword for semantic comparison."""
    return set(normalize_keyword(keyword).split())


def detect_duplicates(keywords: List[Dict]) -> Dict[str, Any]:
    """Find exact duplicate keywords across campaigns and ad groups."""
    # Group by normalized keyword + match type
    keyword_map = defaultdict(list)

    for kw in keywords:
        keyword_text = kw.get("keyword", "")
        match_type = kw.get("match_type", "unknown")
        normalized = normalize_keyword(keyword_text)
        key = f"{normalized}|{match_type.lower()}"

        keyword_map[key].append({
            "keyword": keyword_text,
            "match_type": match_type,
            "campaign": kw.get("campaign_name", "unknown"),
            "ad_group": kw.get("ad_group_name", "unknown"),
            "cost": kw.get("cost") or 0.0,
            "impressions": kw.get("impressions") or 0,
            "conversions": kw.get("conversions") or 0,
            "quality_score": kw.get("quality_score")
        })

    # Find duplicates (same keyword+match in multiple locations)
    duplicates = []
    total_duplicate_cost = 0.0

    for key, instances in keyword_map.items():
        if len(instances) > 1:
            # Check if they're in different campaigns/ad groups
            locations = set(f"{i['campaign']}|{i['ad_group']}" for i in instances)
            if len(locations) > 1:
                total_cost = sum(i["cost"] for i in instances)
                duplicates.append({
                    "keyword": instances[0]["keyword"],
                    "match_type": instances[0]["match_type"],
                    "instance_count": len(instances),
                    "total_cost": round(total_cost, 2),
                    "instances": instances
                })
                # Waste = cost of all but the best-performing instance
                sorted_instances = sorted(instances, key=lambda x: x["conversions"], reverse=True)
                total_duplicate_cost += sum(i["cost"] for i in sorted_instances[1:])

    duplicates.sort(key=lambda x: x["total_cost"], reverse=True)

    return {
        "conflict_type": "exact_duplicates",
        "duplicate_count": len(duplicates),
        "estimated_waste": round(total_duplicate_cost, 2),
        "duplicates": duplicates[:20],
        "recommendation": "Consolidate duplicate keywords into a single campaign/ad group. Keep the instance with the best Quality Score and conversion history."
    }


def detect_match_type_conflicts(keywords: List[Dict]) -> Dict[str, Any]:
    """Find same keywords with different match types competing against each other."""
    # Group by normalized keyword (ignoring match type)
    keyword_groups = defaultdict(list)

    for kw in keywords:
        keyword_text = kw.get("keyword", "")
        normalized = normalize_keyword(keyword_text)
        keyword_groups[normalized].append({
            "keyword": keyword_text,
            "match_type": kw.get("match_type", "unknown"),
            "campaign": kw.get("campaign_name", "unknown"),
            "ad_group": kw.get("ad_group_name", "unknown"),
            "cost": kw.get("cost") or 0.0,
            "ctr": kw.get("ctr") or 0,
            "conversions": kw.get("conversions") or 0,
            "quality_score": kw.get("quality_score")
        })

    conflicts = []
    for normalized_kw, instances in keyword_groups.items():
        match_types = set(i["match_type"].lower() for i in instances)
        if len(match_types) > 1:
            # Same keyword exists in multiple match types
            campaigns = set(i["campaign"] for i in instances)
            if len(campaigns) > 1:  # Cross-campaign conflict is more serious
                conflicts.append({
                    "keyword": normalized_kw,
                    "match_types": list(match_types),
                    "campaign_count": len(campaigns),
                    "total_cost": round(sum(i["cost"] for i in instances), 2),
                    "instances": instances
                })

    conflicts.sort(key=lambda x: x["total_cost"], reverse=True)

    return {
        "conflict_type": "match_type_conflicts",
        "conflict_count": len(conflicts),
        "conflicts": conflicts[:20],
        "recommendation": "Use a tiered match type strategy: Exact in one campaign (high priority), Phrase/Broad in another with exact negatives to prevent overlap."
    }


def detect_cannibalization(keywords: List[Dict]) -> Dict[str, Any]:
    """Detect semantic keyword cannibalization where keywords compete for similar queries."""
    # Group keywords by campaign
    campaign_keywords = defaultdict(list)
    for kw in keywords:
        campaign_keywords[kw.get("campaign_name", "unknown")].append(kw)

    # Find cross-campaign overlaps using token similarity
    all_campaigns = list(campaign_keywords.keys())
    cannibalization_pairs = []

    for i, camp_a in enumerate(all_campaigns):
        for camp_b in all_campaigns[i + 1:]:
            for kw_a in campaign_keywords[camp_a]:
                tokens_a = get_keyword_tokens(kw_a.get("keyword", ""))
                if len(tokens_a) < 2:
                    continue
                for kw_b in campaign_keywords[camp_b]:
                    tokens_b = get_keyword_tokens(kw_b.get("keyword", ""))
                    if len(tokens_b) < 2:
                        continue

                    # Calculate Jaccard similarity
                    intersection = tokens_a & tokens_b
                    union = tokens_a | tokens_b
                    similarity = len(intersection) / len(union) if union else 0

                    if similarity >= 0.7 and normalize_keyword(kw_a.get("keyword", "")) != normalize_keyword(kw_b.get("keyword", "")):
                        cannibalization_pairs.append({
                            "keyword_a": kw_a.get("keyword"),
                            "campaign_a": camp_a,
                            "keyword_b": kw_b.get("keyword"),
                            "campaign_b": camp_b,
                            "similarity": round(similarity, 2),
                            "combined_cost": round((kw_a.get("cost") or 0) + (kw_b.get("cost") or 0), 2)
                        })

    # Deduplicate and sort
    seen = set()
    unique_pairs = []
    for pair in cannibalization_pairs:
        key = tuple(sorted([pair["keyword_a"], pair["keyword_b"]]))
        if key not in seen:
            seen.add(key)
            unique_pairs.append(pair)

    unique_pairs.sort(key=lambda x: x["combined_cost"], reverse=True)

    return {
        "conflict_type": "semantic_cannibalization",
        "pair_count": len(unique_pairs),
        "pairs": unique_pairs[:20],
        "recommendation": "Consolidate semantically similar keywords into a single campaign. Use negative keywords to prevent cross-campaign auction competition."
    }


def detect_negative_conflicts(keywords: List[Dict]) -> Dict[str, Any]:
    """
    Detect potential negative keyword conflicts.
    Note: Full detection requires negative keyword list data. This checks for
    keywords that may be blocked by negatives in other campaigns.
    """
    # Group by campaign
    campaign_keywords = defaultdict(set)
    campaign_data = defaultdict(list)

    for kw in keywords:
        campaign = kw.get("campaign_name", "unknown")
        normalized = normalize_keyword(kw.get("keyword", ""))
        campaign_keywords[campaign].add(normalized)
        campaign_data[campaign].append(kw)

    # Check if any campaign's keywords appear as potential negatives for another
    potential_conflicts = []
    campaigns = list(campaign_keywords.keys())

    for i, camp_a in enumerate(campaigns):
        for camp_b in campaigns[i + 1:]:
            # Find keywords in camp_a that contain words from camp_b keywords
            for kw_a in campaign_keywords[camp_a]:
                tokens_a = set(kw_a.split())
                for kw_b in campaign_keywords[camp_b]:
                    # If keyword B is a single word contained in keyword A,
                    # it could be a problematic negative
                    if kw_b in tokens_a and kw_b != kw_a and len(kw_b.split()) == 1:
                        potential_conflicts.append({
                            "blocked_keyword": kw_a,
                            "blocked_in": camp_a,
                            "potential_negative": kw_b,
                            "negative_from": camp_b
                        })

    return {
        "conflict_type": "potential_negative_conflicts",
        "conflict_count": len(potential_conflicts),
        "note": "Full negative keyword conflict detection requires negative keyword list export. These are potential conflicts based on keyword analysis.",
        "potential_conflicts": potential_conflicts[:20],
        "recommendation": "Export negative keyword lists and cross-reference with active keywords. Use shared negative keyword lists at the account level for consistency."
    }


def generate_conflict_report(account_data: Dict) -> Dict[str, Any]:
    """Generate complete keyword conflict report."""
    keywords = account_data.get("account_data", {}).get("keywords", {}).get("data", [])

    if not keywords:
        return {"error": "No keyword data found in account data."}

    duplicates = detect_duplicates(keywords)
    match_conflicts = detect_match_type_conflicts(keywords)
    cannibalization = detect_cannibalization(keywords)
    negative_conflicts = detect_negative_conflicts(keywords)

    total_issues = (
        duplicates["duplicate_count"] +
        match_conflicts["conflict_count"] +
        cannibalization["pair_count"] +
        negative_conflicts["conflict_count"]
    )

    return {
        "keyword_conflict_analysis": {
            "total_keywords_analyzed": len(keywords),
            "total_conflicts_found": total_issues,
            "estimated_waste_from_duplicates": duplicates["estimated_waste"],
            "conflicts": {
                "duplicates": duplicates,
                "match_type_conflicts": match_conflicts,
                "cannibalization": cannibalization,
                "negative_conflicts": negative_conflicts
            },
            "priority_actions": [
                f"Remove {duplicates['duplicate_count']} duplicate keywords (est. ${duplicates['estimated_waste']:,.2f} waste)",
                f"Resolve {match_conflicts['conflict_count']} match type conflicts with campaign-level negatives",
                f"Consolidate {cannibalization['pair_count']} cannibalized keyword pairs",
                f"Review {negative_conflicts['conflict_count']} potential negative keyword conflicts"
            ]
        }
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python keyword_conflict_detector.py <account_data.json> [output.json]")
        sys.exit(1)

    input_path = os.path.abspath(sys.argv[1])
    output_path = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else "keyword_conflicts.json")

    print("Keyword Conflict Detector")
    print("=" * 40)

    account_data = load_account_data(input_path)
    report = generate_conflict_report(account_data)

    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2)

    kca = report.get("keyword_conflict_analysis", {})
    print(f"\nKeywords analyzed: {kca.get('total_keywords_analyzed', 0)}")
    print(f"Total conflicts: {kca.get('total_conflicts_found', 0)}")
    print(f"Estimated waste from duplicates: ${kca.get('estimated_waste_from_duplicates', 0):,.2f}")
    print(f"\nOutput written to: {output_path}")


if __name__ == "__main__":
    main()
