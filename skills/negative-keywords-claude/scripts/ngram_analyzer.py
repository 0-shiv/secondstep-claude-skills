#!/usr/bin/env python3
"""
N-Gram Analyzer for Negative Keyword Discovery
Extracts 1-gram, 2-gram, and 3-gram patterns from search term reports.
Calculates waste scores and prioritizes negative keyword recommendations.
"""

import csv
import sys
import argparse
from collections import defaultdict
from typing import Dict, List, Tuple, Optional

STOP_WORDS = {"a", "an", "the", "and", "or", "in", "on", "at", "to", "for", "of", "is", "it", "by", "with", "as"}

# Intent words to preserve (never remove as stop words)
INTENT_WORDS = {"how", "what", "why", "when", "where", "who", "free", "cheap", "best", "top", "buy", "hire", "cost", "price", "near", "vs", "review", "alternative"}


def clean_term(term: str) -> str:
    """Lowercase, strip punctuation (except hyphens), trim whitespace."""
    cleaned = term.lower().strip()
    cleaned = "".join(c for c in cleaned if c.isalnum() or c in (" ", "-"))
    return " ".join(cleaned.split())


def tokenize(term: str) -> List[str]:
    """Split search term into tokens, removing stop words but preserving intent words."""
    words = clean_term(term).split()
    return [w for w in words if w not in STOP_WORDS or w in INTENT_WORDS]


def extract_ngrams(tokens: List[str], n: int) -> List[str]:
    """Extract N-grams of size n from token list."""
    if len(tokens) < n:
        return []
    return [" ".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]


def parse_csv(filepath: str) -> List[Dict]:
    """Parse search term CSV. Handles Google Ads export format."""
    rows = []
    with open(filepath, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Normalize column names (Google Ads exports vary)
            normalized = {}
            for key, value in row.items():
                key_lower = key.strip().lower().replace(" ", "_")
                normalized[key_lower] = value

            # Extract required fields
            search_term = normalized.get("search_term", normalized.get("search_terms", ""))
            if not search_term:
                continue

            try:
                impressions = int(normalized.get("impressions", "0").replace(",", ""))
                clicks = int(normalized.get("clicks", "0").replace(",", ""))
                cost = float(normalized.get("cost", "0").replace(",", "").replace("$", ""))
                conversions = float(normalized.get("conversions", "0").replace(",", ""))
                conv_value = float(normalized.get("conversion_value", normalized.get("conv._value", "0")).replace(",", "").replace("$", ""))
            except (ValueError, AttributeError):
                continue

            rows.append({
                "search_term": search_term,
                "impressions": impressions,
                "clicks": clicks,
                "cost": cost,
                "conversions": conversions,
                "conv_value": conv_value,
            })
    return rows


def build_ngram_table(rows: List[Dict], n: int) -> Dict:
    """Build N-gram frequency table with aggregated metrics."""
    table = defaultdict(lambda: {
        "count": 0,
        "impressions": 0,
        "clicks": 0,
        "cost": 0.0,
        "conversions": 0.0,
        "conv_value": 0.0,
        "terms": set(),
    })

    for row in rows:
        tokens = tokenize(row["search_term"])
        ngrams = extract_ngrams(tokens, n)
        for ng in ngrams:
            entry = table[ng]
            entry["count"] += 1
            entry["impressions"] += row["impressions"]
            entry["clicks"] += row["clicks"]
            entry["cost"] += row["cost"]
            entry["conversions"] += row["conversions"]
            entry["conv_value"] += row["conv_value"]
            entry["terms"].add(row["search_term"])

    return dict(table)


def calculate_waste_score(
    ngram_cost: float,
    total_cost: float,
    ngram_conversions: float,
    ngram_count: int,
    total_terms: int,
    ngram_ctr: float,
    avg_ctr: float,
) -> float:
    """Calculate waste score 0-100 for an N-gram."""
    # Cost weight (40%)
    cost_weight = min((ngram_cost / max(total_cost, 1)) * 100 * 10, 100)

    # Zero conversion weight (30%)
    if ngram_conversions == 0:
        conv_weight = 100
    else:
        conv_weight = max(0, 50 - (ngram_conversions * 10))

    # Frequency weight (20%)
    freq_weight = min((ngram_count / max(total_terms, 1)) * 100 * 5, 100)

    # CTR weight (10%) — high CTR + no conversions = expensive waste
    if avg_ctr > 0 and ngram_conversions == 0:
        ctr_weight = min((ngram_ctr / avg_ctr) * 50, 100)
    else:
        ctr_weight = 0

    score = (cost_weight * 0.4) + (conv_weight * 0.3) + (freq_weight * 0.2) + (ctr_weight * 0.1)
    return round(min(score, 100), 1)


def assign_match_type(ngram: str, n: int, has_conversions: bool) -> str:
    """Assign recommended negative match type."""
    if has_conversions:
        return "REVIEW (converts in some contexts)"
    if n == 1:
        return "Broad"
    return "Phrase"


def assign_tier(waste_score: float) -> str:
    """Assign action tier based on waste score."""
    if waste_score >= 70:
        return "IMMEDIATE"
    elif waste_score >= 40:
        return "STRONG CANDIDATE"
    elif waste_score >= 20:
        return "MONITOR"
    return "KEEP"


def analyze(filepath: str, min_cost: float = 0, min_clicks: int = 1, top_n: int = 50):
    """Run full N-gram analysis on a search term CSV."""
    rows = parse_csv(filepath)
    if not rows:
        print("ERROR: No valid rows found in CSV.")
        sys.exit(1)

    # Filter
    rows = [r for r in rows if r["clicks"] >= min_clicks and r["cost"] >= min_cost]

    # Account totals
    total_cost = sum(r["cost"] for r in rows)
    total_clicks = sum(r["clicks"] for r in rows)
    total_impressions = sum(r["impressions"] for r in rows)
    total_conversions = sum(r["conversions"] for r in rows)
    total_terms = len(rows)
    avg_ctr = total_clicks / max(total_impressions, 1)

    print(f"\n{'='*70}")
    print(f"N-GRAM ANALYSIS REPORT")
    print(f"{'='*70}")
    print(f"Search terms analyzed: {total_terms:,}")
    print(f"Total cost: ${total_cost:,.2f}")
    print(f"Total conversions: {total_conversions:,.1f}")
    print(f"Average CTR: {avg_ctr*100:.2f}%")
    print()

    all_recommendations = []

    for n, label in [(1, "1-GRAM (UNIGRAMS)"), (2, "2-GRAM (BIGRAMS)"), (3, "3-GRAM (TRIGRAMS)")]:
        table = build_ngram_table(rows, n)

        scored = []
        for ngram, data in table.items():
            if data["clicks"] == 0:
                continue
            ngram_ctr = data["clicks"] / max(data["impressions"], 1)
            waste_score = calculate_waste_score(
                data["cost"], total_cost, data["conversions"],
                data["count"], total_terms, ngram_ctr, avg_ctr
            )
            tier = assign_tier(waste_score)
            match_type = assign_match_type(ngram, n, data["conversions"] > 0)
            scored.append({
                "ngram": ngram,
                "n": n,
                "count": data["count"],
                "impressions": data["impressions"],
                "clicks": data["clicks"],
                "cost": data["cost"],
                "conversions": data["conversions"],
                "waste_score": waste_score,
                "tier": tier,
                "match_type": match_type,
            })

        scored.sort(key=lambda x: x["waste_score"], reverse=True)

        print(f"\n{label}")
        print(f"{'-'*70}")
        print(f"{'N-Gram':<30} {'Count':>6} {'Cost':>10} {'Conv':>6} {'Waste':>6} {'Tier':<18} {'Match Type':<10}")
        print(f"{'-'*70}")

        for item in scored[:top_n]:
            print(
                f"{item['ngram']:<30} {item['count']:>6} "
                f"${item['cost']:>8,.2f} {item['conversions']:>6.1f} "
                f"{item['waste_score']:>5.1f} {item['tier']:<18} {item['match_type']:<10}"
            )

        # Collect waste items for summary
        waste_items = [s for s in scored if s["tier"] in ("IMMEDIATE", "STRONG CANDIDATE")]
        all_recommendations.extend(waste_items)

    # Summary
    immediate = [r for r in all_recommendations if r["tier"] == "IMMEDIATE"]
    strong = [r for r in all_recommendations if r["tier"] == "STRONG CANDIDATE"]

    print(f"\n{'='*70}")
    print("SUMMARY")
    print(f"{'='*70}")
    print(f"Tier 1 (Immediate) negatives: {len(immediate)}, total waste: ${sum(r['cost'] for r in immediate):,.2f}/mo")
    print(f"Tier 2 (Strong Candidate) negatives: {len(strong)}, total waste: ${sum(r['cost'] for r in strong):,.2f}/mo")
    total_savings = sum(r["cost"] for r in immediate) + sum(r["cost"] for r in strong)
    print(f"Estimated monthly savings: ${total_savings:,.2f}")
    print(f"Estimated annual savings: ${total_savings * 12:,.2f}")
    print()


def main():
    parser = argparse.ArgumentParser(description="N-Gram Analyzer for Negative Keyword Discovery")
    parser.add_argument("filepath", help="Path to search term CSV file")
    parser.add_argument("--min-cost", type=float, default=0, help="Minimum cost threshold for terms")
    parser.add_argument("--min-clicks", type=int, default=1, help="Minimum clicks threshold")
    parser.add_argument("--top-n", type=int, default=50, help="Number of top N-grams to display per category")
    args = parser.parse_args()

    analyze(args.filepath, args.min_cost, args.min_clicks, args.top_n)


if __name__ == "__main__":
    main()
