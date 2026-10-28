# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Finite Arb checks for the full-source Laplace bounds; no rank integral."""

import argparse
import json
from fractions import Fraction
from pathlib import Path

from flint import acb, arb, ctx


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    ctx.prec = 192
    pi = arb.pi()
    beta = pi / arb(15).sqrt()
    scalar = acb(0, 2 * pi / 5).exp()
    angular = acb(-beta, -pi / 5).exp()
    electric = angular * scalar**2

    def letter(mode):
        return 1 - (1 - scalar**mode) * (1 - electric**mode) ** 2 / (
            1 - angular**mode
        ) ** 2

    energy = [(letter(mode) - 1).real for mode in (1, 2, 3)]
    a = energy[0]
    b = -energy[1] / 2
    regular_first = letter(1) - scalar
    v2 = a / 2 + a**2 / (16 * b)
    trial = arb(9) / 16 * energy[0] + arb(9) / 200 * energy[1]
    trial += arb(1) / 1200 * energy[2]
    target = 3 * beta / 2
    rational_cap = Fraction(342, 125) / 2
    rational_cap += Fraction(342, 125) ** 2 / (16 * Fraction(123, 100))

    assert a > 0 and a < arb(342) / 125
    assert b > arb(123) / 100 and a < 4 * b
    assert rational_cap == Fraction(44802, 25625)
    assert Fraction(7, 4) - rational_cap == Fraction(167, 102500)
    assert v2 < arb(7) / 4
    assert trial > arb(7) / 5
    assert target < arb(5) / 4

    result = {
        "precision_bits": ctx.prec,
        "first_regular_coupling": str(regular_first),
        "first_energy": str(a),
        "second_penalty": str(b),
        "two_moment_upper": str(v2),
        "rational_upper": str(rational_cap),
        "rational_gap_to_7_over_4": str(Fraction(7, 4) - rational_cap),
        "degree_three_trial": str(trial),
        "target_pressure": str(target),
        "status": "PASS",
        "scope": "Constant enclosures only; all-mode analytic input is inherited.",
    }
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
