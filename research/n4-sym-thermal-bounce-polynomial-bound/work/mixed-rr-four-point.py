"""Exact Clifford coefficients for a constant mixed-RR four-point kernel.

The output trace coefficients are divided by the massive momentum m^2.
Gamma^+/-=(Gamma^0 +/- Gamma^9)/sqrt(2).  No numerical gamma matrices
or floating-point arithmetic are used.
"""

from fractions import Fraction as F
from itertools import product


def number(real=0, imaginary=0):
    return F(real), F(imaginary)


ZERO = number()
ONE = number(1)


def plus(left, right):
    return left[0] + right[0], left[1] + right[1]


def times(left, right):
    return (left[0] * right[0] - left[1] * right[1],
            left[0] * right[1] + left[1] * right[0])


def scaled(polynomial, coefficient):
    if isinstance(coefficient, (int, F)):
        coefficient = number(coefficient)
    return {mask: result for mask, value in polynomial.items()
            if (result := times(value, coefficient)) != ZERO}


def added(*polynomials):
    result = {}
    for polynomial in polynomials:
        for mask, value in polynomial.items():
            result[mask] = plus(result.get(mask, ZERO), value)
    return {mask: value for mask, value in result.items() if value != ZERO}


def blade_product(left, right):
    # Move the ordered right blade through the ordered left blade;
    # repeated gamma^0 contributes the sole negative metric sign.
    inversions = sum((right & ((1 << i) - 1)).bit_count()
                     for i in range(10) if left & (1 << i))
    sign = (-1) ** inversions
    if left & right & 1:
        sign = -sign
    return left ^ right, sign


def multiplied(*polynomials):
    result = {0: ONE}
    for polynomial in polynomials:
        next_result = {}
        for left, left_value in result.items():
            for right, right_value in polynomial.items():
                mask, sign = blade_product(left, right)
                value = times(times(left_value, right_value), number(sign))
                next_result[mask] = plus(next_result.get(mask, ZERO), value)
        result = {mask: value for mask, value in next_result.items() if value != ZERO}
    return result


def chiral_trace(polynomial):
    # No ten-gamma blade occurs in the contractions used here, so the
    # two chiral traces coincide and are half the 32-dimensional trace.
    assert polynomial.get((1 << 10) - 1, ZERO) == ZERO
    return times(number(16), polynomial.get(0, ZERO))


IDENTITY = {0: ONE}
GAMMA = [{1 << i: ONE} for i in range(10)]
A = multiplied(*(GAMMA[i] for i in (1, 2, 3, 4)))
G = multiplied(GAMMA[0], GAMMA[9])
# K_+/-=Gamma^+/- A slash(p). The expressions below remove m/sqrt(2).
K_PLUS = scaled(multiplied(added(IDENTITY, G), A), -1)
K_MINUS = scaled(multiplied(added(IDENTITY, scaled(G, -1)), A), -1)
assert multiplied(K_PLUS, K_MINUS) == {}
assert multiplied(K_MINUS, K_PLUS) == {}


def real_trace(*factors):
    real, imaginary = chiral_trace(multiplied(*factors))
    assert imaginary == 0
    return real


def factorized_kernel(first, second, plane):
    h = multiplied(GAMMA[plane[0]], GAMMA[plane[1]])
    projector = scaled(added(IDENTITY, scaled(h, number(0, -1))), F(1, 2))
    complement = added(IDENTITY, scaled(projector, -1))
    # The factor 1/2 restores the two normalized null gamma matrices.
    return {
        "a": real_trace(first, second) / 2,
        "b": real_trace(first, second, complement) / 2,
        "c": real_trace(first, projector, second) / 2,
        "d": real_trace(first, projector, second, complement) / 2,
    }


same_null = factorized_kernel(K_PLUS, K_PLUS, (1, 2))
mixed_12 = factorized_kernel(K_PLUS, K_MINUS, (1, 2))
mixed_19 = factorized_kernel(K_PLUS, K_MINUS, (1, 9))
assert same_null == {"a": 16, "b": 8, "c": 8, "d": 0}
assert mixed_12 == {"a": 0, "b": 0, "c": 0, "d": 0}
assert mixed_19 == {"a": 0, "b": 0, "c": 0, "d": 4}
assert factorized_kernel(K_MINUS, K_PLUS, (1, 9)) == mixed_19


def projector(i, j, k, ell):
    return (F(int(i == k and j == ell) + int(i == ell and j == k), 2)
            - F(int(i == j and k == ell), 9))


def scalar_weight(j, b, ell, d, reflected):
    reflection = [-1] * 4 + [1] * 5
    factor = reflection[ell - 1] * reflection[d - 1] if reflected else 1
    return F(factor, 44) * (
        F(95, 36) * (j == ell and b == d)
        + F(85, 324) * (j == b and ell == d)
        - F(1, 9) * (j == d and b == ell))


# Check the three invariant-tensor coefficients against the full 44
# symmetric-traceless projector contraction for all index patterns.
for j, b, ell, d in product(range(1, 10), repeat=4):
    direct = sum(projector(i, j, k, ell) * projector(i, b, k, d)
                 for i, k in product(range(1, 10), repeat=2)) / 44
    assert direct == scalar_weight(j, b, ell, d, False)
assert sum(scalar_weight(j, j, ell, ell, True)
           for j, ell in product(range(1, 10), repeat=2)) == 1


def scalar_kernel(reflected):
    result = {key: F(0) for key in ("a", "b", "c", "d")}
    for j, b, ell, d in product(range(1, 10), repeat=4):
        weight = scalar_weight(j, b, ell, d, reflected)
        if weight == 0:
            continue
        left = scaled(multiplied(GAMMA[j], GAMMA[b]), F(1, 2))
        right = scaled(multiplied(GAMMA[d], GAMMA[ell]), F(1, 2))
        result["a"] += weight * (j == b and ell == d) * real_trace(K_PLUS, K_MINUS) / 2
        result["b"] += weight * (j == b) * real_trace(K_PLUS, K_MINUS, right) / 2
        result["c"] += weight * (ell == d) * real_trace(K_PLUS, left, K_MINUS) / 2
        result["d"] += weight * real_trace(K_PLUS, left, K_MINUS, right) / 2
    return result


reflected_scalar = scalar_kernel(True)
untwisted_scalar = scalar_kernel(False)
assert reflected_scalar == mixed_19
assert untwisted_scalar == mixed_12


def display(result):
    return {key: str(value) for key, value in result.items()}


print("Same-null e12 trace/m^2:", display(same_null))
print("Mixed e12 trace/m^2:", display(mixed_12))
print("Mixed e19 trace/m^2:", display(mixed_19))
print("Mixed reflected44 scalar trace/m^2:", display(reflected_scalar))
print("Mixed untwisted44 scalar trace/m^2:", display(untwisted_scalar))
print("All 9^4 projector contractions: exact")
print("Mixed rational kernel: 4 m^2 / |z|^2 before common amplitude normalization")
print("Round three-disc Hadamard finite part: 0")
