#!/usr/bin/env python3
"""
Calculate Meta Ads Health Score from sub-dimension scores.

Applies weighted averages across 7 audit dimensions to produce
a composite health score (0-100) with letter grade.

Usage:
    python score_calculator.py --pixel 85 --capi 70 --creative 60 --audience 75 --budget 80 --advantage 65 --copy 90
    python score_calculator.py --input scores.json --output report_scores.json
"""

import argparse
import json
import sys
from typing import Any


# Dimension weights (must sum to 1.0)
DIMENSION_WEIGHTS = {
    "pixel": 0.20,
    "capi": 0.15,
    "creative": 0.20,
    "audience": 0.15,
    "budget": 0.10,
    "advantage": 0.10,
    "copy_placements": 0.10,
}

GRADE_THRESHOLDS = [
    (90, "A+", "Elite — top 5% of accounts"),
    (80, "A", "Excellent — minor optimizations available"),
    (70, "B", "Good — clear improvement opportunities"),
    (60, "C", "Fair — significant issues need attention"),
    (40, "D", "Poor — major problems hurting performance"),
    (0, "F", "Critical — immediate intervention required"),
]


def get_grade(score: float) -> tuple[str, str]:
    """Convert numeric score to letter grade and description."""
    for threshold, grade, desc in GRADE_THRESHOLDS:
        if score >= threshold:
            return grade, desc
    return "F", "Critical — immediate intervention required"


def calculate_composite_score(scores: dict[str, float]) -> dict[str, Any]:
    """Calculate weighted composite score from dimension scores."""
    # Validate all dimensions present
    missing = []
    for dim in DIMENSION_WEIGHTS:
        if dim not in scores:
            missing.append(dim)

    # Calculate with available dimensions (re-weight if some are missing)
    available_weights = {k: v for k, v in DIMENSION_WEIGHTS.items() if k in scores}
    total_weight = sum(available_weights.values())

    if total_weight == 0:
        return {
            "composite_score": 0,
            "grade": "F",
            "grade_description": "No scores available",
            "dimensions": {},
            "missing_dimensions": list(DIMENSION_WEIGHTS.keys()),
        }

    # Normalize weights if some dimensions are missing
    normalized_weights = {k: v / total_weight for k, v in available_weights.items()}

    # Calculate weighted score
    weighted_scores = {}
    composite = 0.0
    for dim, weight in normalized_weights.items():
        raw_score = max(0, min(100, scores[dim]))
        weighted = raw_score * weight
        composite += weighted
        grade, grade_desc = get_grade(raw_score)
        weighted_scores[dim] = {
            "raw_score": raw_score,
            "weight": round(DIMENSION_WEIGHTS[dim] * 100),
            "normalized_weight": round(weight * 100, 1),
            "weighted_score": round(weighted, 2),
            "grade": grade,
            "grade_description": grade_desc,
        }

    composite = round(composite, 1)
    grade, grade_desc = get_grade(composite)

    # Identify strengths and weaknesses
    sorted_dims = sorted(weighted_scores.items(), key=lambda x: x[1]["raw_score"], reverse=True)
    strengths = [(k, v["raw_score"]) for k, v in sorted_dims[:3] if v["raw_score"] >= 70]
    weaknesses = [(k, v["raw_score"]) for k, v in sorted_dims if v["raw_score"] < 70]
    weaknesses.reverse()  # Worst first

    return {
        "composite_score": composite,
        "grade": grade,
        "grade_description": grade_desc,
        "dimensions": weighted_scores,
        "missing_dimensions": missing,
        "strengths": [{"dimension": k, "score": s} for k, s in strengths],
        "weaknesses": [{"dimension": k, "score": s} for k, s in weaknesses],
        "improvement_potential": round(100 - composite, 1),
    }


def generate_radar_chart(scores: dict[str, float]) -> str:
    """Generate a text-based radar chart visualization."""
    dimensions = [
        ("Pixel & Tracking", scores.get("pixel", 0)),
        ("Conversions API", scores.get("capi", 0)),
        ("Creative Health", scores.get("creative", 0)),
        ("Audience Strategy", scores.get("audience", 0)),
        ("Budget & Bidding", scores.get("budget", 0)),
        ("Advantage+ Config", scores.get("advantage", 0)),
        ("Copy & Placements", scores.get("copy_placements", 0)),
    ]

    lines = []
    lines.append("=" * 50)
    lines.append("       META ADS HEALTH SCORE RADAR")
    lines.append("=" * 50)
    lines.append("")

    max_bar = 30
    for name, score in dimensions:
        bar_len = int(score / 100 * max_bar)
        bar = "#" * bar_len + "." * (max_bar - bar_len)
        grade, _ = get_grade(score)
        lines.append(f"  {name:<22} [{bar}] {score:>5.1f} ({grade})")

    lines.append("")
    lines.append("-" * 50)

    composite = sum(
        scores.get(k, 0) * w
        for k, w in DIMENSION_WEIGHTS.items()
    )
    total_w = sum(DIMENSION_WEIGHTS.values())
    composite = composite / total_w if total_w > 0 else 0
    grade, desc = get_grade(composite)

    lines.append(f"  {'COMPOSITE SCORE':<22}  {composite:>27.1f} ({grade})")
    lines.append(f"  {desc}")
    lines.append("=" * 50)

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Calculate Meta Ads Health Score")
    parser.add_argument("--pixel", type=float, help="Pixel health score (0-100)")
    parser.add_argument("--capi", type=float, help="CAPI score (0-100)")
    parser.add_argument("--creative", type=float, help="Creative health score (0-100)")
    parser.add_argument("--audience", type=float, help="Audience strategy score (0-100)")
    parser.add_argument("--budget", type=float, help="Budget optimization score (0-100)")
    parser.add_argument("--advantage", type=float, help="Advantage+ config score (0-100)")
    parser.add_argument("--copy-placements", type=float, dest="copy_placements", help="Copy & placements score (0-100)")
    parser.add_argument("--input", "-i", help="Input JSON with scores")
    parser.add_argument("--output", "-o", help="Output JSON path")
    args = parser.parse_args()

    # Build scores dict
    if args.input:
        with open(args.input, "r") as f:
            scores = json.load(f)
    else:
        scores = {}
        if args.pixel is not None:
            scores["pixel"] = args.pixel
        if args.capi is not None:
            scores["capi"] = args.capi
        if args.creative is not None:
            scores["creative"] = args.creative
        if args.audience is not None:
            scores["audience"] = args.audience
        if args.budget is not None:
            scores["budget"] = args.budget
        if args.advantage is not None:
            scores["advantage"] = args.advantage
        if args.copy_placements is not None:
            scores["copy_placements"] = args.copy_placements

    if not scores:
        print("Error: No scores provided. Use --pixel, --capi, etc. or --input file.json", file=sys.stderr)
        sys.exit(1)

    # Calculate
    result = calculate_composite_score(scores)

    # Generate radar chart
    radar = generate_radar_chart(scores)

    if args.output:
        result["radar_chart"] = radar
        with open(args.output, "w") as f:
            json.dump(result, f, indent=2)
        print(f"Score report written to {args.output}")
    else:
        print(radar)
        print()
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
