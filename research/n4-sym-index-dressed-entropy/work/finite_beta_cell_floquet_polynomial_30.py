# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact coefficient-space Floquet spectra for the colored cotangent cell.

Every assertion is algebraic. No root search or frequency sampling is used.
"""

import json
from pathlib import Path

import sympy as sp


z, theta, coupling, x, s, w, a = sp.symbols("z theta coupling x s w a")


def euler(expression):
    return z * sp.diff(expression, z)


def coefficient_pencil(A, B, n, k, lam=1, reduce=lambda expression: sp.expand(expression)):
    """Return L_theta and the Sylvester map H:(delta A,delta B)->delta(AB)."""
    length = n + k
    L_column, H_column = [], []
    for aa, bb in [(z**j, 0) for j in range(n)] + [(0, z**j) for j in range(k)]:
        H = aa * B + A * bb
        L = (
            euler(euler(H)) + 2 * theta * euler(H) + theta**2 * H
            - (length - lam * k) * ((euler(aa) + theta * aa) * B + euler(A) * bb)
            - (length + lam * n) * (aa * euler(B) + A * (euler(bb) + theta * bb))
        )
        L_column.append(sp.Matrix([reduce(sp.expand(L).coeff(z, j)) for j in range(length)]))
        H_column.append(sp.Matrix([reduce(sp.expand(H).coeff(z, j)) for j in range(length)]))
    return sp.Matrix.hstack(*L_column), sp.Matrix.hstack(*H_column)


def fold_frequency(expression):
    numerator, denominator = sp.fraction(sp.cancel(expression))
    folded = sp.rem(numerator, theta**2 - theta + s, theta)
    assert theta not in folded.free_symbols
    return sp.factor(folded / denominator)


# Entire grouped four-site homotopy; eliminate roots before computing spectra.
r = (2 * coupling + 3) / (2 * coupling - 3)
b = 2 * (9 - 4 * coupling**2) / (9 - 8 * coupling**2)
A = z**2 - 2 * z + b
B = z**2 - 2 * r * z + r**2 * b
L, H = coefficient_pencil(A, B, 2, 2, coupling)
four_char = sp.factor((x * H - L / 4).det(method="domain-ge") / H.det(method="domain-ge"))
four_char = fold_frequency(four_char)
four_char = sp.Poly(four_char, coupling)
assert all(power[0] % 2 == 0 for power, _ in four_char.terms())
four_char = sp.expand(sum(coefficient * (1 - w) ** (power[0] // 2)
                          for power, coefficient in four_char.terms()))

four_coefficient = [sp.factor(four_char.coeff(x, j)) for j in range(5)]
A0, A1, A2, A3, A4 = four_coefficient
assert A4 == 1
for coefficient in four_coefficient:
    assert all(value > 0 for value in sp.Poly(coefficient, s, w).coeffs())
hurwitz_two = sp.factor(A3 * A2 - A1)
hurwitz_three = sp.factor(A3 * A2 * A1 - A1**2 - A3**2 * A0)
assert all(value > 0 for value in sp.Poly(hurwitz_two, s, w).coeffs())
assert all(value > 0 for value in sp.Poly(hurwitz_three, s, w).coeffs())
# Universal acoustic slope, including both coupling endpoints.
assert sp.simplify((sp.diff(A0, s) / A1).subs(s, 0)) == 1


def algebraic_pencil(A, B, n, k, relation):
    reduce = lambda expression: sp.rem(sp.expand(expression), relation, a)
    L, H = coefficient_pencil(A, B, n, k, reduce=reduce)
    determinant_H = reduce(H.det(method="domain-ge"))
    inverse_H_determinant = sp.invert(determinant_H, relation, a)
    length = n + k
    characteristic = reduce((x * H - sp.Rational(4, length**2) * L).det(method="domain-ge"))
    characteristic = reduce(characteristic * inverse_H_determinant)
    return fold_frequency(characteristic)


# The unique five-site physical cell modulo common scaling.
relation_five = 49 * a**2 - 52
A = z**2 + a * z + 1
B = z**3 - sp.Rational(7, 2) * a * z**2 + 7 * z - sp.Rational(1029, 26) * a
five_char = algebraic_pencil(A, B, 2, 3, relation_five)
five_determinant = -five_char.subs(x, 0)
assert sp.simplify(five_determinant + 4 * s * (
    20736 * s**4 + 207360 * s**3 + 861408 * s**2 + 2749264 * s + 3105375
) / 791015625) == 0
five_optical = sp.factor(five_char.subs(s, 0) / x)
optical_coefficient = [sp.expand(five_optical).coeff(x, j) for j in range(5)]
c0, c1, c2, c3, c4 = optical_coefficient
assert c4 == 1 and min(c0, c1, c2, c3) > 0
assert c3 * c2 - c1 > 0
five_hurwitz_three = sp.factor(c3 * c2 * c1 - c1**2 - c3**2 * c0)
assert five_hurwitz_three == -sp.Rational(5629110361, 1601806640625)

# Both six-site physical cells. Their only algebraic parameter is a^2.
relation_six = 45 * a**4 - 84 * a**2 + 16
A = z**2 + a * z + 1
B = (z**4 - 3 * a * z**3 + (15 * a**2 - 8) * z**2 / 2
     + (-45 * a**3 + 54 * a) * z / 2 + (315 * a**2 - 378) / 2)
# Only the determinant is needed; avoiding a full degree-six characteristic
# expression keeps the retained calculation small.
reduce_six = lambda expression: sp.rem(sp.expand(expression), relation_six, a)
L, H = coefficient_pencil(A, B, 2, 4, reduce=reduce_six)
six_determinant = reduce_six(L.det(method="domain-ge"))
six_determinant = reduce_six(six_determinant * sp.invert(
    reduce_six(H.det(method="domain-ge")), relation_six, a)) / 9**6
six_determinant = fold_frequency(six_determinant)
six_numerator = sp.factor(six_determinant / s * 830376562500)
# Both roots a^2=(14 +/- 2 sqrt(29))/15 exceed 1/5.
assert 11**2 > 4 * 29
six_shifted = sp.Poly(sp.expand(six_numerator).subs(a**2, w + sp.Rational(1, 5)), s, w)
assert all(value > 0 for value in six_shifted.coeffs())

result = {
    "scope": "Exact frozen-cell Floquet algebra; not a physical stationary point or an entropy estimate.",
    "four_site": {
        "parameter": "s=theta*(1-theta), w=1-coupling^2",
        "characteristic_coefficient_in_ascending_x": [str(v) for v in four_coefficient],
        "second_hurwitz_minor": str(hurwitz_two),
        "third_hurwitz_minor": str(hurwitz_three),
        "all_displayed_polynomial_coefficients_positive": True,
        "acoustic_eigenvalue_derivative_for_J_over_pi_squared": "-1",
    },
    "five_site": {
        "determinant_J_over_pi_squared": str(five_determinant),
        "optical_characteristic_at_zero_frequency": str(five_optical),
        "third_hurwitz_minor": str(five_hurwitz_three),
        "right_half_plane_optical_eigenvalue_count": 2,
    },
    "six_site": {
        "parameter_relation": str(relation_six),
        "determinant_J_over_pi_squared": str(six_determinant),
        "determinant_divided_by_s_positive_for_both_cells": True,
    },
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
