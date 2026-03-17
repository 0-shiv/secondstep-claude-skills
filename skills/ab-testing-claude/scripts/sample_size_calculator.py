#!/usr/bin/env python3
"""
A/B Test Sample Size Calculator

Calculates required sample sizes for A/B tests comparing proportions or means.
Uses exact Z-score calculations via scipy.stats.

Usage:
    python sample_size_calculator.py --baseline 0.05 --mde 0.20 --alpha 0.05 --power 0.80 --daily-traffic 5000
    python sample_size_calculator.py --baseline 0.03 --mde 0.15 --alpha 0.05 --power 0.80 --variants 3
"""

import argparse
import math
import sys

try:
    from scipy import stats
    import numpy as np
except ImportError:
    print("Error: scipy and numpy are required. Install with: pip install scipy numpy")
    sys.exit(1)


def sample_size_proportions(
    p1: float,
    relative_mde: float,
    alpha: float = 0.05,
    power: float = 0.80,
    two_tailed: bool = True,
    variants: int = 2,
) -> dict:
    """
    Calculate required sample size per variant for a proportions test.

    Parameters
    ----------
    p1 : float
        Baseline conversion rate (e.g., 0.05 for 5%).
    relative_mde : float
        Minimum detectable effect as a relative change (e.g., 0.20 for 20% relative lift).
    alpha : float
        Significance level (default 0.05).
    power : float
        Statistical power (default 0.80).
    two_tailed : bool
        Whether to use a two-tailed test (default True).
    variants : int
        Total number of variants including control (default 2).

    Returns
    -------
    dict
        Dictionary with sample size details.
    """
    p2 = p1 * (1 + relative_mde)

    if p2 > 1.0:
        raise ValueError(
            f"Expected variant rate {p2:.4f} exceeds 1.0. "
            f"Baseline {p1:.4f} with {relative_mde:.0%} relative MDE is not valid."
        )

    # Apply Bonferroni correction for multiple variants
    comparisons = variants - 1
    corrected_alpha = alpha / comparisons if comparisons > 1 else alpha

    # Z-scores
    if two_tailed:
        z_alpha = stats.norm.ppf(1 - corrected_alpha / 2)
    else:
        z_alpha = stats.norm.ppf(1 - corrected_alpha)

    z_beta = stats.norm.ppf(power)

    # Sample size formula for two proportions
    numerator = (z_alpha + z_beta) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2))
    denominator = (p2 - p1) ** 2

    n_per_variant = math.ceil(numerator / denominator)
    n_total = n_per_variant * variants

    # Effect size (Cohen's h)
    cohens_h = 2 * math.asin(math.sqrt(p2)) - 2 * math.asin(math.sqrt(p1))

    return {
        "baseline_rate": p1,
        "variant_rate": p2,
        "absolute_mde": p2 - p1,
        "relative_mde": relative_mde,
        "alpha": alpha,
        "corrected_alpha": corrected_alpha,
        "power": power,
        "z_alpha": z_alpha,
        "z_beta": z_beta,
        "n_per_variant": n_per_variant,
        "n_total": n_total,
        "variants": variants,
        "cohens_h": abs(cohens_h),
        "two_tailed": two_tailed,
    }


def sample_size_means(
    sigma: float,
    delta: float,
    alpha: float = 0.05,
    power: float = 0.80,
    two_tailed: bool = True,
) -> dict:
    """
    Calculate required sample size per variant for a means test.

    Parameters
    ----------
    sigma : float
        Standard deviation of the metric.
    delta : float
        Minimum detectable difference in means.
    alpha : float
        Significance level.
    power : float
        Statistical power.
    two_tailed : bool
        Whether to use a two-tailed test.

    Returns
    -------
    dict
        Dictionary with sample size details.
    """
    if two_tailed:
        z_alpha = stats.norm.ppf(1 - alpha / 2)
    else:
        z_alpha = stats.norm.ppf(1 - alpha)

    z_beta = stats.norm.ppf(power)

    n_per_variant = math.ceil((z_alpha + z_beta) ** 2 * 2 * sigma**2 / delta**2)
    n_total = n_per_variant * 2

    cohens_d = delta / sigma

    return {
        "sigma": sigma,
        "delta": delta,
        "alpha": alpha,
        "power": power,
        "z_alpha": z_alpha,
        "z_beta": z_beta,
        "n_per_variant": n_per_variant,
        "n_total": n_total,
        "cohens_d": abs(cohens_d),
        "two_tailed": two_tailed,
    }


def sensitivity_table(
    p1: float,
    alpha: float = 0.05,
    power: float = 0.80,
    daily_traffic: int = None,
    variants: int = 2,
) -> list:
    """
    Generate a sensitivity table showing sample sizes for different MDE levels.
    """
    mde_levels = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.40, 0.50]
    results = []

    for mde in mde_levels:
        p2 = p1 * (1 + mde)
        if p2 > 1.0:
            continue

        try:
            result = sample_size_proportions(p1, mde, alpha, power, variants=variants)
            duration = None
            if daily_traffic and daily_traffic > 0:
                duration = math.ceil(result["n_total"] / daily_traffic)

            results.append(
                {
                    "relative_mde": mde,
                    "absolute_mde": p2 - p1,
                    "n_per_variant": result["n_per_variant"],
                    "n_total": result["n_total"],
                    "duration_days": duration,
                }
            )
        except ValueError:
            continue

    return results


def format_results(result: dict, daily_traffic: int = None) -> str:
    """Format sample size calculation results for display."""
    lines = []
    lines.append("=" * 60)
    lines.append("A/B TEST SAMPLE SIZE CALCULATION")
    lines.append("=" * 60)
    lines.append("")

    if "baseline_rate" in result:
        # Proportions test
        lines.append(f"  Baseline conversion rate:  {result['baseline_rate']:.4%}")
        lines.append(f"  Expected variant rate:     {result['variant_rate']:.4%}")
        lines.append(
            f"  Relative MDE:              {result['relative_mde']:.1%}"
        )
        lines.append(
            f"  Absolute MDE:              {result['absolute_mde']:.4%}"
        )
    else:
        # Means test
        lines.append(f"  Standard deviation:        {result['sigma']:.4f}")
        lines.append(f"  Minimum detectable diff:   {result['delta']:.4f}")

    lines.append(f"  Significance level:        {result['alpha']}")
    if "corrected_alpha" in result and result.get("variants", 2) > 2:
        lines.append(
            f"  Corrected alpha:           {result['corrected_alpha']:.4f} "
            f"(Bonferroni, {result['variants'] - 1} comparisons)"
        )
    lines.append(f"  Statistical power:         {result['power']}")
    lines.append(f"  Test type:                 {'Two-tailed' if result['two_tailed'] else 'One-tailed'}")
    lines.append("")
    lines.append("-" * 60)
    lines.append(f"  Required per variant:      {result['n_per_variant']:,}")
    lines.append(
        f"  Total required:            {result.get('n_total', result['n_per_variant'] * 2):,}"
    )

    if daily_traffic and daily_traffic > 0:
        n_total = result.get("n_total", result["n_per_variant"] * 2)
        duration = math.ceil(n_total / daily_traffic)
        lines.append(f"  Daily eligible traffic:    {daily_traffic:,}")
        lines.append(f"  Estimated duration:        {duration} days")
        if duration < 7:
            lines.append(f"  Recommended minimum:       7 days (weekly cycle)")
        elif duration > 42:
            lines.append(
                f"  WARNING: Duration exceeds 42 days. Consider increasing MDE or traffic."
            )
    lines.append("-" * 60)

    if "cohens_h" in result:
        h = result["cohens_h"]
        size = "small" if h < 0.3 else ("medium" if h < 0.5 else "large")
        lines.append(f"  Effect size (Cohen's h):   {h:.4f} ({size})")
    elif "cohens_d" in result:
        d = result["cohens_d"]
        size = "small" if d < 0.3 else ("medium" if d < 0.5 else "large")
        lines.append(f"  Effect size (Cohen's d):   {d:.4f} ({size})")

    lines.append("")
    return "\n".join(lines)


def format_sensitivity_table(table: list) -> str:
    """Format the sensitivity table for display."""
    lines = []
    lines.append("")
    lines.append("SENSITIVITY TABLE")
    lines.append("=" * 70)

    header = f"{'Rel MDE':>8} | {'Abs MDE':>8} | {'Per Variant':>12} | {'Total':>12}"
    if table and table[0].get("duration_days") is not None:
        header += f" | {'Duration':>10}"
    lines.append(header)
    lines.append("-" * 70)

    for row in table:
        line = (
            f"{row['relative_mde']:>7.0%} | "
            f"{row['absolute_mde']:>7.2%} | "
            f"{row['n_per_variant']:>11,} | "
            f"{row['n_total']:>11,}"
        )
        if row.get("duration_days") is not None:
            line += f" | {row['duration_days']:>8} days"
        lines.append(line)

    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="A/B Test Sample Size Calculator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic conversion rate test
  python sample_size_calculator.py --baseline 0.05 --mde 0.20

  # With traffic and duration estimate
  python sample_size_calculator.py --baseline 0.05 --mde 0.20 --daily-traffic 5000

  # Higher power, stricter significance
  python sample_size_calculator.py --baseline 0.03 --mde 0.15 --alpha 0.01 --power 0.90

  # Three variants (A/B/C test)
  python sample_size_calculator.py --baseline 0.05 --mde 0.20 --variants 3

  # Continuous metric (means test)
  python sample_size_calculator.py --type means --sigma 25.0 --delta 5.0
        """,
    )

    parser.add_argument(
        "--type",
        choices=["proportions", "means"],
        default="proportions",
        help="Type of test (default: proportions)",
    )
    parser.add_argument(
        "--baseline", type=float, help="Baseline conversion rate (for proportions test)"
    )
    parser.add_argument(
        "--mde",
        type=float,
        help="Minimum detectable effect as relative change (e.g., 0.20 for 20%%)",
    )
    parser.add_argument(
        "--alpha", type=float, default=0.05, help="Significance level (default: 0.05)"
    )
    parser.add_argument(
        "--power", type=float, default=0.80, help="Statistical power (default: 0.80)"
    )
    parser.add_argument(
        "--daily-traffic",
        type=int,
        default=None,
        help="Average daily eligible traffic (for duration estimate)",
    )
    parser.add_argument(
        "--variants",
        type=int,
        default=2,
        help="Total number of variants including control (default: 2)",
    )
    parser.add_argument(
        "--one-tailed",
        action="store_true",
        help="Use one-tailed test (default: two-tailed)",
    )
    parser.add_argument(
        "--sigma", type=float, help="Standard deviation (for means test)"
    )
    parser.add_argument(
        "--delta",
        type=float,
        help="Minimum detectable difference in means (for means test)",
    )

    args = parser.parse_args()

    if args.type == "proportions":
        if args.baseline is None or args.mde is None:
            parser.error("--baseline and --mde are required for proportions test")

        result = sample_size_proportions(
            p1=args.baseline,
            relative_mde=args.mde,
            alpha=args.alpha,
            power=args.power,
            two_tailed=not args.one_tailed,
            variants=args.variants,
        )

        print(format_results(result, args.daily_traffic))

        table = sensitivity_table(
            p1=args.baseline,
            alpha=args.alpha,
            power=args.power,
            daily_traffic=args.daily_traffic,
            variants=args.variants,
        )
        print(format_sensitivity_table(table))

    elif args.type == "means":
        if args.sigma is None or args.delta is None:
            parser.error("--sigma and --delta are required for means test")

        result = sample_size_means(
            sigma=args.sigma,
            delta=args.delta,
            alpha=args.alpha,
            power=args.power,
            two_tailed=not args.one_tailed,
        )

        print(format_results(result, args.daily_traffic))


if __name__ == "__main__":
    main()
