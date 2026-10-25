#!/usr/bin/env python3
"""Exact new bath-pressure inequalities for the batch-44 mixed source.

The complete normalization, mode-sum, and Cauchy-radius bounds are inherited
from batch 42. This certificate does not rerun that angular certificate.
"""

from fractions import Fraction
import json
from pathlib import Path


def source_upper(radius: Fraction, mode: int) -> Fraction:
    r = radius**mode
    return (
        r / (1 + r)
        + 3 * (r**17 + r**34) / ((1 - r) * (1 - r**50))
        + r**50 / (1 - r**50)
    )


def main() -> None:
    radius = Fraction(19, 20)
    upper = {k: source_upper(radius, k) for k in (2, 3, 4)}
    assert upper[2] < Fraction(171, 25)
    assert upper[3] < Fraction(423, 200)
    assert upper[4] < 1
    pressure = (upper[2] - 1) / 2 + (upper[3] - 1) / 3
    rational_pressure = (Fraction(171, 25) - 1) / 2 + (
        Fraction(423, 200) - 1
    ) / 3
    assert rational_pressure == Fraction(79, 24)
    assert pressure < rational_pressure < Fraction(33, 10)
    scalar_margin = Fraction(348, 40) - Fraction(53, 10)
    probe_margin = scalar_margin - 2
    assert scalar_margin == Fraction(17, 5)
    assert probe_margin == Fraction(7, 5)
    result = {
        "arithmetic": "exact rational",
        "radius": "19/20",
        "new_mode_bound": {
            str(k): {"decimal": float(upper[k]), "certified": True}
            for k in upper
        },
        "bath_pressure_decimal": float(pressure),
        "bath_pressure_rational_upper": "79/24 < 33/10",
        "fixed_first_mode_assumption": "Re(g) <= 3",
        "mixed_pressure_upper": "53/10",
        "native_cutoff": "348 N^2",
        "scalar_quadratic_margin": str(scalar_margin),
        "unit_probe_quadratic_margin": str(probe_margin),
        "inherited_batch_42_bound": {
            "sum_positive_mode": "< 62",
            "normalization": "< exp(64)",
            "log_radius_ratio": "> 1/40",
            "geometric_factor": "< 41",
        },
        "all_assertions_passed": True,
    }
    destination = Path(__file__).with_name("frozen-first-mode-certificate-44.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
