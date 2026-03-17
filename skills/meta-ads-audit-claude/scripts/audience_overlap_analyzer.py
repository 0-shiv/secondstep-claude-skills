#!/usr/bin/env python3
"""
Meta Audience Overlap Analyzer
================================
Compares audience definitions and sizes to estimate overlap between ad sets,
identifies self-competition, and recommends exclusion strategies.

Usage:
    python audience_overlap_analyzer.py --input audiences.json
    python audience_overlap_analyzer.py --input audiences.csv --format csv
"""

import argparse
import json
import csv
import sys
from collections import defaultdict
from itertools import combinations
from typing import Dict, List, Optional, Tuple


# Overlap severity thresholds
OVERLAP_THRESHOLDS = {
    "healthy": 0.10,       # 0-10%
    "minor": 0.20,         # 10-20%
    "moderate": 0.30,      # 20-30%
    "significant": 0.50,   # 30-50%
    "critical": 1.0,       # > 50%
}

# Recommended funnel budget split
FUNNEL_BUDGET_SPLIT = {
    "prospecting": {"min": 0.50, "ideal": 0.65, "max": 0.80},
    "retargeting": {"min": 0.15, "ideal": 0.25, "max": 0.35},
    "retention": {"min": 0.05, "ideal": 0.10, "max": 0.15},
}


class AudienceOverlapAnalyzer:
    """Analyzes audience overlap and exclusion strategy for Meta Ads."""

    def __init__(self):
        self.audiences: List[Dict] = []
        self.overlap_pairs: List[Dict] = []

    def load_json(self, filepath: str) -> None:
        """Load audience data from JSON."""
        with open(filepath, "r") as f:
            data = json.load(f)
        if isinstance(data, list):
            self.audiences = data
        elif isinstance(data, dict):
            self.audiences = data.get("audiences", data.get("data", [data]))
        print(f"Loaded {len(self.audiences)} audiences from {filepath}")

    def load_csv(self, filepath: str) -> None:
        """Load audience data from CSV."""
        with open(filepath, "r") as f:
            reader = csv.DictReader(f)
            self.audiences = list(reader)
        print(f"Loaded {len(self.audiences)} audiences from {filepath}")

    def _safe_int(self, value, default: int = 0) -> int:
        """Safely convert value to integer."""
        if value is None:
            return default
        try:
            return int(str(value).replace(",", "").replace(" ", ""))
        except (ValueError, TypeError):
            return default

    def _safe_float(self, value, default: float = 0.0) -> float:
        """Safely convert value to float."""
        if value is None:
            return default
        try:
            return float(str(value).replace("%", "").replace("$", "").replace(",", ""))
        except (ValueError, TypeError):
            return default

    def _classify_audience_type(self, audience: Dict) -> str:
        """Classify audience as prospecting, retargeting, or retention."""
        name = str(audience.get("name", audience.get("audience_name", ""))).lower()
        audience_type = str(audience.get("type", audience.get("audience_type", ""))).lower()

        if any(kw in name for kw in ["customer", "purchaser", "buyer", "retention", "loyal"]):
            return "retention"
        if any(kw in name for kw in ["retarget", "remarket", "visitor", "engager", "cart"]):
            return "retargeting"
        if any(kw in name for kw in ["lookalike", "lal", "interest", "broad", "prospect", "cold"]):
            return "prospecting"
        if "custom" in audience_type and "website" in audience_type:
            return "retargeting"
        if "lookalike" in audience_type:
            return "prospecting"
        if "customer_list" in audience_type:
            return "retention"
        return "prospecting"

    def estimate_overlap(self, aud_a: Dict, aud_b: Dict) -> Dict:
        """Estimate overlap between two audiences based on available data."""
        name_a = aud_a.get("name", aud_a.get("audience_name", "Audience A"))
        name_b = aud_b.get("name", aud_b.get("audience_name", "Audience B"))
        size_a = self._safe_int(aud_a.get("size", aud_a.get("audience_size")))
        size_b = self._safe_int(aud_b.get("size", aud_b.get("audience_size")))

        # If explicit overlap is provided, use it
        overlap_pct = self._safe_float(aud_a.get(f"overlap_with_{name_b}"))
        if overlap_pct == 0:
            overlap_pct = self._safe_float(aud_b.get(f"overlap_with_{name_a}"))

        # If overlap data from Meta's tool is provided
        if overlap_pct == 0:
            overlap_pct = self._safe_float(
                aud_a.get("overlap_pct", aud_a.get("overlap_percentage"))
            )

        # Estimate overlap based on audience characteristics
        if overlap_pct == 0 and size_a > 0 and size_b > 0:
            type_a = self._classify_audience_type(aud_a)
            type_b = self._classify_audience_type(aud_b)

            # Heuristic overlap estimation
            smaller = min(size_a, size_b)
            larger = max(size_a, size_b)
            size_ratio = smaller / larger

            # Same funnel stage = higher estimated overlap
            if type_a == type_b:
                base_overlap = 0.25 * size_ratio
            elif {type_a, type_b} == {"prospecting", "retargeting"}:
                base_overlap = 0.15 * size_ratio
            else:
                base_overlap = 0.10 * size_ratio

            # Lookalike audiences from similar sources have higher overlap
            lal_a = "lookalike" in str(aud_a.get("name", "")).lower()
            lal_b = "lookalike" in str(aud_b.get("name", "")).lower()
            if lal_a and lal_b:
                base_overlap *= 1.5

            overlap_pct = round(min(base_overlap * 100, 95), 1)

        # Classify severity
        overlap_decimal = overlap_pct / 100
        if overlap_decimal <= OVERLAP_THRESHOLDS["healthy"]:
            severity = "Healthy"
            action = "No action needed"
        elif overlap_decimal <= OVERLAP_THRESHOLDS["minor"]:
            severity = "Minor"
            action = "Monitor, consider exclusions"
        elif overlap_decimal <= OVERLAP_THRESHOLDS["moderate"]:
            severity = "Moderate"
            action = "Add exclusions between audiences"
        elif overlap_decimal <= OVERLAP_THRESHOLDS["significant"]:
            severity = "Significant"
            action = "Restructure or consolidate"
        else:
            severity = "Critical"
            action = "Merge ad sets immediately"

        return {
            "audience_a": name_a,
            "audience_b": name_b,
            "size_a": size_a,
            "size_b": size_b,
            "overlap_pct": overlap_pct,
            "severity": severity,
            "action": action,
        }

    def analyze_exclusions(self) -> Dict:
        """Check exclusion strategy across audiences."""
        exclusion_results = {
            "total_audiences": len(self.audiences),
            "audiences_with_exclusions": 0,
            "exclusion_coverage_pct": 0.0,
            "issues": [],
        }

        for aud in self.audiences:
            exclusions = aud.get("exclusions", aud.get("excluded_audiences", []))
            if exclusions:
                exclusion_results["audiences_with_exclusions"] += 1

        if self.audiences:
            exclusion_results["exclusion_coverage_pct"] = round(
                exclusion_results["audiences_with_exclusions"]
                / len(self.audiences) * 100, 1
            )

        if exclusion_results["exclusion_coverage_pct"] < 50:
            exclusion_results["issues"].append(
                f"Only {exclusion_results['exclusion_coverage_pct']:.0f}% of "
                f"audiences have exclusions configured"
            )

        return exclusion_results

    def analyze_funnel_segmentation(self) -> Dict:
        """Assess funnel-based audience segmentation."""
        funnel_counts = defaultdict(int)
        funnel_budgets = defaultdict(float)

        for aud in self.audiences:
            funnel_stage = self._classify_audience_type(aud)
            funnel_counts[funnel_stage] += 1
            budget = self._safe_float(aud.get("budget", aud.get("daily_budget")))
            funnel_budgets[funnel_stage] += budget

        total_budget = sum(funnel_budgets.values())
        budget_split = {}
        if total_budget > 0:
            for stage, amount in funnel_budgets.items():
                budget_split[stage] = round(amount / total_budget * 100, 1)

        has_segmentation = len(funnel_counts) >= 2
        issues = []

        if not has_segmentation:
            issues.append("No funnel segmentation — all audiences in same tier")

        if "retargeting" not in funnel_counts:
            issues.append("No retargeting audiences configured")

        if total_budget > 0:
            prospecting_pct = funnel_budgets.get("prospecting", 0) / total_budget
            if prospecting_pct < FUNNEL_BUDGET_SPLIT["prospecting"]["min"]:
                issues.append(
                    f"Prospecting budget too low ({prospecting_pct*100:.0f}%) "
                    f"— target {FUNNEL_BUDGET_SPLIT['prospecting']['ideal']*100:.0f}%"
                )

        return {
            "funnel_counts": dict(funnel_counts),
            "budget_split": budget_split,
            "has_segmentation": has_segmentation,
            "issues": issues,
        }

    def analyze_lookalikes(self) -> Dict:
        """Assess lookalike audience quality."""
        lookalikes = []
        issues = []

        for aud in self.audiences:
            name = str(aud.get("name", aud.get("audience_name", ""))).lower()
            if "lookalike" in name or "lal" in name:
                source_size = self._safe_int(
                    aud.get("source_size", aud.get("source_audience_size"))
                )
                lal_pct = self._safe_float(
                    aud.get("lookalike_pct", aud.get("percentage"))
                )
                lookalikes.append({
                    "name": aud.get("name", aud.get("audience_name", "")),
                    "source_size": source_size,
                    "percentage": lal_pct,
                    "audience_size": self._safe_int(aud.get("size", aud.get("audience_size"))),
                })
                if source_size > 0 and source_size < 1000:
                    issues.append(
                        f"Lookalike '{aud.get('name', '')}' source has only "
                        f"{source_size:,} people (minimum: 1,000)"
                    )
                if lal_pct > 5:
                    issues.append(
                        f"Lookalike '{aud.get('name', '')}' uses {lal_pct}% "
                        f"(recommend 1-3% for conversion campaigns)"
                    )

        return {
            "count": len(lookalikes),
            "lookalikes": lookalikes,
            "issues": issues,
        }

    def run_analysis(self) -> Dict:
        """Run complete audience overlap analysis."""
        if not self.audiences:
            return {"error": "No audiences loaded."}

        # Pairwise overlap analysis
        self.overlap_pairs = []
        for aud_a, aud_b in combinations(self.audiences, 2):
            pair = self.estimate_overlap(aud_a, aud_b)
            self.overlap_pairs.append(pair)

        self.overlap_pairs.sort(key=lambda x: x["overlap_pct"], reverse=True)

        flagged = [p for p in self.overlap_pairs if p["overlap_pct"] > 30]
        critical = [p for p in self.overlap_pairs if p["severity"] == "Critical"]

        exclusion_results = self.analyze_exclusions()
        funnel_results = self.analyze_funnel_segmentation()
        lookalike_results = self.analyze_lookalikes()

        # Calculate score
        overlap_penalty = len(flagged) * 5 + len(critical) * 10
        exclusion_score = exclusion_results["exclusion_coverage_pct"] / 100 * 25
        funnel_score = 25 if funnel_results["has_segmentation"] else 0
        lookalike_penalty = len(lookalike_results["issues"]) * 5

        raw_score = max(0, 100 - overlap_penalty - lookalike_penalty) * 0.5 + \
                    exclusion_score + funnel_score
        overall_score = int(min(100, max(0, raw_score)))

        if overall_score >= 90:
            grade = "A+"
        elif overall_score >= 80:
            grade = "A"
        elif overall_score >= 70:
            grade = "B"
        elif overall_score >= 60:
            grade = "C"
        elif overall_score >= 40:
            grade = "D"
        else:
            grade = "F"

        return {
            "summary": {
                "total_audiences": len(self.audiences),
                "total_pairs_analyzed": len(self.overlap_pairs),
                "pairs_above_30pct": len(flagged),
                "critical_pairs": len(critical),
                "exclusion_coverage": exclusion_results["exclusion_coverage_pct"],
                "has_funnel_segmentation": funnel_results["has_segmentation"],
                "score": overall_score,
                "grade": grade,
            },
            "overlap_pairs": self.overlap_pairs[:20],  # Top 20
            "exclusions": exclusion_results,
            "funnel": funnel_results,
            "lookalikes": lookalike_results,
        }

    def print_report(self, results: Dict) -> None:
        """Print formatted overlap analysis report."""
        summary = results["summary"]
        print("\n" + "=" * 70)
        print("  META AUDIENCE OVERLAP ANALYSIS REPORT")
        print("=" * 70)
        print(f"\n  Score: {summary['score']}/100 (Grade: {summary['grade']})")
        print(f"  Total Audiences: {summary['total_audiences']}")
        print(f"  Pairs Analyzed: {summary['total_pairs_analyzed']}")
        print(f"  Pairs > 30% Overlap: {summary['pairs_above_30pct']}")
        print(f"  Critical Pairs (> 50%): {summary['critical_pairs']}")
        print(f"  Exclusion Coverage: {summary['exclusion_coverage']:.0f}%")
        print(f"  Funnel Segmentation: {'Yes' if summary['has_funnel_segmentation'] else 'No'}")

        # Overlap pairs
        print(f"\n{'─' * 70}")
        print("  TOP OVERLAP PAIRS")
        print(f"{'─' * 70}")
        print(f"  {'Audience A':<25} {'Audience B':<25} {'Overlap':>8} {'Severity':<12}")
        print(f"  {'─' * 66}")
        for pair in results["overlap_pairs"][:15]:
            name_a = pair["audience_a"][:23]
            name_b = pair["audience_b"][:23]
            print(
                f"  {name_a:<25} {name_b:<25} "
                f"{pair['overlap_pct']:>6.1f}% {pair['severity']:<12}"
            )

        # Funnel breakdown
        funnel = results["funnel"]
        print(f"\n{'─' * 70}")
        print("  FUNNEL SEGMENTATION")
        print(f"{'─' * 70}")
        for stage, count in funnel["funnel_counts"].items():
            budget_pct = funnel["budget_split"].get(stage, 0)
            print(f"  {stage.title():<20} {count:>3} audiences  Budget: {budget_pct:.0f}%")

        # Issues
        all_issues = (
            results["exclusions"]["issues"]
            + results["funnel"]["issues"]
            + results["lookalikes"]["issues"]
        )
        if all_issues:
            print(f"\n{'─' * 70}")
            print("  ISSUES & RECOMMENDATIONS")
            print(f"{'─' * 70}")
            for i, issue in enumerate(all_issues, 1):
                print(f"  {i}. {issue}")

        print("\n" + "=" * 70)


def main():
    parser = argparse.ArgumentParser(
        description="Meta Audience Overlap Analyzer"
    )
    parser.add_argument(
        "--input", "-i", required=True, help="Path to audience data (JSON or CSV)"
    )
    parser.add_argument(
        "--format", "-f", choices=["json", "csv"], default="json",
        help="Input file format (default: json)"
    )
    parser.add_argument(
        "--output", "-o", help="Output JSON file (optional)"
    )
    args = parser.parse_args()

    analyzer = AudienceOverlapAnalyzer()
    if args.format == "csv":
        analyzer.load_csv(args.input)
    else:
        analyzer.load_json(args.input)

    results = analyzer.run_analysis()
    analyzer.print_report(results)

    if args.output:
        with open(args.output, "w") as f:
            json.dump(results, f, indent=2, default=str)
        print(f"\nResults saved to {args.output}")


if __name__ == "__main__":
    main()
