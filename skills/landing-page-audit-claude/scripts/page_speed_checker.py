#!/usr/bin/env python3
"""
Page Speed Checker — Google PageSpeed Insights API Wrapper

Fetches Core Web Vitals and performance data for a given URL
using the Google PageSpeed Insights API.

Usage:
    python page_speed_checker.py --url "https://example.com" --api-key "YOUR_KEY"
    python page_speed_checker.py --url "https://example.com" --api-key "YOUR_KEY" --strategy mobile
    python page_speed_checker.py --url "https://example.com" --api-key "YOUR_KEY" --output json

Requirements:
    pip install requests
"""

import argparse
import json
import sys
from typing import Any

try:
    import requests
except ImportError:
    print("Error: 'requests' package is required. Install with: pip install requests")
    sys.exit(1)

API_ENDPOINT = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"

# Thresholds for Core Web Vitals
THRESHOLDS = {
    "LCP": {"good": 2500, "poor": 4000, "unit": "ms"},
    "INP": {"good": 200, "poor": 500, "unit": "ms"},
    "CLS": {"good": 0.1, "poor": 0.25, "unit": "score"},
    "FCP": {"good": 1800, "poor": 3000, "unit": "ms"},
    "TTFB": {"good": 200, "poor": 600, "unit": "ms"},
    "TBT": {"good": 200, "poor": 600, "unit": "ms"},
    "SI": {"good": 3400, "poor": 5800, "unit": "ms"},
}

# Scoring weights for the speed dimension (out of 100)
SCORE_WEIGHTS = {
    "LCP": 35,
    "INP": 20,
    "CLS": 15,
    "TTFB": 8,
    "page_weight": 7,
    "image_optimization": 5,
    "code_optimization": 5,
    "render_blocking": 5,
}


def rate_metric(metric_name: str, value: float) -> str:
    """Rate a metric as Good, Needs Improvement, or Poor."""
    thresholds = THRESHOLDS.get(metric_name)
    if not thresholds:
        return "unknown"
    if value <= thresholds["good"]:
        return "Good"
    elif value <= thresholds["poor"]:
        return "Needs Improvement"
    else:
        return "Poor"


def score_metric(metric_name: str, value: float, max_points: int) -> int:
    """Score a metric based on its thresholds and max possible points."""
    thresholds = THRESHOLDS.get(metric_name)
    if not thresholds:
        return 0
    if value <= thresholds["good"]:
        return max_points
    elif value <= thresholds["poor"]:
        ratio = (thresholds["poor"] - value) / (thresholds["poor"] - thresholds["good"])
        return int(max_points * 0.4 + max_points * 0.6 * ratio)
    else:
        ratio = max(0, 1 - (value - thresholds["poor"]) / thresholds["poor"])
        return int(max_points * 0.4 * ratio)


def fetch_pagespeed(url: str, api_key: str, strategy: str = "mobile") -> dict[str, Any]:
    """Fetch PageSpeed Insights data for a URL."""
    params = {
        "url": url,
        "key": api_key,
        "strategy": strategy,
        "category": "performance",
    }

    print(f"Fetching PageSpeed data for {url} ({strategy})...")
    response = requests.get(API_ENDPOINT, params=params, timeout=60)

    if response.status_code != 200:
        print(f"Error: API returned status {response.status_code}")
        print(response.text)
        sys.exit(1)

    return response.json()


def extract_metrics(data: dict[str, Any]) -> dict[str, Any]:
    """Extract key metrics from PageSpeed Insights response."""
    lighthouse = data.get("lighthouseResult", {})
    audits = lighthouse.get("audits", {})
    categories = lighthouse.get("categories", {})

    # Core Web Vitals from field data (CrUX)
    field_data = data.get("loadingExperience", {}).get("metrics", {})

    # Lab data from Lighthouse
    metrics = {}

    # Performance score (0-100)
    perf_category = categories.get("performance", {})
    metrics["performance_score"] = int((perf_category.get("score", 0) or 0) * 100)

    # LCP
    lcp_audit = audits.get("largest-contentful-paint", {})
    metrics["LCP"] = {
        "value": lcp_audit.get("numericValue", 0),
        "display": lcp_audit.get("displayValue", "N/A"),
        "rating": rate_metric("LCP", lcp_audit.get("numericValue", 0)),
        "score": score_metric("LCP", lcp_audit.get("numericValue", 0), SCORE_WEIGHTS["LCP"]),
    }

    # CLS
    cls_audit = audits.get("cumulative-layout-shift", {})
    metrics["CLS"] = {
        "value": cls_audit.get("numericValue", 0),
        "display": cls_audit.get("displayValue", "N/A"),
        "rating": rate_metric("CLS", cls_audit.get("numericValue", 0)),
        "score": score_metric("CLS", cls_audit.get("numericValue", 0), SCORE_WEIGHTS["CLS"]),
    }

    # TBT (proxy for INP in lab data)
    tbt_audit = audits.get("total-blocking-time", {})
    metrics["TBT_as_INP_proxy"] = {
        "value": tbt_audit.get("numericValue", 0),
        "display": tbt_audit.get("displayValue", "N/A"),
        "rating": rate_metric("INP", tbt_audit.get("numericValue", 0)),
        "score": score_metric("INP", tbt_audit.get("numericValue", 0), SCORE_WEIGHTS["INP"]),
    }

    # FCP
    fcp_audit = audits.get("first-contentful-paint", {})
    metrics["FCP"] = {
        "value": fcp_audit.get("numericValue", 0),
        "display": fcp_audit.get("displayValue", "N/A"),
        "rating": rate_metric("FCP", fcp_audit.get("numericValue", 0)),
    }

    # Speed Index
    si_audit = audits.get("speed-index", {})
    metrics["SI"] = {
        "value": si_audit.get("numericValue", 0),
        "display": si_audit.get("displayValue", "N/A"),
        "rating": rate_metric("SI", si_audit.get("numericValue", 0)),
    }

    # TTFB (server response time)
    ttfb_audit = audits.get("server-response-time", {})
    metrics["TTFB"] = {
        "value": ttfb_audit.get("numericValue", 0),
        "display": ttfb_audit.get("displayValue", "N/A"),
        "rating": rate_metric("TTFB", ttfb_audit.get("numericValue", 0)),
        "score": score_metric("TTFB", ttfb_audit.get("numericValue", 0), SCORE_WEIGHTS["TTFB"]),
    }

    # Page weight and resource counts
    resource_summary = audits.get("resource-summary", {})
    if resource_summary.get("details", {}).get("items"):
        for item in resource_summary["details"]["items"]:
            if item.get("resourceType") == "total":
                metrics["total_bytes"] = item.get("transferSize", 0)
                metrics["total_requests"] = item.get("requestCount", 0)
            elif item.get("resourceType") == "image":
                metrics["image_bytes"] = item.get("transferSize", 0)
                metrics["image_count"] = item.get("requestCount", 0)
            elif item.get("resourceType") == "script":
                metrics["script_bytes"] = item.get("transferSize", 0)
                metrics["script_count"] = item.get("requestCount", 0)
            elif item.get("resourceType") == "stylesheet":
                metrics["css_bytes"] = item.get("transferSize", 0)
                metrics["css_count"] = item.get("requestCount", 0)

    # Render-blocking resources
    render_blocking = audits.get("render-blocking-resources", {})
    metrics["render_blocking_count"] = len(
        render_blocking.get("details", {}).get("items", [])
    )
    metrics["render_blocking_ms"] = render_blocking.get("numericValue", 0)

    # Image optimization opportunities
    unoptimized_images = audits.get("uses-optimized-images", {})
    metrics["unoptimized_images"] = len(
        unoptimized_images.get("details", {}).get("items", [])
    )

    # Uses next-gen image formats
    next_gen = audits.get("modern-image-formats", {})
    metrics["missing_next_gen_images"] = len(
        next_gen.get("details", {}).get("items", [])
    )

    # Unused CSS/JS
    unused_css = audits.get("unused-css-rules", {})
    metrics["unused_css_bytes"] = unused_css.get("numericValue", 0)

    unused_js = audits.get("unused-javascript", {})
    metrics["unused_js_bytes"] = unused_js.get("numericValue", 0)

    # Field data (real user data from CrUX)
    if field_data:
        for metric_key, metric_data in field_data.items():
            percentile = metric_data.get("percentiles", {}).get("p75")
            category = metric_data.get("category")
            if percentile is not None:
                metrics[f"field_{metric_key}"] = {
                    "p75": percentile,
                    "category": category,
                }

    return metrics


def calculate_speed_score(metrics: dict[str, Any]) -> dict[str, Any]:
    """Calculate the overall speed score (0-100)."""
    scores = {}

    # Core Web Vitals scores
    scores["LCP"] = metrics.get("LCP", {}).get("score", 0)
    scores["INP"] = metrics.get("TBT_as_INP_proxy", {}).get("score", 0)
    scores["CLS"] = metrics.get("CLS", {}).get("score", 0)
    scores["TTFB"] = metrics.get("TTFB", {}).get("score", 0)

    # Page weight score (out of 7)
    total_bytes = metrics.get("total_bytes", 0)
    total_mb = total_bytes / (1024 * 1024)
    if total_mb < 1:
        scores["page_weight"] = 7
    elif total_mb < 3:
        scores["page_weight"] = int(3 + 4 * (3 - total_mb) / 2)
    else:
        scores["page_weight"] = max(0, int(3 * (5 - total_mb) / 2))

    # Image optimization score (out of 5)
    unopt = metrics.get("unoptimized_images", 0)
    missing_ng = metrics.get("missing_next_gen_images", 0)
    img_issues = unopt + missing_ng
    scores["image_optimization"] = max(0, 5 - img_issues)

    # Code optimization score (out of 5)
    unused_css_kb = metrics.get("unused_css_bytes", 0) / 1024
    unused_js_kb = metrics.get("unused_js_bytes", 0) / 1024
    if unused_css_kb < 10 and unused_js_kb < 50:
        scores["code_optimization"] = 5
    elif unused_css_kb < 50 and unused_js_kb < 150:
        scores["code_optimization"] = 3
    else:
        scores["code_optimization"] = 1

    # Render-blocking score (out of 5)
    rb_count = metrics.get("render_blocking_count", 0)
    if rb_count == 0:
        scores["render_blocking"] = 5
    elif rb_count <= 2:
        scores["render_blocking"] = 3
    else:
        scores["render_blocking"] = 1

    # Total score
    total = sum(scores.values())

    return {
        "total_score": min(100, total),
        "breakdown": scores,
        "grade": get_grade(total),
    }


def get_grade(score: int) -> str:
    """Convert score to letter grade."""
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B+"
    elif score >= 60:
        return "B"
    elif score >= 50:
        return "C+"
    elif score >= 40:
        return "C"
    else:
        return "D"


def format_bytes(bytes_val: int) -> str:
    """Format bytes into human-readable string."""
    if bytes_val < 1024:
        return f"{bytes_val} B"
    elif bytes_val < 1024 * 1024:
        return f"{bytes_val / 1024:.1f} KB"
    else:
        return f"{bytes_val / (1024 * 1024):.2f} MB"


def print_report(url: str, strategy: str, metrics: dict, score: dict) -> None:
    """Print a formatted speed audit report."""
    print("\n" + "=" * 60)
    print(f"PAGE SPEED AUDIT REPORT")
    print(f"=" * 60)
    print(f"URL:      {url}")
    print(f"Strategy: {strategy}")
    print(f"Score:    {score['total_score']}/100 — Grade: {score['grade']}")
    print(f"{'=' * 60}\n")

    # Core Web Vitals
    print("CORE WEB VITALS")
    print("-" * 50)
    lcp = metrics.get("LCP", {})
    print(f"  LCP:  {lcp.get('display', 'N/A'):>10}  [{lcp.get('rating', 'N/A'):>20}]  {lcp.get('score', 0):>3}/35")
    inp = metrics.get("TBT_as_INP_proxy", {})
    print(f"  INP*: {inp.get('display', 'N/A'):>10}  [{inp.get('rating', 'N/A'):>20}]  {inp.get('score', 0):>3}/20")
    cls_m = metrics.get("CLS", {})
    print(f"  CLS:  {cls_m.get('display', 'N/A'):>10}  [{cls_m.get('rating', 'N/A'):>20}]  {cls_m.get('score', 0):>3}/15")
    print("  * INP approximated from TBT (lab data)")
    print()

    # Additional Metrics
    print("ADDITIONAL METRICS")
    print("-" * 50)
    ttfb = metrics.get("TTFB", {})
    print(f"  TTFB:              {ttfb.get('display', 'N/A'):>10}  {score['breakdown'].get('TTFB', 0):>3}/8")
    print(f"  Page Weight:       {format_bytes(metrics.get('total_bytes', 0)):>10}  {score['breakdown'].get('page_weight', 0):>3}/7")
    print(f"  Total Requests:    {metrics.get('total_requests', 'N/A'):>10}")
    print(f"  Image Optimization:{'':>10}  {score['breakdown'].get('image_optimization', 0):>3}/5")
    print(f"  Code Optimization: {'':>10}  {score['breakdown'].get('code_optimization', 0):>3}/5")
    print(f"  Render-Blocking:   {metrics.get('render_blocking_count', 0):>10}  {score['breakdown'].get('render_blocking', 0):>3}/5")
    print()

    # Resource Breakdown
    print("RESOURCE BREAKDOWN")
    print("-" * 50)
    print(f"  Images:      {metrics.get('image_count', 'N/A'):>4} files  {format_bytes(metrics.get('image_bytes', 0)):>10}")
    print(f"  Scripts:     {metrics.get('script_count', 'N/A'):>4} files  {format_bytes(metrics.get('script_bytes', 0)):>10}")
    print(f"  Stylesheets: {metrics.get('css_count', 'N/A'):>4} files  {format_bytes(metrics.get('css_bytes', 0)):>10}")
    print()

    # Issues
    print("ISSUES DETECTED")
    print("-" * 50)
    if metrics.get("unoptimized_images", 0) > 0:
        print(f"  ! {metrics['unoptimized_images']} unoptimized images found")
    if metrics.get("missing_next_gen_images", 0) > 0:
        print(f"  ! {metrics['missing_next_gen_images']} images not using next-gen format (WebP/AVIF)")
    if metrics.get("render_blocking_count", 0) > 2:
        print(f"  ! {metrics['render_blocking_count']} render-blocking resources ({metrics.get('render_blocking_ms', 0):.0f}ms impact)")
    if metrics.get("unused_css_bytes", 0) > 50000:
        print(f"  ! {format_bytes(metrics['unused_css_bytes'])} of unused CSS")
    if metrics.get("unused_js_bytes", 0) > 100000:
        print(f"  ! {format_bytes(metrics['unused_js_bytes'])} of unused JavaScript")
    print()

    # Field Data (if available)
    field_keys = [k for k in metrics if k.startswith("field_")]
    if field_keys:
        print("REAL USER DATA (Chrome UX Report)")
        print("-" * 50)
        for key in field_keys:
            data = metrics[key]
            clean_name = key.replace("field_", "").replace("_", " ").upper()
            print(f"  {clean_name}: p75={data['p75']}  [{data['category']}]")
        print()

    print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Fetch and analyze PageSpeed Insights data for a landing page."
    )
    parser.add_argument("--url", required=True, help="URL to analyze")
    parser.add_argument("--api-key", required=True, help="Google PageSpeed Insights API key")
    parser.add_argument(
        "--strategy",
        choices=["mobile", "desktop"],
        default="mobile",
        help="Analysis strategy (default: mobile)",
    )
    parser.add_argument(
        "--output",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )
    parser.add_argument(
        "--both",
        action="store_true",
        help="Run both mobile and desktop analysis",
    )

    args = parser.parse_args()

    strategies = ["mobile", "desktop"] if args.both else [args.strategy]

    results = {}
    for strategy in strategies:
        data = fetch_pagespeed(args.url, args.api_key, strategy)
        metrics = extract_metrics(data)
        speed_score = calculate_speed_score(metrics)

        results[strategy] = {
            "metrics": metrics,
            "score": speed_score,
        }

        if args.output == "text":
            print_report(args.url, strategy, metrics, speed_score)
        elif args.output == "json":
            # Convert non-serializable values
            print(json.dumps({
                "url": args.url,
                "strategy": strategy,
                "score": speed_score,
                "metrics": {
                    k: v for k, v in metrics.items()
                    if isinstance(v, (int, float, str, dict, list, bool, type(None)))
                },
            }, indent=2))


if __name__ == "__main__":
    main()
