#!/usr/bin/env python3
"""Exact genus-one bath bound for the actual high-degree exclusion.

All arithmetic in the asserted inequalities is rational. The complete
chiral denominator tail is bounded geometrically after degree 32.
"""

from fractions import Fraction
import json
from pathlib import Path


def main() -> None:
    radius = Fraction(19, 20)
    activity = Fraction(2)
    cutoff = 32
    chiral_ratio = activity * radius**17
    assert chiral_ratio < 1

    vector = activity**2 / 2 * (
        radius**2 / (1 - radius**2)
        + radius**100 / (1 - radius**100)
    )
    numerator = (
        3 * activity**2 * radius**68
        / (2 * (1 - radius**2) * (1 - radius**100))
    )
    denominator_head = 3 * sum(
        chiral_ratio**k
        / (k * (1 - radius**k) * (1 - radius**(50 * k)))
        for k in range(2, cutoff + 1)
    )
    denominator_tail = (
        3 * chiral_ratio**(cutoff + 1)
        / (
            (cutoff + 1)
            * (1 - radius**(cutoff + 1))
            * (1 - radius**(50 * (cutoff + 1)))
            * (1 - chiral_ratio)
        )
    )
    total = vector + numerator + denominator_head + denominator_tail
    assert total < 41

    log_gain = Fraction(2, 3) + Fraction(1, 40)
    assert log_gain == Fraction(83, 120)
    retained_degree = 72
    scalar_margin = retained_degree * log_gain - 44
    probe_margin = retained_degree * log_gain - 46
    assert scalar_margin == Fraction(29, 5)
    assert probe_margin == Fraction(19, 5)

    result = {
        "arithmetic": "exact rational",
        "nome_radius": "19/20",
        "activity_radius": "2",
        "chiral_ratio_decimal": float(chiral_ratio),
        "vector_genus_one_upper_decimal": float(vector),
        "chiral_numerator_upper_decimal": float(numerator),
        "chiral_denominator_head_cutoff": cutoff,
        "chiral_denominator_head_decimal": float(denominator_head),
        "chiral_denominator_tail_upper_decimal": float(denominator_tail),
        "complete_bath_upper_decimal": float(total),
        "complete_bath_certified_upper": "41",
        "log_activity_nome_gain_lower": "83/120",
        "native_nome_cutoff": "348 N^2",
        "removed_balanced_degree": "d >= 72 N^2",
        "scalar_removed_part_bound": "82 exp(64 - 29 N^2/5)",
        "unit_probe_removed_part_bound": "82 exp(64 - 19 N^2/5)",
        "all_assertions_passed": True,
    }
    path = Path(__file__).with_name("frozen-degree-certificate-45.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
