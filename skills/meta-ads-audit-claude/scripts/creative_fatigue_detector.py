#!/usr/bin/env python3
"""
Meta Creative Fatigue Detector
===============================
Analyzes ad performance data to detect creative fatigue by comparing frequency
trends against CTR and ROAS decline curves. Flags fatigued ads with severity
classification and recommends refresh timelines.

Usage:
    python creative_fatigue_detector.py --input ad_performance.csv
    python creative_fatigue_detector.py --input ad_performance.json --format json
"""

import argparse
import json
import csv
import sys
from collections import defaultdict
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple


# Fatigue thresholds by campaign type
FREQUENCY_THRESHOLDS = {
    "prospecting": {"healthy": 3.0, "warning": 4.0, "critical": 5.0},
    "retargeting": {"healthy": 5.0, "warning": 7.0, "critical": 10.0},
    "awareness": {"healthy": 2.0, "warning": 3.0, "critical": 4.0},
    "retention": {"healthy": 4.0, "warning": 6.0, "critical": 8.0},
    "default": {"healthy": 3.0, "warning": 4.0, "critical": 5.0},
}

CTR_DECLINE_THRESHOLDS = {
    "healthy": 0.10,       # < 10% decline
    "early_fatigue": 0.20, # 10-20% decline
    "fatigued": 0.40,      # 20-40% decline
    "severe": 1.0,         # > 40% decline
}

# Creative lifespan benchmarks (days)
CREATIVE_LIFESPAN = {
    "static_image": {"prospecting": 14, "retargeting": 7},
    "single_video": {"prospecting": 21, "retargeting": 10},
    "carousel": {"prospecting": 21, "retargeting": 14},
    "collection": {"prospecting": 30, "retargeting": 21},
    "reels": {"prospecting": 10, "retargeting": 5},
    "slideshow": {"prospecting": 14, "retargeting": 7},
}


class CreativeFatigueDetector:
    """Detects creative fatigue in Meta ad performance data."""

    def __init__(self):
        self.ads: List[Dict] = []
        self.results: List[Dict] = []
        self.format_counts: Dict[str, int] = defaultdict(int)

    def load_json(self, filepath: str) -> None:
        """Load ad performance data from JSON."""
        with open(filepath, "r") as f:
            data = json.load(f)
        if isinstance(data, list):
            self.ads = data
        elif isinstance(data, dict):
            self.ads = data.get("ads", data.get("data", [data]))
        print(f"Loaded {len(self.ads)} ads from {filepath}")

    def load_csv(self, filepath: str) -> None:
        """Load ad performance data from CSV."""
        with open(filepath, "r") as f:
            reader = csv.DictReader(f)
            self.ads = list(reader)
        print(f"Loaded {len(self.ads)} ads from {filepath}")

    def _safe_float(self, value, default: float = 0.0) -> float:
        """Safely convert a value to float."""
        if value is None:
            return default
        try:
            return float(str(value).replace("%", "").replace("$", "").replace(",", ""))
        except (ValueError, TypeError):
            return default

    def _get_campaign_type(self, ad: Dict) -> str:
        """Determine campaign type from ad data."""
        campaign_name = str(ad.get("campaign_name", "")).lower()
        objective = str(ad.get("objective", "")).lower()

        if any(kw in campaign_name for kw in ["retarget", "remarket", "rt", "warm"]):
            return "retargeting"
        if any(kw in campaign_name for kw in ["prospect", "cold", "acquisition", "tof"]):
            return "prospecting"
        if any(kw in campaign_name for kw in ["awareness", "reach", "brand"]):
            return "awareness"
        if any(kw in campaign_name for kw in ["retention", "loyalty", "upsell", "cross"]):
            return "retention"
        if "retarget" in objective or "remarket" in objective:
            return "retargeting"
        if "awareness" in objective or "reach" in objective:
            return "awareness"
        return "default"

    def _get_creative_format(self, ad: Dict) -> str:
        """Determine creative format from ad data."""
        format_field = str(ad.get("creative_format", ad.get("format", ""))).lower()
        ad_name = str(ad.get("ad_name", "")).lower()

        if "carousel" in format_field or "carousel" in ad_name:
            return "carousel"
        if "video" in format_field or "video" in ad_name:
            return "single_video"
        if "collection" in format_field or "collection" in ad_name:
            return "collection"
        if "reel" in format_field or "reel" in ad_name:
            return "reels"
        if "slideshow" in format_field or "slideshow" in ad_name:
            return "slideshow"
        return "static_image"

    def _calculate_ad_age(self, ad: Dict) -> int:
        """Calculate how many days the ad has been running."""
        start_date = ad.get("start_date", ad.get("created_time", ""))
        if not start_date:
            return 0
        try:
            if "T" in str(start_date):
                start = datetime.fromisoformat(str(start_date).replace("Z", ""))
            else:
                for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%d/%m/%Y"):
                    try:
                        start = datetime.strptime(str(start_date), fmt)
                        break
                    except ValueError:
                        continue
                else:
                    return 0
            return (datetime.now() - start).days
        except (ValueError, TypeError):
            return 0

    def analyze_ad(self, ad: Dict) -> Dict:
        """Analyze a single ad for fatigue signals."""
        ad_name = ad.get("ad_name", ad.get("name", "Unknown"))
        campaign_type = self._get_campaign_type(ad)
        creative_format = self._get_creative_format(ad)
        ad_age = self._calculate_ad_age(ad)

        # Extract metrics
        baseline_ctr = self._safe_float(ad.get("baseline_ctr", ad.get("initial_ctr")))
        current_ctr = self._safe_float(ad.get("ctr", ad.get("current_ctr")))
        frequency_7d = self._safe_float(ad.get("frequency", ad.get("frequency_7d")))
        impressions = self._safe_float(ad.get("impressions"))
        reach = self._safe_float(ad.get("reach"))
        cpc = self._safe_float(ad.get("cpc", ad.get("cost_per_click")))
        cpm = self._safe_float(ad.get("cpm", ad.get("cost_per_mille")))
        roas = self._safe_float(ad.get("roas", ad.get("purchase_roas")))
        baseline_roas = self._safe_float(ad.get("baseline_roas", ad.get("initial_roas")))
        spend = self._safe_float(ad.get("spend", ad.get("amount_spent")))

        # Calculate frequency from impressions/reach if not provided
        if frequency_7d == 0 and reach > 0:
            frequency_7d = round(impressions / reach, 2)

        # Calculate CTR decline
        ctr_decline = 0.0
        if baseline_ctr > 0 and current_ctr > 0:
            ctr_decline = (baseline_ctr - current_ctr) / baseline_ctr

        # Calculate ROAS decline
        roas_decline = 0.0
        if baseline_roas > 0 and roas > 0:
            roas_decline = (baseline_roas - roas) / baseline_roas

        # Get thresholds for this campaign type
        freq_thresholds = FREQUENCY_THRESHOLDS.get(
            campaign_type, FREQUENCY_THRESHOLDS["default"]
        )

        # Determine fatigue status
        status = "HEALTHY"
        action = "Monitor — no action needed"
        severity_score = 0

        if ctr_decline > CTR_DECLINE_THRESHOLDS["fatigued"]:
            status = "SEVERE"
            action = "Replace immediately — severe performance decline"
            severity_score = 4
        elif ctr_decline > CTR_DECLINE_THRESHOLDS["early_fatigue"]:
            if frequency_7d > freq_thresholds["warning"]:
                status = "FATIGUED"
                action = "Replace within 3 days"
                severity_score = 3
            else:
                status = "EARLY FATIGUE"
                action = "Prepare replacement creative"
                severity_score = 2
        elif ctr_decline > CTR_DECLINE_THRESHOLDS["healthy"]:
            status = "EARLY FATIGUE"
            action = "Prepare replacement creative"
            severity_score = 2
        elif frequency_7d > freq_thresholds["critical"]:
            status = "FATIGUED"
            action = "Frequency critical — audience saturated"
            severity_score = 3
        elif frequency_7d > freq_thresholds["warning"]:
            status = "EARLY FATIGUE"
            action = "Frequency rising — monitor closely"
            severity_score = 2

        # Check ad age against creative lifespan benchmark
        lifespan = CREATIVE_LIFESPAN.get(creative_format, {}).get(
            campaign_type,
            CREATIVE_LIFESPAN.get(creative_format, {}).get("prospecting", 14),
        )
        age_warning = ""
        if ad_age > lifespan * 1.5:
            age_warning = f"Ad age ({ad_age}d) exceeds typical lifespan ({lifespan}d)"
            if status == "HEALTHY":
                status = "MONITOR"
                action = "Evergreen candidate — but monitor for decline"
                severity_score = 1

        # Track format
        self.format_counts[creative_format] += 1

        return {
            "ad_name": ad_name,
            "campaign_type": campaign_type,
            "creative_format": creative_format,
            "ad_age_days": ad_age,
            "baseline_ctr": round(baseline_ctr, 4),
            "current_ctr": round(current_ctr, 4),
            "ctr_decline_pct": round(ctr_decline * 100, 1),
            "frequency_7d": round(frequency_7d, 2),
            "roas": round(roas, 2),
            "roas_decline_pct": round(roas_decline * 100, 1),
            "spend": round(spend, 2),
            "status": status,
            "severity_score": severity_score,
            "action": action,
            "age_warning": age_warning,
            "lifespan_benchmark_days": lifespan,
        }

    def run_analysis(self) -> Dict:
        """Run fatigue analysis on all ads."""
        if not self.ads:
            return {"error": "No ads loaded. Use load_json() or load_csv() first."}

        self.results = [self.analyze_ad(ad) for ad in self.ads]
        self.results.sort(key=lambda x: x["severity_score"], reverse=True)

        # Summary statistics
        status_counts = defaultdict(int)
        total_spend = 0
        fatigued_spend = 0
        for r in self.results:
            status_counts[r["status"]] += 1
            total_spend += r["spend"]
            if r["status"] in ("FATIGUED", "SEVERE"):
                fatigued_spend += r["spend"]

        # Format diversity analysis
        total_formats = len(self.format_counts)
        format_distribution = dict(self.format_counts)
        has_video = any(
            f in self.format_counts
            for f in ["single_video", "reels", "slideshow"]
        )
        video_pct = sum(
            self.format_counts.get(f, 0)
            for f in ["single_video", "reels", "slideshow"]
        ) / max(len(self.results), 1) * 100

        # Calculate overall creative health score
        healthy_count = status_counts.get("HEALTHY", 0) + status_counts.get("MONITOR", 0)
        health_ratio = healthy_count / max(len(self.results), 1)
        format_score = min(total_formats / 3, 1.0)  # 3+ formats = full score
        video_score = min(video_pct / 40, 1.0)  # 40%+ video = full score

        overall_score = round(
            (health_ratio * 50 + format_score * 30 + video_score * 20), 0
        )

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
                "total_ads": len(self.results),
                "score": int(overall_score),
                "grade": grade,
                "status_breakdown": dict(status_counts),
                "fatigued_ads": status_counts.get("FATIGUED", 0)
                    + status_counts.get("SEVERE", 0),
                "fatigued_pct": round(
                    (status_counts.get("FATIGUED", 0) + status_counts.get("SEVERE", 0))
                    / max(len(self.results), 1) * 100, 1
                ),
                "total_spend": round(total_spend, 2),
                "fatigued_spend": round(fatigued_spend, 2),
                "format_diversity": total_formats,
                "video_percentage": round(video_pct, 1),
            },
            "format_distribution": format_distribution,
            "ads": self.results,
        }

    def print_report(self, results: Dict) -> None:
        """Print formatted fatigue analysis report."""
        summary = results["summary"]
        print("\n" + "=" * 70)
        print("  META CREATIVE FATIGUE ANALYSIS REPORT")
        print("=" * 70)
        print(f"\n  Score: {summary['score']}/100 (Grade: {summary['grade']})")
        print(f"  Total Ads Analyzed: {summary['total_ads']}")
        print(f"  Fatigued Ads: {summary['fatigued_ads']} ({summary['fatigued_pct']}%)")
        print(f"  Format Diversity: {summary['format_diversity']} formats")
        print(f"  Video Coverage: {summary['video_percentage']}%")
        if summary['total_spend'] > 0:
            print(f"  Total Spend: ${summary['total_spend']:,.2f}")
            print(f"  Spend on Fatigued Ads: ${summary['fatigued_spend']:,.2f}")

        # Status breakdown
        print(f"\n{'─' * 70}")
        print("  STATUS BREAKDOWN")
        print(f"{'─' * 70}")
        for status, count in sorted(summary["status_breakdown"].items()):
            bar = "#" * count
            print(f"  {status:<15} {count:>3}  {bar}")

        # Format distribution
        print(f"\n{'─' * 70}")
        print("  FORMAT DISTRIBUTION")
        print(f"{'─' * 70}")
        for fmt, count in sorted(
            results["format_distribution"].items(), key=lambda x: -x[1]
        ):
            pct = count / max(summary["total_ads"], 1) * 100
            print(f"  {fmt:<20} {count:>3} ({pct:.0f}%)")

        # Ad-level results
        print(f"\n{'─' * 70}")
        print("  AD FATIGUE STATUS")
        print(f"{'─' * 70}")
        header = (
            f"  {'Ad Name':<30} {'CTR Baseline':>12} {'Current CTR':>12} "
            f"{'Decline':>8} {'Freq':>6} {'Status':<12}"
        )
        print(header)
        print(f"  {'─' * 66}")
        for ad in results["ads"]:
            baseline = (
                f"{ad['baseline_ctr']*100:.2f}%" if ad["baseline_ctr"] > 0 else "N/A"
            )
            current = (
                f"{ad['current_ctr']*100:.2f}%" if ad["current_ctr"] > 0 else "N/A"
            )
            decline = f"-{ad['ctr_decline_pct']:.0f}%" if ad["ctr_decline_pct"] > 0 else "—"
            name = ad["ad_name"][:28]
            print(
                f"  {name:<30} {baseline:>12} {current:>12} "
                f"{decline:>8} {ad['frequency_7d']:>6.1f} {ad['status']:<12}"
            )
            if ad["age_warning"]:
                print(f"  {'':>30} ^ {ad['age_warning']}")

        # Recommendations
        print(f"\n{'─' * 70}")
        print("  RECOMMENDATIONS")
        print(f"{'─' * 70}")
        severe = [a for a in results["ads"] if a["status"] == "SEVERE"]
        fatigued = [a for a in results["ads"] if a["status"] == "FATIGUED"]
        early = [a for a in results["ads"] if a["status"] == "EARLY FATIGUE"]

        if severe:
            print(f"\n  [P0] IMMEDIATE: Replace {len(severe)} severely fatigued ad(s):")
            for ad in severe:
                print(f"       - {ad['ad_name']} (CTR decline: {ad['ctr_decline_pct']:.0f}%)")

        if fatigued:
            print(f"\n  [P1] THIS WEEK: Replace {len(fatigued)} fatigued ad(s):")
            for ad in fatigued:
                print(f"       - {ad['ad_name']} (Freq: {ad['frequency_7d']:.1f})")

        if early:
            print(f"\n  [P2] PREPARE: {len(early)} ad(s) showing early fatigue:")
            for ad in early:
                print(f"       - {ad['ad_name']}")

        if summary["format_diversity"] < 3:
            print(f"\n  [P1] FORMAT: Only {summary['format_diversity']} format(s) in use."
                  f" Add video, carousel, or Reels for 20-30% lower CPMs.")

        if summary["video_percentage"] < 40:
            print(f"\n  [P2] VIDEO: Only {summary['video_percentage']:.0f}% video coverage."
                  f" Target 40%+ for priority delivery.")

        print("\n" + "=" * 70)


def main():
    parser = argparse.ArgumentParser(
        description="Meta Creative Fatigue Detector — identify fatigued ads"
    )
    parser.add_argument(
        "--input", "-i", required=True,
        help="Path to ad performance data (JSON or CSV)"
    )
    parser.add_argument(
        "--format", "-f", choices=["json", "csv"], default="csv",
        help="Input file format (default: csv)"
    )
    parser.add_argument(
        "--output", "-o", help="Output JSON file for results (optional)"
    )
    args = parser.parse_args()

    detector = CreativeFatigueDetector()

    if args.format == "json":
        detector.load_json(args.input)
    else:
        detector.load_csv(args.input)

    results = detector.run_analysis()
    detector.print_report(results)

    if args.output:
        with open(args.output, "w") as f:
            json.dump(results, f, indent=2, default=str)
        print(f"\nResults saved to {args.output}")


if __name__ == "__main__":
    main()
