#!/usr/bin/env python3
"""
Smart Bidding Analyzer
Analyzes Google Ads campaign data to evaluate bid strategy configuration,
target accuracy, and generate optimization recommendations.

Usage:
    python bid_analyzer.py --input campaigns.csv --output report.json
    python bid_analyzer.py --input campaigns.csv --format markdown
"""

import argparse
import csv
import json
import sys
from dataclasses import dataclass, field, asdict
from enum import Enum
from typing import Optional


class BidStrategy(Enum):
    TCPA = "Target CPA"
    TROAS = "Target ROAS"
    MAX_CONVERSIONS = "Maximize Conversions"
    MAX_CONV_VALUE = "Maximize Conversion Value"
    MANUAL_CPC = "Manual CPC"
    ECPC = "Enhanced CPC"
    MAX_CLICKS = "Maximize Clicks"
    TARGET_IMP_SHARE = "Target Impression Share"
    PORTFOLIO = "Portfolio"


class CampaignType(Enum):
    SEARCH = "Search"
    PMAX = "Performance Max"
    SHOPPING = "Shopping"
    DISPLAY = "Display"
    VIDEO = "Video"
    DEMAND_GEN = "Demand Gen"


class Severity(Enum):
    CRITICAL = "critical"
    WARNING = "warning"
    INFO = "info"
    OK = "ok"


@dataclass
class CampaignData:
    name: str
    campaign_type: str
    bid_strategy: str
    target_cpa: Optional[float] = None
    target_roas: Optional[float] = None
    daily_budget: float = 0.0
    conversions_30d: float = 0.0
    cost_30d: float = 0.0
    conv_value_30d: float = 0.0
    impressions_30d: int = 0
    clicks_30d: int = 0
    impression_share: Optional[float] = None
    lost_is_budget: Optional[float] = None
    lost_is_rank: Optional[float] = None
    learning_status: str = "Eligible"
    days_in_learning: int = 0

    @property
    def actual_cpa(self) -> Optional[float]:
        if self.conversions_30d > 0:
            return self.cost_30d / self.conversions_30d
        return None

    @property
    def actual_roas(self) -> Optional[float]:
        if self.cost_30d > 0 and self.conv_value_30d > 0:
            return self.conv_value_30d / self.cost_30d
        return None

    @property
    def conversion_rate(self) -> Optional[float]:
        if self.clicks_30d > 0:
            return self.conversions_30d / self.clicks_30d
        return None

    @property
    def avg_cpc(self) -> Optional[float]:
        if self.clicks_30d > 0:
            return self.cost_30d / self.clicks_30d
        return None

    @property
    def budget_to_cpa_ratio(self) -> Optional[float]:
        cpa = self.actual_cpa
        if cpa and cpa > 0:
            return self.daily_budget / cpa
        return None


@dataclass
class Finding:
    campaign: str
    severity: str
    category: str
    title: str
    description: str
    recommendation: str
    expected_impact: str
    priority: int = 0


@dataclass
class StrategyRecommendation:
    campaign: str
    current_strategy: str
    recommended_strategy: str
    recommended_target: Optional[float]
    rationale: str
    fit_score: int


@dataclass
class AuditReport:
    health_score: int
    dimension_scores: dict
    campaigns_analyzed: int
    findings: list
    strategy_recommendations: list
    ratcheting_plans: list


def parse_bid_strategy(strategy_str: str) -> str:
    """Normalize bid strategy string to standard format."""
    s = strategy_str.lower().strip()
    if "target cpa" in s or "tcpa" in s:
        return BidStrategy.TCPA.value
    elif "target roas" in s or "troas" in s:
        return BidStrategy.TROAS.value
    elif "maximize conversion value" in s or "max conv value" in s or "max conversion value" in s:
        return BidStrategy.MAX_CONV_VALUE.value
    elif "maximize conversions" in s or "max conv" in s or "max conversions" in s:
        return BidStrategy.MAX_CONVERSIONS.value
    elif "enhanced cpc" in s or "ecpc" in s:
        return BidStrategy.ECPC.value
    elif "manual cpc" in s or "manual" in s:
        return BidStrategy.MANUAL_CPC.value
    elif "maximize clicks" in s or "max clicks" in s:
        return BidStrategy.MAX_CLICKS.value
    elif "target impression share" in s or "target imp" in s:
        return BidStrategy.TARGET_IMP_SHARE.value
    elif "portfolio" in s:
        return BidStrategy.PORTFOLIO.value
    return strategy_str


def assess_strategy_fit(campaign: CampaignData) -> tuple[int, str, str]:
    """
    Assess whether the current bid strategy is optimal for this campaign.
    Returns (fit_score, recommended_strategy, rationale).
    """
    strategy = parse_bid_strategy(campaign.bid_strategy)
    conv = campaign.conversions_30d
    has_value = campaign.conv_value_30d > 0 and campaign.actual_roas is not None
    cpa = campaign.actual_cpa

    # eCPC is always wrong (deprecated)
    if strategy == BidStrategy.ECPC.value:
        return (
            10,
            BidStrategy.MAX_CONVERSIONS.value,
            "Enhanced CPC was deprecated in 2025. Migrate to Max Conversions immediately, "
            "then graduate to tCPA once 30+ conversions/month is reached."
        )

    # Max Clicks with conversion tracking is suboptimal
    if strategy == BidStrategy.MAX_CLICKS.value and conv > 0:
        return (
            20,
            BidStrategy.MAX_CONVERSIONS.value,
            "Campaign has conversion tracking but optimizes for clicks. "
            "Switch to Max Conversions to optimize toward actual business outcomes."
        )

    # Target Impression Share on non-brand
    if strategy == BidStrategy.TARGET_IMP_SHARE.value:
        if "brand" not in campaign.name.lower():
            return (
                30,
                BidStrategy.MAX_CONVERSIONS.value if conv < 30 else BidStrategy.TCPA.value,
                "Target Impression Share on non-brand campaign optimizes for visibility, "
                "not conversions. Switch to a conversion-based strategy."
            )
        else:
            return (90, strategy, "Target Impression Share is appropriate for brand campaigns.")

    # Max Conversions assessment
    if strategy == BidStrategy.MAX_CONVERSIONS.value:
        if conv >= 50 and cpa is not None:
            return (
                50,
                BidStrategy.TCPA.value,
                f"Campaign has {conv:.0f} conversions/month with CPA of ${cpa:.2f}. "
                f"Ready to graduate to tCPA. Set initial target at ${cpa:.2f}."
            )
        elif conv >= 30 and cpa is not None:
            return (
                65,
                BidStrategy.TCPA.value,
                f"Campaign has {conv:.0f} conversions/month. Consider graduating to tCPA "
                f"with target at ${cpa:.2f}. Meets minimum threshold."
            )
        elif conv < 15:
            return (80, strategy, "Max Conversions is appropriate. Building conversion data.")
        else:
            return (
                75,
                strategy,
                f"Campaign has {conv:.0f} conversions/month. Approaching tCPA readiness. "
                f"Continue gathering data."
            )

    # Max Conversion Value assessment
    if strategy == BidStrategy.MAX_CONV_VALUE.value:
        if conv >= 50 and has_value:
            roas = campaign.actual_roas
            return (
                50,
                BidStrategy.TROAS.value,
                f"Campaign has {conv:.0f} conversions/month with ROAS of {roas:.1f}x. "
                f"Ready to graduate to tROAS. Set target at {roas:.0%}."
            )
        else:
            return (75, strategy, "Max Conversion Value is appropriate. Building value data.")

    # tCPA assessment
    if strategy == BidStrategy.TCPA.value:
        if conv < 15:
            return (
                25,
                BidStrategy.MAX_CONVERSIONS.value,
                f"Campaign has only {conv:.0f} conversions/month. Insufficient for tCPA. "
                f"Switch to Max Conversions until volume builds to 30+."
            )
        elif conv < 30:
            return (
                55,
                strategy,
                f"Campaign has {conv:.0f} conversions/month. Below recommended minimum of 30 "
                f"for tCPA. Monitor closely or consider Max Conversions."
            )
        else:
            return (85, strategy, f"tCPA is well-suited. {conv:.0f} conversions/month.")

    # tROAS assessment
    if strategy == BidStrategy.TROAS.value:
        if not has_value:
            return (
                15,
                BidStrategy.TCPA.value if conv >= 30 else BidStrategy.MAX_CONVERSIONS.value,
                "tROAS is active but conversion value tracking appears missing or static. "
                "tROAS without accurate value data degrades to poor tCPA behavior."
            )
        elif conv < 30:
            return (
                30,
                BidStrategy.MAX_CONV_VALUE.value,
                f"Campaign has only {conv:.0f} conversions/month. tROAS needs 50+. "
                f"Switch to Max Conversion Value until volume builds."
            )
        elif conv < 50:
            return (
                55,
                strategy,
                f"Campaign has {conv:.0f} conversions/month. Below ideal of 50 for tROAS. "
                f"Performance may be inconsistent."
            )
        else:
            return (85, strategy, f"tROAS is well-suited. {conv:.0f} conversions with value data.")

    # Manual CPC
    if strategy == BidStrategy.MANUAL_CPC.value:
        if conv >= 30:
            return (
                40,
                BidStrategy.TCPA.value,
                f"Campaign has {conv:.0f} conversions/month on Manual CPC. "
                f"Significant optimization potential with automated bidding."
            )
        elif conv >= 15:
            return (
                55,
                BidStrategy.MAX_CONVERSIONS.value,
                f"Campaign has {conv:.0f} conversions/month. Test Max Conversions "
                f"to let the algorithm optimize."
            )
        else:
            return (70, strategy, "Manual CPC is acceptable for low-volume campaigns.")

    return (50, strategy, "Unable to assess strategy fit with available data.")


def assess_target_accuracy(campaign: CampaignData) -> Optional[Finding]:
    """Assess whether tCPA or tROAS target is well-calibrated."""
    strategy = parse_bid_strategy(campaign.bid_strategy)

    if strategy == BidStrategy.TCPA.value and campaign.target_cpa and campaign.actual_cpa:
        ratio = campaign.target_cpa / campaign.actual_cpa

        if ratio < 0.60:
            return Finding(
                campaign=campaign.name, severity=Severity.CRITICAL.value,
                category="Target Accuracy",
                title=f"tCPA target dangerously aggressive",
                description=(
                    f"Target CPA ${campaign.target_cpa:.2f} is {ratio:.0%} of actual CPA "
                    f"${campaign.actual_cpa:.2f}. Smart Bidding is severely throttling volume."
                ),
                recommendation=f"Raise target to ${campaign.actual_cpa * 0.95:.2f} immediately.",
                expected_impact="40-80% volume recovery within 2-3 weeks.",
                priority=1
            )
        elif ratio < 0.80:
            return Finding(
                campaign=campaign.name, severity=Severity.WARNING.value,
                category="Target Accuracy",
                title=f"tCPA target too aggressive",
                description=(
                    f"Target CPA ${campaign.target_cpa:.2f} is {ratio:.0%} of actual CPA "
                    f"${campaign.actual_cpa:.2f}. Volume is likely suppressed."
                ),
                recommendation=f"Raise target to ${campaign.actual_cpa * 0.90:.2f}.",
                expected_impact="20-40% volume recovery.",
                priority=2
            )
        elif ratio > 1.50:
            return Finding(
                campaign=campaign.name, severity=Severity.WARNING.value,
                category="Target Accuracy",
                title=f"tCPA target too conservative",
                description=(
                    f"Target CPA ${campaign.target_cpa:.2f} is {ratio:.0%} of actual CPA "
                    f"${campaign.actual_cpa:.2f}. Overpaying per conversion."
                ),
                recommendation=f"Lower target to ${campaign.actual_cpa * 1.10:.2f}.",
                expected_impact="10-25% CPA improvement.",
                priority=3
            )

    elif strategy == BidStrategy.TROAS.value and campaign.target_roas and campaign.actual_roas:
        ratio = campaign.target_roas / campaign.actual_roas

        if ratio > 1.50:
            return Finding(
                campaign=campaign.name, severity=Severity.CRITICAL.value,
                category="Target Accuracy",
                title=f"tROAS target too aggressive",
                description=(
                    f"Target ROAS {campaign.target_roas:.0%} is {ratio:.1f}x actual ROAS "
                    f"{campaign.actual_roas:.0%}. Volume severely limited."
                ),
                recommendation=f"Lower target to {campaign.actual_roas * 1.10:.0%}.",
                expected_impact="30-60% volume recovery.",
                priority=1
            )
        elif ratio > 1.20:
            return Finding(
                campaign=campaign.name, severity=Severity.WARNING.value,
                category="Target Accuracy",
                title=f"tROAS target aggressive",
                description=(
                    f"Target ROAS {campaign.target_roas:.0%} exceeds actual "
                    f"{campaign.actual_roas:.0%}. Some volume loss expected."
                ),
                recommendation=f"Lower target to {campaign.actual_roas * 1.05:.0%}.",
                expected_impact="15-30% volume improvement.",
                priority=2
            )
        elif ratio < 0.50:
            return Finding(
                campaign=campaign.name, severity=Severity.WARNING.value,
                category="Target Accuracy",
                title=f"tROAS target too conservative",
                description=(
                    f"Target ROAS {campaign.target_roas:.0%} is far below actual "
                    f"{campaign.actual_roas:.0%}. Accepting poor returns."
                ),
                recommendation=f"Raise target to {campaign.actual_roas * 0.90:.0%}.",
                expected_impact="15-30% ROAS improvement.",
                priority=3
            )

    return None


def assess_learning_phase(campaign: CampaignData) -> Optional[Finding]:
    """Check for learning phase issues."""
    if campaign.learning_status.lower() in ("learning", "learning (new)"):
        if campaign.days_in_learning > 21:
            return Finding(
                campaign=campaign.name, severity=Severity.CRITICAL.value,
                category="Learning Phase",
                title="Campaign stuck in learning phase",
                description=(
                    f"Campaign has been in learning for {campaign.days_in_learning} days. "
                    f"Normal learning is 7-14 days. Performance is suboptimal."
                ),
                recommendation=(
                    "Investigate root cause. Consider switching to Max Conversions to "
                    "reset, gather data for 30 days, then re-attempt target-based strategy."
                ),
                expected_impact="Exit learning and stabilize within 2-4 weeks.",
                priority=1
            )
        elif campaign.days_in_learning > 14:
            return Finding(
                campaign=campaign.name, severity=Severity.WARNING.value,
                category="Learning Phase",
                title="Campaign learning phase extended",
                description=(
                    f"Campaign in learning for {campaign.days_in_learning} days. "
                    f"May exit soon but monitor closely."
                ),
                recommendation="Do NOT make any changes. Wait 5-7 more days.",
                expected_impact="Natural exit from learning expected.",
                priority=4
            )
    return None


def assess_budget_ratio(campaign: CampaignData) -> Optional[Finding]:
    """Check budget-to-CPA ratio."""
    ratio = campaign.budget_to_cpa_ratio
    if ratio is None:
        return None

    strategy = parse_bid_strategy(campaign.bid_strategy)
    if strategy not in (BidStrategy.TCPA.value, BidStrategy.MAX_CONVERSIONS.value):
        return None

    if ratio < 2:
        return Finding(
            campaign=campaign.name, severity=Severity.CRITICAL.value,
            category="Budget",
            title="Budget far too low relative to CPA",
            description=(
                f"Daily budget ${campaign.daily_budget:.2f} is only {ratio:.1f}x the CPA "
                f"${campaign.actual_cpa:.2f}. Smart Bidding cannot optimize with < 2 "
                f"expected conversions per day."
            ),
            recommendation=(
                f"Increase daily budget to at least ${campaign.actual_cpa * 5:.2f} "
                f"(5x CPA) for adequate performance."
            ),
            expected_impact="Significantly improved Smart Bidding optimization.",
            priority=2
        )
    elif ratio < 5:
        return Finding(
            campaign=campaign.name, severity=Severity.WARNING.value,
            category="Budget",
            title="Budget tight relative to CPA",
            description=(
                f"Daily budget ${campaign.daily_budget:.2f} is {ratio:.1f}x CPA. "
                f"Ideally budget should be 5-10x CPA."
            ),
            recommendation=f"Consider increasing to ${campaign.actual_cpa * 10:.2f} if possible.",
            expected_impact="More consistent daily performance.",
            priority=5
        )

    return None


def calculate_health_score(campaigns: list[CampaignData], findings: list[Finding],
                           strategy_recs: list[StrategyRecommendation]) -> tuple[int, dict]:
    """Calculate overall Bidding Health Score (0-100)."""
    n = len(campaigns)
    if n == 0:
        return 0, {}

    # Strategy Fit (25%)
    fit_scores = [r.fit_score for r in strategy_recs]
    strategy_fit = sum(fit_scores) / len(fit_scores) if fit_scores else 50

    # Target Accuracy (20%)
    target_findings = [f for f in findings if f.category == "Target Accuracy"]
    critical_targets = len([f for f in target_findings if f.severity == Severity.CRITICAL.value])
    warning_targets = len([f for f in target_findings if f.severity == Severity.WARNING.value])
    target_accuracy = max(0, 100 - critical_targets * 30 - warning_targets * 15)

    # Learning Stability (20%)
    learning_findings = [f for f in findings if f.category == "Learning Phase"]
    stuck = len([f for f in learning_findings if f.severity == Severity.CRITICAL.value])
    in_learning = len([f for f in learning_findings if f.severity == Severity.WARNING.value])
    learning_stability = max(0, 100 - stuck * 35 - in_learning * 15)

    # Conversion Volume (15%)
    volume_ok = sum(1 for c in campaigns if c.conversions_30d >= 30)
    conv_volume = (volume_ok / n) * 100 if n > 0 else 0

    # Auction Position (10%)
    is_values = [c.impression_share for c in campaigns if c.impression_share is not None]
    auction_position = (sum(is_values) / len(is_values)) * 100 if is_values else 50

    # Adjustment Hygiene (10%) — default to 75 without adjustment data
    adjustment_hygiene = 75

    dimensions = {
        "strategy_fit": round(strategy_fit),
        "target_accuracy": round(target_accuracy),
        "learning_stability": round(learning_stability),
        "conversion_volume": round(conv_volume),
        "auction_position": round(auction_position),
        "adjustment_hygiene": round(adjustment_hygiene),
    }

    score = (
        strategy_fit * 0.25 +
        target_accuracy * 0.20 +
        learning_stability * 0.20 +
        conv_volume * 0.15 +
        auction_position * 0.10 +
        adjustment_hygiene * 0.10
    )

    return round(score), dimensions


def generate_ratcheting_plan(campaign: CampaignData, target_goal: Optional[float] = None) -> Optional[dict]:
    """Generate a tCPA ratcheting plan for a campaign."""
    strategy = parse_bid_strategy(campaign.bid_strategy)
    if strategy != BidStrategy.TCPA.value or not campaign.target_cpa or not campaign.actual_cpa:
        return None

    ratio = campaign.target_cpa / campaign.actual_cpa

    # Only generate plan if target needs adjustment
    if 0.85 <= ratio <= 1.25:
        return None  # Target is approximately correct

    steps = []
    current = campaign.target_cpa

    if ratio < 0.85:
        # Target too aggressive — raise to actual, then hold
        new_target = round(campaign.actual_cpa * 0.95, 2)
        steps.append({
            "week": 0, "target": new_target,
            "note": "Raise to 95% of actual CPA to restore volume"
        })
        steps.append({
            "week": 2, "target": new_target,
            "note": "Evaluate: has volume recovered? Is CPA at/below target?"
        })

    elif ratio > 1.25:
        # Target too conservative — ratchet down
        goal = target_goal or campaign.actual_cpa * 1.10
        target = current
        week = 0
        while target > goal and week < 12:
            reduction = min(0.15, (target - goal) / target)
            target = round(target * (1 - reduction), 2)
            if target < goal:
                target = round(goal, 2)
            steps.append({
                "week": week, "target": target,
                "note": f"Reduce by {reduction:.0%}" if week > 0 else "Initial tightening"
            })
            week += 2

    if steps:
        return {
            "campaign": campaign.name,
            "current_target": campaign.target_cpa,
            "actual_cpa": campaign.actual_cpa,
            "steps": steps,
            "revert_criteria": "If conversion volume drops >25%, revert to previous target."
        }

    return None


def load_campaigns_csv(filepath: str) -> list[CampaignData]:
    """Load campaign data from CSV file."""
    campaigns = []
    with open(filepath, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            campaign = CampaignData(
                name=row.get("Campaign", row.get("campaign_name", "")),
                campaign_type=row.get("Campaign Type", row.get("campaign_type", "Search")),
                bid_strategy=row.get("Bid Strategy Type", row.get("bid_strategy", "")),
                target_cpa=_parse_float(row.get("Target CPA", row.get("target_cpa"))),
                target_roas=_parse_float(row.get("Target ROAS", row.get("target_roas"))),
                daily_budget=_parse_float(row.get("Budget", row.get("daily_budget"))) or 0,
                conversions_30d=_parse_float(row.get("Conversions", row.get("conversions_30d"))) or 0,
                cost_30d=_parse_float(row.get("Cost", row.get("cost_30d"))) or 0,
                conv_value_30d=_parse_float(row.get("Conv. value", row.get("conv_value_30d"))) or 0,
                impressions_30d=int(_parse_float(row.get("Impressions", row.get("impressions_30d"))) or 0),
                clicks_30d=int(_parse_float(row.get("Clicks", row.get("clicks_30d"))) or 0),
                impression_share=_parse_percent(row.get("Search impr. share", row.get("impression_share"))),
                lost_is_budget=_parse_percent(row.get("Search lost IS (budget)", row.get("lost_is_budget"))),
                lost_is_rank=_parse_percent(row.get("Search lost IS (rank)", row.get("lost_is_rank"))),
                learning_status=row.get("Bid Strategy Status", row.get("learning_status", "Eligible")),
                days_in_learning=int(_parse_float(row.get("days_in_learning")) or 0),
            )
            campaigns.append(campaign)
    return campaigns


def _parse_float(value) -> Optional[float]:
    """Parse a float from various string formats."""
    if value is None or value == "":
        return None
    try:
        cleaned = str(value).replace("$", "").replace(",", "").replace("%", "").strip()
        if cleaned == "--" or cleaned == "":
            return None
        return float(cleaned)
    except (ValueError, TypeError):
        return None


def _parse_percent(value) -> Optional[float]:
    """Parse a percentage string to a decimal (e.g., '45%' -> 0.45)."""
    f = _parse_float(value)
    if f is not None and f > 1:
        return f / 100
    return f


def run_audit(campaigns: list[CampaignData]) -> AuditReport:
    """Run the full bidding audit on a list of campaigns."""
    findings = []
    strategy_recs = []
    ratcheting_plans = []

    for campaign in campaigns:
        # Strategy fit assessment
        fit_score, rec_strategy, rationale = assess_strategy_fit(campaign)
        strategy_recs.append(StrategyRecommendation(
            campaign=campaign.name,
            current_strategy=campaign.bid_strategy,
            recommended_strategy=rec_strategy,
            recommended_target=campaign.actual_cpa if "tCPA" in rec_strategy else None,
            rationale=rationale,
            fit_score=fit_score,
        ))

        if fit_score < 70:
            findings.append(Finding(
                campaign=campaign.name,
                severity=Severity.CRITICAL.value if fit_score < 40 else Severity.WARNING.value,
                category="Strategy Fit",
                title=f"Suboptimal bid strategy: {campaign.bid_strategy}",
                description=rationale,
                recommendation=f"Switch to {rec_strategy}.",
                expected_impact="Improved conversion efficiency.",
                priority=2 if fit_score < 40 else 4,
            ))

        # Target accuracy
        target_finding = assess_target_accuracy(campaign)
        if target_finding:
            findings.append(target_finding)

        # Learning phase
        learning_finding = assess_learning_phase(campaign)
        if learning_finding:
            findings.append(learning_finding)

        # Budget ratio
        budget_finding = assess_budget_ratio(campaign)
        if budget_finding:
            findings.append(budget_finding)

        # Ratcheting plan
        plan = generate_ratcheting_plan(campaign)
        if plan:
            ratcheting_plans.append(plan)

    # Sort findings by priority
    findings.sort(key=lambda f: f.priority)

    # Calculate health score
    health_score, dimensions = calculate_health_score(campaigns, findings, strategy_recs)

    return AuditReport(
        health_score=health_score,
        dimension_scores=dimensions,
        campaigns_analyzed=len(campaigns),
        findings=[asdict(f) for f in findings],
        strategy_recommendations=[asdict(r) for r in strategy_recs],
        ratcheting_plans=ratcheting_plans,
    )


def format_report_markdown(report: AuditReport) -> str:
    """Format the audit report as markdown."""
    lines = []
    lines.append("# Smart Bidding Audit Report\n")

    # Health Score
    if report.health_score >= 90:
        interpretation = "Elite"
    elif report.health_score >= 75:
        interpretation = "Healthy"
    elif report.health_score >= 50:
        interpretation = "Needs Work"
    elif report.health_score >= 25:
        interpretation = "Critical"
    else:
        interpretation = "Emergency"

    lines.append(f"## Bidding Health Score: {report.health_score}/100 ({interpretation})\n")
    lines.append(f"Campaigns analyzed: {report.campaigns_analyzed}\n")

    lines.append("### Dimension Breakdown\n")
    lines.append("| Dimension | Score | Weight |")
    lines.append("|-----------|-------|--------|")
    dim_names = {
        "strategy_fit": ("Strategy Fit", "25%"),
        "target_accuracy": ("Target Accuracy", "20%"),
        "learning_stability": ("Learning Stability", "20%"),
        "conversion_volume": ("Conversion Volume", "15%"),
        "auction_position": ("Auction Position", "10%"),
        "adjustment_hygiene": ("Adjustment Hygiene", "10%"),
    }
    for key, (name, weight) in dim_names.items():
        score = report.dimension_scores.get(key, 0)
        lines.append(f"| {name} | {score}/100 | {weight} |")

    # Findings
    lines.append("\n## Findings\n")
    critical = [f for f in report.findings if f["severity"] == "critical"]
    warnings = [f for f in report.findings if f["severity"] == "warning"]
    info = [f for f in report.findings if f["severity"] == "info"]

    if critical:
        lines.append("### Critical\n")
        for f in critical:
            lines.append(f"**{f['campaign']}** — {f['title']}")
            lines.append(f"- {f['description']}")
            lines.append(f"- Recommendation: {f['recommendation']}")
            lines.append(f"- Expected impact: {f['expected_impact']}\n")

    if warnings:
        lines.append("### Warning\n")
        for f in warnings:
            lines.append(f"**{f['campaign']}** — {f['title']}")
            lines.append(f"- {f['description']}")
            lines.append(f"- Recommendation: {f['recommendation']}\n")

    if info:
        lines.append("### Info\n")
        for f in info:
            lines.append(f"**{f['campaign']}** — {f['title']}")
            lines.append(f"- {f['description']}\n")

    # Strategy Recommendations
    lines.append("## Strategy Recommendations\n")
    lines.append("| Campaign | Current | Recommended | Fit Score | Rationale |")
    lines.append("|----------|---------|-------------|-----------|-----------|")
    for r in report.strategy_recommendations:
        lines.append(
            f"| {r['campaign']} | {r['current_strategy']} | "
            f"{r['recommended_strategy']} | {r['fit_score']}/100 | "
            f"{r['rationale'][:80]}... |"
        )

    # Ratcheting Plans
    if report.ratcheting_plans:
        lines.append("\n## Target Ratcheting Plans\n")
        for plan in report.ratcheting_plans:
            lines.append(f"### {plan['campaign']}")
            lines.append(f"Current target: ${plan['current_target']:.2f} | "
                         f"Actual CPA: ${plan['actual_cpa']:.2f}\n")
            lines.append("| Week | Target | Note |")
            lines.append("|------|--------|------|")
            for step in plan["steps"]:
                lines.append(f"| {step['week']} | ${step['target']:.2f} | {step['note']} |")
            lines.append(f"\n*Revert criteria: {plan['revert_criteria']}*\n")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Smart Bidding Analyzer")
    parser.add_argument("--input", "-i", required=True, help="Input CSV file with campaign data")
    parser.add_argument("--output", "-o", help="Output file (default: stdout)")
    parser.add_argument("--format", "-f", choices=["json", "markdown"], default="json",
                        help="Output format (default: json)")
    args = parser.parse_args()

    campaigns = load_campaigns_csv(args.input)
    if not campaigns:
        print("No campaigns found in input file.", file=sys.stderr)
        sys.exit(1)

    report = run_audit(campaigns)

    if args.format == "markdown":
        output = format_report_markdown(report)
    else:
        output = json.dumps(asdict(report), indent=2)

    if args.output:
        with open(args.output, "w") as f:
            f.write(output)
        print(f"Report written to {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
