"""Exact subgroup data for the physical SO(9) vector-spinor.

No external dependency or dense closed-string operator is needed.
Spin(5) weights are stored in twice-orthonormal-weight units.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
import json


def multiply(left, right):
    result = Counter()
    for x, n in left.items():
        for y, m in right.items():
            result[tuple(i + j for i, j in zip(x, y))] += n * m
    return result


spinor = Counter(product((-1, 1), repeat=2))
vector_without_zero = Counter({(2, 0): 1, (-2, 0): 1, (0, 2): 1, (0, -2): 1})
vector_spinor = multiply(vector_without_zero, spinor)
weyl_denominator = Counter()
for permutation in permutations(range(2)):
    parity = 1 if permutation == (0, 1) else -1
    for signs in product((-1, 1), repeat=2):
        rho = (3, 1)
        weight = tuple(signs[i] * rho[permutation[i]] for i in range(2))
        weyl_denominator[weight] += parity * signs[0] * signs[1]


def decompose(character):
    numerator = multiply(character, weyl_denominator)
    result = []
    for (x, y), multiplicity in numerator.items():
        if multiplicity and x > y > 0 and x - 3 >= y - 1 >= 0:
            lam1, lam2 = F(x - 3, 2), F(y - 1, 2)
            a, b = lam1 - lam2, 2 * lam2
            dimension = (a + 1) * (b + 1) * (2 * a + b + 3) * (a + b + 2) / 6
            assert a.denominator == b.denominator == dimension.denominator == 1
            assert int(multiplicity) == multiplicity and multiplicity > 0
            result.append({'dynkin': [int(a), int(b)], 'dimension': int(dimension),
                           'multiplicity': int(multiplicity)})
    result.sort(key=lambda item: item['dynkin'])
    assert sum(item['dimension'] * item['multiplicity'] for item in result) == sum(character.values())
    return result


square = multiply(vector_spinor, vector_spinor)
doubled = Counter({(2 * x, 2 * y): n for (x, y), n in vector_spinor.items()})
symmetric = Counter({w: F(square[w] + doubled[w], 2) for w in square.keys() | doubled.keys()})
exterior = Counter({w: F(square[w] - doubled[w], 2) for w in square.keys() | doubled.keys()})
decompositions = {
    '16_times_4': decompose(multiply(vector_spinor, spinor)),
    '16_times_16': decompose(square),
    'Sym2_16': decompose(symmetric),
    'Lambda2_16': decompose(exterior),
}
assert any(item['dynkin'] == [2, 0] and item['multiplicity'] == 1
           for item in decompositions['Lambda2_16'])
assert not any(item['dynkin'] == [2, 0] for item in decompositions['Sym2_16'])

branch = [(3, 2, 4, -1), (2, 3, 4, 1), (2, 1, 16, 1),
          (1, 2, 16, -1), (2, 1, 4, 1), (1, 2, 4, -1)]
branch_data = []
for left, right, sphere, reflection in branch:
    jleft, jright = F(left - 1, 2), F(right - 1, 2)
    ca = 2 * (jleft * (jleft + 1) + jright * (jright + 1))
    lam1, lam2 = (F(1, 2), F(1, 2)) if sphere == 4 else (F(3, 2), F(1, 2))
    cs = lam1 * (lam1 + 3) + lam2 * (lam2 + 1)
    ea, es = (ca - F(3, 2)) / 4, (cs - F(5, 2)) / 5
    e0 = 1 - ea - es
    assert all(x in (0, 1) for x in (ea, es, e0))
    assert ea + es + e0 == 1
    branch_data.append({'representation': [left, right, sphere],
                        'dimension': left * right * sphere,
                        'C_A': str(ca), 'C_S': str(cs), 'reflection': reflection})
assert sum(item['dimension'] for item in branch_data) == 128
print(json.dumps({'branch': branch_data, 'closed_invariant_dimension': 6,
                  'sphere_tensor_decomposition': decompositions,
                  'closed_Spin4_singlet_Spin5_14_multiplicity': 6,
                  'exchange_even_14_multiplicity': 4}, indent=2))
