#!/usr/bin/env python3
"""
Audit Report Generator
Generates a PDF audit report using ReportLab. Includes charts (QS distribution,
budget allocation, score radar), color-coded tables, executive summary, and action plan.
"""

import json
import sys
import os
from datetime import datetime
from typing import Dict, List, Any, Optional

try:
    from reportlab.lib.pagesizes import letter, A4
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch, cm
    from reportlab.lib.colors import HexColor, white, black
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
        PageBreak, Image, KeepTogether
    )
    from reportlab.graphics.shapes import Drawing, Rect, String, Line, Circle
    from reportlab.graphics.charts.barcharts import VerticalBarChart
    from reportlab.graphics.charts.piecharts import Pie
    from reportlab.graphics import renderPDF
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False


# Brand colors
COLORS = {
    "primary": HexColor("#1b1b1b") if REPORTLAB_AVAILABLE else "#1b1b1b",
    "accent": HexColor("#E87811") if REPORTLAB_AVAILABLE else "#E87811",
    "success": HexColor("#22c55e") if REPORTLAB_AVAILABLE else "#22c55e",
    "warning": HexColor("#f59e0b") if REPORTLAB_AVAILABLE else "#f59e0b",
    "danger": HexColor("#ef4444") if REPORTLAB_AVAILABLE else "#ef4444",
    "info": HexColor("#3b82f6") if REPORTLAB_AVAILABLE else "#3b82f6",
    "light_bg": HexColor("#f8f9fa") if REPORTLAB_AVAILABLE else "#f8f9fa",
    "border": HexColor("#e5e7eb") if REPORTLAB_AVAILABLE else "#e5e7eb",
    "text": HexColor("#374151") if REPORTLAB_AVAILABLE else "#374151",
    "text_light": HexColor("#6b7280") if REPORTLAB_AVAILABLE else "#6b7280",
}


def score_to_color(score: float) -> Any:
    """Return color based on score (0-100)."""
    if score >= 80:
        return COLORS["success"]
    elif score >= 60:
        return COLORS["warning"]
    else:
        return COLORS["danger"]


def score_to_grade(score: float) -> str:
    """Convert numeric score to letter grade."""
    if score >= 90: return "A+"
    elif score >= 85: return "A"
    elif score >= 80: return "A-"
    elif score >= 75: return "B+"
    elif score >= 70: return "B"
    elif score >= 65: return "B-"
    elif score >= 60: return "C+"
    elif score >= 55: return "C"
    elif score >= 50: return "C-"
    elif score >= 45: return "D+"
    elif score >= 40: return "D"
    else: return "F"


def load_audit_data(filepath: str) -> Dict[str, Any]:
    """Load audit results JSON."""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def create_styles() -> Dict[str, ParagraphStyle]:
    """Create custom paragraph styles."""
    base = getSampleStyleSheet()
    styles = {}

    styles["title"] = ParagraphStyle(
        "CustomTitle", parent=base["Title"],
        fontSize=28, textColor=COLORS["primary"],
        spaceAfter=30, alignment=TA_CENTER
    )
    styles["subtitle"] = ParagraphStyle(
        "CustomSubtitle", parent=base["Normal"],
        fontSize=14, textColor=COLORS["text_light"],
        spaceAfter=20, alignment=TA_CENTER
    )
    styles["heading1"] = ParagraphStyle(
        "CustomH1", parent=base["Heading1"],
        fontSize=20, textColor=COLORS["accent"],
        spaceBefore=20, spaceAfter=12
    )
    styles["heading2"] = ParagraphStyle(
        "CustomH2", parent=base["Heading2"],
        fontSize=14, textColor=COLORS["primary"],
        spaceBefore=15, spaceAfter=8
    )
    styles["body"] = ParagraphStyle(
        "CustomBody", parent=base["Normal"],
        fontSize=10, textColor=COLORS["text"],
        spaceAfter=6, leading=14
    )
    styles["score_large"] = ParagraphStyle(
        "ScoreLarge", parent=base["Normal"],
        fontSize=48, textColor=COLORS["accent"],
        alignment=TA_CENTER, spaceAfter=5
    )
    styles["finding"] = ParagraphStyle(
        "Finding", parent=base["Normal"],
        fontSize=10, textColor=COLORS["text"],
        leftIndent=20, spaceAfter=4, leading=13,
        bulletIndent=10
    )

    return styles


def build_cover_page(styles: Dict, account_name: str, audit_date: str) -> List:
    """Build the cover page elements."""
    elements = []
    elements.append(Spacer(1, 2 * inch))
    elements.append(Paragraph("Google Ads Account Audit", styles["title"]))
    elements.append(Paragraph(f"Prepared for: {account_name}", styles["subtitle"]))
    elements.append(Paragraph(f"Audit Date: {audit_date}", styles["subtitle"]))
    elements.append(Spacer(1, inch))
    elements.append(Paragraph("Powered by Claude Code + Google Ads Audit Skill", styles["subtitle"]))
    elements.append(Paragraph("getsecondstep.com", styles["subtitle"]))
    elements.append(PageBreak())
    return elements


def build_executive_summary(styles: Dict, audit_data: Dict) -> List:
    """Build the executive summary section."""
    elements = []
    elements.append(Paragraph("Executive Summary", styles["heading1"]))

    # Overall score
    overall_score = audit_data.get("overall_score", 0)
    grade = score_to_grade(overall_score)
    elements.append(Paragraph(f"{overall_score}/100 ({grade})", styles["score_large"]))
    elements.append(Spacer(1, 10))

    # Category scores table
    categories = audit_data.get("agent_scores", {})
    if categories:
        table_data = [["Category", "Score", "Grade", "Status"]]
        for cat_name, cat_data in categories.items():
            score = cat_data.get("score", 0)
            table_data.append([
                cat_name.replace("_", " ").title(),
                f"{score}/100",
                score_to_grade(score),
                "Healthy" if score >= 70 else "Needs Work" if score >= 50 else "Critical"
            ])

        table = Table(table_data, colWidths=[2.5 * inch, 1 * inch, 0.8 * inch, 1.2 * inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), COLORS["primary"]),
            ('TEXTCOLOR', (0, 0), (-1, 0), white),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
            ('GRID', (0, 0), (-1, -1), 0.5, COLORS["border"]),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, COLORS["light_bg"]]),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        elements.append(table)
        elements.append(Spacer(1, 20))

    # Key findings
    waste = audit_data.get("total_estimated_waste", 0)
    if waste:
        elements.append(Paragraph(
            f"<b>Estimated Monthly Wasted Spend:</b> ${waste:,.2f}",
            styles["body"]
        ))

    critical = audit_data.get("critical_issues", [])
    if critical:
        elements.append(Spacer(1, 10))
        elements.append(Paragraph("Critical Issues:", styles["heading2"]))
        for issue in critical[:5]:
            elements.append(Paragraph(f"\u2022 {issue}", styles["finding"]))

    elements.append(PageBreak())
    return elements


def build_qs_chart(qs_data: Dict) -> Drawing:
    """Build Quality Score distribution bar chart."""
    drawing = Drawing(400, 200)
    chart = VerticalBarChart()
    chart.x = 50
    chart.y = 30
    chart.width = 300
    chart.height = 140

    histogram = qs_data.get("distribution", {}).get("histogram", {})
    values = [histogram.get(str(i), {}).get("keyword_count", 0) for i in range(1, 11)]

    chart.data = [values]
    chart.categoryAxis.categoryNames = [str(i) for i in range(1, 11)]
    chart.categoryAxis.labels.fontSize = 8
    chart.valueAxis.labels.fontSize = 8
    chart.valueAxis.valueMin = 0
    chart.bars[0].fillColor = COLORS["accent"]

    drawing.add(chart)

    # Title
    drawing.add(String(200, 185, "Quality Score Distribution",
                       fontSize=12, textAnchor='middle',
                       fillColor=COLORS["primary"]))

    return drawing


def build_category_section(styles: Dict, category_name: str, category_data: Dict) -> List:
    """Build a detailed section for each audit category."""
    elements = []
    elements.append(Paragraph(category_name.replace("_", " ").title(), styles["heading1"]))

    score = category_data.get("score", 0)
    elements.append(Paragraph(
        f"Score: <b>{score}/100</b> ({score_to_grade(score)})",
        styles["body"]
    ))
    elements.append(Spacer(1, 10))

    # Findings
    findings = category_data.get("findings", [])
    if findings:
        elements.append(Paragraph("Findings:", styles["heading2"]))
        for finding in findings:
            elements.append(Paragraph(f"\u2022 {finding}", styles["finding"]))
        elements.append(Spacer(1, 10))

    # Recommendations
    recommendations = category_data.get("recommendations", [])
    if recommendations:
        elements.append(Paragraph("Recommendations:", styles["heading2"]))
        for i, rec in enumerate(recommendations, 1):
            elements.append(Paragraph(f"{i}. {rec}", styles["finding"]))
        elements.append(Spacer(1, 10))

    return elements


def build_action_plan(styles: Dict, audit_data: Dict) -> List:
    """Build prioritized action plan section."""
    elements = []
    elements.append(Paragraph("Prioritized Action Plan", styles["heading1"]))

    actions = audit_data.get("action_plan", [])
    if not actions:
        # Generate default actions from critical issues
        actions = [
            {"priority": "HIGH", "action": issue, "timeline": "Week 1"}
            for issue in audit_data.get("critical_issues", [])[:5]
        ]

    if actions:
        table_data = [["Priority", "Action Item", "Timeline"]]
        for action in actions:
            table_data.append([
                action.get("priority", "MEDIUM"),
                action.get("action", ""),
                action.get("timeline", "TBD")
            ])

        table = Table(table_data, colWidths=[1 * inch, 3.5 * inch, 1 * inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), COLORS["primary"]),
            ('TEXTCOLOR', (0, 0), (-1, 0), white),
            ('FONTSIZE', (0, 0), (-1, -1), 9),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('ALIGN', (0, 0), (0, -1), 'CENTER'),
            ('ALIGN', (2, 0), (2, -1), 'CENTER'),
            ('GRID', (0, 0), (-1, -1), 0.5, COLORS["border"]),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [white, COLORS["light_bg"]]),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        elements.append(table)

    return elements


def generate_pdf_report(audit_data: Dict, output_path: str, account_name: str = "Google Ads Account"):
    """Generate the complete PDF audit report."""
    if not REPORTLAB_AVAILABLE:
        print("ERROR: reportlab is not installed. Run: pip install reportlab")
        sys.exit(1)

    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        rightMargin=0.75 * inch,
        leftMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch
    )

    styles = create_styles()
    elements = []

    # Cover page
    audit_date = audit_data.get("audit_date", datetime.now().strftime("%B %d, %Y"))
    elements.extend(build_cover_page(styles, account_name, audit_date))

    # Executive summary
    elements.extend(build_executive_summary(styles, audit_data))

    # QS chart if available
    qs_data = audit_data.get("quality_score_analysis")
    if qs_data:
        elements.append(Paragraph("Quality Score Analysis", styles["heading1"]))
        try:
            chart = build_qs_chart(qs_data)
            elements.append(chart)
            elements.append(Spacer(1, 20))
        except Exception as e:
            elements.append(Paragraph(f"(Chart generation error: {e})", styles["body"]))

    # Category sections
    agent_scores = audit_data.get("agent_scores", {})
    for cat_name, cat_data in agent_scores.items():
        elements.extend(build_category_section(styles, cat_name, cat_data))
        elements.append(PageBreak())

    # Action plan
    elements.extend(build_action_plan(styles, audit_data))

    # Footer
    elements.append(Spacer(1, 30))
    elements.append(Paragraph(
        "Generated by Google Ads Audit Skill for Claude Code | getsecondstep.com",
        styles["subtitle"]
    ))

    # Build PDF
    doc.build(elements)
    print(f"PDF report generated: {output_path}")


def generate_markdown_report(audit_data: Dict, output_path: str, account_name: str = "Google Ads Account"):
    """Generate a Markdown audit report as fallback when ReportLab is unavailable."""
    audit_date = audit_data.get("audit_date", datetime.now().strftime("%B %d, %Y"))
    overall_score = audit_data.get("overall_score", 0)
    grade = score_to_grade(overall_score)

    lines = [
        f"# Google Ads Account Audit",
        f"**Account:** {account_name}",
        f"**Date:** {audit_date}",
        f"**Overall Score:** {overall_score}/100 ({grade})",
        "",
        "---",
        "",
        "## Executive Summary",
        ""
    ]

    waste = audit_data.get("total_estimated_waste", 0)
    if waste:
        lines.append(f"**Estimated Monthly Wasted Spend:** ${waste:,.2f}")
        lines.append("")

    # Category scores
    agent_scores = audit_data.get("agent_scores", {})
    if agent_scores:
        lines.append("| Category | Score | Grade |")
        lines.append("|----------|-------|-------|")
        for cat, data in agent_scores.items():
            s = data.get("score", 0)
            lines.append(f"| {cat.replace('_', ' ').title()} | {s}/100 | {score_to_grade(s)} |")
        lines.append("")

    # Critical issues
    critical = audit_data.get("critical_issues", [])
    if critical:
        lines.append("## Critical Issues")
        for issue in critical:
            lines.append(f"- {issue}")
        lines.append("")

    # Detailed sections
    for cat, data in agent_scores.items():
        lines.append(f"## {cat.replace('_', ' ').title()}")
        lines.append(f"**Score:** {data.get('score', 0)}/100")
        lines.append("")
        for f in data.get("findings", []):
            lines.append(f"- {f}")
        if data.get("recommendations"):
            lines.append("")
            lines.append("**Recommendations:**")
            for i, r in enumerate(data["recommendations"], 1):
                lines.append(f"{i}. {r}")
        lines.append("")

    # Action plan
    actions = audit_data.get("action_plan", [])
    if actions:
        lines.append("## Action Plan")
        lines.append("| Priority | Action | Timeline |")
        lines.append("|----------|--------|----------|")
        for a in actions:
            lines.append(f"| {a.get('priority', 'MEDIUM')} | {a.get('action', '')} | {a.get('timeline', 'TBD')} |")

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("\n".join(lines))

    print(f"Markdown report generated: {output_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_audit_report.py <audit_results.json> [output.pdf] [account_name]")
        print("\nGenerates a branded PDF audit report from audit results.")
        print("Falls back to Markdown if ReportLab is not installed.")
        sys.exit(1)

    input_path = os.path.abspath(sys.argv[1])
    output_path = sys.argv[2] if len(sys.argv) > 2 else "audit_report.pdf"
    output_path = os.path.abspath(output_path)
    account_name = sys.argv[3] if len(sys.argv) > 3 else "Google Ads Account"

    print("Audit Report Generator")
    print("=" * 40)

    audit_data = load_audit_data(input_path)

    if output_path.endswith(".pdf") and REPORTLAB_AVAILABLE:
        generate_pdf_report(audit_data, output_path, account_name)
    else:
        if output_path.endswith(".pdf"):
            output_path = output_path.replace(".pdf", ".md")
            print("ReportLab not available, generating Markdown report instead.")
        generate_markdown_report(audit_data, output_path, account_name)

    print(f"\nReport saved to: {output_path}")


if __name__ == "__main__":
    main()
