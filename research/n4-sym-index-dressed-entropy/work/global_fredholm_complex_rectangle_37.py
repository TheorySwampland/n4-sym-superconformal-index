"""Exact scalar certificate for the complex Hall--Littlewood rectangle bound."""

from fractions import Fraction as F
import json
from pathlib import Path


def cmul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def norm2(a):
    return a[0] ** 2 + a[1] ** 2


def main():
    p = F(9, 10), -F(1, 4)
    s_upper = F(187, 200)
    assert norm2(p) == F(349, 400) < s_upper**2
    ell = F(4, 3)
    pk = F(1), F(0)
    phi = F(1), F(0)
    finite_phi_lower = F(9, 100)
    finite_checks = []
    spectral_checks = []
    cutoff = 64
    for k in range(1, cutoff + 1):
        pk = cmul(pk, p)
        one_minus = F(1) - pk[0], -pk[1]
        phi = cmul(phi, one_minus)
        assert norm2(phi) > finite_phi_lower**2
        finite_checks.append(float(norm2(phi)))
        if k <= 6:
            margin = ell ** (2 * k) - 9 * norm2(one_minus)
            assert margin > 0
            spectral_checks.append(float(margin))
    assert ell**7 > 6  # 3 |1-p^k| < 6 for every k >= 7.
    tail = s_upper ** (cutoff + 1) / (1 - s_upper)
    assert tail < 1
    tail_phi_lower_squared = norm2(phi) * (1 - tail) ** 2
    assert tail_phi_lower_squared > finite_phi_lower**2
    assert 1 / finite_phi_lower**2 < 128

    # r L / (1-s) < 1600/273 < exp(9/5).
    ratio_upper = F(2, 7) * ell / (1 - s_upper)
    assert ratio_upper == F(1600, 273)
    exponential_lower = F(1)
    term = F(1)
    for j in range(1, 12):
        term *= F(9, 5) / j
        exponential_lower += term
    assert exponential_lower > ratio_upper

    # log(s) <= -51/800; m >= 32N leaves -3m^2/400.
    assert (1 - norm2(p)) / 2 == F(51, 800)
    assert F(51, 800) - F(9, 5) / 32 == F(3, 400)
    assert F(3, 400) * 32**2 == F(192, 25)
    # log(3/2) < 5/12 < (3/400)(2*32+1).
    assert F(1, 2) - F(1, 2) ** 2 / 2 + F(1, 2) ** 3 / 3 == F(5, 12)
    assert F(5, 12) < F(3, 400) * 65
    # The low-aspect geometric factor is 4 sqrt(3)/7.
    assert F(48, 49) < 1

    result = {
        "status": "passed; all assertions use exact rational arithmetic",
        "nome_modulus_squared": "349/400",
        "nome_modulus_upper": "187/200",
        "spectral_upper": "4/3",
        "spectral_squared_margins_modes_1_to_6": spectral_checks,
        "phi_finite_minimum_squared": min(finite_checks),
        "phi_tail_lower_squared": float(tail_phi_lower_squared),
        "phi_uniform_lower": "9/100",
        "prefactor_upper": 128,
        "far_jet_threshold": "m >= 32 N",
        "far_jet_sum_upper": "384 exp(-192 N^2 / 25)",
        "low_jet_threshold": "1 <= m <= floor(N/2)",
        "low_jet_ratio_squared": "48/49",
        "scope": "Minimal physical monomials only; no complete-sector upper bound.",
    }
    destination = Path(__file__).with_name("global-fredholm-complex-rectangle-37.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
