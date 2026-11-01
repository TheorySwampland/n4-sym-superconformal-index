"""Exact Clifford polynomial for the 44/84 mixed NSNS RR-background block.

The scalar coefficients retain the common external normalization separately.
Run with uv run. No earlier four-point script is imported or rerun.
"""

from fractions import Fraction as F
from itertools import combinations
import json
import sys


def add(*terms):
    result = {}
    for term in terms:
        for mask, coefficient in term.items():
            result[mask] = result.get(mask, F(0)) + coefficient
    return {mask: coefficient for mask, coefficient in result.items() if coefficient}


def scale(term, coefficient):
    return {mask: coefficient * value for mask, value in term.items() if coefficient * value}


def blade_product(left, right):
    inversions = sum((right & ((1 << i) - 1)).bit_count()
                     for i in range(10) if left & (1 << i))
    sign = (-1) ** inversions
    if left & right & 1:
        sign = -sign
    return left ^ right, sign


def multiply(*terms):
    result = {0: F(1)}
    for term in terms:
        next_result = {}
        for left, lc in result.items():
            for right, rc in term.items():
                mask, sign = blade_product(left, right)
                next_result[mask] = next_result.get(mask, F(0)) + sign * lc * rc
        result = {mask: value for mask, value in next_result.items() if value}
    return result


def reverse(term):
    return {mask: (-1) ** (mask.bit_count() * (mask.bit_count() - 1) // 2) * value
            for mask, value in term.items()}


def trace(*terms):
    result = multiply(*terms)
    assert not result.get(1023, 0), "Keep the chiral ten-form trace if it occurs."
    return 16 * result.get(0, 0)


gamma = [{1 << i: F(1)} for i in range(10)]
four = multiply(*(gamma[i] for i in (1, 2, 3, 4)))
null_plus = add(gamma[0], gamma[9])
null_minus = add(gamma[0], scale(gamma[9], -1))
flux_kind = sys.argv[1] if len(sys.argv) > 1 else "mixed"
null_weight = F(1, 2)
if flux_kind == "full":
    null_plus = null_minus = gamma[0]
    null_weight = F(1)
elif flux_kind == "same":
    null_minus = null_plus
elif flux_kind == "reverse":
    null_plus, null_minus = null_minus, null_plus
k_plus = [multiply(null_plus, four, gamma[i]) for i in range(10)]
k_minus = [multiply(null_minus, four, gamma[i]) for i in range(10)]
flux_minus = multiply(null_minus, four)
reflection = [0] + [-1] * 4 + [1] * 5


def mixed_chiral(j, triple):
    a, b, c = triple
    three = multiply(gamma[a], gamma[b], gamma[c])
    contractions = add(
        scale(multiply(gamma[b], gamma[c]), int(j == a)),
        scale(multiply(gamma[a], gamma[c]), -int(j == b)),
        scale(multiply(gamma[a], gamma[b]), int(j == c)),
    )
    # The current OPE at the ket puts the ket gamma on the right of
    # the bra three-form matrix. Reversing this order changes the
    # overlap-dependent relative sign, not merely an overall phase.
    return [scale(multiply(three, gamma[j]), F(1, 4)),
            scale(contractions, F(1, 2))]


coefficients = [[F(0), F(0)], [F(0), F(0)]]
for triple in combinations(range(1, 10), 3):
    triple_sign = reflection[triple[0]] * reflection[triple[1]] * reflection[triple[2]]
    chiral = {j: mixed_chiral(j, triple) for j in range(1, 10)}
    rev = {j: [reverse(value) for value in chiral[j]] for j in range(1, 10)}
    for i in range(1, 10):
        for j in range(1, 10):
            for a in range(2):
                for b in range(2):
                    # The raised RR polarization is Gamma_i^T t_F Gamma_k.
                    # The resulting trace has Gamma_k AFTER the reversed
                    # right spin polynomial. It cannot be moved through it.
                    value = F(reflection[i] * reflection[j], 2) * (
                        trace(k_plus[i], chiral[j][a], flux_minus, rev[j][b], gamma[i])
                        + trace(k_plus[i], chiral[j][a], flux_minus, rev[i][b], gamma[j]))
                    value -= F(1, 9) * trace(
                        k_plus[i], chiral[i][a], flux_minus, rev[j][b], gamma[j])
                    # Gamma^+/- each carries 1/sqrt(2).
                    coefficients[a][b] += triple_sign * null_weight * value

expected = {"mixed": F(2464), "reverse": F(2464),
            "same": F(1232), "full": F(3696)}[flux_kind]
assert coefficients == [[expected, expected], [expected, expected]]

print(json.dumps({
    "flux_kind": flux_kind,
    "polynomial_before_external_scalar_norm_and_2_over_alpha_prime":
        [[str(value) for value in row] for row in coefficients],
    "external_scalar_norm": "1/sqrt(44*84)",
    "relative_derivative_factor": "2/alpha_prime = m^2/2",
    "worldsheet_prefactor_44_at_zero_84_at_infinity": "abs(1-z)^2/abs(z)^2",
}, indent=2))
