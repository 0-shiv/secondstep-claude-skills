#!/usr/bin/env python3
"""
PMax Asset Scorer — Scores Performance Max asset groups for completeness and performance.

Usage:
    python asset_scorer.py --input assets.csv
    python asset_scorer.py --input assets.json --format json
    python asset_scorer.py --interactive

Scores are calculated across two dimensions:
    - Asset Completeness (0-50 points): Asset counts vs. Google specifications
    - Asset Performance (0-50 points): Distribution of Best/Good/Low/Unrated ratings

Total Asset Score: 0-100

Author: Shivendra Rawat (@0-shiv) | Second Step
"""

import argparse
import csv
import json
import sys
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class AssetType(Enum):
    HEADLINE = "headline"
    LONG_HEADLINE = "long_headline"
    DESCRIPTION = "description"
    LANDSCAPE_IMAGE = "landscape_image"
    SQUARE_IMAGE = "square_image"
    PORTRAIT_IMAGE = "portrait_image"
    HORIZONTAL_VIDEO = "horizontal_video"
    VERTICAL_VIDEO = "vertical_video"
    SQUARE_VIDEO = "square_video"
    SQUARE_LOGO = "square_logo"
    LANDSCAPE_LOGO = "landscape_logo"


class PerformanceRating(Enum):
    BEST = "best"
    GOOD = "good"
    LOW = "low"
    UNRATED = "unrated"
    PENDING = "pending"


# Google's asset specifications
ASSET_SPECS = {
    AssetType.HEADLINE: {
        "char_limit": 30,
        "min_required": 3,
        "recommended": 5,
        "ideal": 15,
        "max_allowed": 15,
        "completeness_points": 10,
    },
    AssetType.LONG_HEADLINE: {
        "char_limit": 90,
        "min_required": 1,
        "recommended": 3,
        "ideal": 5,
        "max_allowed": 5,
        "completeness_points": 5,
    },
    AssetType.DESCRIPTION: {
        "char_limit": 90,
        "min_required": 2,
        "recommended": 4,
        "ideal": 5,
        "max_allowed": 5,
        "completeness_points": 5,
    },
    AssetType.LANDSCAPE_IMAGE: {
        "min_dimensions": (600, 314),
        "recommended_dimensions": (1200, 628),
        "aspect_ratio": "1.91:1",
        "max_file_size_kb": 5120,
        "min_required": 1,
        "recommended": 4,
        "ideal": 6,
        "completeness_points": 8,
    },
    AssetType.SQUARE_IMAGE: {
        "min_dimensions": (300, 300),
        "recommended_dimensions": (1200, 1200),
        "aspect_ratio": "1:1",
        "max_file_size_kb": 5120,
        "min_required": 1,
        "recommended": 4,
        "ideal": 6,
        "completeness_points": 7,
    },
    AssetType.PORTRAIT_IMAGE: {
        "min_dimensions": (480, 600),
        "recommended_dimensions": (960, 1200),
        "aspect_ratio": "4:5",
        "max_file_size_kb": 5120,
        "min_required": 0,
        "recommended": 2,
        "ideal": 4,
        "completeness_points": 5,
    },
    AssetType.HORIZONTAL_VIDEO: {
        "aspect_ratio": "16:9",
        "min_duration_sec": 10,
        "recommended_duration_sec": 30,
        "completeness_points": 3,
    },
    AssetType.VERTICAL_VIDEO: {
        "aspect_ratio": "9:16",
        "min_duration_sec": 10,
        "recommended_duration_sec": 30,
        "completeness_points": 2,
    },
    AssetType.SQUARE_VIDEO: {
        "aspect_ratio": "1:1",
        "min_duration_sec": 10,
        "recommended_duration_sec": 30,
        "completeness_points": 2,
    },
    AssetType.SQUARE_LOGO: {
        "min_dimensions": (128, 128),
        "recommended_dimensions": (1200, 1200),
        "min_required": 1,
        "completeness_points": 2,
    },
    AssetType.LANDSCAPE_LOGO: {
        "min_dimensions": (512, 128),
        "recommended_dimensions": (1200, 300),
        "min_required": 0,
        "completeness_points": 1,
    },
}


@dataclass
class Asset:
    """Represents a single PMax asset."""
    asset_type: AssetType
    content: str = ""
    char_count: int = 0
    width: int = 0
    height: int = 0
    file_size_kb: int = 0
    duration_sec: int = 0
    performance_rating: PerformanceRating = PerformanceRating.UNRATED
    asset_group: str = ""

    def validate(self) -> list[str]:
        """Validate asset against Google specifications."""
        issues = []
        spec = ASSET_SPECS.get(self.asset_type, {})

        # Text asset validation
        if self.asset_type in (AssetType.HEADLINE, AssetType.LONG_HEADLINE, AssetType.DESCRIPTION):
            char_limit = spec.get("char_limit", 0)
            if self.char_count > char_limit:
                issues.append(
                    f"CRITICAL: {self.asset_type.value} exceeds {char_limit} char limit "
                    f"({self.char_count} chars): '{self.content[:50]}...'"
                )
            elif self.char_count < 10:
                issues.append(
                    f"WARNING: {self.asset_type.value} is very short ({self.char_count} chars)"
                )

        # Image validation
        if "min_dimensions" in spec and (self.width > 0 or self.height > 0):
            min_w, min_h = spec["min_dimensions"]
            if self.width < min_w or self.height < min_h:
                issues.append(
                    f"WARNING: {self.asset_type.value} below minimum dimensions "
                    f"({self.width}x{self.height} vs {min_w}x{min_h})"
                )
            if self.file_size_kb > spec.get("max_file_size_kb", 99999):
                issues.append(
                    f"CRITICAL: {self.asset_type.value} exceeds max file size "
                    f"({self.file_size_kb}KB vs {spec['max_file_size_kb']}KB)"
                )

        # Video validation
        if self.asset_type in (AssetType.HORIZONTAL_VIDEO, AssetType.VERTICAL_VIDEO, AssetType.SQUARE_VIDEO):
            min_dur = spec.get("min_duration_sec", 10)
            if 0 < self.duration_sec < min_dur:
                issues.append(
                    f"CRITICAL: {self.asset_type.value} below minimum duration "
                    f"({self.duration_sec}s vs {min_dur}s)"
                )

        return issues


@dataclass
class AssetGroupAudit:
    """Audit results for a single asset group."""
    name: str
    assets: list[Asset] = field(default_factory=list)
    completeness_score: float = 0.0
    performance_score: float = 0.0
    total_score: float = 0.0
    issues: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def count_by_type(self, asset_type: AssetType) -> int:
        return sum(1 for a in self.assets if a.asset_type == asset_type)

    def count_by_rating(self, rating: PerformanceRating) -> int:
        return sum(1 for a in self.assets if a.performance_rating == rating)


def calculate_completeness_score(audit: AssetGroupAudit) -> float:
    """Calculate asset completeness score (0-50 points)."""
    score = 0.0

    # Headlines (10 points)
    count = audit.count_by_type(AssetType.HEADLINE)
    if count >= 15:
        score += 10
    elif count >= 5:
        score += 7
    elif count >= 3:
        score += 4
    # else: 0

    # Long Headlines (5 points)
    count = audit.count_by_type(AssetType.LONG_HEADLINE)
    if count >= 5:
        score += 5
    elif count >= 3:
        score += 3
    elif count >= 1:
        score += 1

    # Descriptions (5 points)
    count = audit.count_by_type(AssetType.DESCRIPTION)
    if count >= 5:
        score += 5
    elif count >= 3:
        score += 3
    elif count >= 2:
        score += 1

    # Landscape Images (8 points)
    count = audit.count_by_type(AssetType.LANDSCAPE_IMAGE)
    if count >= 4:
        score += 8
    elif count >= 2:
        score += 5
    elif count >= 1:
        score += 2

    # Square Images (7 points)
    count = audit.count_by_type(AssetType.SQUARE_IMAGE)
    if count >= 4:
        score += 7
    elif count >= 2:
        score += 4
    elif count >= 1:
        score += 2

    # Portrait Images (5 points)
    count = audit.count_by_type(AssetType.PORTRAIT_IMAGE)
    if count >= 2:
        score += 5
    elif count >= 1:
        score += 3

    # Videos (7 points) — across all orientations
    video_types = {AssetType.HORIZONTAL_VIDEO, AssetType.VERTICAL_VIDEO, AssetType.SQUARE_VIDEO}
    video_orientations = sum(1 for vt in video_types if audit.count_by_type(vt) > 0)
    total_videos = sum(audit.count_by_type(vt) for vt in video_types)
    if video_orientations >= 3:
        score += 7
    elif total_videos >= 1:
        score += 4
    elif total_videos == 0:
        audit.issues.append("CRITICAL: No video assets — Google will auto-generate low-quality slideshows")

    # Logos (3 points)
    has_square_logo = audit.count_by_type(AssetType.SQUARE_LOGO) > 0
    has_landscape_logo = audit.count_by_type(AssetType.LANDSCAPE_LOGO) > 0
    if has_square_logo and has_landscape_logo:
        score += 3
    elif has_square_logo:
        score += 2
    elif not has_square_logo:
        audit.issues.append("CRITICAL: No square logo — required asset")

    return score


def calculate_performance_score(audit: AssetGroupAudit) -> float:
    """Calculate asset performance score (0-50 points)."""
    score = 0.0
    total = len(audit.assets)
    if total == 0:
        return 0.0

    best = audit.count_by_rating(PerformanceRating.BEST)
    good = audit.count_by_rating(PerformanceRating.GOOD)
    low = audit.count_by_rating(PerformanceRating.LOW)
    unrated = audit.count_by_rating(PerformanceRating.UNRATED) + audit.count_by_rating(PerformanceRating.PENDING)

    best_pct = (best / total) * 100
    low_pct = (low / total) * 100
    rated_pct = ((total - unrated) / total) * 100 if total > 0 else 0

    # Best-rated percentage (15 points)
    if best_pct > 30:
        score += 15
    elif best_pct > 20:
        score += 10
    elif best_pct > 10:
        score += 5

    # Low-rated percentage (15 points) — lower is better
    if low_pct < 10:
        score += 15
    elif low_pct < 20:
        score += 10
    elif low_pct < 30:
        score += 5
    else:
        audit.warnings.append(f"WARNING: {low_pct:.0f}% of assets rated Low — creative refresh needed")

    # Rating coverage (10 points)
    if rated_pct > 80:
        score += 10
    elif rated_pct > 60:
        score += 7
    elif rated_pct > 40:
        score += 4
    else:
        audit.warnings.append(f"WARNING: Only {rated_pct:.0f}% of assets have ratings — insufficient data")

    # Creative diversity bonus (10 points) — simplified check
    text_types = {AssetType.HEADLINE, AssetType.LONG_HEADLINE, AssetType.DESCRIPTION}
    image_types = {AssetType.LANDSCAPE_IMAGE, AssetType.SQUARE_IMAGE, AssetType.PORTRAIT_IMAGE}
    video_types = {AssetType.HORIZONTAL_VIDEO, AssetType.VERTICAL_VIDEO, AssetType.SQUARE_VIDEO}

    has_text = any(audit.count_by_type(t) > 0 for t in text_types)
    has_images = any(audit.count_by_type(t) > 0 for t in image_types)
    has_video = any(audit.count_by_type(t) > 0 for t in video_types)

    diversity_count = sum([has_text, has_images, has_video])
    if diversity_count == 3:
        score += 10
    elif diversity_count == 2:
        score += 7
    elif diversity_count == 1:
        score += 3

    return score


def score_asset_group(name: str, assets: list[Asset]) -> AssetGroupAudit:
    """Score a complete asset group."""
    audit = AssetGroupAudit(name=name, assets=assets)

    # Validate individual assets
    for asset in assets:
        validation_issues = asset.validate()
        audit.issues.extend(validation_issues)

    # Calculate scores
    audit.completeness_score = calculate_completeness_score(audit)
    audit.performance_score = calculate_performance_score(audit)
    audit.total_score = audit.completeness_score + audit.performance_score

    return audit


def print_report(audits: list[AssetGroupAudit]) -> None:
    """Print a formatted audit report."""
    print("\n" + "=" * 60)
    print("  PMax Asset Audit Report")
    print("=" * 60)

    for audit in audits:
        print(f"\n{'─' * 60}")
        print(f"  Asset Group: {audit.name}")
        print(f"{'─' * 60}")

        # Score summary
        print(f"\n  Total Score: {audit.total_score:.0f}/100")
        print(f"    Completeness: {audit.completeness_score:.0f}/50")
        print(f"    Performance:  {audit.performance_score:.0f}/50")

        # Rating
        if audit.total_score >= 90:
            rating = "Excellent"
        elif audit.total_score >= 75:
            rating = "Good"
        elif audit.total_score >= 60:
            rating = "Fair"
        elif audit.total_score >= 40:
            rating = "Poor"
        else:
            rating = "Critical"
        print(f"    Rating: {rating}")

        # Asset inventory
        print("\n  Asset Inventory:")
        print(f"  {'Type':<22} {'Count':>5} {'Min':>5} {'Ideal':>5} {'Status':<10}")
        print(f"  {'─' * 52}")

        for asset_type in AssetType:
            spec = ASSET_SPECS.get(asset_type, {})
            count = audit.count_by_type(asset_type)
            min_req = spec.get("min_required", 0)
            ideal = spec.get("ideal", spec.get("recommended", "-"))

            if count >= spec.get("ideal", spec.get("recommended", 1)):
                status = "OK"
            elif count >= spec.get("min_required", 0):
                status = "WARNING"
            else:
                status = "CRITICAL" if min_req > 0 else "WARNING"

            print(f"  {asset_type.value:<22} {count:>5} {min_req:>5} {str(ideal):>5} {status:<10}")

        # Performance distribution
        print("\n  Performance Distribution:")
        total = len(audit.assets)
        if total > 0:
            for rating_type in PerformanceRating:
                count = audit.count_by_rating(rating_type)
                pct = (count / total) * 100
                bar = "#" * int(pct / 2)
                print(f"    {rating_type.value:<10} {count:>3} ({pct:>5.1f}%) {bar}")

        # Issues
        if audit.issues:
            print("\n  Critical Issues:")
            for issue in audit.issues:
                print(f"    - {issue}")

        if audit.warnings:
            print("\n  Warnings:")
            for warning in audit.warnings:
                print(f"    - {warning}")

    # Overall summary
    if len(audits) > 1:
        avg_score = sum(a.total_score for a in audits) / len(audits)
        print(f"\n{'=' * 60}")
        print(f"  Overall Average Score: {avg_score:.0f}/100")
        print(f"  Asset Groups Audited: {len(audits)}")
        print(f"{'=' * 60}")


def load_from_csv(filepath: str) -> list[Asset]:
    """Load assets from a CSV file."""
    assets = []
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                asset_type = AssetType(row.get("asset_type", "").lower().strip())
            except ValueError:
                print(f"  Skipping unknown asset type: {row.get('asset_type')}")
                continue

            rating_str = row.get("performance_rating", "unrated").lower().strip()
            try:
                rating = PerformanceRating(rating_str)
            except ValueError:
                rating = PerformanceRating.UNRATED

            asset = Asset(
                asset_type=asset_type,
                content=row.get("content", ""),
                char_count=int(row.get("char_count", len(row.get("content", "")))),
                width=int(row.get("width", 0)),
                height=int(row.get("height", 0)),
                file_size_kb=int(row.get("file_size_kb", 0)),
                duration_sec=int(row.get("duration_sec", 0)),
                performance_rating=rating,
                asset_group=row.get("asset_group", "Default"),
            )
            assets.append(asset)
    return assets


def load_from_json(filepath: str) -> list[Asset]:
    """Load assets from a JSON file."""
    assets = []
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    asset_list = data if isinstance(data, list) else data.get("assets", [])
    for item in asset_list:
        try:
            asset_type = AssetType(item.get("asset_type", "").lower().strip())
        except ValueError:
            continue

        rating_str = item.get("performance_rating", "unrated").lower().strip()
        try:
            rating = PerformanceRating(rating_str)
        except ValueError:
            rating = PerformanceRating.UNRATED

        asset = Asset(
            asset_type=asset_type,
            content=item.get("content", ""),
            char_count=item.get("char_count", len(item.get("content", ""))),
            width=item.get("width", 0),
            height=item.get("height", 0),
            file_size_kb=item.get("file_size_kb", 0),
            duration_sec=item.get("duration_sec", 0),
            performance_rating=rating,
            asset_group=item.get("asset_group", "Default"),
        )
        assets.append(asset)
    return assets


def interactive_mode() -> list[Asset]:
    """Interactively collect asset data from user."""
    print("\n  PMax Asset Scorer — Interactive Mode")
    print("  " + "=" * 40)
    assets = []

    asset_group = input("\n  Asset group name: ").strip() or "Default"

    print("\n  Enter asset counts:")
    type_prompts = [
        (AssetType.HEADLINE, "Headlines (30 char max)"),
        (AssetType.LONG_HEADLINE, "Long Headlines (90 char max)"),
        (AssetType.DESCRIPTION, "Descriptions (90 char max)"),
        (AssetType.LANDSCAPE_IMAGE, "Landscape Images (1200x628)"),
        (AssetType.SQUARE_IMAGE, "Square Images (1200x1200)"),
        (AssetType.PORTRAIT_IMAGE, "Portrait Images (960x1200)"),
        (AssetType.HORIZONTAL_VIDEO, "Horizontal Videos (16:9)"),
        (AssetType.VERTICAL_VIDEO, "Vertical Videos (9:16)"),
        (AssetType.SQUARE_VIDEO, "Square Videos (1:1)"),
        (AssetType.SQUARE_LOGO, "Square Logos"),
        (AssetType.LANDSCAPE_LOGO, "Landscape Logos"),
    ]

    for asset_type, label in type_prompts:
        try:
            count = int(input(f"    {label}: ") or "0")
        except ValueError:
            count = 0

        for i in range(count):
            assets.append(Asset(
                asset_type=asset_type,
                content=f"{label} #{i+1}",
                char_count=20,
                asset_group=asset_group,
                performance_rating=PerformanceRating.UNRATED,
            ))

    # Ask for performance ratings
    print("\n  Enter performance rating distribution:")
    total = len(assets)
    if total > 0:
        try:
            best = int(input(f"    Best-rated count (of {total}): ") or "0")
            good = int(input(f"    Good-rated count: ") or "0")
            low = int(input(f"    Low-rated count: ") or "0")
        except ValueError:
            best = good = low = 0

        # Assign ratings
        idx = 0
        for rating, count in [(PerformanceRating.BEST, best),
                               (PerformanceRating.GOOD, good),
                               (PerformanceRating.LOW, low)]:
            for _ in range(min(count, total - idx)):
                assets[idx].performance_rating = rating
                idx += 1

    return assets


def main():
    parser = argparse.ArgumentParser(
        description="PMax Asset Scorer — Score Performance Max asset groups"
    )
    parser.add_argument("--input", "-i", help="Input file path (CSV or JSON)")
    parser.add_argument("--format", "-f", choices=["csv", "json"], default="csv",
                        help="Input file format (default: csv)")
    parser.add_argument("--interactive", action="store_true",
                        help="Run in interactive mode")
    parser.add_argument("--output", "-o", help="Output file path (JSON)")

    args = parser.parse_args()

    if args.interactive:
        assets = interactive_mode()
    elif args.input:
        if args.format == "json":
            assets = load_from_json(args.input)
        else:
            assets = load_from_csv(args.input)
    else:
        parser.print_help()
        sys.exit(1)

    # Group assets by asset group
    groups: dict[str, list[Asset]] = {}
    for asset in assets:
        group_name = asset.asset_group or "Default"
        groups.setdefault(group_name, []).append(asset)

    # Score each group
    audits = []
    for group_name, group_assets in groups.items():
        audit = score_asset_group(group_name, group_assets)
        audits.append(audit)

    # Print report
    print_report(audits)

    # Save output if requested
    if args.output:
        output_data = []
        for audit in audits:
            output_data.append({
                "asset_group": audit.name,
                "total_score": audit.total_score,
                "completeness_score": audit.completeness_score,
                "performance_score": audit.performance_score,
                "issues": audit.issues,
                "warnings": audit.warnings,
                "asset_counts": {
                    at.value: audit.count_by_type(at) for at in AssetType
                },
                "rating_distribution": {
                    pr.value: audit.count_by_rating(pr) for pr in PerformanceRating
                },
            })
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(output_data, f, indent=2)
        print(f"\n  Results saved to: {args.output}")


if __name__ == "__main__":
    main()
