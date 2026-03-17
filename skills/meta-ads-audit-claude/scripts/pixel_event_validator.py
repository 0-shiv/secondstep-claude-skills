#!/usr/bin/env python3
"""
Validate Meta Pixel events against standard event specifications.

Checks:
- Event names match Meta's standard events
- Required parameters are present and valid
- Value/currency parameters are properly formatted
- Event deduplication IDs are present
- Funnel integrity (logical event sequence)

Usage:
    python pixel_event_validator.py --input events.json
    python pixel_event_validator.py --input events.csv --output validation_report.json
"""

import argparse
import json
import os
import sys
from datetime import datetime
from typing import Any


# Meta Standard Events and their required/recommended parameters
STANDARD_EVENTS = {
    "PageView": {
        "required_params": [],
        "recommended_params": [],
        "description": "Page load tracking",
    },
    "ViewContent": {
        "required_params": ["content_ids", "content_type"],
        "recommended_params": ["value", "currency", "content_name", "content_category"],
        "description": "Product or content page view",
    },
    "Search": {
        "required_params": ["search_string"],
        "recommended_params": ["content_category", "content_ids", "value", "currency"],
        "description": "Search action on site",
    },
    "AddToCart": {
        "required_params": ["content_ids", "content_type", "value", "currency"],
        "recommended_params": ["content_name", "num_items"],
        "description": "Item added to shopping cart",
    },
    "AddToWishlist": {
        "required_params": ["content_ids", "content_type"],
        "recommended_params": ["value", "currency", "content_name"],
        "description": "Item added to wishlist",
    },
    "InitiateCheckout": {
        "required_params": ["value", "currency"],
        "recommended_params": ["content_ids", "content_type", "num_items"],
        "description": "Checkout process started",
    },
    "AddPaymentInfo": {
        "required_params": [],
        "recommended_params": ["value", "currency", "content_ids", "content_type"],
        "description": "Payment information added",
    },
    "Purchase": {
        "required_params": ["value", "currency", "content_ids", "content_type"],
        "recommended_params": ["content_name", "num_items", "order_id"],
        "description": "Purchase completed",
    },
    "Lead": {
        "required_params": [],
        "recommended_params": ["value", "currency", "content_name", "content_category"],
        "description": "Lead form submitted",
    },
    "CompleteRegistration": {
        "required_params": [],
        "recommended_params": ["value", "currency", "content_name", "status"],
        "description": "Registration completed",
    },
    "Contact": {
        "required_params": [],
        "recommended_params": [],
        "description": "Contact initiated (phone, email, chat)",
    },
    "FindLocation": {
        "required_params": [],
        "recommended_params": [],
        "description": "Store/location finder used",
    },
    "Schedule": {
        "required_params": [],
        "recommended_params": [],
        "description": "Appointment scheduled",
    },
    "StartTrial": {
        "required_params": [],
        "recommended_params": ["value", "currency", "predicted_ltv"],
        "description": "Free trial started",
    },
    "Subscribe": {
        "required_params": [],
        "recommended_params": ["value", "currency", "predicted_ltv"],
        "description": "Subscription started",
    },
    "SubmitApplication": {
        "required_params": [],
        "recommended_params": [],
        "description": "Application submitted",
    },
}

VALID_CURRENCIES = [
    "USD", "EUR", "GBP", "CAD", "AUD", "JPY", "INR", "BRL", "MXN",
    "SGD", "HKD", "NZD", "CHF", "SEK", "NOK", "DKK", "PLN", "CZK",
    "ZAR", "AED", "SAR", "ILS", "TRY", "KRW", "TWD", "THB", "MYR",
    "PHP", "IDR", "VND", "EGP", "NGN", "KES", "GHS", "COP", "ARS",
    "CLP", "PEN", "PKR", "BDT", "LKR",
]

# Expected funnel order
FUNNEL_ORDER = [
    "PageView", "ViewContent", "Search", "AddToWishlist",
    "AddToCart", "InitiateCheckout", "AddPaymentInfo", "Purchase",
]


def validate_event(event: dict) -> dict:
    """Validate a single Pixel event against standard specifications."""
    findings = []
    score = 100

    event_name = event.get("event_name", event.get("event", ""))
    params = event.get("parameters", event.get("custom_data", {}))
    if isinstance(params, str):
        try:
            params = json.loads(params)
        except json.JSONDecodeError:
            params = {}

    # Check if event name is standard
    is_standard = event_name in STANDARD_EVENTS
    is_custom = event_name.startswith("Custom") or not is_standard

    if not event_name:
        findings.append({
            "severity": "critical",
            "message": "Event has no event_name",
        })
        score -= 50

    if is_standard:
        spec = STANDARD_EVENTS[event_name]

        # Check required parameters
        for param in spec["required_params"]:
            if param not in params or not params[param]:
                findings.append({
                    "severity": "high",
                    "message": f"{event_name}: Missing required parameter '{param}'",
                })
                score -= 15

        # Check recommended parameters
        for param in spec["recommended_params"]:
            if param not in params or not params[param]:
                findings.append({
                    "severity": "low",
                    "message": f"{event_name}: Missing recommended parameter '{param}'",
                })
                score -= 5

    # Validate value parameter
    if "value" in params:
        try:
            val = float(params["value"])
            if val <= 0:
                findings.append({
                    "severity": "high",
                    "message": f"{event_name}: 'value' is {val} (should be > 0)",
                })
                score -= 15
        except (ValueError, TypeError):
            findings.append({
                "severity": "high",
                "message": f"{event_name}: 'value' is not a valid number: {params['value']}",
            })
            score -= 15

    # Validate currency parameter
    if "currency" in params:
        if params["currency"] not in VALID_CURRENCIES:
            findings.append({
                "severity": "medium",
                "message": f"{event_name}: Invalid currency code '{params['currency']}'",
            })
            score -= 10

    # Check for event_id (deduplication)
    event_id = event.get("event_id", event.get("eventID", ""))
    if not event_id and event_name in ["Purchase", "Lead", "AddToCart", "InitiateCheckout", "CompleteRegistration"]:
        findings.append({
            "severity": "high",
            "message": f"{event_name}: No event_id for deduplication — duplicate counting risk",
        })
        score -= 10

    return {
        "event_name": event_name,
        "is_standard": is_standard,
        "score": max(0, score),
        "findings": findings,
        "parameters_present": list(params.keys()) if params else [],
    }


def validate_funnel_integrity(events: list[dict]) -> list[dict]:
    """Check that events follow a logical funnel sequence."""
    findings = []
    event_names = [e.get("event_name", e.get("event", "")) for e in events]
    event_set = set(event_names)

    # Check for funnel gaps
    funnel_present = [e for e in FUNNEL_ORDER if e in event_set]

    if "Purchase" in event_set and "AddToCart" not in event_set:
        findings.append({
            "severity": "medium",
            "message": "Funnel gap: Purchase tracked but AddToCart is missing",
        })

    if "Purchase" in event_set and "InitiateCheckout" not in event_set:
        findings.append({
            "severity": "medium",
            "message": "Funnel gap: Purchase tracked but InitiateCheckout is missing",
        })

    if "AddToCart" in event_set and "ViewContent" not in event_set:
        findings.append({
            "severity": "low",
            "message": "Funnel gap: AddToCart tracked but ViewContent is missing",
        })

    if "PageView" not in event_set:
        findings.append({
            "severity": "critical",
            "message": "PageView event not detected — base Pixel may not be firing",
        })

    return findings


def generate_validation_report(events: list[dict]) -> dict:
    """Generate a complete validation report for all events."""
    event_results = [validate_event(e) for e in events]
    funnel_findings = validate_funnel_integrity(events)

    # Summary
    total_events = len(events)
    standard_events = [r for r in event_results if r["is_standard"]]
    custom_events = [r for r in event_results if not r["is_standard"]]
    avg_score = sum(r["score"] for r in event_results) / total_events if total_events > 0 else 0

    unique_standards = set(r["event_name"] for r in standard_events)
    standard_coverage = len(unique_standards.intersection(STANDARD_EVENTS.keys()))

    all_findings = []
    for r in event_results:
        all_findings.extend(r["findings"])
    all_findings.extend(funnel_findings)

    critical_count = len([f for f in all_findings if f["severity"] == "critical"])
    high_count = len([f for f in all_findings if f["severity"] == "high"])

    return {
        "metadata": {
            "validated_at": datetime.now().isoformat(),
            "total_events": total_events,
        },
        "summary": {
            "average_score": round(avg_score, 1),
            "standard_events_active": standard_coverage,
            "standard_events_total": len(STANDARD_EVENTS),
            "custom_events_count": len(set(r["event_name"] for r in custom_events)),
            "critical_findings": critical_count,
            "high_findings": high_count,
            "total_findings": len(all_findings),
        },
        "standard_event_coverage": {
            name: name in unique_standards
            for name in STANDARD_EVENTS
        },
        "event_results": event_results,
        "funnel_findings": funnel_findings,
        "all_findings": all_findings,
    }


def main():
    parser = argparse.ArgumentParser(description="Validate Meta Pixel events")
    parser.add_argument("--input", "-i", required=True, help="Path to events file (JSON or CSV)")
    parser.add_argument("--output", "-o", default=None, help="Output report path")
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Error: File not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    # Load events
    if args.input.endswith(".json"):
        with open(args.input, "r") as f:
            data = json.load(f)
            events = data if isinstance(data, list) else data.get("events", data.get("data", [data]))
    else:
        import csv as csv_mod
        events = []
        with open(args.input, "r", encoding="utf-8-sig") as f:
            reader = csv_mod.DictReader(f)
            for row in reader:
                events.append(row)

    # Validate
    report = generate_validation_report(events)

    # Output
    if args.output:
        with open(args.output, "w") as f:
            json.dump(report, f, indent=2)
        print(f"Validation report written to {args.output}")
    else:
        print(json.dumps(report, indent=2))

    # Summary to stderr
    s = report["summary"]
    print(f"\n--- Pixel Event Validation Summary ---", file=sys.stderr)
    print(f"Score: {s['average_score']}/100", file=sys.stderr)
    print(f"Standard Events: {s['standard_events_active']}/{s['standard_events_total']}", file=sys.stderr)
    print(f"Critical Findings: {s['critical_findings']}", file=sys.stderr)
    print(f"High Findings: {s['high_findings']}", file=sys.stderr)


if __name__ == "__main__":
    main()
