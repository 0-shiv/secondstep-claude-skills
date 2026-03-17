#!/usr/bin/env python3
"""
Google Ads CSV Export Parser
Reads campaign, keyword, and search term reports from CSV exports.
Cleans data, normalizes columns, and outputs structured JSON.
"""

import csv
import json
import os
import sys
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional, Any


# Column name mappings: Google Ads export names -> normalized names
COLUMN_MAP = {
    # Campaign columns
    "Campaign": "campaign_name",
    "Campaign ID": "campaign_id",
    "Campaign type": "campaign_type",
    "Campaign status": "campaign_status",
    "Campaign state": "campaign_status",
    "Budget": "daily_budget",
    "Bid strategy type": "bid_strategy",
    "Bid strategy": "bid_strategy",
    # Ad group columns
    "Ad group": "ad_group_name",
    "Ad group ID": "ad_group_id",
    "Ad group state": "ad_group_status",
    # Keyword columns
    "Keyword": "keyword",
    "Match type": "match_type",
    "Quality Score": "quality_score",
    "Quality score": "quality_score",
    "Exp. CTR": "expected_ctr",
    "Ad relevance": "ad_relevance",
    "Landing page exp.": "landing_page_experience",
    # Search term columns
    "Search term": "search_term",
    "Added / Excluded": "added_excluded",
    # Performance columns
    "Impressions": "impressions",
    "Clicks": "clicks",
    "Cost": "cost",
    "Conversions": "conversions",
    "Conv. value": "conversion_value",
    "Conversion value": "conversion_value",
    "CTR": "ctr",
    "Avg. CPC": "avg_cpc",
    "Avg. CPC (USD)": "avg_cpc",
    "Conv. rate": "conversion_rate",
    "Cost / conv.": "cost_per_conversion",
    "Cost per conversion": "cost_per_conversion",
    "Search impr. share": "search_impression_share",
    "Search lost IS (budget)": "lost_is_budget",
    "Search lost IS (rank)": "lost_is_rank",
    "Impr. (Top) %": "top_impression_rate",
    "Impr. (Abs. Top) %": "abs_top_impression_rate",
    # Location columns
    "Country/Territory": "country",
    "Location type": "location_type",
    "Most specific location": "location",
    # Network columns
    "Network": "network",
    "Network (with search partners)": "network_with_partners",
}


def clean_numeric(value: str) -> Optional[float]:
    """Convert Google Ads formatted numbers to float."""
    if not value or value == "--" or value == "":
        return None
    value = value.strip()
    value = re.sub(r'[,$]', '', value)
    value = value.replace('%', '')
    try:
        return float(value)
    except ValueError:
        return None


def clean_currency(value: str) -> Optional[float]:
    """Convert currency strings like '$1,234.56' to float."""
    if not value or value == "--" or value == "":
        return None
    value = re.sub(r'[^\d.\-]', '', value.strip())
    try:
        return float(value)
    except ValueError:
        return None


def detect_report_type(headers: List[str]) -> str:
    """Detect the type of Google Ads report based on column headers."""
    header_set = set(h.lower() for h in headers)
    if "search term" in header_set:
        return "search_terms"
    elif "keyword" in header_set or "quality score" in header_set:
        return "keywords"
    elif "ad group" in header_set and "headline" in header_set:
        return "ads"
    elif "campaign" in header_set:
        return "campaigns"
    else:
        return "unknown"


def skip_google_ads_header(filepath: str) -> int:
    """Skip the Google Ads report metadata rows and return the data start line."""
    with open(filepath, 'r', encoding='utf-8-sig') as f:
        for i, line in enumerate(f):
            stripped = line.strip()
            # Google Ads exports often start with report metadata
            if stripped and not stripped.startswith(('Report', 'All time', 'Date range', 'Filters', '')):
                # Check if this looks like a header row
                if any(col in stripped for col in ['Campaign', 'Keyword', 'Search term', 'Impressions']):
                    return i
    return 0


def normalize_headers(headers: List[str]) -> List[str]:
    """Map Google Ads export headers to normalized column names."""
    normalized = []
    for h in headers:
        h_stripped = h.strip()
        normalized.append(COLUMN_MAP.get(h_stripped, h_stripped.lower().replace(' ', '_').replace('.', '')))
    return normalized


def parse_csv_report(filepath: str) -> Dict[str, Any]:
    """Parse a Google Ads CSV export file into structured data."""
    filepath = os.path.abspath(filepath)
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    skip_lines = skip_google_ads_header(filepath)
    rows = []

    with open(filepath, 'r', encoding='utf-8-sig') as f:
        # Skip metadata lines
        for _ in range(skip_lines):
            next(f)

        reader = csv.DictReader(f)
        raw_headers = reader.fieldnames or []
        report_type = detect_report_type(raw_headers)
        normalized = normalize_headers(raw_headers)

        # Build mapping from raw to normalized
        header_map = dict(zip(raw_headers, normalized))

        for row in reader:
            # Skip summary/total rows
            if any(v and 'Total' in str(v) for v in list(row.values())[:2]):
                continue

            clean_row = {}
            for raw_key, norm_key in header_map.items():
                value = row.get(raw_key, '').strip()

                # Auto-detect and convert numeric fields
                if norm_key in ('impressions', 'clicks', 'conversions', 'quality_score'):
                    clean_row[norm_key] = clean_numeric(value)
                elif norm_key in ('cost', 'avg_cpc', 'cost_per_conversion',
                                  'conversion_value', 'daily_budget'):
                    clean_row[norm_key] = clean_currency(value)
                elif norm_key in ('ctr', 'conversion_rate', 'search_impression_share',
                                  'lost_is_budget', 'lost_is_rank',
                                  'top_impression_rate', 'abs_top_impression_rate'):
                    clean_row[norm_key] = clean_numeric(value)
                else:
                    clean_row[norm_key] = value if value and value != '--' else None

            rows.append(clean_row)

    return {
        "report_type": report_type,
        "source_file": os.path.basename(filepath),
        "parsed_at": datetime.now().isoformat(),
        "row_count": len(rows),
        "columns": normalized,
        "data": rows
    }


def parse_multiple_reports(directory: str) -> Dict[str, Any]:
    """Parse all CSV files in a directory and combine results."""
    directory = os.path.abspath(directory)
    results = {
        "account_data": {},
        "parsed_at": datetime.now().isoformat(),
        "source_directory": directory,
        "files_processed": []
    }

    csv_files = list(Path(directory).glob("*.csv"))
    if not csv_files:
        print(f"No CSV files found in {directory}")
        return results

    for csv_file in csv_files:
        try:
            report = parse_csv_report(str(csv_file))
            report_type = report["report_type"]
            results["account_data"][report_type] = report
            results["files_processed"].append(str(csv_file.name))
            print(f"  Parsed {csv_file.name}: {report['row_count']} rows ({report_type})")
        except Exception as e:
            print(f"  Error parsing {csv_file.name}: {e}")

    return results


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python fetch_account_data.py <csv_file_or_directory> [output.json]")
        print("\nExamples:")
        print("  python fetch_account_data.py campaign_report.csv")
        print("  python fetch_account_data.py ./exports/ account_data.json")
        sys.exit(1)

    input_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "account_data.json"

    print(f"Google Ads Data Parser")
    print(f"{'=' * 40}")

    if os.path.isdir(input_path):
        print(f"Parsing directory: {input_path}")
        results = parse_multiple_reports(input_path)
    else:
        print(f"Parsing file: {input_path}")
        results = {"account_data": {}}
        report = parse_csv_report(input_path)
        results["account_data"][report["report_type"]] = report

    # Write output
    output_path = os.path.abspath(output_path)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, default=str)

    print(f"\nOutput written to: {output_path}")
    total_rows = sum(r.get("row_count", 0) for r in results["account_data"].values())
    print(f"Total rows parsed: {total_rows}")
    print(f"Report types: {', '.join(results['account_data'].keys())}")


if __name__ == "__main__":
    main()
