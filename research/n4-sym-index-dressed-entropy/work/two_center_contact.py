# /// script
# dependencies = ["sympy"]
# ///
"""Exact finite checks for double-scalar-two-center-contact.md.

Run with: uv run research/n4-sym-index-dressed-entropy/work/two_center_contact.py
"""

import itertools
import json
import math
from pathlib import Path

import sympy as sp


def ordered_covariance_integral(size, x):
    """Integrate the determinant in ordered nonnegative Fourier times."""
    cp = 1 / (x * (x + sp.I))
    cm = 1 / (x * (x - sp.I))
    amplitude = 2 / (1 + x * x)
    result = 0
    for permutation in itertools.permutations(range(size)):
        sign = (-1) ** sum(
            permutation[i] > permutation[j]
            for i in range(size)
            for j in range(i + 1, size)
        )
        edge = [
            (min(i, j), max(i, j))
            for i, j in enumerate(permutation)
            if i != j
        ]
        for orientation in itertools.product((-1, 1), repeat=len(edge)):
            term = sign * amplitude ** (size - len(edge))
            term *= cp ** orientation.count(1) * cm ** orientation.count(-1)
            for cut in range(size - 1):
                active = [
                    direction
                    for (left, right), direction in zip(edge, orientation)
                    if left <= cut < right
                ]
                term /= (
                    size - cut - 1
                    + sp.Rational(len(active), 2)
                    - sp.I * x * sum(active) / 2
                )
            result += term
    return sp.factor(sp.together(math.factorial(size - 1) * result))


def main():
    x = sp.Symbol("x")
    conditional = []
    for size in range(1, 5):
        direct = ordered_covariance_integral(size, x)
        formula = sp.binomial(2 * size, size) / (
            sp.factorial(size) * sp.prod(x * x + j * j for j in range(1, size + 1))
        )
        assert sp.cancel(direct - formula) == 0
        conditional.append({"size": size, "formula": str(sp.factor(formula))})

    contact = []
    for size in range(1, 9):
        conditional_formula = sp.binomial(2 * size, size) / (
            sp.factorial(size) * sp.prod(x * x + j * j for j in range(1, size + 1))
        )
        integrand = x * x / (1 + x * x) * conditional_formula
        residue = sp.simplify(
            sp.I * sum(sp.residue(integrand, x, j * sp.I) for j in range(1, size + 1))
        )
        harmonic = (
            sp.binomial(2 * size, size) / sp.factorial(size) ** 3
            * sp.Rational(size, size + 1)
            * (
                sp.Rational(3 * size, 2 * (2 * size - 1))
                - sp.harmonic(2 * size - 1)
                + sp.harmonic(size - 1)
            )
        )
        assert sp.simplify(residue - harmonic) == 0
        contact.append({"size": size, "exact": str(residue)})

    result = {
        "conditional_symbolic_check": conditional,
        "contact_residue_check": contact,
        "asymptotic_constant": str(sp.Rational(3, 4) - sp.log(2)),
    }
    destination = Path(__file__).with_name("two-center-contact.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
