"""Exact reflected 84-by-84 scalar mixed-RR four-point contraction.

Uses ordered three-form basis states and real rational Clifford algebra.
The earlier 44 calculation is not imported or rerun.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


def blade_product(left, right):
    inversions = sum((right & ((1 << i) - 1)).bit_count()
                     for i in range(10) if left & (1 << i))
    sign = (-1) ** inversions
    if left & right & 1:
        sign = -sign
    return left ^ right, sign


def added(*polynomials):
    result = Counter()
    for polynomial in polynomials:
        for mask, value in polynomial.items():
            result[mask] += value
    return {mask: value for mask, value in result.items() if value}


def scaled(polynomial, coefficient):
    return {mask: coefficient * value for mask, value in polynomial.items()
            if coefficient * value}


def multiplied(*polynomials):
    result = {0: 1}
    for polynomial in polynomials:
        following = Counter()
        for left, left_value in result.items():
            for right, right_value in polynomial.items():
                mask, sign = blade_product(left, right)
                following[mask] += sign * left_value * right_value
        result = {mask: value for mask, value in following.items() if value}
    return result


def trace(polynomial):
    assert polynomial.get(1023, 0) == 0
    return 16 * polynomial.get(0, 0)


IDENTITY = {0: 1}
GAMMA = [{1 << index: 1} for index in range(10)]
A = multiplied(*(GAMMA[index] for index in (1, 2, 3, 4)))
G = multiplied(GAMMA[0], GAMMA[9])
# Actual K_+/-=(m/sqrt(2)) times these integer Clifford polynomials.
K_PLUS = scaled(multiplied(added(IDENTITY, G), A), -1)
K_MINUS = scaled(multiplied(added(IDENTITY, scaled(G, -1)), A), -1)
TRIPLES = list(combinations(range(1, 10), 3))
TRIPLE_GAMMA = {indices: multiplied(*(GAMMA[index] for index in indices))
                for indices in TRIPLES}
REFLECTION = {indices: (-1) ** sum(index <= 4 for index in indices)
              for indices in TRIPLES}
assert len(TRIPLES) == 84


def coefficients(first, second, reflected=True):
    counts = Counter()
    answer = Counter()
    for ket, bra in product(TRIPLES, repeat=2):
        overlap = len(set(ket) & set(bra))
        left = multiplied(TRIPLE_GAMMA[ket], TRIPLE_GAMMA[bra])
        right = multiplied(TRIPLE_GAMMA[bra], TRIPLE_GAMMA[ket])
        value = trace(multiplied(first, left, second, right))
        if reflected:
            value *= REFLECTION[ket] * REFLECTION[bra]
        # 1/2 from normalized Gamma^+/-; 1/8 in each six-fermion
        # polynomial; 1/84 from the normalized closed scalar.
        answer[overlap] += F(value, 2 * 8 * 8 * 84)
        if value:
            counts[overlap] += 1
    return dict(sorted(answer.items())), dict(sorted(counts.items()))


mixed, mixed_counts = coefficients(K_PLUS, K_MINUS)
reverse, reverse_counts = coefficients(K_MINUS, K_PLUS)
same, same_counts = coefficients(K_PLUS, K_PLUS)
assert mixed == {0: F(10, 3), 1: F(5), 2: F(1), 3: F(0)}
assert mixed_counts == {0: 1120, 1: 1680, 2: 336}
assert reverse == mixed and reverse_counts == mixed_counts
assert same == {0: F(5, 3), 1: F(25, 4), 2: F(7, 2), 3: F(1, 4)}
assert same_counts == {0: 560, 1: 2100, 2: 1176, 3: 84}

# Independent binomial count of all contributing mixed pairs.
from math import comb
for overlap in range(3):
    assert mixed_counts[overlap] == 2 * comb(8, 2) * comb(2, overlap) * comb(6, 3 - overlap)

# Expand the mixed kernel in z, zbar. A term (p,q) denotes z^p zbar^q;
# the common denominator is |z|^4 and the common numerator factor m^2.
def multiply_polynomials(left, right):
    result = Counter()
    for (p, q), value in left.items():
        for (r, s), other in right.items():
            result[p + r, q + s] += value * other
    return {power: value for power, value in result.items() if value}


minus_square = {(0, 0): 1, (1, 0): -1, (0, 1): -1, (1, 1): 1}
plus_square = {(0, 0): 1, (1, 0): 1, (0, 1): 1, (1, 1): 1}
numerator = Counter()
for coefficient, left, right in (
        (F(10, 3), minus_square, minus_square),
        (F(5), minus_square, plus_square),
        (F(1), plus_square, plus_square)):
    for power, value in multiply_polynomials(left, right).items():
        numerator[power] += coefficient * value
radial = {p - 2: value for (p, q), value in numerator.items() if p == q and value}
assert radial == {-2: F(28, 3), -1: F(52, 3), 0: F(28, 3)}
assert sum(numerator.values()) == 16  # The z=1 collision is regular.

# Same-null highest-degree term has precisely the universal 44 metric
# collision coefficient 16m^2: (1/4)*|1+2x|^6 times the prefactor.
assert same[3] * 2**6 == 16

# Total Freund-Rubin gamma source K_++K_-.  The on-shell massive radial
# coefficient at z=0 is 84m^2, independently testing unit-84 normalization.
full = {overlap: 2 * (same[overlap] + mixed[overlap]) for overlap in range(4)}
assert full == {0: F(10), 1: F(45, 2), 2: F(9), 3: F(1, 2)}
full_massive_residue = 4 * full[0] + 4 * full[2] + 16 * full[3]
assert full_massive_residue == 84

print("Mixed overlap counts:", mixed_counts)
print("Mixed trace/m^2 coefficients of |1+2x|^(2t):",
      {key: str(value) for key, value in mixed.items()})
print("Same-null trace/m^2 coefficients:", {key: str(value) for key, value in same.items()})
print("Mixed radial coefficient/m^2, indexed by powers of |z|^2:",
      {key: str(value) for key, value in radial.items()})
print("Full-FR on-shell massive residue/m^2:", full_massive_residue)
print("Round integral: (112pi/3)m^2 epsilon^-2 + (416pi/3)m^2 log(1/epsilon) + o(1)")
print("Off-level analytic radial finite terms: -56pi m^2/3 and +56pi m^2/3")
print("Round power/log Hadamard finite part: 0")
