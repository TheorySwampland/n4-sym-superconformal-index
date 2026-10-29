"""Exact certificate for one fixed global first/second-mode inequality.

Run with: uv run --with sympy python work/joint-mode-global-certificate.py

This expands rational polynomials and checks their Bernstein coefficients.
It contains no phase samples, parameter search, or floating-point arithmetic.
"""

import json
from functools import reduce
from pathlib import Path

import sympy as sp


def fraction(value):
    value = sp.cancel(value)
    return {"numerator": int(sp.numer(value)), "denominator": int(sp.denom(value))}


s, z = sp.symbols("s z")
A = sp.Rational(1947, 1000)
D = sp.Rational(4506, 1225)
h = sp.Rational(146, 1225)
C = sp.Rational(4, 25)
L = sp.Rational(7, 50)
R = sp.Rational(6, 25)
a = s * (A - D * s - A * s**2 / 2)
d = s * (4 * s - 4 * s**3 - 2 * h + h * s**2)

P = sp.Poly(sp.cancel((16 * d * (C - a / 2) - a**2) / s), s)
translated = sp.Poly(sp.expand(P.as_expr().subs(s, L + (R - L) * z)), z)
degree = translated.degree()
bernstein = [
    sp.factor(
        sum(
            translated.nth(k) * sp.binomial(j, k) / sp.binomial(degree, k)
            for k in range(j + 1)
        )
    )
    for j in range(degree + 1)
]
common = reduce(sp.ilcm, (value.q for value in bernstein))
numerators = [int(value * common) for value in bernstein]
assert degree == 6
assert all(value > sp.Rational(1, 50) for value in bernstein)

M = D + 4 - 4 * L**2
psi = sp.Rational(296, 1225)
d_middle = sp.Rational(3841, 24500)
tail = sp.Rational(96 * 46657, 35 * 46655**2)
H_main = sp.Rational(1088, 3375)
H_small = sp.Rational(1035, 10648)
gaussian = sp.Rational(243, 409600)
upper_main = C + sp.Rational(1, 16000) + H_main * sp.Rational(9, 5) + gaussian
upper_small = C + sp.Rational(1, 16000) + H_small * sp.Rational(9, 5) + gaussian

positive_margin = {
    "A_squared_minus_64_times_37_over_625": A**2 - sp.Rational(64 * 37, 625),
    "small_interval_a_over_s_positive": A - D * R - A * R**2 / 2,
    "small_interval_a_minus_4d_over_s_lower": (
        A + 8 * h - (D + 16) * L - (A / 2 + 4 * h) * L**2
    ),
    "small_interval_quadratic_gap": 16 * M / 25 - (A + 2 * h)**2,
    "middle_interval_d_over_s_lower": 4 * L - 4 * R**3 - 2 * h,
    "upper_real_coordinate_active_through_R": (
        sp.Rational(148, 1225)
        - (sp.Rational(49, 25) + sp.Rational(148, 1225)) * R**2
    ),
    "middle_scalar_v_squared_margin": (
        R**2 * (1 - R**2) - sp.Rational(23, 100)**2
    ),
    "middle_moment_gap_to_3_over_20": (
        sp.Rational(3, 20) - psi / 2 - psi**2 / (16 * d_middle)
    ),
    "large_scalar_a_minus_squared_minus_4B_squared": (
        sp.Rational(25, 49) - 4 * sp.Rational(148, 1225)
    ),
    "full_tail_gap_to_1_over_16000": sp.Rational(1, 16000) - tail,
    "exp_9_over_5_taylor6_minus_6": (
        sum(sp.Rational(9, 5)**k / sp.factorial(k) for k in range(7)) - 6
    ),
    "main_global_gap_to_741_over_1000": sp.Rational(741, 1000) - upper_main,
    "smaller_target_gap_to_337_over_1000": sp.Rational(337, 1000) - upper_small,
    "main_radial_cost_lower_above_gravity_upper": (
        H_main * sp.Rational(3, 2) - sp.Rational(352, 735)
    ),
}
assert all(value > 0 for value in positive_margin.values())

record = {
    "kind": "fixed_exact_rational_certificate",
    "transverse_radius": fraction(sp.Rational(1, 6)),
    "scalar_interval": [fraction(L), fraction(R)],
    "P_degree": degree,
    "P_coefficients_descending": [fraction(value) for value in P.all_coeffs()],
    "Bernstein_common_denominator": int(common),
    "Bernstein_integer_numerator": numerators,
    "Bernstein_lower_bound": fraction(sp.Rational(1, 50)),
    "positive_margin": {name: fraction(value) for name, value in positive_margin.items()},
    "complete_tail_upper": fraction(tail),
    "main_global_rational_upper": fraction(upper_main),
    "smaller_target_global_rational_upper": fraction(upper_small),
}

destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(record, indent=2) + "\n")
print(f"Exact certificate saved to {destination}")
print("Seven Bernstein coefficients exceed 1/50; all fixed rational margins are positive.")
