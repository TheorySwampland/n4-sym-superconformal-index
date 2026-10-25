"""Exact rational certificate for the rank-two projected HS generating function."""

from fractions import Fraction as F
import json
from pathlib import Path

import sympy as sp


def multiply(left, right):
    return (
        left[0] * right[0] - left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
    )


def modulus_squared(value):
    return value[0] ** 2 + value[1] ** 2


def finite_hs(n, degree, p):
    half, parity = divmod(degree, 2)
    maximum = n + 2 * half + parity + 1
    power = [(F(1), F(0))]
    for _ in range(maximum):
        power.append(multiply(power[-1], p))
    one_minus_p = (1 - p[0], -p[1])
    one_minus_p2 = (1 - power[2][0], -power[2][1])
    phi_squared = modulus_squared(one_minus_p) * modulus_squared(one_minus_p2)
    denominator = modulus_squared(one_minus_p) * phi_squared
    total = F(0)
    for a in range(half + 1):
        for b in range(n + half + 1):
            first = power[abs(b - a)]
            second = power[a + b + parity + 1]
            total += modulus_squared((first[0] - second[0], first[1] - second[1]))
    return total / denominator


def main():
    p, q, z = sp.symbols("p q z")
    w = p * q
    phi_squared = (1 - p) * (1 - p**2) * (1 - q) * (1 - q**2)
    row_sum = 1 / (1 - z) - p / (1 - z * p) - q / (1 - z * q) + w / (1 - z * w)
    row_closed = (
        (1 - p) * (1 - q) * (1 - w * z**2)
        / ((1 - z) * (1 - p * z) * (1 - q * z) * (1 - w * z))
    )
    assert sp.cancel(row_sum - row_closed) == 0
    defect_before = row_sum / (
        (1 - p) * (1 - q) * phi_squared * (1 - w) * (1 - z**2 * w)
    )
    defect_after = 1 / (
        phi_squared * (1 - w) * (1 - z) * (1 - p * z)
        * (1 - q * z) * (1 - w * z)
    )
    assert sp.cancel(defect_before - defect_after) == 0
    bessel = (1 + w * z) / (
        phi_squared * (1 - z) * (1 - z**2) * (1 - w)
        * (1 - p * z) * (1 - q * z)
    )
    assert sp.cancel(defect_after / bessel - (1 - z**2) / (1 - w**2 * z**2)) == 0

    actual_p = (F(9, 10), F(-1, 4))
    actual_w = sp.Rational(349, 400)
    actual_phi_squared = sp.Rational(1235429, 64000000)
    actual_bessel = (1 + actual_w * z) / (
        actual_phi_squared * (1 - z) * (1 - z**2) * (1 - actual_w)
        * (1 - sp.Rational(9, 5) * z + actual_w * z**2)
    )
    checked = []
    for n in [1, 2, 3]:
        generating = actual_bessel * (
            1 - actual_w ** (n + 1) * (1 - z**2) / (1 - actual_w**2 * z**2)
        )
        series = sp.Poly(sp.series(generating, z, 0, 7).removeO(), z)
        for degree in range(7):
            direct = finite_hs(n, degree, actual_p)
            symbolic = series.nth(degree)
            assert direct == F(int(symbolic.p), int(symbolic.q))
            checked.append(
                {"N": n, "reverse_degree": degree, "HS_squared": str(direct), "match": True}
            )
    assert sp.limit((1 - z**2) / (1 - w**2 * z**2), z, 1) == 0
    result = {
        "status": "all exact symbolic and rational assertions passed",
        "formal_identity": [
            "geometric row sum",
            "excluded-output defect",
            "relative defect factor",
        ],
        "rank_two_case": checked,
        "relative_defect": "|p|^(2*N+2)*(1-z^2)/(1-|p|^4*z^2)",
        "scope": (
            "Exact all-N rank-two formula plus general fixed-rank projection theorem; "
            "no inference about a joint macroscopic rank limit."
        ),
    }
    destination = Path(__file__).with_name("global-fredholm-degree-projection-40.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
