# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Outward certificate for the sharp gravitational chemical-scale threshold."""

from fractions import Fraction
import json
from pathlib import Path

from flint import arb, ctx


def exact(value: Fraction) -> arb:
    return arb(value.numerator) / value.denominator


def main() -> None:
    ctx.prec = 256
    spin_constant = 2 * arb(50).sqrt() / 17

    def polynomial(value: arb) -> arb:
        return (
            16 * value**4
            + 4 * spin_constant * value**3
            - 8 * value**2
            - 3 * spin_constant * value
            - 2
        )

    left, right = Fraction(1, 2), Fraction(1)
    for _ in range(160):
        middle = (left + right) / 2
        value = polynomial(exact(middle))
        if value < 0:
            left = middle
        elif value > 0:
            right = middle
        else:
            raise ArithmeticError("Insufficient precision for the root sign")

    left_value, right_value = polynomial(exact(left)), polynomial(exact(right))
    assert left_value < 0 < right_value
    root = exact(left).union(exact(right))
    minimum = (6 * root + spin_constant) / (
        (1 - root**2).sqrt() * (4 * root**2 - 1)
    )
    critical_scale = 2 * arb.pi() / minimum
    assert arb("1.05") < critical_scale < arb("1.07")

    electric = Fraction(1)
    spin_one, spin_two = Fraction(183, 37), Fraction(1, 5)
    core_A = 3 * electric**2 - (spin_one + spin_two) / 2
    core_P = electric**3 + spin_one * spin_two / 2
    assert core_A == Fraction(79, 185)
    assert core_P == Fraction(553, 370)
    assert core_P == (3 * electric + Fraction(1, 2)) * core_A
    dressing = Fraction(1, 100)
    charge = [electric + spin_two + 2 * dressing] * 3 + [spin_one - spin_two]
    assert charge == [Fraction(61, 50)] * 3 + [Fraction(878, 185)]
    dressed_cost = sum(charge[:3]) + charge[3] / 17
    assert dressed_cost == Fraction(2440, 629) + Fraction(3, 50)
    entropy = 2 * arb.pi() * exact(core_A).sqrt()
    cost = exact(dressed_cost)
    witness_gap = entropy - cost
    assert witness_gap > arb("0.16")

    document = {
        "status": "Passed outward scalar root and original-charge witness certificate",
        "precision_bits": 256,
        "bisections": 160,
        "spin_constant_exact": "2*sqrt(50)/17",
        "stationary_polynomial": "16*x^4+4*c*x^3-8*x^2-3*c*x-2",
        "derivative_factorization": "(4*x^2-1)*(16*x+3*c)",
        "unique_root_interval_exact": [str(left), str(right)],
        "left_polynomial_value": str(left_value),
        "right_polynomial_value": str(right_value),
        "root_enclosure": str(root),
        "minimum_cost_ratio_enclosure": str(minimum),
        "critical_scale_enclosure": str(critical_scale),
        "critical_scale_formula": "2*pi/minimum_cost_ratio",
        "core_exact": ["1", "1", "1", "183/37", "1/5"],
        "core_A_exact": "79/185",
        "core_P_exact": "553/370",
        "strict_positive_dressing_exact": ["1/100"] * 5,
        "original_index_charge_exact": ["61/50", "61/50", "61/50", "878/185"],
        "chemical_scale_for_witness": "1",
        "entropy_enclosure": str(entropy),
        "dressed_cost_exact": "2440/629+3/50",
        "positive_pressure_gap_enclosure": str(witness_gap),
        "positive_pressure_gap_clean_lower": "4/25",
        "scope": (
            "New gravitational comparison only. No index integral, phase cover, "
            "coefficient-window asymptotic, or conjecture conclusion is inferred."
        ),
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(document, indent=2) + "\n")
    print(f"critical scale: {critical_scale}")
    print(f"interior charge witness gap: {witness_gap}")
    print(f"saved {target.name}")


if __name__ == "__main__":
    main()
