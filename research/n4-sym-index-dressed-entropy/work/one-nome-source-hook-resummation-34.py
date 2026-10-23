"""Rational author certificate for the new three-hook source identities.

Run with uv run python <this-file>. No earlier certificate is imported or
executed. The infinite-nome contour and principal-part proof is in the note.
"""

from fractions import Fraction as F
from math import comb, factorial, prod
import json


def transpose(shape):
    return tuple(sum(part >= j for part in shape)
                 for j in range(1, max(shape, default=0) + 1))


def from_arm_leg(alpha, beta):
    return tuple(part + 3 for part in alpha) + transpose(beta)


def dimension_three(shape):
    a, b, c = shape
    return (a - b + 1) * (a - c + 2) * (b - c + 1) // 2


def determinant(matrix):
    matrix = [list(row) for row in matrix]
    result = F(1)
    size = len(matrix)
    for column in range(size):
        pivot = next((row for row in range(column, size)
                      if matrix[row][column] != 0), None)
        if pivot is None:
            return F(0)
        if pivot != column:
            matrix[pivot], matrix[column] = matrix[column], matrix[pivot]
            result = -result
        diagonal = matrix[column][column]
        result *= diagonal
        for row in range(column + 1, size):
            scale = matrix[row][column] / diagonal
            for index in range(column + 1, size):
                matrix[row][index] -= scale * matrix[column][index]
            matrix[row][column] = F(0)
    return result


def complete_zero_nome(n, x):
    if n < 0:
        return F(0)
    return sum((-1) ** j * comb(3, j) * comb(n - j + 2, 2)
               * x ** (n + j) for j in range(min(3, n) + 1))


def schur_zero_nome(shape, x):
    rows = len(shape)
    return determinant([[complete_zero_nome(shape[i] - i + j, x)
                         for j in range(rows)] for i in range(rows)])


factorization_checks = 0
for alpha, beta in [
    ((0, 0, 0), (0, 0, 0)),
    ((4, 2, 1), (3, 1, 0)),
    ((5, 5, 5), (4, 4, 4)),
    ((6, 3, 0), (3, 2, 0)),
]:
    shape = from_arm_leg(alpha, beta)
    assert sum(shape) == 9 + sum(alpha) + sum(beta)
    for x in [F(2, 7), F(-1, 5)]:
        predicted = ((x - x ** 2) ** 9 * x ** sum(alpha)
                     * (-x ** 2) ** sum(beta)
                     * dimension_three(alpha) * dimension_three(beta))
        assert schur_zero_nome(shape, x) == predicted
        factorization_checks += 1

# Coefficients of (1-U V)/[(1-U)^3(1-V)^3(1-W)].
for u in range(8):
    for v in range(8):
        rational_coefficient = (comb(u + 2, 2) * comb(v + 2, 2)
                                - comb(u + 1, 2) * comb(v + 1, 2))
        assert rational_coefficient == (u + 1) * (v + 1) * (u + v + 2) // 2


def hook_dimension(shape):
    conjugate = transpose(shape)
    hook_product = prod(shape[i] - j + conjugate[j] - i - 1
                        for i in range(len(shape)) for j in range(shape[i]))
    return F(factorial(sum(shape)), hook_product)


dimension_checks = 0
for a, b in [(0, 0), (1, 2), (3, 4), (9, 5)]:
    shape = (a + 3,) * 3 + (3,) * b
    degree = 3 * a + 3 * b + 9
    denominator = (prod(factorial(a + i) * factorial(b + i) for i in range(3))
                   * prod(a + b + i + j + 1 for i in range(3) for j in range(3)))
    assert hook_dimension(shape) == F(4 * factorial(degree), denominator)
    dimension_checks += 1


def exp_minus_bounds(value, order=100):
    value = F(value)
    total = sum((-value) ** k / factorial(k) for k in range(order + 1))
    error = value ** (order + 1) / factorial(order + 1)
    return total - error, total + error


def decimal_interval(lo, hi, digits=18):
    scale = 10 ** digits
    lower = lo.numerator * scale // lo.denominator
    upper = -((-hi.numerator * scale) // hi.denominator)

    def format_integer(value):
        sign = "-" if value < 0 else ""
        value = abs(value)
        return f"{sign}{value // scale}.{value % scale:0{digits}d}"

    return [format_integer(lower), format_integer(upper)]


theta = F(13, 10)
r_lo, r_hi = exp_minus_bounds(theta)
p_lo, p_hi = exp_minus_bounds(3 * theta / 51)
q_lo, q_hi = exp_minus_bounds(150 * theta / 51)
assert F(272, 1000) < r_lo < r_hi < F(273, 1000) < F(1, 3)
assert q_hi < F(219, 10000)
assert 10 * F(219, 10000) < 3 * F(272, 1000) ** 2
eta_v_lo = 10 * q_lo / (9 * r_hi ** 2)
eta_v_hi = 10 * q_hi / (9 * r_lo ** 2)
assert eta_v_hi < F(1, 3)
variation_lo = 3 * r_lo + 3 * r_lo ** 2
variation_hi = 3 * r_hi + 3 * r_hi ** 2
assert 1 < variation_lo
full_rate_lo = (3 * r_lo + 3 * r_lo ** 2 + (1 + p_lo) * q_lo) / (1 - q_lo)
full_rate_hi = (3 * r_hi + 3 * r_hi ** 2 + (1 + p_hi) * q_hi) / (1 - q_hi)
assert variation_hi < full_rate_lo

print(json.dumps({
    "zero_nome_factorization_checks": factorization_checks,
    "six_coordinate_generating_function_checks": 64,
    "frobenius_hook_dimension_checks": dimension_checks,
    "theta": "13/10",
    "arm_remainder_ratio_interval": decimal_interval(r_lo, r_hi),
    "leg_remainder_ratio_interval": decimal_interval(eta_v_lo, eta_v_hi),
    "both_remainder_ratios_below_one_third": True,
    "full_source_character_variation_lower_base_interval":
        decimal_interval(variation_lo, variation_hi),
    "variation_lower_base_above_one": True,
    "full_source_character_variation_exact_rate_interval":
        decimal_interval(full_rate_lo, full_rate_hi),
}, indent=2))
