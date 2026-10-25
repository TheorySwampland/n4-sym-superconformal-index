"""Exact finite-rank check of the first-surplus Hall--Littlewood identity.

The contour side expands the complete residual exponential before integration.
The symmetric-function side uses the defining finite-variable symmetrization,
interpolates in the power-sum basis, and evaluates the stable bilinear form.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import permutations
import json
from math import comb, factorial
from pathlib import Path
from random import Random


def partitions(n, maximum=None):
    if n == 0:
        yield ()
        return
    maximum = n if maximum is None else min(maximum, n)
    for first in range(maximum, 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def invert(matrix):
    n = len(matrix)
    rows = [
        list(map(F, row)) + [F(i == j) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for j in range(n):
        pivot = next((i for i in range(j, n) if rows[i][j]), None)
        if pivot is None:
            raise ValueError("Singular interpolation matrix")
        rows[j], rows[pivot] = rows[pivot], rows[j]
        value = rows[j][j]
        rows[j] = [a / value for a in rows[j]]
        for i in range(n):
            if i != j:
                value = rows[i][j]
                rows[i] = [a - value * b for a, b in zip(rows[i], rows[j])]
    return [row[n:] for row in rows]


def power_value(part, point):
    result = F(1)
    for k in part:
        result *= sum(x**k for x in point)
    return result


@cache
def interpolation(degree):
    basis = tuple(partitions(degree))
    random = Random(38000 + degree)
    while True:
        points = tuple(
            tuple(map(F, random.sample(range(1, 41), degree)))
            for _ in basis
        )
        matrix = [[power_value(part, point) for part in basis] for point in points]
        try:
            inverse = invert(matrix)
            return basis, points, inverse
        except ValueError:
            pass


def hl_value(shape, p, point):
    padded = shape + (0,) * (len(point) - len(shape))
    normalization = F(1)
    for multiplicity in Counter(padded).values():
        for j in range(1, multiplicity + 1):
            normalization *= (1 - p**j) / (1 - p)
    total = F(0)
    for permuted in permutations(point):
        value = F(1)
        for x, exponent in zip(permuted, padded):
            value *= x**exponent
        for i in range(len(point)):
            for j in range(i + 1, len(point)):
                value *= (permuted[i] - p * permuted[j]) / (
                    permuted[i] - permuted[j]
                )
        total += value
    return total / normalization


@cache
def hl_power(shape, p):
    degree = sum(shape)
    if not degree:
        return {(): F(1)}
    basis, points, inverse = interpolation(degree)
    values = [hl_value(shape, p, point) for point in points]
    answer = {
        part: sum(weight * value for weight, value in zip(row, values))
        for part, row in zip(basis, inverse)
    }
    extra = tuple(map(F, range(43, 43 + degree)))
    assert sum(c * power_value(part, extra) for part, c in answer.items()) == (
        hl_value(shape, p, extra)
    )
    return answer


def pairing(left, right, p):
    assert sum(left) == sum(right)
    answer = F(0)
    for part, a in hl_power(left, p).items():
        b = hl_power(right, p)[part]
        norm = F(1)
        for k, multiplicity in Counter(part).items():
            norm *= k**multiplicity * factorial(multiplicity)
        for k in part:
            norm /= 1 - p**k
        answer += a * b * 3 ** len(part) * norm
    return answer


def add_term(poly, exponent, value):
    if value:
        poly[exponent] = poly.get(exponent, F(0)) + value
        if not poly[exponent]:
            del poly[exponent]


def polynomial_product(left, right):
    answer = {}
    for a, av in left.items():
        for b, bv in right.items():
            add_term(answer, tuple(x + y for x, y in zip(a, b)), av * bv)
    return answer


def source_exponential(m, degree, p):
    zero = (0,) * (2 * m)
    logarithm = [{} for _ in range(degree + 1)]
    for k in range(1, degree + 1):
        for j in range(1, degree // k + 1):
            scalar = F(comb(j + 2, 2))
            if j >= 3:
                scalar -= p ** (-k) * comb(j - 1, 2)
            scalar *= (1 - p**k) / k
            for first_species, second_species, sign in [
                (0, 0, -1),
                (1, 1, -1),
                (0, 1, 1),
                (1, 0, 1),
            ]:
                for a in range(m):
                    for b in range(m):
                        exponent = list(zero)
                        exponent[first_species * m + a] += k
                        exponent[second_species * m + b] -= k
                        add_term(logarithm[j * k], tuple(exponent), sign * scalar)
    exponential = [{zero: F(1)}]
    for n in range(1, degree + 1):
        row = {}
        for k in range(1, n + 1):
            for exponent, value in polynomial_product(
                logarithm[k], exponential[n - k]
            ).items():
                add_term(row, exponent, value * F(k, n))
        exponential.append(row)
    return exponential[degree]


def haar_weight_moment(exponents, p):
    if sum(exponents):
        return F(0)
    if len(exponents) == 1:
        return 1 / (1 - p)
    assert len(exponents) == 2
    n = abs(exponents[0])
    if n == 0:
        return 1 / ((1 - p) * (1 - p**2))
    return -p ** (n - 1) / (2 * (1 - p**2))


def direct_coefficient(m, n, p):
    degree = m * n + 1
    source = source_exponential(m, degree, p)
    beta = (1 - p) * (1 - 1 / p)
    answer = F(0)
    for exponent, value in source.items():
        # The remaining baseline reverse kernel can have central degree 0 or 1.
        shifts = [((0,) * (2 * m), F(1))]
        for a in range(m):
            for b in range(m):
                shift = [0] * (2 * m)
                shift[a] -= 1
                shift[m + b] += 1
                shifts.append((tuple(shift), beta))
        for shift, baseline in shifts:
            u = tuple(exponent[i] + shift[i] - n for i in range(m))
            v = tuple(exponent[m + i] + shift[m + i] + n for i in range(m))
            answer += (
                value
                * baseline
                * haar_weight_moment(u, p)
                * haar_weight_moment(v, p)
            )
    return p ** (m * m) * answer


def hl_coefficient(m, n, p):
    s_shape = tuple(i for i in (n,) * (m - 1) + (n - 1,) if i)
    t_shape = (n + 1,) + (n,) * (m - 1)
    l_shape = (n,) * m + (1,)
    kappa = F(1) if n >= 2 else 1 / (1 - p)
    pieri = F(1) if n >= 2 else (1 - p ** (m + 1)) / (1 - p)
    return p ** (m * m) * (
        6 * (1 - p) * kappa**2 * pairing(s_shape, s_shape, p)
        + (p - 1 / p) * pairing(t_shape, t_shape, p)
        - 2 * (1 - p) * pieri * pairing(l_shape, t_shape, p)
    )


def main():
    case = []
    for p in [F(1, 3), F(2, 5)]:
        for m, n in [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2)]:
            direct = direct_coefficient(m, n, p)
            projected = hl_coefficient(m, n, p)
            assert direct == projected, (m, n, p, direct, projected)
            case.append(
                {
                    "m": m,
                    "N": n,
                    "p": str(p),
                    "degree": m * n + 1,
                    "coefficient": str(direct),
                    "match": True,
                }
            )
    assert 31 * F(400, 9) ** 2 < 2**16
    assert F(1) + F(100, 93) < 3
    assert F(87, 32) < F(11, 4)
    assert F(11, 4) ** 2 < 8
    assert -F(51, 800) + F(9, 5) / 32 == -F(3, 400)
    result = {
        "status": "all exact rational assertions passed",
        "finite_identity_case": case,
        "uniform_coefficient_constant": 2**16,
        "uniform_coefficient_base": "800/39",
        "far_sector_threshold": "m >= 32*N",
        "summed_first_surplus_tail_bound": "3*2^19*exp(-192*N^2/25)",
        "scope": "First surplus coefficient only; no complete-sector bound.",
    }
    destination = Path(__file__).with_name("global-fredholm-first-surplus-38.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
