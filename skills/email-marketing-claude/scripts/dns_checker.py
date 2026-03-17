#!/usr/bin/env python3
"""
DNS Checker for Email Authentication Records
Validates SPF, DKIM, and DMARC records for a given domain.

Usage:
    python3 dns_checker.py example.com
    python3 dns_checker.py example.com --dkim-selector k1
"""

import sys
import json
import argparse

try:
    import dns.resolver
    DNS_AVAILABLE = True
except ImportError:
    DNS_AVAILABLE = False


def check_spf(domain: str) -> dict:
    """Check SPF record for a domain."""
    result = {
        "record_found": False,
        "record": None,
        "valid": False,
        "policy": None,
        "includes": [],
        "lookup_count": 0,
        "issues": [],
        "score": 0
    }

    if not DNS_AVAILABLE:
        result["issues"].append("dnspython not installed. Run: pip3 install dnspython")
        return result

    try:
        answers = dns.resolver.resolve(domain, "TXT")
        spf_records = []

        for rdata in answers:
            txt = rdata.to_text().strip('"')
            if txt.startswith("v=spf1"):
                spf_records.append(txt)

        if len(spf_records) == 0:
            result["issues"].append("No SPF record found")
            result["score"] = 0
            return result

        if len(spf_records) > 1:
            result["issues"].append(f"Multiple SPF records found ({len(spf_records)}). Only one is allowed.")
            result["score"] = 0
            return result

        record = spf_records[0]
        result["record_found"] = True
        result["record"] = record

        # Parse includes
        parts = record.split()
        for part in parts:
            if part.startswith("include:"):
                result["includes"].append(part.replace("include:", ""))
                result["lookup_count"] += 1
            elif part.startswith("redirect="):
                result["includes"].append(part.replace("redirect=", ""))
                result["lookup_count"] += 1
            elif part.startswith("a:") or part.startswith("mx:"):
                result["lookup_count"] += 1

        # Check policy
        if record.endswith("-all"):
            result["policy"] = "hardfail (-all)"
            result["score"] = 100
        elif record.endswith("~all"):
            result["policy"] = "softfail (~all)"
            result["score"] = 80
        elif record.endswith("?all"):
            result["policy"] = "neutral (?all)"
            result["score"] = 50
            result["issues"].append("SPF policy is neutral (?all). Use ~all or -all.")
        elif record.endswith("+all"):
            result["policy"] = "pass (+all)"
            result["score"] = 0
            result["issues"].append("CRITICAL: SPF policy is +all. Anyone can send as your domain.")
        else:
            result["policy"] = "unknown"
            result["score"] = 30

        # Check lookup count
        if result["lookup_count"] > 10:
            result["issues"].append(f"SPF has {result['lookup_count']} DNS lookups (limit is 10).")
            result["score"] = min(result["score"], 30)
        elif result["lookup_count"] > 7:
            result["issues"].append(f"SPF has {result['lookup_count']} DNS lookups. Approaching the 10 limit.")

        result["valid"] = len(result["issues"]) == 0

    except dns.resolver.NXDOMAIN:
        result["issues"].append(f"Domain {domain} does not exist")
    except dns.resolver.NoAnswer:
        result["issues"].append("No TXT records found for domain")
    except Exception as e:
        result["issues"].append(f"Error checking SPF: {str(e)}")

    return result


def check_dkim(domain: str, selector: str = "default") -> dict:
    """Check DKIM record for a domain with a given selector."""
    result = {
        "record_found": False,
        "selector": selector,
        "record": None,
        "key_type": None,
        "issues": [],
        "score": 0
    }

    if not DNS_AVAILABLE:
        result["issues"].append("dnspython not installed. Run: pip3 install dnspython")
        return result

    dkim_domain = f"{selector}._domainkey.{domain}"

    try:
        answers = dns.resolver.resolve(dkim_domain, "TXT")
        for rdata in answers:
            txt = rdata.to_text().strip('"')
            if "v=DKIM1" in txt or "k=rsa" in txt:
                result["record_found"] = True
                result["record"] = txt[:100] + "..." if len(txt) > 100 else txt

                if "k=rsa" in txt:
                    result["key_type"] = "RSA"

                # Check key length (rough estimate from p= value length)
                if "p=" in txt:
                    p_value = txt.split("p=")[1].split(";")[0].strip()
                    key_len = len(p_value)
                    if key_len > 350:
                        result["score"] = 100
                        result["key_length_estimate"] = "2048-bit (good)"
                    elif key_len > 170:
                        result["score"] = 70
                        result["key_length_estimate"] = "1024-bit (upgrade recommended)"
                        result["issues"].append("DKIM key appears to be 1024-bit. Upgrade to 2048-bit.")
                    else:
                        result["score"] = 40
                        result["key_length_estimate"] = "512-bit or less (insecure)"
                        result["issues"].append("DKIM key is too short. Upgrade to 2048-bit immediately.")

                break

        if not result["record_found"]:
            result["issues"].append(f"No DKIM record found for selector '{selector}' at {dkim_domain}")
            result["score"] = 0

    except dns.resolver.NXDOMAIN:
        result["issues"].append(f"No DKIM record found at {dkim_domain}")
        result["score"] = 0
    except dns.resolver.NoAnswer:
        result["issues"].append(f"No TXT record at {dkim_domain}")
        result["score"] = 0
    except Exception as e:
        result["issues"].append(f"Error checking DKIM: {str(e)}")

    return result


def check_dmarc(domain: str) -> dict:
    """Check DMARC record for a domain."""
    result = {
        "record_found": False,
        "record": None,
        "policy": None,
        "rua": None,
        "ruf": None,
        "pct": 100,
        "issues": [],
        "score": 0
    }

    if not DNS_AVAILABLE:
        result["issues"].append("dnspython not installed. Run: pip3 install dnspython")
        return result

    dmarc_domain = f"_dmarc.{domain}"

    try:
        answers = dns.resolver.resolve(dmarc_domain, "TXT")
        for rdata in answers:
            txt = rdata.to_text().strip('"')
            if txt.startswith("v=DMARC1"):
                result["record_found"] = True
                result["record"] = txt

                # Parse policy
                parts = txt.split(";")
                for part in parts:
                    part = part.strip()
                    if part.startswith("p="):
                        result["policy"] = part.replace("p=", "")
                    elif part.startswith("rua="):
                        result["rua"] = part.replace("rua=", "")
                    elif part.startswith("ruf="):
                        result["ruf"] = part.replace("ruf=", "")
                    elif part.startswith("pct="):
                        try:
                            result["pct"] = int(part.replace("pct=", ""))
                        except ValueError:
                            pass

                # Score based on policy
                has_reporting = result["rua"] is not None
                if result["policy"] == "reject":
                    result["score"] = 100 if has_reporting else 90
                elif result["policy"] == "quarantine":
                    result["score"] = 80 if has_reporting else 70
                elif result["policy"] == "none":
                    result["score"] = 50 if has_reporting else 30
                    result["issues"].append("DMARC policy is 'none' — no enforcement. Plan to escalate to 'quarantine' then 'reject'.")
                else:
                    result["score"] = 20

                if not has_reporting:
                    result["issues"].append("No DMARC aggregate reporting (rua) configured. Add rua= to receive reports.")

                if result["pct"] < 100:
                    result["issues"].append(f"DMARC only applies to {result['pct']}% of emails. Increase to 100% when ready.")

                break

        if not result["record_found"]:
            result["issues"].append("No DMARC record found. Add a DMARC TXT record at _dmarc.{domain}")
            result["score"] = 0

    except dns.resolver.NXDOMAIN:
        result["issues"].append(f"No DMARC record found at {dmarc_domain}")
        result["score"] = 0
    except dns.resolver.NoAnswer:
        result["issues"].append(f"No TXT record at {dmarc_domain}")
        result["score"] = 0
    except Exception as e:
        result["issues"].append(f"Error checking DMARC: {str(e)}")

    return result


def calculate_deliverability_score(spf: dict, dkim: dict, dmarc: dict) -> dict:
    """Calculate overall deliverability authentication score."""
    auth_score = (
        spf["score"] * 0.33 +
        dkim["score"] * 0.33 +
        dmarc["score"] * 0.34
    )

    all_issues = spf["issues"] + dkim["issues"] + dmarc["issues"]

    grade = "A+" if auth_score >= 90 else \
            "A" if auth_score >= 80 else \
            "B" if auth_score >= 70 else \
            "C" if auth_score >= 60 else \
            "D" if auth_score >= 50 else \
            "F" if auth_score >= 40 else "Critical"

    return {
        "authentication_score": round(auth_score, 1),
        "grade": grade,
        "spf_score": spf["score"],
        "dkim_score": dkim["score"],
        "dmarc_score": dmarc["score"],
        "total_issues": len(all_issues),
        "issues": all_issues
    }


def main():
    parser = argparse.ArgumentParser(
        description="Check email authentication DNS records (SPF, DKIM, DMARC)"
    )
    parser.add_argument("domain", help="Domain to check (e.g., example.com)")
    parser.add_argument(
        "--dkim-selector", "-s",
        default="default",
        help="DKIM selector to check (default: 'default'). Common: k1 (Mailchimp), kl (Klaviyo), s1 (SendGrid)"
    )
    parser.add_argument(
        "--json", "-j",
        action="store_true",
        help="Output results as JSON"
    )

    args = parser.parse_args()
    domain = args.domain

    print(f"\n{'='*60}")
    print(f"  Email Authentication Check: {domain}")
    print(f"{'='*60}\n")

    # Run checks
    spf_result = check_spf(domain)
    dkim_result = check_dkim(domain, args.dkim_selector)
    dmarc_result = check_dmarc(domain)
    overall = calculate_deliverability_score(spf_result, dkim_result, dmarc_result)

    if args.json:
        output = {
            "domain": domain,
            "spf": spf_result,
            "dkim": dkim_result,
            "dmarc": dmarc_result,
            "overall": overall
        }
        print(json.dumps(output, indent=2))
        return

    # SPF
    spf_status = "PASS" if spf_result["record_found"] and not spf_result["issues"] else "FAIL"
    print(f"SPF:   [{spf_status}] Score: {spf_result['score']}/100")
    if spf_result["record"]:
        print(f"       Record: {spf_result['record']}")
        print(f"       Policy: {spf_result['policy']}")
        print(f"       DNS Lookups: {spf_result['lookup_count']}/10")
    for issue in spf_result["issues"]:
        print(f"       [!] {issue}")
    print()

    # DKIM
    dkim_status = "PASS" if dkim_result["record_found"] and not dkim_result["issues"] else "FAIL"
    print(f"DKIM:  [{dkim_status}] Score: {dkim_result['score']}/100")
    print(f"       Selector: {dkim_result['selector']}")
    if dkim_result["record"]:
        print(f"       Record: {dkim_result['record']}")
        if "key_length_estimate" in dkim_result:
            print(f"       Key: {dkim_result['key_length_estimate']}")
    for issue in dkim_result["issues"]:
        print(f"       [!] {issue}")
    print()

    # DMARC
    dmarc_status = "PASS" if dmarc_result["record_found"] and not dmarc_result["issues"] else "FAIL"
    print(f"DMARC: [{dmarc_status}] Score: {dmarc_result['score']}/100")
    if dmarc_result["record"]:
        print(f"       Record: {dmarc_result['record']}")
        print(f"       Policy: {dmarc_result['policy']}")
        if dmarc_result["rua"]:
            print(f"       Reports: {dmarc_result['rua']}")
    for issue in dmarc_result["issues"]:
        print(f"       [!] {issue}")
    print()

    # Overall
    print(f"{'='*60}")
    print(f"  Authentication Score: {overall['authentication_score']}/100 (Grade: {overall['grade']})")
    print(f"  Issues Found: {overall['total_issues']}")
    print(f"{'='*60}\n")

    if overall["total_issues"] > 0:
        print("All Issues:")
        for i, issue in enumerate(overall["issues"], 1):
            print(f"  {i}. {issue}")
        print()


if __name__ == "__main__":
    if not DNS_AVAILABLE:
        print("WARNING: dnspython package not installed.")
        print("Install with: pip3 install dnspython")
        print("Running with limited functionality.\n")
    main()
