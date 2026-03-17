#!/usr/bin/env python3
"""
Meta Pixel Event Auditor
========================
Parses Meta Pixel event data, validates standard events, checks parameter
completeness, estimates Event Match Quality (EMQ), and flags configuration issues.

Usage:
    python pixel_auditor.py --input pixel_events.json
    python pixel_auditor.py --input pixel_events.csv --format csv
"""

import argparse
import json
import csv
import sys
from collections import defaultdict, Counter
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple

# Meta standard events and their required parameters
STANDARD_EVENTS = {
    "PageView": {"required": [], "recommended": []},
    "ViewContent": {
        "required": ["content_ids", "content_type", "value", "currency"],
        "recommended": ["content_name", "content_category"],
    },
    "AddToCart": {
        "required": ["content_ids", "content_type", "value", "currency"],
        "recommended": ["content_name", "num_items"],
    },
    "InitiateCheckout": {
        "required": ["value", "currency", "num_items"],
        "recommended": ["content_ids", "content_type"],
    },
    "AddPaymentInfo": {
        "required": ["value", "currency"],
        "recommended": ["content_category"],
    },
    "Purchase": {
        "required": ["content_ids", "content_type", "value", "currency"],
        "recommended": ["content_name", "num_items"],
    },
    "Lead": {
        "required": ["value", "currency"],
        "recommended": ["content_name", "content_category"],
    },
    "CompleteRegistration": {
        "required": ["value", "currency", "status"],
        "recommended": ["content_name"],
    },
    "Search": {
        "required": ["search_string", "content_category"],
        "recommended": ["content_ids", "value", "currency"],
    },
}

# EMQ customer info parameters and their impact weights
EMQ_PARAMETERS = {
    "em": {"name": "Email (hashed)", "impact": "very_high", "weight": 3.0},
    "ph": {"name": "Phone (hashed)", "impact": "high", "weight": 2.0},
    "fn": {"name": "First Name (hashed)", "impact": "medium", "weight": 1.0},
    "ln": {"name": "Last Name (hashed)", "impact": "medium", "weight": 1.0},
    "external_id": {"name": "External ID", "impact": "high", "weight": 2.0},
    "fbp": {"name": "Facebook Pixel Cookie", "impact": "very_high", "weight": 3.0},
    "fbc": {"name": "Facebook Click ID", "impact": "very_high", "weight": 3.0},
    "client_ip_address": {"name": "Client IP", "impact": "medium", "weight": 1.0},
    "client_user_agent": {"name": "User Agent", "impact": "medium", "weight": 1.0},
    "ct": {"name": "City (hashed)", "impact": "low", "weight": 0.5},
    "st": {"name": "State (hashed)", "impact": "low", "weight": 0.5},
    "zp": {"name": "Zip Code (hashed)", "impact": "low", "weight": 0.5},
    "country": {"name": "Country (hashed)", "impact": "low", "weight": 0.5},
}

VALID_CURRENCIES = [
    "USD", "EUR", "GBP", "AUD", "CAD", "JPY", "INR", "BRL", "MXN",
    "KRW", "SGD", "HKD", "NZD", "SEK", "NOK", "DKK", "CHF", "ZAR",
]


class PixelAuditor:
    """Audits Meta Pixel event data for completeness, accuracy, and quality."""

    def __init__(self):
        self.events: List[Dict] = []
        self.findings: List[Dict] = []
        self.scores: Dict[str, float] = {}
        self.event_counts: Counter = Counter()
        self.parameter_coverage: Dict[str, Dict] = {}

    def load_json(self, filepath: str) -> None:
        """Load pixel event data from JSON file."""
        with open(filepath, "r") as f:
            data = json.load(f)
        if isinstance(data, list):
            self.events = data
        elif isinstance(data, dict) and "events" in data:
            self.events = data["events"]
        elif isinstance(data, dict) and "data" in data:
            self.events = data["data"]
        else:
            self.events = [data]
        print(f"Loaded {len(self.events)} events from {filepath}")

    def load_csv(self, filepath: str) -> None:
        """Load pixel event data from CSV file."""
        with open(filepath, "r") as f:
            reader = csv.DictReader(f)
            self.events = list(reader)
        print(f"Loaded {len(self.events)} events from {filepath}")

    def validate_standard_events(self) -> Dict:
        """Validate all standard events for presence and parameter completeness."""
        results = {}
        for event_name, params in STANDARD_EVENTS.items():
            matching = [e for e in self.events if e.get("event_name") == event_name]
            self.event_counts[event_name] = len(matching)

            event_result = {
                "count": len(matching),
                "present": len(matching) > 0,
                "required_params_present": {},
                "recommended_params_present": {},
                "issues": [],
            }

            if matching:
                sample = matching[0]
                event_data = sample.get("custom_data", sample.get("parameters", sample))

                # Check required parameters
                for param in params["required"]:
                    value = event_data.get(param)
                    is_present = value is not None and str(value).strip() != ""
                    event_result["required_params_present"][param] = is_present
                    if not is_present:
                        event_result["issues"].append(
                            f"Missing required parameter: {param}"
                        )

                # Validate value parameter
                if "value" in params["required"]:
                    value = event_data.get("value")
                    if value is not None:
                        try:
                            float_val = float(value)
                            if float_val <= 0:
                                event_result["issues"].append(
                                    f"Value parameter is {float_val} (should be > 0)"
                                )
                        except (ValueError, TypeError):
                            event_result["issues"].append(
                                f"Value parameter is not numeric: {value}"
                            )

                # Validate currency
                if "currency" in params["required"]:
                    currency = event_data.get("currency", "")
                    if currency and currency.upper() not in VALID_CURRENCIES:
                        event_result["issues"].append(
                            f"Invalid currency code: {currency}"
                        )

                # Check recommended parameters
                for param in params["recommended"]:
                    value = event_data.get(param)
                    event_result["recommended_params_present"][param] = (
                        value is not None and str(value).strip() != ""
                    )
            else:
                event_result["issues"].append(f"{event_name} event not detected")

            results[event_name] = event_result

        return results

    def check_deduplication(self) -> Dict:
        """Check for event deduplication via event_id parameter."""
        dedup_results = {
            "event_id_present": False,
            "event_id_count": 0,
            "total_events": len(self.events),
            "duplicate_ids": [],
            "dedup_rate": 0.0,
            "issues": [],
        }

        event_ids = []
        events_with_id = 0
        for event in self.events:
            eid = event.get("event_id") or event.get("eventID")
            if eid:
                events_with_id += 1
                event_ids.append(eid)

        dedup_results["event_id_present"] = events_with_id > 0
        dedup_results["event_id_count"] = events_with_id

        if event_ids:
            id_counts = Counter(event_ids)
            duplicates = {k: v for k, v in id_counts.items() if v > 1}
            dedup_results["duplicate_ids"] = list(duplicates.keys())[:10]  # top 10
            total_dupes = sum(v - 1 for v in duplicates.values())
            dedup_results["dedup_rate"] = (
                (total_dupes / len(event_ids)) * 100 if event_ids else 0.0
            )

        if not dedup_results["event_id_present"]:
            dedup_results["issues"].append(
                "No event_id found on any events — deduplication not configured"
            )
        elif dedup_results["dedup_rate"] > 5.0:
            dedup_results["issues"].append(
                f"Deduplication rate is {dedup_results['dedup_rate']:.1f}% "
                f"(target: < 5%)"
            )

        coverage = (
            (events_with_id / len(self.events) * 100) if self.events else 0
        )
        if 0 < coverage < 80:
            dedup_results["issues"].append(
                f"Only {coverage:.0f}% of events have event_id — "
                f"partial dedup coverage"
            )

        return dedup_results

    def estimate_emq(self) -> Dict:
        """Estimate Event Match Quality based on customer info parameters."""
        emq_results = {
            "parameters_present": {},
            "parameters_missing": {},
            "estimated_emq": 0.0,
            "recommendations": [],
        }

        total_weight = sum(p["weight"] for p in EMQ_PARAMETERS.values())
        achieved_weight = 0.0

        for param_key, param_info in EMQ_PARAMETERS.items():
            # Check if parameter exists in any event's user_data
            found = False
            for event in self.events:
                user_data = event.get("user_data", {})
                if isinstance(user_data, dict) and param_key in user_data:
                    found = True
                    break
                # Also check top-level for flat structures
                if param_key in event:
                    found = True
                    break

            if found:
                emq_results["parameters_present"][param_key] = param_info["name"]
                achieved_weight += param_info["weight"]
            else:
                emq_results["parameters_missing"][param_key] = param_info["name"]
                if param_info["impact"] in ("very_high", "high"):
                    emq_results["recommendations"].append(
                        f"Add {param_info['name']} ({param_key}) — "
                        f"{param_info['impact']} impact on EMQ"
                    )

        # Estimate EMQ on 0-10 scale
        emq_results["estimated_emq"] = round(
            (achieved_weight / total_weight) * 10, 1
        )

        return emq_results

    def check_funnel_integrity(self) -> Dict:
        """Validate logical event sequence through the conversion funnel."""
        funnel_order = [
            "PageView", "ViewContent", "AddToCart",
            "InitiateCheckout", "AddPaymentInfo", "Purchase",
        ]

        funnel_results = {
            "funnel_events": {},
            "drop_rates": {},
            "issues": [],
        }

        for event_name in funnel_order:
            count = self.event_counts.get(event_name, 0)
            funnel_results["funnel_events"][event_name] = count

        # Calculate drop rates between funnel stages
        for i in range(len(funnel_order) - 1):
            current = funnel_order[i]
            next_event = funnel_order[i + 1]
            current_count = self.event_counts.get(current, 0)
            next_count = self.event_counts.get(next_event, 0)

            if current_count > 0:
                drop_rate = ((current_count - next_count) / current_count) * 100
                funnel_results["drop_rates"][
                    f"{current} -> {next_event}"
                ] = round(drop_rate, 1)

                if drop_rate > 99.5:
                    funnel_results["issues"].append(
                        f"Extreme drop-off: {current} ({current_count}) to "
                        f"{next_event} ({next_count}) — "
                        f"{drop_rate:.1f}% drop. Possible tracking break."
                    )

        # Check for out-of-order volumes
        for i in range(len(funnel_order) - 1):
            current = funnel_order[i]
            next_event = funnel_order[i + 1]
            if (
                self.event_counts.get(next_event, 0)
                > self.event_counts.get(current, 0)
                and self.event_counts.get(current, 0) > 0
            ):
                funnel_results["issues"].append(
                    f"Inverted funnel: {next_event} "
                    f"({self.event_counts[next_event]}) > "
                    f"{current} ({self.event_counts[current]}). "
                    f"Possible duplicate or misconfigured event."
                )

        return funnel_results

    def calculate_score(
        self,
        standard_results: Dict,
        dedup_results: Dict,
        emq_results: Dict,
        funnel_results: Dict,
    ) -> Dict:
        """Calculate overall Pixel Health Score (0-100)."""
        score = 0.0
        max_score = 100.0
        breakdown = {}

        # 1. Standard Event Presence (30 points)
        events_present = sum(
            1 for r in standard_results.values() if r["present"]
        )
        event_score = (events_present / len(STANDARD_EVENTS)) * 30
        breakdown["standard_events"] = {
            "score": round(event_score, 1),
            "max": 30,
            "detail": f"{events_present}/{len(STANDARD_EVENTS)} events present",
        }
        score += event_score

        # 2. Parameter Completeness (25 points)
        total_required = 0
        filled_required = 0
        for result in standard_results.values():
            for param, present in result.get("required_params_present", {}).items():
                total_required += 1
                if present:
                    filled_required += 1
        param_score = (
            (filled_required / total_required * 25) if total_required > 0 else 25
        )
        breakdown["parameter_completeness"] = {
            "score": round(param_score, 1),
            "max": 25,
            "detail": f"{filled_required}/{total_required} required params filled",
        }
        score += param_score

        # 3. Deduplication (15 points)
        dedup_score = 0
        if dedup_results["event_id_present"]:
            dedup_score += 10
            if dedup_results["dedup_rate"] < 5.0:
                dedup_score += 5
            elif dedup_results["dedup_rate"] < 10.0:
                dedup_score += 2.5
        breakdown["deduplication"] = {
            "score": round(dedup_score, 1),
            "max": 15,
            "detail": f"Event IDs: {'Yes' if dedup_results['event_id_present'] else 'No'}, "
            f"Dedup rate: {dedup_results['dedup_rate']:.1f}%",
        }
        score += dedup_score

        # 4. EMQ Estimation (20 points)
        emq_score = (emq_results["estimated_emq"] / 10) * 20
        breakdown["emq"] = {
            "score": round(emq_score, 1),
            "max": 20,
            "detail": f"Estimated EMQ: {emq_results['estimated_emq']}/10",
        }
        score += emq_score

        # 5. Funnel Integrity (10 points)
        funnel_issues = len(funnel_results["issues"])
        funnel_score = max(0, 10 - (funnel_issues * 3))
        breakdown["funnel_integrity"] = {
            "score": round(funnel_score, 1),
            "max": 10,
            "detail": f"{funnel_issues} funnel issues detected",
        }
        score += funnel_score

        # Grade assignment
        final_score = round(min(score, max_score))
        if final_score >= 90:
            grade = "A+"
        elif final_score >= 80:
            grade = "A"
        elif final_score >= 70:
            grade = "B"
        elif final_score >= 60:
            grade = "C"
        elif final_score >= 40:
            grade = "D"
        else:
            grade = "F"

        return {
            "total_score": final_score,
            "grade": grade,
            "breakdown": breakdown,
        }

    def run_audit(self) -> Dict:
        """Run the complete Pixel audit and return results."""
        if not self.events:
            return {"error": "No events loaded. Use load_json() or load_csv() first."}

        standard_results = self.validate_standard_events()
        dedup_results = self.check_deduplication()
        emq_results = self.estimate_emq()
        funnel_results = self.check_funnel_integrity()
        score_results = self.calculate_score(
            standard_results, dedup_results, emq_results, funnel_results
        )

        return {
            "summary": {
                "total_events": len(self.events),
                "unique_event_types": len(set(e.get("event_name", "") for e in self.events)),
                "score": score_results["total_score"],
                "grade": score_results["grade"],
            },
            "standard_events": standard_results,
            "deduplication": dedup_results,
            "emq_estimation": emq_results,
            "funnel_integrity": funnel_results,
            "score_breakdown": score_results["breakdown"],
        }

    def print_report(self, results: Dict) -> None:
        """Print a formatted audit report to stdout."""
        summary = results["summary"]
        print("\n" + "=" * 60)
        print("  META PIXEL HEALTH AUDIT REPORT")
        print("=" * 60)
        print(f"\n  Score: {summary['score']}/100 (Grade: {summary['grade']})")
        print(f"  Total Events Analyzed: {summary['total_events']}")
        print(f"  Unique Event Types: {summary['unique_event_types']}")

        # Standard Events
        print(f"\n{'─' * 60}")
        print("  STANDARD EVENTS")
        print(f"{'─' * 60}")
        print(f"  {'Event':<25} {'Count':>8} {'Status':<10} {'Issues'}")
        print(f"  {'─' * 55}")
        for event_name, data in results["standard_events"].items():
            status = "OK" if data["present"] and not data["issues"] else "WARN"
            if not data["present"]:
                status = "MISSING"
            issues_str = "; ".join(data["issues"][:2]) if data["issues"] else "—"
            print(
                f"  {event_name:<25} {data['count']:>8} {status:<10} {issues_str}"
            )

        # EMQ Estimation
        emq = results["emq_estimation"]
        print(f"\n{'─' * 60}")
        print("  EVENT MATCH QUALITY (EMQ) ESTIMATION")
        print(f"{'─' * 60}")
        print(f"  Estimated EMQ: {emq['estimated_emq']}/10")
        print(f"\n  Parameters Present:")
        for key, name in emq["parameters_present"].items():
            print(f"    [x] {name} ({key})")
        print(f"\n  Parameters Missing:")
        for key, name in emq["parameters_missing"].items():
            print(f"    [ ] {name} ({key})")

        # Deduplication
        dedup = results["deduplication"]
        print(f"\n{'─' * 60}")
        print("  DEDUPLICATION STATUS")
        print(f"{'─' * 60}")
        print(f"  Event IDs Present: {'Yes' if dedup['event_id_present'] else 'No'}")
        print(f"  Events with ID: {dedup['event_id_count']}/{dedup['total_events']}")
        print(f"  Dedup Rate: {dedup['dedup_rate']:.1f}%")

        # Funnel Integrity
        funnel = results["funnel_integrity"]
        print(f"\n{'─' * 60}")
        print("  FUNNEL INTEGRITY")
        print(f"{'─' * 60}")
        for stage, count in funnel["funnel_events"].items():
            print(f"  {stage:<25} {count:>8} events")
        if funnel["drop_rates"]:
            print(f"\n  Drop Rates:")
            for transition, rate in funnel["drop_rates"].items():
                print(f"    {transition}: {rate}%")
        if funnel["issues"]:
            print(f"\n  Issues:")
            for issue in funnel["issues"]:
                print(f"    ! {issue}")

        # Score Breakdown
        print(f"\n{'─' * 60}")
        print("  SCORE BREAKDOWN")
        print(f"{'─' * 60}")
        for dim, data in results["score_breakdown"].items():
            print(
                f"  {dim.replace('_', ' ').title():<30} "
                f"{data['score']:>5.1f} / {data['max']:<5} "
                f"{data['detail']}"
            )
        print(f"\n  {'TOTAL':<30} {summary['score']:>5} / 100   "
              f"Grade: {summary['grade']}")
        print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Meta Pixel Event Auditor — validate events, parameters, and EMQ"
    )
    parser.add_argument(
        "--input", "-i", required=True, help="Path to event data file (JSON or CSV)"
    )
    parser.add_argument(
        "--format", "-f", choices=["json", "csv"], default="json",
        help="Input file format (default: json)"
    )
    parser.add_argument(
        "--output", "-o", help="Output JSON file for results (optional)"
    )
    args = parser.parse_args()

    auditor = PixelAuditor()

    if args.format == "csv":
        auditor.load_csv(args.input)
    else:
        auditor.load_json(args.input)

    results = auditor.run_audit()
    auditor.print_report(results)

    if args.output:
        with open(args.output, "w") as f:
            json.dump(results, f, indent=2, default=str)
        print(f"\nResults saved to {args.output}")


if __name__ == "__main__":
    main()
