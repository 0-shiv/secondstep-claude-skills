#!/usr/bin/env python3
"""
Message Match Scorer — Ad-to-Landing Page Alignment Analyzer

Scores how well a landing page aligns with an ad headline
by analyzing keyword overlap, semantic similarity, and offer consistency.

Usage:
    python message_match_scorer.py --url "https://example.com" --ad-headline "Get 50% Off Today"
    python message_match_scorer.py --page-h1 "Save 50% on All Products" --ad-headline "Get 50% Off Today"
    python message_match_scorer.py --page-file page.html --ad-headline "Free Consultation" --ad-description "Expert legal advice"

Requirements:
    pip install requests beautifulsoup4
"""

import argparse
import json
import re
import sys
from collections import Counter
from typing import Optional

try:
    from bs4 import BeautifulSoup
except ImportError:
    BeautifulSoup = None

try:
    import requests
except ImportError:
    requests = None


# Common stop words to ignore in keyword matching
STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "in", "on", "at", "to", "for",
    "of", "with", "by", "from", "is", "are", "was", "were", "be", "been",
    "being", "have", "has", "had", "do", "does", "did", "will", "would",
    "shall", "should", "may", "might", "can", "could", "must", "that",
    "this", "these", "those", "it", "its", "i", "we", "you", "your",
    "our", "my", "me", "us", "he", "she", "they", "them", "his", "her",
}

# Power words that carry strong intent signal
POWER_WORDS = {
    "free", "save", "discount", "off", "sale", "deal", "offer",
    "guaranteed", "proven", "exclusive", "limited", "instant",
    "best", "top", "premium", "professional", "expert",
    "fast", "quick", "easy", "simple", "affordable",
    "new", "now", "today", "bonus", "trial",
}


def extract_keywords(text: str) -> list[str]:
    """Extract meaningful keywords from text, excluding stop words."""
    words = re.findall(r'\b[a-z]+\b', text.lower())
    return [w for w in words if w not in STOP_WORDS and len(w) > 2]


def extract_numbers(text: str) -> list[str]:
    """Extract numbers and percentages from text."""
    return re.findall(r'\d+%?', text)


def fetch_page_content(url: str) -> dict:
    """Fetch a page and extract key elements."""
    if requests is None:
        print("Error: 'requests' package required. Install: pip install requests")
        sys.exit(1)
    if BeautifulSoup is None:
        print("Error: 'beautifulsoup4' package required. Install: pip install beautifulsoup4")
        sys.exit(1)

    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) "
                       "Chrome/120.0.0.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers, timeout=15)
    soup = BeautifulSoup(response.text, "html.parser")

    # Extract H1
    h1_tag = soup.find("h1")
    h1 = h1_tag.get_text(strip=True) if h1_tag else ""

    # Extract H2s
    h2_tags = soup.find_all("h2")
    h2s = [tag.get_text(strip=True) for tag in h2_tags]

    # Extract first sub-headline (first H2 or first paragraph after H1)
    sub_headline = h2s[0] if h2s else ""
    if not sub_headline and h1_tag:
        next_p = h1_tag.find_next("p")
        if next_p:
            sub_headline = next_p.get_text(strip=True)

    # Extract body text (first 2000 chars)
    body_text = soup.get_text(separator=" ", strip=True)[:2000]

    # Extract CTA buttons
    ctas = []
    for btn in soup.find_all(["button", "a"], class_=re.compile(r"btn|button|cta", re.I)):
        text = btn.get_text(strip=True)
        if text and len(text) < 50:
            ctas.append(text)
    # Also check input[type=submit]
    for inp in soup.find_all("input", {"type": "submit"}):
        val = inp.get("value", "")
        if val:
            ctas.append(val)

    # Extract meta description
    meta_desc = ""
    meta_tag = soup.find("meta", {"name": "description"})
    if meta_tag:
        meta_desc = meta_tag.get("content", "")

    # Extract page title
    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else ""

    return {
        "h1": h1,
        "h2s": h2s,
        "sub_headline": sub_headline,
        "body_text": body_text,
        "ctas": ctas,
        "meta_description": meta_desc,
        "title": title,
    }


def score_headline_alignment(ad_headline: str, page_h1: str) -> dict:
    """Score how well the page H1 matches the ad headline (0-35 points)."""
    if not page_h1:
        return {"score": 0, "level": "No match", "details": "No H1 found on page"}

    ad_lower = ad_headline.lower().strip()
    h1_lower = page_h1.lower().strip()

    # Exact match
    if ad_lower == h1_lower:
        return {"score": 35, "level": "Exact match", "details": "H1 matches ad headline verbatim"}

    # Near-exact match (same words, different order or minor differences)
    ad_words = set(extract_keywords(ad_headline))
    h1_words = set(extract_keywords(page_h1))

    if not ad_words:
        return {"score": 15, "level": "Moderate match", "details": "Ad headline has no meaningful keywords to match"}

    overlap = ad_words & h1_words
    overlap_ratio = len(overlap) / len(ad_words) if ad_words else 0

    # Check if numbers/percentages match
    ad_numbers = set(extract_numbers(ad_headline))
    h1_numbers = set(extract_numbers(page_h1))
    numbers_match = bool(ad_numbers and ad_numbers & h1_numbers)

    # Check for power words
    ad_power = ad_words & POWER_WORDS
    h1_power = h1_words & POWER_WORDS
    power_match = bool(ad_power and ad_power & h1_power)

    # Score calculation
    if overlap_ratio >= 0.8 and numbers_match:
        score = 32
        level = "Strong match"
    elif overlap_ratio >= 0.6:
        score = 28
        level = "Strong match"
    elif overlap_ratio >= 0.4:
        score = 22
        level = "Moderate match"
    elif overlap_ratio >= 0.2:
        score = 15
        level = "Weak match"
    else:
        score = 5
        level = "No match"

    # Bonus for number match
    if numbers_match:
        score = min(35, score + 3)

    # Bonus for power word match
    if power_match:
        score = min(35, score + 2)

    details = (
        f"Keyword overlap: {len(overlap)}/{len(ad_words)} "
        f"({overlap_ratio:.0%}). "
        f"Matching: {', '.join(overlap) if overlap else 'none'}. "
        f"Numbers match: {'Yes' if numbers_match else 'No'}."
    )

    return {"score": score, "level": level, "details": details}


def score_subheadline(ad_headline: str, sub_headline: str) -> dict:
    """Score sub-headline reinforcement (0-15 points)."""
    if not sub_headline:
        return {"score": 3, "level": "Missing", "details": "No sub-headline found"}

    ad_keywords = set(extract_keywords(ad_headline))
    sub_keywords = set(extract_keywords(sub_headline))

    overlap = ad_keywords & sub_keywords
    has_specifics = bool(extract_numbers(sub_headline))

    if overlap and has_specifics:
        return {"score": 14, "level": "Expands on ad promise", "details": f"Contains ad keywords + specific details"}
    elif overlap:
        return {"score": 10, "level": "Supports headline", "details": f"Contains {len(overlap)} ad keywords"}
    elif has_specifics:
        return {"score": 8, "level": "Adds specificity", "details": "Has specific details but no ad keyword overlap"}
    else:
        return {"score": 5, "level": "Generic", "details": "Doesn't reinforce ad message"}


def score_keyword_presence(ad_headline: str, body_text: str, ad_description: Optional[str] = None) -> dict:
    """Score keyword presence in body copy (0-15 points)."""
    score = 0
    details = []

    ad_keywords = extract_keywords(ad_headline)
    if not ad_keywords:
        return {"score": 8, "level": "N/A", "details": "No meaningful keywords to check"}

    primary_keyword = ad_keywords[0] if ad_keywords else ""
    body_lower = body_text.lower()

    # Check first paragraph (first 300 chars)
    first_para = body_lower[:300]

    # Primary keyword in first paragraph (+5)
    if primary_keyword and primary_keyword in first_para:
        score += 5
        details.append(f"Primary keyword '{primary_keyword}' found in first paragraph")
    elif primary_keyword and primary_keyword in body_lower:
        score += 2
        details.append(f"Primary keyword '{primary_keyword}' found but not in first paragraph")

    # Primary keyword frequency (+4)
    if primary_keyword:
        count = body_lower.count(primary_keyword)
        if 2 <= count <= 5:
            score += 4
            details.append(f"Primary keyword appears {count} times (good frequency)")
        elif count == 1:
            score += 2
            details.append("Primary keyword appears only once")
        elif count > 5:
            score += 2
            details.append(f"Primary keyword appears {count} times (possible keyword stuffing)")
        else:
            details.append("Primary keyword not found in body")

    # Secondary keywords (+3, 1 point each, max 3)
    secondary = ad_keywords[1:4]  # Up to 3 secondary keywords
    if ad_description:
        secondary.extend(extract_keywords(ad_description)[:3])
    secondary = list(set(secondary))[:3]

    secondary_found = sum(1 for kw in secondary if kw in body_lower)
    score += min(3, secondary_found)
    if secondary:
        details.append(f"Secondary keywords found: {secondary_found}/{len(secondary)}")

    # Natural usage (+3) - check keyword density isn't too high
    total_words = len(body_lower.split())
    if total_words > 0 and primary_keyword:
        density = body_lower.count(primary_keyword) / total_words
        if 0.005 <= density <= 0.03:
            score += 3
            details.append("Keywords used naturally (good density)")
        elif density < 0.005:
            score += 1
            details.append("Keyword density is low")
        else:
            details.append("Keyword density is high (possible stuffing)")

    return {"score": min(15, score), "level": "See details", "details": "; ".join(details)}


def score_offer_match(ad_headline: str, page_content: dict, ad_description: Optional[str] = None) -> dict:
    """Score offer match between ad and page (0-20 points)."""
    score = 0
    details = []

    ad_text = (ad_headline + " " + (ad_description or "")).lower()
    page_text = (
        page_content.get("h1", "") + " " +
        page_content.get("sub_headline", "") + " " +
        " ".join(page_content.get("ctas", [])) + " " +
        page_content.get("body_text", "")[:500]
    ).lower()

    # Check for offer-related patterns
    offer_patterns = {
        "discount": r'\d+%\s*(?:off|discount|save)',
        "free": r'free\s+(?:trial|demo|consultation|quote|estimate|audit|shipping)',
        "price": r'(?:starting\s+at|from|only)\s+\$?\d+',
        "guarantee": r'(?:money.?back|satisfaction)\s+guarantee',
        "limited": r'limited\s+(?:time|offer|spots|availability)',
    }

    ad_offers = {}
    page_offers = {}

    for pattern_name, pattern in offer_patterns.items():
        ad_match = re.search(pattern, ad_text)
        page_match = re.search(pattern, page_text)
        if ad_match:
            ad_offers[pattern_name] = ad_match.group()
        if page_match:
            page_offers[pattern_name] = page_match.group()

    # Check number/percentage match
    ad_numbers = set(extract_numbers(ad_text))
    page_numbers = set(extract_numbers(page_text))

    if ad_offers:
        matched = set(ad_offers.keys()) & set(page_offers.keys())
        if len(matched) == len(ad_offers):
            score = 18
            details.append(f"All ad offers found on page: {', '.join(matched)}")
        elif matched:
            score = 12
            details.append(f"Partial offer match: {', '.join(matched)}")
            missing = set(ad_offers.keys()) - matched
            details.append(f"Missing from page: {', '.join(missing)}")
        else:
            score = 5
            details.append("Ad offers not found on page")
    else:
        # No specific offer pattern in ad — check general alignment
        if ad_numbers and ad_numbers & page_numbers:
            score = 15
            details.append("Numbers from ad appear on page")
        else:
            score = 10
            details.append("No specific offer pattern detected in ad")

    # Bonus: CTA relevance
    ctas = [c.lower() for c in page_content.get("ctas", [])]
    if any("submit" in c for c in ctas):
        score = max(0, score - 3)
        details.append("Generic 'Submit' CTA detected (penalty)")

    return {"score": min(20, score), "level": "See details", "details": "; ".join(details)}


def calculate_total_score(scores: dict) -> dict:
    """Calculate the total message match score."""
    total = sum(s["score"] for s in scores.values())

    if total >= 85:
        grade = "A+"
    elif total >= 75:
        grade = "A"
    elif total >= 65:
        grade = "B+"
    elif total >= 55:
        grade = "B"
    elif total >= 45:
        grade = "C+"
    elif total >= 35:
        grade = "C"
    else:
        grade = "D"

    return {"total": total, "max": 100, "grade": grade}


def print_report(ad_headline: str, page_content: dict, scores: dict, total: dict) -> None:
    """Print a formatted message match report."""
    print("\n" + "=" * 60)
    print("MESSAGE MATCH ANALYSIS REPORT")
    print("=" * 60)
    print(f'Ad Headline: "{ad_headline}"')
    print(f'Page H1:     "{page_content.get("h1", "NOT FOUND")}"')
    print(f"\nMessage Match Score: {total['total']}/100 — Grade: {total['grade']}")
    print("=" * 60 + "\n")

    print("SCORE BREAKDOWN")
    print("-" * 50)
    for dimension, data in scores.items():
        label = dimension.replace("_", " ").title()
        max_pts = {"headline_alignment": 35, "subheadline": 15, "keyword_presence": 15, "offer_match": 20}.get(dimension, 15)
        bar_filled = int(data["score"] / max_pts * 20)
        bar = "#" * bar_filled + "-" * (20 - bar_filled)
        print(f"  {label:25s} [{bar}] {data['score']:>3}/{max_pts}")
        print(f"    Level: {data['level']}")
        print(f"    {data['details']}")
        print()

    # Recommendations
    print("RECOMMENDATIONS")
    print("-" * 50)
    if scores["headline_alignment"]["score"] < 25:
        print(f'  ! Align H1 with ad headline. Current H1 is not reinforcing the ad promise.')
        print(f'    Suggested H1: Use key phrases from "{ad_headline}"')
    if scores["subheadline"]["score"] < 10:
        print(f"  ! Add or improve sub-headline to expand on the ad's promise with specifics.")
    if scores["keyword_presence"]["score"] < 10:
        print(f"  ! Increase ad keyword usage in body copy (naturally, 2-4 mentions).")
    if scores["offer_match"]["score"] < 14:
        print(f"  ! Ensure the ad's offer/promotion is clearly visible on the landing page.")
    print()
    print("=" * 60)


def main():
    parser = argparse.ArgumentParser(
        description="Score message match between an ad and a landing page."
    )
    parser.add_argument("--ad-headline", required=True, help="The ad headline text")
    parser.add_argument("--ad-description", help="The ad description text (optional)")
    parser.add_argument("--url", help="Landing page URL to fetch and analyze")
    parser.add_argument("--page-h1", help="Landing page H1 text (alternative to URL)")
    parser.add_argument("--page-file", help="Path to local HTML file (alternative to URL)")
    parser.add_argument(
        "--output",
        choices=["text", "json"],
        default="text",
        help="Output format (default: text)",
    )

    args = parser.parse_args()

    # Get page content
    if args.url:
        page_content = fetch_page_content(args.url)
    elif args.page_file:
        if BeautifulSoup is None:
            print("Error: 'beautifulsoup4' required. Install: pip install beautifulsoup4")
            sys.exit(1)
        with open(args.page_file, "r", encoding="utf-8") as f:
            soup = BeautifulSoup(f.read(), "html.parser")
        h1_tag = soup.find("h1")
        page_content = {
            "h1": h1_tag.get_text(strip=True) if h1_tag else "",
            "sub_headline": "",
            "body_text": soup.get_text(separator=" ", strip=True)[:2000],
            "ctas": [],
            "h2s": [t.get_text(strip=True) for t in soup.find_all("h2")],
        }
    elif args.page_h1:
        page_content = {
            "h1": args.page_h1,
            "sub_headline": "",
            "body_text": "",
            "ctas": [],
            "h2s": [],
        }
    else:
        print("Error: Provide --url, --page-file, or --page-h1")
        sys.exit(1)

    # Score each dimension
    scores = {
        "headline_alignment": score_headline_alignment(args.ad_headline, page_content["h1"]),
        "subheadline": score_subheadline(args.ad_headline, page_content.get("sub_headline", "")),
        "keyword_presence": score_keyword_presence(
            args.ad_headline,
            page_content.get("body_text", ""),
            args.ad_description,
        ),
        "offer_match": score_offer_match(args.ad_headline, page_content, args.ad_description),
    }

    total = calculate_total_score(scores)

    if args.output == "json":
        print(json.dumps({
            "ad_headline": args.ad_headline,
            "page_h1": page_content.get("h1", ""),
            "scores": scores,
            "total": total,
        }, indent=2))
    else:
        print_report(args.ad_headline, page_content, scores, total)


if __name__ == "__main__":
    main()
