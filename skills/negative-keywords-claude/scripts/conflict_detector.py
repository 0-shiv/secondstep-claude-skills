#!/usr/bin/env python3
"""
Negative Keyword Conflict Detector
Finds where negative keywords block active keywords or converting search terms.
Prioritizes conflicts by conversion value at risk.
"""

import csv
import sys
import argparse
from typing import Dict, List, Optional, Set


def parse_keywords_csv(filepath: str) -> List[Dict]:
    """Parse active keywords CSV."""
    keywords = []
    with open(filepath, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            normalized = {k.strip().lower().replace(" ", "_"): v for k, v in row.items()}
            keyword = normalized.get("keyword", "")
            if not keyword:
                continue
            keywords.append({
                "keyword": keyword.strip().lower(),
                "match_type": normalized.get("match_type", "broad").strip().lower(),
                "campaign": normalized.get("campaign", "").strip(),
                "ad_group": normalized.get("ad_group", "").strip(),
                "impressions": int(normalized.get("impressions", "0").replace(",", "")),
                "clicks": int(normalized.get("clicks", "0").replace(",", "")),
                "conversions": float(normalized.get("conversions", "0").replace(",", "")),
                "conv_value": float(normalized.get("conversion_value", normalized.get("conv._value", "0")).replace(",", "").replace("$", "")),
            })
    return keywords


def parse_negatives_csv(filepath: str) -> List[Dict]:
    """Parse negative keywords CSV."""
    negatives = []
    with open(filepath, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            normalized = {k.strip().lower().replace(" ", "_"): v for k, v in row.items()}
            keyword = normalized.get("keyword", normalized.get("negative_keyword", ""))
            if not keyword:
                continue

            # Detect match type from syntax or column
            kw_clean = keyword.strip()
            if kw_clean.startswith("[") and kw_clean.endswith("]"):
                match_type = "exact"
                kw_clean = kw_clean[1:-1].strip().lower()
            elif kw_clean.startswith('"') and kw_clean.endswith('"'):
                match_type = "phrase"
                kw_clean = kw_clean[1:-1].strip().lower()
            else:
                match_type = normalized.get("match_type", "broad").strip().lower()
                kw_clean = kw_clean.lower()

            negatives.append({
                "keyword": kw_clean,
                "match_type": match_type,
                "campaign": normalized.get("campaign", "").strip(),
                "ad_group": normalized.get("ad_group", "").strip(),
                "level": normalized.get("level", "campaign").strip().lower(),
            })
    return negatives


def broad_negative_matches(negative: str, target: str) -> bool:
    """Check if a broad match negative blocks a target keyword/term.
    Broad negative blocks if ALL words in the negative appear in the target.
    """
    neg_words = set(negative.split())
    target_words = set(target.split())
    return neg_words.issubset(target_words)


def phrase_negative_matches(negative: str, target: str) -> bool:
    """Check if a phrase match negative blocks a target keyword/term.
    Phrase negative blocks if the negative phrase appears as a contiguous substring.
    """
    return negative in target


def exact_negative_matches(negative: str, target: str) -> bool:
    """Check if an exact match negative blocks a target keyword/term.
    Exact negative blocks only the exact same query.
    """
    return negative.strip() == target.strip()


def negative_matches_target(negative: Dict, target_text: str) -> bool:
    """Check if a negative keyword matches a target text based on match type."""
    mt = negative["match_type"]
    nk = negative["keyword"]

    if mt == "broad":
        return broad_negative_matches(nk, target_text)
    elif mt == "phrase":
        return phrase_negative_matches(nk, target_text)
    elif mt == "exact":
        return exact_negative_matches(nk, target_text)
    return False


def is_same_scope(negative: Dict, keyword: Dict) -> bool:
    """Check if a negative keyword could affect a given keyword based on campaign/ad group scope."""
    # Account-level negatives affect everything
    if negative["level"] == "account":
        return True
    # Campaign-level negatives affect all ad groups in that campaign
    if negative["level"] == "campaign":
        if not negative["campaign"] or negative["campaign"] == keyword.get("campaign", ""):
            return True
    # Ad group level negatives affect only that ad group
    if negative["level"] == "ad_group":
        if (negative["campaign"] == keyword.get("campaign", "") and
                negative["ad_group"] == keyword.get("ad_group", "")):
            return True
    # Shared list — assume affects everything (conservative)
    if negative["level"] in ("shared", "shared_list"):
        return True
    # If no campaign info, assume potential conflict (conservative)
    if not negative["campaign"]:
        return True
    return False


def detect_conflicts(keywords: List[Dict], negatives: List[Dict]) -> List[Dict]:
    """Detect all conflicts between negatives and active keywords."""
    conflicts = []

    for neg in negatives:
        for kw in keywords:
            if not is_same_scope(neg, kw):
                continue

            if negative_matches_target(neg, kw["keyword"]):
                # Calculate severity
                if kw["conversions"] > 0:
                    severity = "CRITICAL"
                    impact = kw["conv_value"]
                elif kw["clicks"] > 10:
                    severity = "HIGH"
                    impact = kw["clicks"] * 2  # Estimated value
                elif kw["impressions"] > 100:
                    severity = "MEDIUM"
                    impact = kw["impressions"] * 0.01
                else:
                    severity = "LOW"
                    impact = 0

                conflicts.append({
                    "negative": neg["keyword"],
                    "negative_match_type": neg["match_type"],
                    "negative_level": neg["level"],
                    "negative_campaign": neg["campaign"],
                    "blocked_keyword": kw["keyword"],
                    "blocked_match_type": kw["match_type"],
                    "blocked_campaign": kw["campaign"],
                    "blocked_ad_group": kw["ad_group"],
                    "conversions_at_risk": kw["conversions"],
                    "value_at_risk": kw["conv_value"],
                    "clicks": kw["clicks"],
                    "severity": severity,
                    "impact_score": impact,
                })

    # Sort by impact
    conflicts.sort(key=lambda x: x["impact_score"], reverse=True)
    return conflicts


def suggest_resolution(conflict: Dict) -> str:
    """Suggest resolution for a conflict."""
    neg_mt = conflict["negative_match_type"]

    if conflict["severity"] == "CRITICAL":
        if neg_mt == "broad":
            return f"Change negative to phrase match or remove. Converting keyword at risk."
        elif neg_mt == "phrase":
            return f"Change negative to exact match or remove. Converting keyword at risk."
        else:
            return f"Remove this exact match negative. It blocks a converting keyword."

    if neg_mt == "broad":
        return "Consider narrowing to phrase match to reduce over-blocking."
    elif neg_mt == "phrase":
        return "Consider narrowing to exact match or restructuring campaigns."
    return "Review and consider removing or restructuring."


def run_detection(keywords_file: str, negatives_file: str):
    """Run full conflict detection and output report."""
    keywords = parse_keywords_csv(keywords_file)
    negatives = parse_negatives_csv(negatives_file)

    if not keywords:
        print("ERROR: No keywords found in keywords file.")
        sys.exit(1)
    if not negatives:
        print("ERROR: No negatives found in negatives file.")
        sys.exit(1)

    print(f"\n{'='*70}")
    print("NEGATIVE KEYWORD CONFLICT DETECTION REPORT")
    print(f"{'='*70}")
    print(f"Active keywords analyzed: {len(keywords)}")
    print(f"Negative keywords analyzed: {len(negatives)}")

    conflicts = detect_conflicts(keywords, negatives)

    if not conflicts:
        print("\nNo conflicts detected. Your negative keywords are clean.")
        return

    print(f"\nTotal conflicts found: {len(conflicts)}")

    # Group by severity
    critical = [c for c in conflicts if c["severity"] == "CRITICAL"]
    high = [c for c in conflicts if c["severity"] == "HIGH"]
    medium = [c for c in conflicts if c["severity"] == "MEDIUM"]
    low = [c for c in conflicts if c["severity"] == "LOW"]

    total_value_at_risk = sum(c["value_at_risk"] for c in conflicts)
    total_conversions_at_risk = sum(c["conversions_at_risk"] for c in conflicts)

    print(f"  CRITICAL: {len(critical)}")
    print(f"  HIGH: {len(high)}")
    print(f"  MEDIUM: {len(medium)}")
    print(f"  LOW: {len(low)}")
    print(f"\nTotal conversion value at risk: ${total_value_at_risk:,.2f}/mo")
    print(f"Total conversions at risk: {total_conversions_at_risk:,.1f}/mo")

    for severity_label, severity_conflicts in [
        ("CRITICAL", critical),
        ("HIGH", high),
        ("MEDIUM", medium),
    ]:
        if not severity_conflicts:
            continue
        print(f"\n{severity_label} CONFLICTS:")
        print(f"{'-'*70}")
        for i, c in enumerate(severity_conflicts, 1):
            resolution = suggest_resolution(c)
            print(f"\n  {i}. Negative: \"{c['negative']}\" [{c['negative_match_type']}]")
            print(f"     Level: {c['negative_level']} | Campaign: {c['negative_campaign'] or 'N/A'}")
            print(f"     Blocks keyword: \"{c['blocked_keyword']}\" [{c['blocked_match_type']}]")
            print(f"     In campaign: {c['blocked_campaign'] or 'N/A'} / {c['blocked_ad_group'] or 'N/A'}")
            print(f"     Conversions at risk: {c['conversions_at_risk']:.1f} | Value: ${c['value_at_risk']:,.2f}")
            print(f"     Resolution: {resolution}")

    print(f"\n{'='*70}")
    print("END OF CONFLICT REPORT")
    print(f"{'='*70}\n")


def main():
    parser = argparse.ArgumentParser(description="Negative Keyword Conflict Detector")
    parser.add_argument("keywords_file", help="Path to active keywords CSV")
    parser.add_argument("negatives_file", help="Path to negative keywords CSV")
    args = parser.parse_args()

    run_detection(args.keywords_file, args.negatives_file)


if __name__ == "__main__":
    main()
