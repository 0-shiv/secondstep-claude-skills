#!/usr/bin/env python3
"""
Meta Ads Audit Report Generator (PDF)
======================================
Generates a branded PDF audit report using ReportLab, compiling scores
from all audit dimensions into a professional deliverable.

Usage:
    python generate_meta_report.py --input audit_results.json --output report.pdf
    python generate_meta_report.py --input audit_results.json --account "My Account"
"""

import argparse
import json
import sys
from datetime import datetime
from typing import Dict, List, Optional

try:
    from reportlab.lib import colors
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch, mm
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
        PageBreak, HRFlowable, KeepTogether,
    )
    from reportlab.graphics.shapes import Drawing, Rect, String, Circle, Line
    from reportlab.graphics.charts.barcharts import VerticalBarChart
    from reportlab.graphics import renderPDF
except ImportError:
    print("ERROR: ReportLab is required. Install with: pip install reportlab")
    sys.exit(1)

# Brand colors
BRAND_DARK = colors.HexColor("#1b1b1b")
BRAND_ORANGE = colors.HexColor("#E87811")
BRAND_WHITE = colors.HexColor("#FFFFFF")
BRAND_GRAY = colors.HexColor("#666666")
BRAND_LIGHT_GRAY = colors.HexColor("#F5F5F5")
BRAND_GREEN = colors.HexColor("#27AE60")
BRAND_YELLOW = colors.HexColor("#F1C40F")
BRAND_RED = colors.HexColor("#E74C3C")

# Scoring dimensions with weights
DIMENSIONS = [
    {"name": "Pixel & Tracking", "key": "pixel", "weight": 0.20},
    {"name": "Conversions API", "key": "capi", "weight": 0.15},
    {"name": "Creative Health", "key": "creative", "weight": 0.20},
    {"name": "Audience Strategy", "key": "audience", "weight": 0.15},
    {"name": "Budget & Bidding", "key": "budget", "weight": 0.15},
    {"name": "Advantage+ Config", "key": "advantage", "weight": 0.10},
    {"name": "Compliance", "key": "compliance", "weight": 0.05},
]


def get_grade(score: int) -> str:
    """Convert numeric score to letter grade."""
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 40:
        return "D"
    return "F"


def get_grade_color(score: int) -> colors.HexColor:
    """Get color for grade visualization."""
    if score >= 80:
        return BRAND_GREEN
    elif score >= 60:
        return BRAND_YELLOW
    return BRAND_RED


def create_styles() -> Dict:
    """Create custom paragraph styles."""
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="CoverTitle",
        fontName="Helvetica-Bold",
        fontSize=28,
        textColor=BRAND_ORANGE,
        alignment=TA_CENTER,
        spaceAfter=20,
    ))
    styles.add(ParagraphStyle(
        name="CoverSubtitle",
        fontName="Helvetica",
        fontSize=14,
        textColor=BRAND_GRAY,
        alignment=TA_CENTER,
        spaceAfter=10,
    ))
    styles.add(ParagraphStyle(
        name="SectionTitle",
        fontName="Helvetica-Bold",
        fontSize=18,
        textColor=BRAND_DARK,
        spaceBefore=20,
        spaceAfter=12,
    ))
    styles.add(ParagraphStyle(
        name="SubSection",
        fontName="Helvetica-Bold",
        fontSize=13,
        textColor=BRAND_ORANGE,
        spaceBefore=14,
        spaceAfter=8,
    ))
    styles.add(ParagraphStyle(
        name="BodyText2",
        fontName="Helvetica",
        fontSize=10,
        textColor=BRAND_DARK,
        spaceAfter=6,
        leading=14,
    ))
    styles.add(ParagraphStyle(
        name="FindingP0",
        fontName="Helvetica-Bold",
        fontSize=10,
        textColor=BRAND_RED,
        spaceBefore=4,
        spaceAfter=4,
        leftIndent=20,
    ))
    styles.add(ParagraphStyle(
        name="FindingP1",
        fontName="Helvetica",
        fontSize=10,
        textColor=BRAND_DARK,
        spaceBefore=4,
        spaceAfter=4,
        leftIndent=20,
    ))
    styles.add(ParagraphStyle(
        name="ScoreDisplay",
        fontName="Helvetica-Bold",
        fontSize=48,
        textColor=BRAND_ORANGE,
        alignment=TA_CENTER,
        spaceBefore=20,
        spaceAfter=10,
    ))
    styles.add(ParagraphStyle(
        name="GradeDisplay",
        fontName="Helvetica-Bold",
        fontSize=24,
        textColor=BRAND_GRAY,
        alignment=TA_CENTER,
        spaceAfter=20,
    ))
    styles.add(ParagraphStyle(
        name="Footer",
        fontName="Helvetica",
        fontSize=8,
        textColor=BRAND_GRAY,
        alignment=TA_CENTER,
    ))

    return styles


def build_cover_page(
    styles: Dict,
    account_name: str,
    date_range: str,
    composite_score: int,
) -> List:
    """Build the cover page elements."""
    elements = []
    elements.append(Spacer(1, 1.5 * inch))
    elements.append(Paragraph("META ADS", styles["CoverTitle"]))
    elements.append(Paragraph("AUDIT REPORT", styles["CoverTitle"]))
    elements.append(Spacer(1, 0.3 * inch))

    # Orange divider
    elements.append(HRFlowable(
        width="40%", thickness=3, color=BRAND_ORANGE,
        spaceAfter=20, spaceBefore=10,
    ))

    elements.append(Paragraph(account_name, styles["CoverSubtitle"]))
    elements.append(Paragraph(date_range, styles["CoverSubtitle"]))
    elements.append(Spacer(1, 0.5 * inch))

    # Health score
    elements.append(Paragraph(str(composite_score), styles["ScoreDisplay"]))
    grade = get_grade(composite_score)
    elements.append(Paragraph(f"Grade: {grade}", styles["GradeDisplay"]))
    elements.append(Paragraph("Meta Ads Health Score", styles["CoverSubtitle"]))

    elements.append(Spacer(1, 1.0 * inch))
    elements.append(Paragraph(
        f"Generated: {datetime.now().strftime('%B %d, %Y')}",
        styles["CoverSubtitle"],
    ))
    elements.append(Paragraph(
        "Powered by Meta Ads Audit for Claude Code",
        styles["CoverSubtitle"],
    ))
    elements.append(PageBreak())
    return elements


def build_score_table(styles: Dict, dimension_scores: Dict) -> List:
    """Build the dimension score breakdown table."""
    elements = []
    elements.append(Paragraph("Score Breakdown by Dimension", styles["SectionTitle"]))

    table_data = [["#", "Dimension", "Weight", "Score", "Weighted", "Grade"]]
    composite = 0.0

    for i, dim in enumerate(DIMENSIONS, 1):
        score = dimension_scores.get(dim["key"], 0)
        weighted = round(score * dim["weight"], 1)
        composite += weighted
        grade = get_grade(score)
        table_data.append([
            str(i),
            dim["name"],
            f"{dim['weight']*100:.0f}%",
            f"{score}/100",
            f"{weighted:.1f}",
            grade,
        ])

    composite_int = int(round(composite))
    table_data.append([
        "", "TOTAL", "100%", "", str(composite_int), get_grade(composite_int),
    ])

    table = Table(table_data, colWidths=[30, 160, 60, 70, 70, 50])
    table.setStyle(TableStyle([
        # Header
        ("BACKGROUND", (0, 0), (-1, 0), BRAND_DARK),
        ("TEXTCOLOR", (0, 0), (-1, 0), BRAND_WHITE),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 10),
        ("ALIGN", (0, 0), (-1, 0), "CENTER"),
        # Body
        ("FONTNAME", (0, 1), (-1, -2), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 9),
        ("ALIGN", (0, 1), (0, -1), "CENTER"),
        ("ALIGN", (2, 1), (-1, -1), "CENTER"),
        # Total row
        ("BACKGROUND", (0, -1), (-1, -1), BRAND_LIGHT_GRAY),
        ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
        # Alternating rows
        ("BACKGROUND", (0, 1), (-1, -2), BRAND_WHITE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -2), [BRAND_WHITE, BRAND_LIGHT_GRAY]),
        # Grid
        ("GRID", (0, 0), (-1, -1), 0.5, BRAND_GRAY),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))

    # Color-code grade cells
    for i in range(1, len(table_data)):
        score_text = table_data[i][3]
        if score_text and "/" in score_text:
            score_val = int(score_text.split("/")[0])
            grade_color = get_grade_color(score_val)
            table.setStyle(TableStyle([
                ("TEXTCOLOR", (5, i), (5, i), grade_color),
                ("FONTNAME", (5, i), (5, i), "Helvetica-Bold"),
            ]))

    elements.append(table)
    return elements


def build_findings_section(styles: Dict, findings: List[Dict]) -> List:
    """Build the prioritized findings section."""
    elements = []
    elements.append(Paragraph("Key Findings", styles["SectionTitle"]))

    priority_groups = {"P0": [], "P1": [], "P2": [], "P3": []}
    for finding in findings:
        priority = finding.get("priority", "P2")
        priority_groups.setdefault(priority, []).append(finding)

    priority_labels = {
        "P0": "Critical — Immediate Action Required",
        "P1": "High Priority — Action Within 1 Week",
        "P2": "Medium Priority — Action Within 2-4 Weeks",
        "P3": "Low Priority — Backlog",
    }

    for priority in ["P0", "P1", "P2", "P3"]:
        group = priority_groups.get(priority, [])
        if not group:
            continue

        elements.append(Paragraph(
            f"{priority}: {priority_labels.get(priority, '')}",
            styles["SubSection"],
        ))

        for finding in group:
            style = styles["FindingP0"] if priority == "P0" else styles["FindingP1"]
            title = finding.get("title", finding.get("finding", ""))
            dimension = finding.get("dimension", "")
            impact = finding.get("impact", "")
            text = f"[{dimension}] {title}"
            if impact:
                text += f" — Impact: {impact}"
            elements.append(Paragraph(text, style))

    return elements


def build_action_plan(styles: Dict, findings: List[Dict]) -> List:
    """Build the prioritized action plan."""
    elements = []
    elements.append(Paragraph("Action Plan", styles["SectionTitle"]))

    quick_wins = [f for f in findings if f.get("priority") in ("P0",) and f.get("effort") == "Low"]
    medium_term = [f for f in findings if f.get("priority") in ("P0", "P1") and f.get("effort") != "Low"]
    strategic = [f for f in findings if f.get("priority") in ("P2", "P3")]

    if quick_wins or not medium_term:
        elements.append(Paragraph("Quick Wins (This Week)", styles["SubSection"]))
        for i, f in enumerate((quick_wins or findings[:3]), 1):
            fix = f.get("fix", f.get("recommendation", f.get("title", "")))
            elements.append(Paragraph(f"{i}. {fix}", styles["BodyText2"]))

    if medium_term:
        elements.append(Paragraph("Medium-Term (Weeks 2-4)", styles["SubSection"]))
        for i, f in enumerate(medium_term[:5], 1):
            fix = f.get("fix", f.get("recommendation", f.get("title", "")))
            elements.append(Paragraph(f"{i}. {fix}", styles["BodyText2"]))

    if strategic:
        elements.append(Paragraph("Strategic (Month 2-3)", styles["SubSection"]))
        for i, f in enumerate(strategic[:5], 1):
            fix = f.get("fix", f.get("recommendation", f.get("title", "")))
            elements.append(Paragraph(f"{i}. {fix}", styles["BodyText2"]))

    return elements


def build_benchmark_table(styles: Dict, benchmarks: Dict) -> List:
    """Build industry benchmark comparison table."""
    elements = []
    elements.append(Paragraph("Industry Benchmark Comparison", styles["SectionTitle"]))

    table_data = [["Metric", "Account", "Industry Avg", "Difference", "Status"]]

    for metric, data in benchmarks.items():
        account_val = data.get("account", "N/A")
        industry_val = data.get("industry", "N/A")
        diff = data.get("difference", "N/A")
        status = data.get("status", "—")
        table_data.append([metric, str(account_val), str(industry_val), str(diff), status])

    if len(table_data) > 1:
        table = Table(table_data, colWidths=[100, 90, 90, 90, 80])
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), BRAND_DARK),
            ("TEXTCOLOR", (0, 0), (-1, 0), BRAND_WHITE),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("ALIGN", (1, 0), (-1, -1), "CENTER"),
            ("GRID", (0, 0), (-1, -1), 0.5, BRAND_GRAY),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [BRAND_WHITE, BRAND_LIGHT_GRAY]),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ]))
        elements.append(table)

    return elements


def add_page_footer(canvas, doc):
    """Add footer to each page."""
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(BRAND_GRAY)
    page_num = canvas.getPageNumber()
    canvas.drawCentredString(
        letter[0] / 2, 0.5 * inch,
        f"Meta Ads Audit Report  |  Page {page_num}  |  "
        f"Generated {datetime.now().strftime('%Y-%m-%d')}  |  "
        f"getsecondstep.com"
    )
    # Orange top bar
    canvas.setFillColor(BRAND_ORANGE)
    canvas.rect(0, letter[1] - 4, letter[0], 4, fill=True, stroke=False)
    canvas.restoreState()


def generate_report(
    audit_data: Dict,
    output_path: str,
    account_name: str = "Meta Ads Account",
) -> None:
    """Generate the complete PDF report."""
    styles = create_styles()

    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        title="Meta Ads Audit Report",
        author="Second Step — Performance Marketing Agency",
    )

    elements = []

    # Extract data
    dimension_scores = audit_data.get("scores", {})
    findings = audit_data.get("findings", [])
    benchmarks = audit_data.get("benchmarks", {})
    date_range = audit_data.get("date_range", "Last 30 Days")

    # Calculate composite score
    composite = 0
    for dim in DIMENSIONS:
        score = dimension_scores.get(dim["key"], 0)
        composite += score * dim["weight"]
    composite_score = int(round(composite))

    # Build pages
    elements.extend(build_cover_page(styles, account_name, date_range, composite_score))

    # Executive Summary
    elements.append(Paragraph("Executive Summary", styles["SectionTitle"]))
    elements.append(Paragraph(
        f"This audit analyzed the Meta Ads account <b>{account_name}</b> "
        f"across 7 key dimensions covering 150+ audit points. "
        f"The overall Meta Ads Health Score is <b>{composite_score}/100 "
        f"(Grade: {get_grade(composite_score)})</b>.",
        styles["BodyText2"],
    ))

    p0_count = len([f for f in findings if f.get("priority") == "P0"])
    p1_count = len([f for f in findings if f.get("priority") == "P1"])
    if p0_count > 0:
        elements.append(Paragraph(
            f"<b>{p0_count} critical issue(s)</b> require immediate attention, "
            f"and <b>{p1_count} high-priority issue(s)</b> should be addressed "
            f"within the next week.",
            styles["BodyText2"],
        ))
    elements.append(Spacer(1, 0.2 * inch))

    # Score table
    elements.extend(build_score_table(styles, dimension_scores))
    elements.append(PageBreak())

    # Findings
    elements.extend(build_findings_section(styles, findings))
    elements.append(PageBreak())

    # Action plan
    elements.extend(build_action_plan(styles, findings))
    elements.append(Spacer(1, 0.3 * inch))

    # Benchmarks
    if benchmarks:
        elements.extend(build_benchmark_table(styles, benchmarks))

    # Methodology note
    elements.append(Spacer(1, 0.5 * inch))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_GRAY))
    elements.append(Spacer(1, 0.1 * inch))
    elements.append(Paragraph(
        "This report was generated by the Meta Ads Audit skill for Claude Code. "
        "Scores are calculated based on weighted analysis of 7 dimensions covering "
        "Pixel health, CAPI quality, creative fatigue, audience overlap, budget "
        "optimization, Advantage+ configuration, and policy compliance. "
        "Industry benchmarks are sourced from aggregated 2025-2026 Meta Ads data.",
        styles["Footer"],
    ))

    # Build PDF
    doc.build(elements, onFirstPage=add_page_footer, onLaterPages=add_page_footer)
    print(f"\nReport generated: {output_path}")
    print(f"Account: {account_name}")
    print(f"Health Score: {composite_score}/100 (Grade: {get_grade(composite_score)})")
    print(f"Findings: {len(findings)} total ({p0_count} critical)")


def create_sample_data() -> Dict:
    """Create sample audit data for testing."""
    return {
        "scores": {
            "pixel": 72,
            "capi": 55,
            "creative": 68,
            "audience": 45,
            "budget": 78,
            "advantage": 60,
            "compliance": 85,
        },
        "findings": [
            {"title": "CAPI not sending Purchase events", "dimension": "CAPI",
             "priority": "P0", "impact": "High", "effort": "Medium",
             "fix": "Implement CAPI for Purchase events to capture 30-40% more conversions"},
            {"title": "Audience overlap > 50% between 3 ad set pairs", "dimension": "Audience",
             "priority": "P0", "impact": "High", "effort": "Low",
             "fix": "Add cross-exclusions between overlapping audiences"},
            {"title": "6/10 ads show creative fatigue", "dimension": "Creative",
             "priority": "P0", "impact": "High", "effort": "Medium",
             "fix": "Replace top 3 fatigued ads within 48 hours"},
            {"title": "EMQ score at 3.8/10", "dimension": "CAPI",
             "priority": "P1", "impact": "High", "effort": "Medium",
             "fix": "Add hashed email, phone, and fbp parameters to CAPI events"},
            {"title": "4/6 ad sets Learning Limited", "dimension": "Budget",
             "priority": "P1", "impact": "Medium", "effort": "Low",
             "fix": "Consolidate to 3 ad sets to meet minimum budget thresholds"},
            {"title": "No retargeting funnel stage", "dimension": "Audience",
             "priority": "P1", "impact": "Medium", "effort": "Medium",
             "fix": "Create dedicated retargeting campaign with website visitor audiences"},
            {"title": "Only static images used", "dimension": "Creative",
             "priority": "P2", "impact": "Medium", "effort": "Medium",
             "fix": "Add video and carousel formats for 20-30% lower CPMs"},
            {"title": "ASC missing customer budget cap", "dimension": "Advantage+",
             "priority": "P1", "impact": "High", "effort": "Low",
             "fix": "Set existing customer budget cap to 25% in ASC campaign"},
        ],
        "benchmarks": {
            "CPM": {"account": "$14.50", "industry": "$11.20", "difference": "+29%", "status": "Above Avg"},
            "CTR": {"account": "0.95%", "industry": "1.32%", "difference": "-28%", "status": "Below Avg"},
            "CPC": {"account": "$1.53", "industry": "$0.85", "difference": "+80%", "status": "Above Avg"},
            "Conv Rate": {"account": "2.10%", "industry": "3.26%", "difference": "-36%", "status": "Below Avg"},
            "ROAS": {"account": "2.8x", "industry": "4.0x", "difference": "-30%", "status": "Below Avg"},
        },
        "date_range": "February 1 - March 1, 2026",
    }


def main():
    parser = argparse.ArgumentParser(
        description="Generate branded Meta Ads Audit PDF report"
    )
    parser.add_argument(
        "--input", "-i",
        help="Path to audit results JSON file (omit for sample data)"
    )
    parser.add_argument(
        "--output", "-o", default="meta_ads_audit_report.pdf",
        help="Output PDF file path (default: meta_ads_audit_report.pdf)"
    )
    parser.add_argument(
        "--account", "-a", default="Meta Ads Account",
        help="Account name for the report cover"
    )
    parser.add_argument(
        "--sample", action="store_true",
        help="Generate report with sample data (for testing)"
    )
    args = parser.parse_args()

    if args.sample or not args.input:
        print("Using sample audit data...")
        audit_data = create_sample_data()
    else:
        with open(args.input, "r") as f:
            audit_data = json.load(f)

    generate_report(audit_data, args.output, args.account)


if __name__ == "__main__":
    main()
