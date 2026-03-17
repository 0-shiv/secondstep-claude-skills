#!/usr/bin/env python3
"""
NAP Consistency Checker
Validates Name, Address, Phone consistency across a business website and directories.

Usage:
    python nap_checker.py --name "Joe's Plumbing LLC" \
                          --address "123 Main St Ste 100, Dallas, TX 75201" \
                          --phone "(214) 555-1234" \
                          --url "https://www.joesplumbing.com"

    Or as a library:
        from nap_checker import NAPChecker
        checker = NAPChecker("Joe's Plumbing LLC", "123 Main St Ste 100, Dallas, TX 75201", "(214) 555-1234")
        result = checker.check_website("https://www.joesplumbing.com")
"""

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from typing import Optional
from urllib.parse import urlparse

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("Required packages: pip install beautifulsoup4 requests lxml")
    print("Run: pip install -r requirements.txt")
    sys.exit(1)


# USPS standard abbreviations for address normalization
USPS_ABBREVIATIONS = {
    "street": "st",
    "avenue": "ave",
    "boulevard": "blvd",
    "drive": "dr",
    "lane": "ln",
    "road": "rd",
    "court": "ct",
    "place": "pl",
    "circle": "cir",
    "terrace": "ter",
    "trail": "trl",
    "parkway": "pkwy",
    "highway": "hwy",
    "suite": "ste",
    "apartment": "apt",
    "building": "bldg",
    "floor": "fl",
    "unit": "unit",
    "north": "n",
    "south": "s",
    "east": "e",
    "west": "w",
    "northeast": "ne",
    "northwest": "nw",
    "southeast": "se",
    "southwest": "sw",
}


@dataclass
class NAPMatch:
    """Result of comparing NAP data from a source against canonical NAP."""
    source: str
    status: str  # MATCH, MISMATCH, MISSING, DUPLICATE
    name_found: Optional[str] = None
    address_found: Optional[str] = None
    phone_found: Optional[str] = None
    name_match: bool = False
    address_match: bool = False
    phone_match: bool = False
    issues: list = field(default_factory=list)
    score_deduction: float = 0.0


def normalize_phone(phone: str) -> str:
    """Strip a phone number to digits only for comparison."""
    digits = re.sub(r"\D", "", phone)
    # Remove leading 1 for US numbers
    if len(digits) == 11 and digits.startswith("1"):
        digits = digits[1:]
    return digits


def normalize_address(address: str) -> str:
    """
    Normalize an address using USPS abbreviation standards.
    Lowercases, strips punctuation, and applies standard abbreviations.
    """
    addr = address.lower().strip()
    # Remove periods
    addr = addr.replace(".", "")
    # Remove commas
    addr = addr.replace(",", " ")
    # Remove hash/pound for suite numbers
    addr = addr.replace("#", "ste ")
    # Collapse multiple spaces
    addr = re.sub(r"\s+", " ", addr)
    # Apply USPS abbreviations
    words = addr.split()
    normalized = []
    for word in words:
        normalized.append(USPS_ABBREVIATIONS.get(word, word))
    return " ".join(normalized)


def normalize_name(name: str) -> str:
    """Normalize a business name for comparison."""
    n = name.lower().strip()
    # Remove common suffixes that are sometimes omitted
    # but keep them for exact match checking
    n = re.sub(r"\s+", " ", n)
    # Remove punctuation except apostrophes
    n = re.sub(r"[^\w\s']", "", n)
    return n


def fuzzy_match(a: str, b: str, threshold: float = 0.85) -> bool:
    """Simple character-level similarity check."""
    if not a or not b:
        return False
    a, b = a.lower(), b.lower()
    if a == b:
        return True
    # Calculate Jaccard similarity on character bigrams
    def bigrams(s):
        return set(s[i : i + 2] for i in range(len(s) - 1))
    a_bi, b_bi = bigrams(a), bigrams(b)
    if not a_bi or not b_bi:
        return a == b
    intersection = len(a_bi & b_bi)
    union = len(a_bi | b_bi)
    return (intersection / union) >= threshold


class NAPChecker:
    """
    Checks NAP consistency for a local business.

    Canonical NAP is the single source of truth (typically the GBP listing).
    All other sources are compared against it.
    """

    def __init__(self, name: str, address: str, phone: str):
        self.canonical_name = name
        self.canonical_address = address
        self.canonical_phone = phone
        self.normalized_name = normalize_name(name)
        self.normalized_address = normalize_address(address)
        self.normalized_phone = normalize_phone(phone)
        self.results: list[NAPMatch] = []
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        }

    def _fetch_page(self, url: str, timeout: int = 10) -> Optional[BeautifulSoup]:
        """Fetch and parse a web page."""
        try:
            resp = requests.get(url, headers=self.headers, timeout=timeout)
            resp.raise_for_status()
            return BeautifulSoup(resp.text, "lxml")
        except requests.RequestException as e:
            print(f"  [ERROR] Could not fetch {url}: {e}")
            return None

    def _extract_phones(self, soup: BeautifulSoup) -> list[str]:
        """Extract phone numbers from page content."""
        text = soup.get_text()
        # Match common US phone patterns
        patterns = [
            r"\(?\d{3}\)?[\s\-.]?\d{3}[\s\-.]?\d{4}",
        ]
        phones = []
        for pattern in patterns:
            phones.extend(re.findall(pattern, text))
        # Also check tel: links
        for a in soup.find_all("a", href=True):
            if a["href"].startswith("tel:"):
                phone = a["href"].replace("tel:", "").strip()
                phones.append(phone)
        return list(set(phones))

    def _extract_schema(self, soup: BeautifulSoup) -> list[dict]:
        """Extract LocalBusiness schema (JSON-LD) from page."""
        schemas = []
        for script in soup.find_all("script", type="application/ld+json"):
            try:
                data = json.loads(script.string)
                if isinstance(data, dict):
                    if "LocalBusiness" in data.get("@type", ""):
                        schemas.append(data)
                    # Check for subtypes
                    schema_type = data.get("@type", "")
                    if isinstance(schema_type, str) and schema_type not in (
                        "Organization",
                        "WebSite",
                        "WebPage",
                        "BreadcrumbList",
                    ):
                        if "address" in data or "telephone" in data:
                            schemas.append(data)
                elif isinstance(data, list):
                    for item in data:
                        if isinstance(item, dict) and (
                            "address" in item or "telephone" in item
                        ):
                            schemas.append(item)
            except (json.JSONDecodeError, TypeError):
                continue
        return schemas

    def check_website(self, url: str) -> NAPMatch:
        """Check NAP on a business website."""
        result = NAPMatch(source=f"Website ({url})")
        soup = self._fetch_page(url)
        if soup is None:
            result.status = "MISSING"
            result.issues.append("Could not access website")
            result.score_deduction = 3.0
            self.results.append(result)
            return result

        page_text = soup.get_text().lower()

        # Check name
        if self.normalized_name in normalize_name(page_text):
            result.name_match = True
            result.name_found = self.canonical_name
        else:
            result.issues.append(f"Business name not found on page")

        # Check address
        norm_page = normalize_address(page_text)
        if self.normalized_address in norm_page:
            result.address_match = True
            result.address_found = self.canonical_address
        else:
            # Try partial matching
            addr_parts = self.normalized_address.split()
            # Check if street number + street name appear
            if len(addr_parts) >= 2:
                street_key = f"{addr_parts[0]} {addr_parts[1]}"
                if street_key in norm_page:
                    result.address_match = True
                    result.address_found = "(partial match)"
                    result.issues.append("Address found but may have formatting differences")
                else:
                    result.issues.append("Address not found on page")

        # Check phone
        phones = self._extract_phones(soup)
        phone_matched = False
        for p in phones:
            if normalize_phone(p) == self.normalized_phone:
                phone_matched = True
                result.phone_found = p
                break
        result.phone_match = phone_matched
        if not phone_matched:
            if phones:
                result.issues.append(
                    f"Phone mismatch. Found: {', '.join(phones[:3])}. "
                    f"Expected: {self.canonical_phone}"
                )
            else:
                result.issues.append("No phone number found on page")

        # Check schema
        schemas = self._extract_schema(soup)
        if not schemas:
            result.issues.append("No LocalBusiness schema markup found")
        else:
            for schema in schemas:
                schema_phone = schema.get("telephone", "")
                if schema_phone and normalize_phone(schema_phone) != self.normalized_phone:
                    result.issues.append(
                        f"Schema phone mismatch: {schema_phone} vs {self.canonical_phone}"
                    )
                schema_name = schema.get("name", "")
                if schema_name and not fuzzy_match(
                    normalize_name(schema_name), self.normalized_name
                ):
                    result.issues.append(
                        f"Schema name mismatch: '{schema_name}' vs '{self.canonical_name}'"
                    )

        # Check for tel: link
        tel_links = soup.find_all("a", href=re.compile(r"^tel:"))
        if not tel_links:
            result.issues.append("No clickable tel: link found (accessibility issue)")

        # Determine overall status
        all_match = result.name_match and result.address_match and result.phone_match
        if all_match and not result.issues:
            result.status = "MATCH"
            result.score_deduction = 0
        elif all_match:
            result.status = "MATCH"
            result.score_deduction = 0.5  # minor issues
        else:
            result.status = "MISMATCH"
            mismatches = sum(
                1 for m in [result.name_match, result.address_match, result.phone_match] if not m
            )
            result.score_deduction = mismatches * 1.0

        self.results.append(result)
        return result

    def generate_report(self) -> str:
        """Generate a text report of all NAP checks."""
        lines = []
        lines.append(f"NAP CONSISTENCY REPORT: {self.canonical_name}")
        lines.append(f"{'=' * 50}")
        lines.append("")
        lines.append("CANONICAL NAP:")
        lines.append(f"  Name:    {self.canonical_name}")
        lines.append(f"  Address: {self.canonical_address}")
        lines.append(f"  Phone:   {self.canonical_phone}")
        lines.append("")

        total_deduction = 0.0
        for r in self.results:
            status_icon = {
                "MATCH": "[MATCH]    ",
                "MISMATCH": "[MISMATCH] ",
                "MISSING": "[MISSING]  ",
                "DUPLICATE": "[DUPLICATE]",
            }.get(r.status, "[UNKNOWN]  ")

            lines.append(f"  {status_icon} {r.source}")
            for issue in r.issues:
                lines.append(f"             - {issue}")
            total_deduction += r.score_deduction

        lines.append("")
        max_score = 20.0
        final_score = max(0, max_score - total_deduction)
        lines.append(f"NAP SCORE: {final_score}/{max_score}")
        lines.append("")

        # Priority fixes
        issues_by_severity = sorted(self.results, key=lambda x: -x.score_deduction)
        if any(r.issues for r in issues_by_severity):
            lines.append("PRIORITY FIXES:")
            fix_num = 1
            for r in issues_by_severity:
                for issue in r.issues:
                    severity = "Critical" if r.score_deduction >= 2 else (
                        "High" if r.score_deduction >= 1 else "Medium"
                    )
                    lines.append(f"  {fix_num}. [{severity}] {r.source}: {issue}")
                    fix_num += 1

        return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Check NAP consistency for a local business"
    )
    parser.add_argument("--name", required=True, help="Canonical business name")
    parser.add_argument("--address", required=True, help="Canonical full address")
    parser.add_argument("--phone", required=True, help="Canonical phone number")
    parser.add_argument("--url", help="Business website URL to check")
    parser.add_argument("--json", action="store_true", help="Output as JSON")

    args = parser.parse_args()

    checker = NAPChecker(args.name, args.address, args.phone)

    if args.url:
        print(f"Checking website: {args.url}")
        checker.check_website(args.url)

    if args.json:
        output = {
            "canonical": {
                "name": checker.canonical_name,
                "address": checker.canonical_address,
                "phone": checker.canonical_phone,
            },
            "results": [
                {
                    "source": r.source,
                    "status": r.status,
                    "name_match": r.name_match,
                    "address_match": r.address_match,
                    "phone_match": r.phone_match,
                    "issues": r.issues,
                    "score_deduction": r.score_deduction,
                }
                for r in checker.results
            ],
        }
        print(json.dumps(output, indent=2))
    else:
        print(checker.generate_report())


if __name__ == "__main__":
    main()
