#!/usr/bin/env python3
"""
Subject Line Scorer for Email Marketing
Analyzes subject lines for length, spam triggers, personalization, and best practices.

Usage:
    python3 subject_line_scorer.py "Your subject line here"
    python3 subject_line_scorer.py --file subjects.txt
    python3 subject_line_scorer.py --json "Your subject line here"
"""

import sys
import re
import json
import argparse

# Spam trigger words categorized by risk level
SPAM_TRIGGERS_HIGH = [
    "100% free", "act now", "additional income", "be your own boss",
    "big bucks", "billion", "cash bonus", "casino", "click here",
    "congratulations", "double your", "earn extra", "easy money",
    "extra cash", "fast cash", "financial freedom", "free access",
    "free gift", "free money", "free offer", "get paid", "get rich",
    "guaranteed", "income from home", "incredible deal", "limited time",
    "make money", "million dollars", "miracle", "money back",
    "no catch", "no cost", "no fees", "no obligation", "once in a lifetime",
    "pennies", "pure profit", "risk free", "satisfaction guaranteed",
    "unlimited", "urgent", "winner", "winning", "you have been selected",
    "you're a winner", "lottery", "viagra", "cialis", "prescription",
    "weight loss", "lose weight", "miracle cure", "no prescription"
]

SPAM_TRIGGERS_MEDIUM = [
    "act immediately", "apply immediately", "apply now", "buy now",
    "call free", "call now", "click below", "click now", "deal ending",
    "do it today", "don't delete", "don't hesitate", "exclusive deal",
    "expire", "get it now", "get started now", "hurry up", "immediately",
    "instant", "now only", "offer expires", "order now", "see for yourself",
    "sign up free", "special offer", "take action", "this won't last",
    "time limited", "what are you waiting for", "while supplies last",
    "compare rates", "cheap", "discount", "lowest price", "save big",
    "save up to", "special promotion", "bonus", "free trial",
    "free consultation", "free preview", "giveaway", "prize"
]


def check_length(subject: str) -> dict:
    """Check subject line length against best practices."""
    length = len(subject)

    if 40 <= length <= 50:
        score = 100
        feedback = f"Length ({length} chars) is optimal for mobile and desktop."
    elif 35 <= length < 40:
        score = 85
        feedback = f"Length ({length} chars) is good. Slightly short but effective."
    elif 50 < length <= 60:
        score = 80
        feedback = f"Length ({length} chars) is acceptable. May be truncated on some mobile devices."
    elif 30 <= length < 35:
        score = 70
        feedback = f"Length ({length} chars) is short. Consider adding more context."
    elif 60 < length <= 80:
        score = 60
        feedback = f"Length ({length} chars) is long. Will be truncated on mobile. Front-load key info."
    elif length < 30:
        score = 50
        feedback = f"Length ({length} chars) is very short. May look like spam or lack context."
    else:
        score = 40
        feedback = f"Length ({length} chars) is too long. Most of it will be hidden on all devices."

    return {"score": score, "length": length, "feedback": feedback}


def check_spam_triggers(subject: str) -> dict:
    """Check for spam trigger words."""
    subject_lower = subject.lower()
    found_high = []
    found_medium = []

    for trigger in SPAM_TRIGGERS_HIGH:
        if trigger in subject_lower:
            found_high.append(trigger)

    for trigger in SPAM_TRIGGERS_MEDIUM:
        if trigger in subject_lower:
            found_medium.append(trigger)

    total_triggers = len(found_high) + len(found_medium)

    if total_triggers == 0:
        score = 100
        feedback = "No spam trigger words detected."
    elif len(found_high) > 0:
        score = max(0, 100 - (len(found_high) * 25) - (len(found_medium) * 10))
        feedback = f"Found {len(found_high)} high-risk and {len(found_medium)} medium-risk spam triggers."
    else:
        score = max(0, 100 - (len(found_medium) * 15))
        feedback = f"Found {len(found_medium)} medium-risk spam trigger(s). Consider alternatives."

    return {
        "score": score,
        "high_risk": found_high,
        "medium_risk": found_medium,
        "total_triggers": total_triggers,
        "feedback": feedback
    }


def check_formatting(subject: str) -> dict:
    """Check formatting issues (ALL CAPS, excessive punctuation, etc.)."""
    issues = []
    score = 100

    # Check for ALL CAPS (more than 50% uppercase)
    alpha_chars = [c for c in subject if c.isalpha()]
    if alpha_chars:
        upper_ratio = sum(1 for c in alpha_chars if c.isupper()) / len(alpha_chars)
        if upper_ratio > 0.5 and len(subject) > 10:
            issues.append("Too many UPPERCASE characters. Avoid ALL CAPS.")
            score -= 25

    # Check for excessive exclamation marks
    excl_count = subject.count("!")
    if excl_count > 1:
        issues.append(f"Multiple exclamation marks ({excl_count}). Use at most one.")
        score -= 15 * (excl_count - 1)

    # Check for excessive question marks
    quest_count = subject.count("?")
    if quest_count > 1:
        issues.append(f"Multiple question marks ({quest_count}). Use at most one.")
        score -= 10

    # Check for dollar signs
    dollar_count = subject.count("$")
    if dollar_count > 1:
        issues.append(f"Multiple dollar signs ({dollar_count}). Potential spam signal.")
        score -= 15

    # Check for emoji overuse
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"
        "\U0001F300-\U0001F5FF"
        "\U0001F680-\U0001F6FF"
        "\U0001F1E0-\U0001F1FF"
        "\U00002702-\U000027B0"
        "\U000024C2-\U0001F251"
        "]+", flags=re.UNICODE
    )
    emojis = emoji_pattern.findall(subject)
    emoji_count = sum(len(e) for e in emojis)
    if emoji_count > 2:
        issues.append(f"Too many emojis ({emoji_count}). Use 1-2 max.")
        score -= 10

    # Check for RE: or FW: (fake reply/forward)
    if re.match(r'^(RE|FW|Fwd):', subject, re.IGNORECASE):
        if True:  # Can't verify if it's a real reply in this context
            issues.append("Starts with RE:/FW:. If this isn't a real reply/forward, it's deceptive.")
            score -= 20

    score = max(0, score)
    feedback = "No formatting issues." if not issues else f"Found {len(issues)} formatting issue(s)."

    return {"score": score, "issues": issues, "feedback": feedback}


def check_personalization(subject: str) -> dict:
    """Check for personalization tokens."""
    tokens_found = []

    # Common personalization patterns
    patterns = [
        (r'\{first_name\}|\{FirstName\}|\{first\.name\}|\[first_name\]', "First Name"),
        (r'\{last_name\}|\{LastName\}|\{last\.name\}|\[last_name\]', "Last Name"),
        (r'\{company\}|\{Company\}|\{company\.name\}|\[company\]', "Company"),
        (r'\{city\}|\{City\}|\{location\}|\[city\]', "Location"),
        (r'\{product\}|\{Product\}|\[product\]', "Product"),
        (r'\*\|FNAME\|\*', "First Name (Mailchimp)"),
        (r'\{\{first_name\}\}', "First Name (Liquid)"),
    ]

    for pattern, name in patterns:
        if re.search(pattern, subject, re.IGNORECASE):
            tokens_found.append(name)

    has_personalization = len(tokens_found) > 0

    # Check for fallback values
    has_fallback = bool(re.search(r'\{[^}]+\|[^}]+\}|\{[^}]+default=[^}]+\}', subject))

    if has_personalization:
        score = 100
        feedback = f"Personalization found: {', '.join(tokens_found)}."
        if not has_fallback:
            score = 85
            feedback += " WARNING: No fallback value detected. Add fallbacks to avoid blank tokens."
    else:
        score = 50
        feedback = "No personalization tokens found. Consider adding first name or other dynamic content."

    return {
        "score": score,
        "tokens": tokens_found,
        "has_fallback": has_fallback,
        "feedback": feedback
    }


def check_mobile_friendly(subject: str) -> dict:
    """Check if key information is visible on mobile (first 35 chars)."""
    first_35 = subject[:35]

    # Check if the first 35 chars contain a meaningful message
    word_count = len(first_35.split())

    if word_count >= 4:
        score = 100
        feedback = f"First 35 chars contain {word_count} words. Good mobile visibility."
    elif word_count >= 3:
        score = 80
        feedback = f"First 35 chars contain {word_count} words. Acceptable for mobile."
    else:
        score = 60
        feedback = f"First 35 chars only contain {word_count} word(s). Front-load your key message."

    return {
        "score": score,
        "first_35_chars": first_35,
        "word_count_in_first_35": word_count,
        "feedback": feedback
    }


def score_subject_line(subject: str) -> dict:
    """Calculate overall subject line score."""
    length = check_length(subject)
    spam = check_spam_triggers(subject)
    formatting = check_formatting(subject)
    personalization = check_personalization(subject)
    mobile = check_mobile_friendly(subject)

    # Weighted score
    overall_score = (
        length["score"] * 0.20 +
        spam["score"] * 0.25 +
        formatting["score"] * 0.15 +
        personalization["score"] * 0.15 +
        mobile["score"] * 0.10
    )

    # Add 15% for "estimated A/B testing" (we can't verify, so give partial credit)
    overall_score += 15 * 0.50  # Assume 50% credit for unverifiable criteria

    overall_score = min(100, round(overall_score, 1))

    grade = "A+" if overall_score >= 90 else \
            "A" if overall_score >= 80 else \
            "B" if overall_score >= 70 else \
            "C" if overall_score >= 60 else \
            "D" if overall_score >= 50 else "F"

    return {
        "subject": subject,
        "overall_score": overall_score,
        "grade": grade,
        "length": length,
        "spam_triggers": spam,
        "formatting": formatting,
        "personalization": personalization,
        "mobile": mobile
    }


def print_report(result: dict):
    """Print a formatted report."""
    print(f"\n{'='*60}")
    print(f"  Subject Line Score: {result['overall_score']}/100 (Grade: {result['grade']})")
    print(f"{'='*60}")
    print(f"\n  \"{result['subject']}\"\n")

    sections = [
        ("Length", result["length"]),
        ("Spam Triggers", result["spam_triggers"]),
        ("Formatting", result["formatting"]),
        ("Personalization", result["personalization"]),
        ("Mobile Friendly", result["mobile"]),
    ]

    for name, data in sections:
        print(f"  {name}: {data['score']}/100")
        print(f"    {data['feedback']}")

        if name == "Spam Triggers" and data["total_triggers"] > 0:
            if data["high_risk"]:
                print(f"    High risk: {', '.join(data['high_risk'])}")
            if data["medium_risk"]:
                print(f"    Medium risk: {', '.join(data['medium_risk'])}")

        if name == "Formatting" and data["issues"]:
            for issue in data["issues"]:
                print(f"    [!] {issue}")

        print()

    print(f"{'='*60}\n")


def main():
    parser = argparse.ArgumentParser(
        description="Score email subject lines for effectiveness and spam risk"
    )
    parser.add_argument(
        "subject",
        nargs="?",
        help="Subject line to analyze"
    )
    parser.add_argument(
        "--file", "-f",
        help="File containing subject lines (one per line)"
    )
    parser.add_argument(
        "--json", "-j",
        action="store_true",
        help="Output as JSON"
    )

    args = parser.parse_args()

    subjects = []

    if args.file:
        try:
            with open(args.file, "r") as f:
                subjects = [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            print(f"Error: File '{args.file}' not found.")
            sys.exit(1)
    elif args.subject:
        subjects = [args.subject]
    else:
        print("Error: Provide a subject line or use --file.")
        parser.print_help()
        sys.exit(1)

    results = [score_subject_line(s) for s in subjects]

    if args.json:
        print(json.dumps(results if len(results) > 1 else results[0], indent=2))
    else:
        for result in results:
            print_report(result)

        if len(results) > 1:
            avg_score = sum(r["overall_score"] for r in results) / len(results)
            best = max(results, key=lambda r: r["overall_score"])
            worst = min(results, key=lambda r: r["overall_score"])
            print(f"\nSummary: {len(results)} subject lines analyzed")
            print(f"  Average Score: {avg_score:.1f}/100")
            print(f"  Best:  \"{best['subject']}\" ({best['overall_score']}/100)")
            print(f"  Worst: \"{worst['subject']}\" ({worst['overall_score']}/100)")


if __name__ == "__main__":
    main()
