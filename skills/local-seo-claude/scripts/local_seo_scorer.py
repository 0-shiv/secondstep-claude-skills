#!/usr/bin/env python3
"""
Local SEO Scoring Engine
Calculates component scores and overall Local SEO Score (0-100).

Usage:
    from local_seo_scorer import LocalSEOScorer

    scorer = LocalSEOScorer("Joe's Plumbing LLC", "Dallas, TX")
    scorer.set_gbp_score(business_identity=4, contact=5, hours=3.5, photos=4, engagement=3)
    scorer.set_nap_score(primary=7, directories=5, aggregators=5)
    scorer.set_review_score(volume=4, velocity=3, response=3, sentiment=3, competitive=2)
    scorer.set_citation_score(core=4, industry=3, aggregators=2, unstructured=1.5, duplicates=0.5)
    scorer.set_schema_score(presence=2.5, required=3, recommended=1, multi_location=0)
    scorer.set_content_score(location_pages=2, service_area=2, blog=1, on_page=1.5)

    report = scorer.generate_report()
    print(report)
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class ComponentScore:
    """A single scored component of the local SEO audit."""
    name: str
    max_score: float
    weight: float
    sub_scores: dict = field(default_factory=dict)

    @property
    def raw_score(self) -> float:
        return min(sum(self.sub_scores.values()), self.max_score)

    @property
    def percentage(self) -> float:
        if self.max_score == 0:
            return 0.0
        return round((self.raw_score / self.max_score) * 100, 1)

    @property
    def weighted_score(self) -> float:
        return round(self.raw_score * (self.weight / self.max_score) * 100, 2)

    @property
    def grade(self) -> str:
        return _percentage_to_grade(self.percentage)


def _percentage_to_grade(pct: float) -> str:
    """Convert a percentage to a letter grade."""
    if pct >= 95:
        return "A+"
    elif pct >= 90:
        return "A"
    elif pct >= 85:
        return "B+"
    elif pct >= 80:
        return "B"
    elif pct >= 70:
        return "C+"
    elif pct >= 60:
        return "C"
    elif pct >= 50:
        return "D"
    else:
        return "F"


class LocalSEOScorer:
    """
    Scoring engine for local SEO audits.

    Component weights (must sum to 100):
        GBP Completeness:  25 points (25%)
        NAP Consistency:   20 points (20%)
        Reviews:           20 points (20%)
        Citations:         15 points (15%)
        Schema Markup:     10 points (10%)
        Local Content:     10 points (10%)
    """

    COMPONENTS = {
        "gbp": ("GBP Completeness", 25, 25),
        "nap": ("NAP Consistency", 20, 20),
        "reviews": ("Reviews", 20, 20),
        "citations": ("Citations", 15, 15),
        "schema": ("Schema Markup", 10, 10),
        "content": ("Local Content", 10, 10),
    }

    def __init__(self, business_name: str, location: str):
        self.business_name = business_name
        self.location = location
        self.audit_date = datetime.now().strftime("%Y-%m-%d")
        self.scores: dict[str, ComponentScore] = {}
        self.action_items: list[dict] = []

        for key, (name, max_score, weight) in self.COMPONENTS.items():
            self.scores[key] = ComponentScore(
                name=name, max_score=max_score, weight=weight
            )

    def set_gbp_score(
        self,
        business_identity: float = 0,
        contact: float = 0,
        hours: float = 0,
        photos: float = 0,
        engagement: float = 0,
    ) -> None:
        """Set GBP completeness sub-scores (max 5 each, total 25)."""
        self.scores["gbp"].sub_scores = {
            "Business Identity": min(business_identity, 5),
            "Contact & Location": min(contact, 5),
            "Hours & Attributes": min(hours, 5),
            "Photos & Media": min(photos, 5),
            "Engagement Features": min(engagement, 5),
        }

    def set_nap_score(
        self,
        primary: float = 0,
        directories: float = 0,
        aggregators: float = 0,
    ) -> None:
        """Set NAP consistency sub-scores (primary=8, directories=6, aggregators=6)."""
        self.scores["nap"].sub_scores = {
            "Primary Sources": min(primary, 8),
            "Major Directories": min(directories, 6),
            "Data Aggregators": min(aggregators, 6),
        }

    def set_review_score(
        self,
        volume: float = 0,
        velocity: float = 0,
        response: float = 0,
        sentiment: float = 0,
        competitive: float = 0,
    ) -> None:
        """Set review sub-scores (volume=5, velocity=4, response=4, sentiment=4, competitive=3)."""
        self.scores["reviews"].sub_scores = {
            "Volume & Rating": min(volume, 5),
            "Velocity": min(velocity, 4),
            "Response Rate": min(response, 4),
            "Sentiment": min(sentiment, 4),
            "Competitive": min(competitive, 3),
        }

    def set_citation_score(
        self,
        core: float = 0,
        industry: float = 0,
        aggregators: float = 0,
        unstructured: float = 0,
        duplicates: float = 0,
    ) -> None:
        """Set citation sub-scores (core=5, industry=4, aggregators=3, unstructured=2, duplicates=1)."""
        self.scores["citations"].sub_scores = {
            "Core Structured": min(core, 5),
            "Industry-Specific": min(industry, 4),
            "Data Aggregators": min(aggregators, 3),
            "Unstructured": min(unstructured, 2),
            "Duplicates & Errors": min(duplicates, 1),
        }

    def set_schema_score(
        self,
        presence: float = 0,
        required: float = 0,
        recommended: float = 0,
        multi_location: float = 0,
    ) -> None:
        """Set schema sub-scores (presence=3, required=4, recommended=2, multi_location=1)."""
        self.scores["schema"].sub_scores = {
            "Presence & Format": min(presence, 3),
            "Required Properties": min(required, 4),
            "Recommended Properties": min(recommended, 2),
            "Multi-Location": min(multi_location, 1),
        }

    def set_content_score(
        self,
        location_pages: float = 0,
        service_area: float = 0,
        blog: float = 0,
        on_page: float = 0,
    ) -> None:
        """Set content sub-scores (location_pages=3, service_area=3, blog=2, on_page=2)."""
        self.scores["content"].sub_scores = {
            "Location Pages": min(location_pages, 3),
            "Service Area Pages": min(service_area, 3),
            "Local Blog Content": min(blog, 2),
            "On-Page Signals": min(on_page, 2),
        }

    def add_action_item(
        self, priority: str, action: str, impact: str, effort: str, component: str
    ) -> None:
        """
        Add a priority action item.

        Args:
            priority: P0 (critical), P1 (high), P2 (medium), P3 (low)
            action: Description of the action
            impact: High, Medium, or Low
            effort: High, Medium, or Low
            component: Which component this relates to (gbp, nap, reviews, etc.)
        """
        self.action_items.append(
            {
                "priority": priority,
                "action": action,
                "impact": impact,
                "effort": effort,
                "component": component,
            }
        )

    @property
    def overall_score(self) -> float:
        """Calculate the overall Local SEO Score (0-100)."""
        total = 0.0
        for score in self.scores.values():
            total += score.raw_score
        return round(min(total, 100), 1)

    @property
    def overall_grade(self) -> str:
        """Get the overall letter grade."""
        return _percentage_to_grade(self.overall_score)

    def _bar(self, score: float, max_score: float, width: int = 20) -> str:
        """Generate an ASCII progress bar."""
        filled = int((score / max_score) * width) if max_score > 0 else 0
        empty = width - filled
        return f"{'█' * filled}{'░' * empty}"

    def generate_report(self) -> str:
        """Generate the full text report."""
        lines = []
        sep = "=" * 60

        lines.append(sep)
        lines.append("        LOCAL SEO AUDIT REPORT")
        lines.append(f"        {self.business_name} | {self.location}")
        lines.append(f"        Audit Date: {self.audit_date}")
        lines.append(sep)
        lines.append("")
        lines.append(f"OVERALL SCORE: {self.overall_score}/100 ({self.overall_grade})")
        lines.append("")

        # Component breakdown with bars
        lines.append("COMPONENT SCORES:")
        for key, score in self.scores.items():
            bar = self._bar(score.raw_score, score.max_score)
            lines.append(
                f"  {score.name:<20} {bar} {score.raw_score}/{score.max_score} ({score.grade})"
            )

        lines.append("")

        # Detailed sub-scores
        lines.append("DETAILED BREAKDOWN:")
        for key, score in self.scores.items():
            lines.append(f"\n  {score.name}: {score.raw_score}/{score.max_score} ({score.grade})")
            for sub_name, sub_val in score.sub_scores.items():
                lines.append(f"    {sub_name}: {sub_val}")

        lines.append("")

        # Action items
        if self.action_items:
            lines.append("PRIORITY ACTIONS:")
            sorted_items = sorted(
                self.action_items, key=lambda x: x["priority"]
            )
            for i, item in enumerate(sorted_items, 1):
                lines.append(
                    f"  {i}. [{item['priority']}] {item['action']} "
                    f"(Impact: {item['impact']}, Effort: {item['effort']})"
                )
            lines.append("")

        lines.append(sep)
        lines.append("  Prepared by Second Step | getsecondstep.com")
        lines.append("  Audit powered by local-seo-claude")
        lines.append(sep)

        return "\n".join(lines)

    def to_dict(self) -> dict:
        """Export scores as a dictionary (for JSON serialization)."""
        return {
            "business_name": self.business_name,
            "location": self.location,
            "audit_date": self.audit_date,
            "overall_score": self.overall_score,
            "overall_grade": self.overall_grade,
            "components": {
                key: {
                    "name": score.name,
                    "raw_score": score.raw_score,
                    "max_score": score.max_score,
                    "percentage": score.percentage,
                    "grade": score.grade,
                    "sub_scores": score.sub_scores,
                }
                for key, score in self.scores.items()
            },
            "action_items": self.action_items,
        }


if __name__ == "__main__":
    # Example usage
    scorer = LocalSEOScorer("Joe's Plumbing LLC", "Dallas, TX")

    scorer.set_gbp_score(
        business_identity=4, contact=5, hours=3.5, photos=3, engagement=2.5
    )
    scorer.set_nap_score(primary=7, directories=5, aggregators=4)
    scorer.set_review_score(
        volume=3, velocity=3, response=2, sentiment=3, competitive=1
    )
    scorer.set_citation_score(
        core=3.5, industry=2, aggregators=2, unstructured=1, duplicates=0.5
    )
    scorer.set_schema_score(presence=2, required=2.5, recommended=0.5, multi_location=0)
    scorer.set_content_score(location_pages=2, service_area=1, blog=0.5, on_page=1)

    scorer.add_action_item("P0", "Change geo-targeting to Presence only", "High", "Low", "geo")
    scorer.add_action_item("P0", "Add telephone to schema markup", "High", "Low", "schema")
    scorer.add_action_item("P1", "Respond to all negative reviews", "High", "Medium", "reviews")
    scorer.add_action_item("P1", "Claim Bing Places listing", "Medium", "Low", "citations")
    scorer.add_action_item("P2", "Create 3 service area pages", "High", "High", "content")
    scorer.add_action_item("P3", "Seed GBP Q&A with 10 questions", "Low", "Medium", "gbp")

    print(scorer.generate_report())
