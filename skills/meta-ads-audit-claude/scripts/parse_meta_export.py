#!/usr/bin/env python3
"""
Parse Meta Ads Manager CSV/JSON exports into structured audit data.

Supports:
- Campaign-level exports
- Ad Set-level exports
- Ad-level exports
- Placement breakdown exports
- Events Manager exports

Usage:
    python parse_meta_export.py --input export.csv --level campaign
    python parse_meta_export.py --input export.json --format json
"""

import argparse
import csv
import json
import os
import sys
from datetime import datetime
from typing import Any


# Meta Ads Manager column name mappings (handles localization variants)
COLUMN_MAPPINGS = {
    "campaign_name": ["Campaign name", "Campaign Name", "campaign_name"],
    "ad_set_name": ["Ad set name", "Ad Set Name", "adset_name"],
    "ad_name": ["Ad name", "Ad Name", "ad_name"],
    "impressions": ["Impressions", "impressions"],
    "clicks": ["Link clicks", "Clicks (all)", "clicks"],
    "ctr": ["CTR (link click-through rate)", "CTR (all)", "ctr"],
    "cpc": ["CPC (cost per link click)", "CPC (all)", "cpc"],
    "cpm": ["CPM (cost per 1,000 impressions)", "CPM", "cpm"],
    "spend": ["Amount spent (USD)", "Amount spent", "spend"],
    "reach": ["Reach", "reach"],
    "frequency": ["Frequency", "frequency"],
    "conversions": ["Results", "Purchases", "Leads", "conversions"],
    "cost_per_result": ["Cost per result", "Cost per purchase", "cost_per_result"],
    "roas": ["Purchase ROAS", "Website purchase ROAS", "roas"],
    "video_views": ["3-second video plays", "ThruPlays", "video_views"],
    "placement": ["Placement", "Publisher platform", "placement"],
    "delivery": ["Delivery", "delivery"],
    "budget": ["Budget", "Daily budget", "Lifetime budget", "budget"],
    "objective": ["Objective", "Campaign objective", "objective"],
    "optimization_event": ["Optimization for ad delivery", "optimization_event"],
    "start_date": ["Reporting starts", "Start date", "start_date"],
    "end_date": ["Reporting ends", "End date", "end_date"],
}


def normalize_column_name(raw_name: str) -> str:
    """Map raw column name to standardized field name."""
    for standard_name, variants in COLUMN_MAPPINGS.items():
        if raw_name.strip() in variants:
            return standard_name
    return raw_name.strip().lower().replace(" ", "_").replace("(", "").replace(")", "")


def parse_numeric(value: str) -> float:
    """Parse a numeric string, handling currency symbols and commas."""
    if not value or value == "--" or value == "N/A":
        return 0.0
    cleaned = value.replace("$", "").replace(",", "").replace("%", "").strip()
    try:
        return float(cleaned)
    except ValueError:
        return 0.0


def parse_csv_export(filepath: str) -> list[dict[str, Any]]:
    """Parse a Meta Ads Manager CSV export file."""
    rows = []
    with open(filepath, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            normalized = {}
            for key, value in row.items():
                std_key = normalize_column_name(key)
                normalized[std_key] = value
            rows.append(normalized)
    return rows


def parse_json_export(filepath: str) -> list[dict[str, Any]]:
    """Parse a Meta Marketing API JSON export."""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)

    if isinstance(data, list):
        return data
    elif isinstance(data, dict) and "data" in data:
        return data["data"]
    else:
        return [data]


def calculate_derived_metrics(row: dict) -> dict:
    """Calculate derived metrics from raw data."""
    impressions = parse_numeric(row.get("impressions", "0"))
    clicks = parse_numeric(row.get("clicks", "0"))
    spend = parse_numeric(row.get("spend", "0"))
    conversions = parse_numeric(row.get("conversions", "0"))
    reach = parse_numeric(row.get("reach", "0"))

    row["_impressions"] = impressions
    row["_clicks"] = clicks
    row["_spend"] = spend
    row["_conversions"] = conversions
    row["_reach"] = reach

    # Calculated metrics
    row["_ctr"] = (clicks / impressions * 100) if impressions > 0 else 0.0
    row["_cpc"] = (spend / clicks) if clicks > 0 else 0.0
    row["_cpm"] = (spend / impressions * 1000) if impressions > 0 else 0.0
    row["_cpa"] = (spend / conversions) if conversions > 0 else 0.0
    row["_frequency"] = (impressions / reach) if reach > 0 else 0.0
    row["_conversion_rate"] = (conversions / clicks * 100) if clicks > 0 else 0.0

    return row


def structure_campaign_hierarchy(rows: list[dict]) -> dict:
    """Organize flat rows into Campaign > Ad Set > Ad hierarchy."""
    hierarchy = {}

    for row in rows:
        campaign = row.get("campaign_name", "Unknown Campaign")
        ad_set = row.get("ad_set_name", "")
        ad = row.get("ad_name", "")

        if campaign not in hierarchy:
            hierarchy[campaign] = {"ad_sets": {}, "metrics": {}}

        if ad_set and ad_set not in hierarchy[campaign]["ad_sets"]:
            hierarchy[campaign]["ad_sets"][ad_set] = {"ads": {}, "metrics": {}}

        if ad and ad_set:
            hierarchy[campaign]["ad_sets"][ad_set]["ads"][ad] = row

    return hierarchy


def generate_summary(rows: list[dict]) -> dict:
    """Generate account-level summary statistics."""
    total_spend = sum(r.get("_spend", 0) for r in rows)
    total_impressions = sum(r.get("_impressions", 0) for r in rows)
    total_clicks = sum(r.get("_clicks", 0) for r in rows)
    total_conversions = sum(r.get("_conversions", 0) for r in rows)
    total_reach = sum(r.get("_reach", 0) for r in rows)

    return {
        "total_spend": round(total_spend, 2),
        "total_impressions": int(total_impressions),
        "total_clicks": int(total_clicks),
        "total_conversions": int(total_conversions),
        "total_reach": int(total_reach),
        "avg_ctr": round((total_clicks / total_impressions * 100) if total_impressions > 0 else 0, 2),
        "avg_cpc": round((total_spend / total_clicks) if total_clicks > 0 else 0, 2),
        "avg_cpm": round((total_spend / total_impressions * 1000) if total_impressions > 0 else 0, 2),
        "avg_cpa": round((total_spend / total_conversions) if total_conversions > 0 else 0, 2),
        "avg_frequency": round((total_impressions / total_reach) if total_reach > 0 else 0, 2),
        "conversion_rate": round((total_conversions / total_clicks * 100) if total_clicks > 0 else 0, 2),
        "row_count": len(rows),
        "campaigns": len(set(r.get("campaign_name", "") for r in rows)),
    }


def main():
    parser = argparse.ArgumentParser(description="Parse Meta Ads Manager exports")
    parser.add_argument("--input", "-i", required=True, help="Path to export file")
    parser.add_argument("--format", "-f", choices=["csv", "json"], default=None, help="File format (auto-detected if not specified)")
    parser.add_argument("--output", "-o", default=None, help="Output JSON file path")
    parser.add_argument("--level", "-l", choices=["campaign", "adset", "ad"], default="ad", help="Report level")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Error: File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    # Auto-detect format
    file_format = args.format or ("json" if args.input.endswith(".json") else "csv")

    # Parse
    if file_format == "csv":
        rows = parse_csv_export(args.input)
    else:
        rows = parse_json_export(args.input)

    # Calculate derived metrics
    rows = [calculate_derived_metrics(row) for row in rows]

    # Build output
    output = {
        "metadata": {
            "source_file": args.input,
            "format": file_format,
            "parsed_at": datetime.now().isoformat(),
            "row_count": len(rows),
        },
        "summary": generate_summary(rows),
        "hierarchy": structure_campaign_hierarchy(rows),
        "rows": rows,
    }

    # Output
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(output, f, indent=2, default=str)
        print(f"Output written to {args.output}")
    else:
        print(json.dumps(output, indent=2, default=str))


if __name__ == "__main__":
    main()
