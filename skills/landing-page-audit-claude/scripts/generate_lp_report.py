#!/usr/bin/env python3
"""
Landing Page CRO Audit Report Generator

Generates a formatted HTML or Markdown audit report from audit data.
Can be used standalone or called from Claude Code skill output.

Usage:
    python generate_lp_report.py --input audit-data.json --output report.html --format html
    python generate_lp_report.py --input audit-data.json --output report.md --format markdown

Input JSON format: See SAMPLE_DATA below for expected structure.

Requirements:
    Python 3.8+ (no external dependencies)
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

SAMPLE_DATA = {
    "url": "https://example.com/landing-page",
    "date": "2026-03-13",
    "industry": "SaaS",
    "page_type": "lead_gen",
    "ad_platform": "Google Ads",
    "scores": {
        "message_match": {"score": 88, "weight": 0.15},
        "page_speed": {"score": 52, "weight": 0.15},
        "mobile_experience": {"score": 90, "weight": 0.15},
        "cta_effectiveness": {"score": 95, "weight": 0.15},
        "form_optimization": {"score": 65, "weight": 0.10},
        "trust_signals": {"score": 78, "weight": 0.10},
        "above_fold": {"score": 85, "weight": 0.10},
        "copy_quality": {"score": 70, "weight": 0.10},
    },
    "issues": {
        "critical": [],
        "high": [],
        "medium": [],
        "low": [],
    },
    "ab_tests": [],
    "quick_wins": [],
}


def calculate_composite(scores: dict[str, dict]) -> dict:
    """Calculate composite score from weighted dimensions."""
    weighted_sum = sum(
        dim["score"] * dim["weight"]
        for dim in scores.values()
    )
    composite = round(weighted_sum)

    if composite >= 90:
        grade = "A+"
    elif composite >= 80:
        grade = "A"
    elif composite >= 75:
        grade = "B+"
    elif composite >= 65:
        grade = "B"
    elif composite >= 55:
        grade = "C+"
    elif composite >= 45:
        grade = "C"
    else:
        grade = "D"

    return {"score": composite, "grade": grade}


def make_bar(score: int, max_score: int = 100, width: int = 20) -> str:
    """Create a text-based progress bar."""
    filled = int(score / max_score * width)
    return "#" * filled + "-" * (width - filled)


def make_html_bar(score: int) -> str:
    """Create an HTML progress bar."""
    if score >= 80:
        color = "#22c55e"  # green
    elif score >= 60:
        color = "#eab308"  # yellow
    elif score >= 40:
        color = "#f97316"  # orange
    else:
        color = "#ef4444"  # red

    return (
        f'<div style="background:#e5e7eb;border-radius:4px;height:20px;width:200px;display:inline-block;vertical-align:middle;">'
        f'<div style="background:{color};border-radius:4px;height:20px;width:{score * 2}px;"></div>'
        f'</div>'
    )


def generate_markdown(data: dict[str, Any]) -> str:
    """Generate a Markdown audit report."""
    composite = calculate_composite(data["scores"])
    lines = []

    lines.append("# Landing Page CRO Audit Report")
    lines.append("")
    lines.append(f"**URL:** {data['url']}")
    lines.append(f"**Date:** {data.get('date', datetime.now().strftime('%Y-%m-%d'))}")
    lines.append(f"**Industry:** {data.get('industry', 'Not specified')}")
    lines.append(f"**Page Type:** {data.get('page_type', 'Not specified')}")
    lines.append(f"**Ad Platform:** {data.get('ad_platform', 'Not specified')}")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Composite Score
    lines.append(f"## Composite Score: {composite['score']}/100 -- Grade: {composite['grade']}")
    lines.append("")

    # Dimension scores
    lines.append("## Dimension Scores")
    lines.append("")
    lines.append("| Dimension | Score | Bar | Weight |")
    lines.append("|-----------|-------|-----|--------|")

    dim_labels = {
        "message_match": "Message Match",
        "page_speed": "Page Speed",
        "mobile_experience": "Mobile Experience",
        "cta_effectiveness": "CTA Effectiveness",
        "form_optimization": "Form Optimization",
        "trust_signals": "Trust Signals",
        "above_fold": "Above the Fold",
        "copy_quality": "Copy Quality",
    }

    for key, dim in data["scores"].items():
        label = dim_labels.get(key, key.replace("_", " ").title())
        bar = make_bar(dim["score"])
        weight_pct = int(dim["weight"] * 100)
        lines.append(f"| {label} | {dim['score']}/100 | `[{bar}]` | {weight_pct}% |")

    lines.append("")

    # Critical Issues
    critical = data.get("issues", {}).get("critical", [])
    if critical:
        lines.append("## Critical Issues (Fix Immediately)")
        lines.append("")
        for i, issue in enumerate(critical, 1):
            lines.append(f"### {i}. {issue.get('title', 'Issue')}")
            lines.append(f"**Dimension:** {issue.get('dimension', 'N/A')}")
            lines.append(f"**Current:** {issue.get('current', 'N/A')}")
            lines.append(f"**Impact:** {issue.get('impact', 'N/A')}")
            lines.append(f"**Fix:** {issue.get('fix', 'N/A')}")
            lines.append(f"**Effort:** {issue.get('effort', 'N/A')}")
            lines.append("")

    # High Priority
    high = data.get("issues", {}).get("high", [])
    if high:
        lines.append("## High Priority Improvements")
        lines.append("")
        for i, issue in enumerate(high, 1):
            lines.append(f"### {i}. {issue.get('title', 'Issue')}")
            lines.append(f"**Dimension:** {issue.get('dimension', 'N/A')}")
            lines.append(f"**Recommended:** {issue.get('fix', 'N/A')}")
            lines.append(f"**Expected Impact:** {issue.get('impact', 'N/A')}")
            lines.append(f"**Effort:** {issue.get('effort', 'N/A')}")
            lines.append("")

    # Quick Wins
    quick_wins = data.get("quick_wins", [])
    if quick_wins:
        lines.append("## Quick Wins (< 1 Hour)")
        lines.append("")
        for i, win in enumerate(quick_wins, 1):
            if isinstance(win, dict):
                lines.append(f"{i}. **{win.get('title', '')}** -- {win.get('impact', '')}")
            else:
                lines.append(f"{i}. {win}")
        lines.append("")

    # A/B Tests
    ab_tests = data.get("ab_tests", [])
    if ab_tests:
        lines.append("## A/B Test Recommendations")
        lines.append("")
        for i, test in enumerate(ab_tests, 1):
            lines.append(f"### Test {i}: {test.get('name', 'Unnamed Test')}")
            lines.append(f"**Hypothesis:** {test.get('hypothesis', 'N/A')}")
            lines.append(f"**Control:** {test.get('control', 'N/A')}")
            lines.append(f"**Variant:** {test.get('variant', 'N/A')}")
            lines.append(f"**Primary Metric:** {test.get('metric', 'Conversion rate')}")
            lines.append(f"**Expected Lift:** {test.get('expected_lift', 'N/A')}")
            lines.append("")

    # Medium & Low Priority
    medium = data.get("issues", {}).get("medium", [])
    if medium:
        lines.append("## Medium Priority")
        lines.append("")
        for i, issue in enumerate(medium, 1):
            if isinstance(issue, dict):
                lines.append(f"{i}. **{issue.get('title', '')}** -- {issue.get('fix', '')}")
            else:
                lines.append(f"{i}. {issue}")
        lines.append("")

    low = data.get("issues", {}).get("low", [])
    if low:
        lines.append("## Low Priority (Backlog)")
        lines.append("")
        for i, issue in enumerate(low, 1):
            if isinstance(issue, dict):
                lines.append(f"{i}. **{issue.get('title', '')}** -- {issue.get('fix', '')}")
            else:
                lines.append(f"{i}. {issue}")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append("*Generated by Landing Page CRO Audit Skill for Claude Code*")
    lines.append(f"*Report date: {datetime.now().strftime('%Y-%m-%d %H:%M')}*")

    return "\n".join(lines)


def generate_html(data: dict[str, Any]) -> str:
    """Generate an HTML audit report."""
    composite = calculate_composite(data["scores"])

    dim_labels = {
        "message_match": "Message Match",
        "page_speed": "Page Speed",
        "mobile_experience": "Mobile Experience",
        "cta_effectiveness": "CTA Effectiveness",
        "form_optimization": "Form Optimization",
        "trust_signals": "Trust Signals",
        "above_fold": "Above the Fold",
        "copy_quality": "Copy Quality",
    }

    # Build score rows
    score_rows = ""
    for key, dim in data["scores"].items():
        label = dim_labels.get(key, key.replace("_", " ").title())
        bar = make_html_bar(dim["score"])
        weight_pct = int(dim["weight"] * 100)
        score_rows += f"""
        <tr>
            <td style="padding:8px 12px;font-weight:500;">{label}</td>
            <td style="padding:8px 12px;text-align:center;">{dim['score']}/100</td>
            <td style="padding:8px 12px;">{bar}</td>
            <td style="padding:8px 12px;text-align:center;color:#6b7280;">{weight_pct}%</td>
        </tr>"""

    # Build issues sections
    def build_issues_html(issues: list, priority_label: str, color: str) -> str:
        if not issues:
            return ""
        items = ""
        for issue in issues:
            if isinstance(issue, dict):
                items += f"""
                <div style="background:#f9fafb;border-left:4px solid {color};padding:12px 16px;margin:8px 0;border-radius:0 4px 4px 0;">
                    <strong>{issue.get('title', 'Issue')}</strong><br>
                    <span style="color:#6b7280;">Dimension: {issue.get('dimension', 'N/A')}</span><br>
                    <span>Fix: {issue.get('fix', 'N/A')}</span><br>
                    <span style="color:#059669;">Impact: {issue.get('impact', 'N/A')}</span>
                </div>"""
            else:
                items += f'<li style="margin:4px 0;">{issue}</li>'
        if not any(isinstance(i, dict) for i in issues):
            items = f"<ul>{items}</ul>"
        return f"""
        <h2 style="color:{color};margin-top:32px;">{priority_label}</h2>
        {items}"""

    issues = data.get("issues", {})
    issues_html = ""
    issues_html += build_issues_html(issues.get("critical", []), "Critical Issues -- Fix Immediately", "#ef4444")
    issues_html += build_issues_html(issues.get("high", []), "High Priority Improvements", "#f97316")
    issues_html += build_issues_html(issues.get("medium", []), "Medium Priority", "#eab308")
    issues_html += build_issues_html(issues.get("low", []), "Low Priority (Backlog)", "#6b7280")

    # Quick wins
    quick_wins_html = ""
    quick_wins = data.get("quick_wins", [])
    if quick_wins:
        items = "".join(
            f'<li style="margin:6px 0;">{w if isinstance(w, str) else w.get("title", "") + " -- " + w.get("impact", "")}</li>'
            for w in quick_wins
        )
        quick_wins_html = f"""
        <h2 style="color:#059669;margin-top:32px;">Quick Wins (Less Than 1 Hour)</h2>
        <ol>{items}</ol>"""

    # A/B tests
    ab_html = ""
    ab_tests = data.get("ab_tests", [])
    if ab_tests:
        test_items = ""
        for i, test in enumerate(ab_tests, 1):
            test_items += f"""
            <div style="background:#f0f9ff;border:1px solid #bae6fd;padding:16px;margin:12px 0;border-radius:8px;">
                <h3 style="margin:0 0 8px;">Test {i}: {test.get('name', 'Unnamed')}</h3>
                <p><strong>Hypothesis:</strong> {test.get('hypothesis', 'N/A')}</p>
                <p><strong>Control:</strong> {test.get('control', 'N/A')}</p>
                <p><strong>Variant:</strong> {test.get('variant', 'N/A')}</p>
                <p><strong>Expected Lift:</strong> {test.get('expected_lift', 'N/A')}</p>
            </div>"""
        ab_html = f"""
        <h2 style="margin-top:32px;">A/B Test Recommendations</h2>
        {test_items}"""

    # Composite color
    if composite["score"] >= 80:
        score_color = "#22c55e"
    elif composite["score"] >= 60:
        score_color = "#eab308"
    elif composite["score"] >= 40:
        score_color = "#f97316"
    else:
        score_color = "#ef4444"

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Landing Page CRO Audit Report</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; color: #1f2937; line-height: 1.6; max-width: 900px; margin: 0 auto; padding: 40px 24px; background: #fff; }}
        h1 {{ font-size: 28px; margin-bottom: 8px; }}
        h2 {{ font-size: 20px; margin-bottom: 12px; }}
        table {{ width: 100%; border-collapse: collapse; margin: 16px 0; }}
        th {{ background: #f3f4f6; padding: 10px 12px; text-align: left; font-weight: 600; border-bottom: 2px solid #e5e7eb; }}
        td {{ border-bottom: 1px solid #e5e7eb; }}
        @media print {{ body {{ max-width: 100%; padding: 20px; }} }}
    </style>
</head>
<body>
    <h1>Landing Page CRO Audit Report</h1>
    <p style="color:#6b7280;margin-bottom:24px;">
        URL: <a href="{data['url']}">{data['url']}</a> |
        Date: {data.get('date', datetime.now().strftime('%Y-%m-%d'))} |
        Industry: {data.get('industry', 'N/A')} |
        Type: {data.get('page_type', 'N/A')}
    </p>

    <div style="background:#f9fafb;border:2px solid #e5e7eb;border-radius:12px;padding:32px;text-align:center;margin:24px 0;">
        <div style="font-size:14px;color:#6b7280;text-transform:uppercase;letter-spacing:1px;">Composite Score</div>
        <div style="font-size:64px;font-weight:700;color:{score_color};margin:8px 0;">{composite['score']}</div>
        <div style="font-size:24px;color:#6b7280;">/ 100 — Grade: {composite['grade']}</div>
    </div>

    <h2>Dimension Scores</h2>
    <table>
        <thead>
            <tr>
                <th>Dimension</th>
                <th style="text-align:center;">Score</th>
                <th>Visual</th>
                <th style="text-align:center;">Weight</th>
            </tr>
        </thead>
        <tbody>
            {score_rows}
        </tbody>
    </table>

    {issues_html}
    {quick_wins_html}
    {ab_html}

    <hr style="margin:40px 0;border:none;border-top:1px solid #e5e7eb;">
    <p style="color:#9ca3af;font-size:13px;text-align:center;">
        Generated by Landing Page CRO Audit Skill for Claude Code |
        {datetime.now().strftime('%Y-%m-%d %H:%M')}
    </p>
</body>
</html>"""

    return html


def main():
    parser = argparse.ArgumentParser(
        description="Generate a CRO audit report from audit data JSON."
    )
    parser.add_argument("--input", required=True, help="Path to audit data JSON file")
    parser.add_argument("--output", required=True, help="Output file path")
    parser.add_argument(
        "--format",
        choices=["html", "markdown", "md"],
        default="html",
        help="Output format (default: html)",
    )
    parser.add_argument(
        "--sample",
        action="store_true",
        help="Generate a sample data JSON file instead of a report",
    )

    args = parser.parse_args()

    if args.sample:
        with open(args.input, "w", encoding="utf-8") as f:
            json.dump(SAMPLE_DATA, f, indent=2)
        print(f"Sample data written to {args.input}")
        return

    # Load audit data
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Error: Input file not found: {args.input}")
        print("Use --sample flag to generate a sample data file first.")
        sys.exit(1)

    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Generate report
    if args.format in ("markdown", "md"):
        report = generate_markdown(data)
    else:
        report = generate_html(data)

    # Write output
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"Report generated: {output_path}")
    print(f"Format: {args.format}")

    composite = calculate_composite(data["scores"])
    print(f"Composite Score: {composite['score']}/100 (Grade: {composite['grade']})")


if __name__ == "__main__":
    main()
