# /// script
# dependencies = ["python-flint"]
# ///
"""Certify the exact physical phase-family floor of the Haar envelope."""

import json
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx


def exact(value):
    value = Fraction(str(value))
    return arb(value.numerator) / value.denominator


def polynomial(value):
    return 3 * value**3 - value**2 + 17 * value - 3


def main():
    ctx.prec = 192
    lower = exact("0.17733632129767128")
    upper = exact("0.17733632129767131")
    root = lower.union(upper)
    value = -3 * root.log() + 8 * root / (1 - root)**2
    gravity = arb.pi() * arb(15).sqrt() / 2
    checks = {
        "lower_endpoint_negative": polynomial(lower) < 0,
        "upper_endpoint_positive": polynomial(upper) > 0,
        "root_inside_unit_interval": root > 0 and root < 1,
        "floor_above_7_28537149": value > exact("7.28537149"),
        "floor_above_gravitational_benchmark": value > gravity,
    }
    assert all(checks.values()), checks
    result = {
        "precision_bits": ctx.prec,
        "exact_lower_endpoint": "0.17733632129767128",
        "exact_upper_endpoint": "0.17733632129767131",
        "polynomial_at_lower": str(polynomial(lower)),
        "polynomial_at_upper": str(polynomial(upper)),
        "root_enclosure": str(root),
        "envelope_floor_enclosure": str(value),
        "gravitational_benchmark_enclosure": str(gravity),
        "floor_minus_gravity_enclosure": str(value - gravity),
        "checks": checks,
        "scope": "Lower bound on the positive-part Haar upper envelope; not an index lower bound.",
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
