"""Rational author certificate for the complete-source hook filtration.

Run with uv run python <this-file>. No earlier certificate is executed.
The all-shape argument is in the companion note; the finite Schur examples
use rational x,p and retain every nome term needed at the tested order.
"""

from fractions import Fraction as F
from itertools import permutations
from math import factorial
import json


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
assert r_hi < F(273, 1000)
assert p_hi < F(927, 1000)
assert q_hi < F(219, 10000)
assert q_hi < F(1, 3)


def eta(radius, p_abs, q_abs):
    return 6 * q_abs * (F(9, 2) * (radius + radius ** 2)
                        + (1 + p_abs) / 2)


eta_lo = eta(r_lo, p_lo, q_lo)
eta_hi = eta(r_hi, p_hi, q_hi)
coarse_eta = eta(F(273, 1000), F(927, 1000), F(219, 10000))
assert eta_hi < coarse_eta < F(1, 3)


def add(left, right):
    return [a + b for a, b in zip(left, right)]


def multiply(left, right):
    order = len(left) - 1
    return [sum(left[j] * right[k - j] for j in range(k + 1))
            for k in range(order + 1)]


def valuation(shape):
    result = 0
    for k in range(1, max(shape, default=0) + 1):
        arm = 4 * k - 1
        result += sum(max(part - arm, 0) for part in shape[arm:])
    return result


def schur_nome_series(shape, order, x=F(1, 5), p=F(1, 2)):
    """Jacobi--Trudi at the full virtual alphabet, modulo q^(order+1)."""
    rows = len(shape)
    max_degree = shape[0] + rows - 1
    zero = [F(0)] * (order + 1)
    one = [F(1)] + [F(0)] * order
    power = [zero]
    for m in range(1, max_degree + 1):
        base = 3 * x ** m - 3 * x ** (2 * m)
        value = [base] + [F(0)] * order
        for level in range(m, order + 1, m):
            value[level] = base + p ** m - 1
        power.append(value)

    complete = [one]
    for n in range(1, max_degree + 1):
        total = zero[:]
        for m in range(1, n + 1):
            total = add(total, multiply(power[m], complete[n - m]))
        complete.append([coefficient / n for coefficient in total])

    result = zero[:]
    for permutation in permutations(range(rows)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(rows) for j in range(i + 1, rows))
        product = one[:]
        for i, j in enumerate(permutation):
            index = shape[i] - i + j
            product = multiply(product, complete[index] if index >= 0 else zero)
        sign = -1 if inversions % 2 else 1
        result = add(result, [sign * coefficient for coefficient in product])
    return result


examples = []
for shape in [(4, 4, 4, 4), (6, 6, 6, 6), (5, 5, 5, 5, 5)]:
    order = valuation(shape)
    series = schur_nome_series(shape, order)
    assert all(coefficient == 0 for coefficient in series[:order])
    assert series[order] != 0
    examples.append({
        "shape": list(shape),
        "predicted_minimum_nome_order": order,
        "actual_first_nonzero_nome_order_at_rational_example": order,
        "first_coefficient": str(series[order]),
    })

print(json.dumps({
    "theta": "13/10",
    "auxiliary_nome_radius": "1/3",
    "eta_interval": decimal_interval(eta_lo, eta_hi),
    "coarse_rational_eta_upper": str(coarse_eta),
    "eta_less_than_one_third": True,
    "schur_specialization_example": {"x": "1/5", "p": "1/2"},
    "filtration_example": examples,
}, indent=2))
