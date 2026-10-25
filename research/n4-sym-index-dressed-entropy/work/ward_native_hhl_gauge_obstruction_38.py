"""Exact physical-endpoint obstruction to the canonical HHL cone gauge.

Only lambda=(2,2,1) is evaluated.  Its complete filling polynomials exhibit a
negative canonical common coefficient and an explicit positive alternate gauge.
"""

from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import json

import sympy as s


h, u = s.symbols("h u")
shape = (2, 2, 1)
cells = [(row, col) for row in range(len(shape) - 1, -1, -1)
         for col in range(shape[row])]
index = {cell: i for i, cell in enumerate(cells)}
n = len(cells)
attacks = [(i, j) for i, (row, col) in enumerate(cells)
           for j, (other_row, other_col) in enumerate(cells)
           if i < j and (row == other_row or
                         (row == other_row + 1 and col > other_col))]
attack_set = set(attacks)
vertical = {}
for i, (row, col) in enumerate(cells):
    if (row - 1, col) in index:
        arm = shape[row] - col - 1
        leg_plus_one = sum(col < length for length in shape[row + 1:]) + 1
        vertical[i, index[row - 1, col]] = (arm, leg_plus_one)

native_degree = sum(row * length for row, length in enumerate(shape))
common = Counter()
row = Counter()
vertical_weight = {pair: Counter() for pair in vertical}
for pair in combinations(range(n), 2):
    other = [i for i in range(n) if i not in pair]
    for perm in permutations(range(3, n + 1)):
        filling = [1] * n
        for i, value in zip(other, perm):
            filling[i] = value
        descent = [data for (i, j), data in vertical.items()
                   if filling[i] > filling[j]]
        inv = sum(filling[i] > filling[j] for i, j in attacks) - sum(a for a, b in descent)
        maj = sum(b for a, b in descent)
        assert inv >= 0 and native_degree >= maj
        if pair in attack_set:
            row[inv, native_degree - maj] += 1
        elif pair in vertical:
            arm, b = vertical[pair]
            assert inv >= arm and native_degree >= maj + b
            vertical_weight[pair][inv - arm, native_degree - maj - b] += 1
        else:
            common[inv, native_degree - maj] += 1


def polynomial(counter):
    return s.expand(sum(value * h**i * u**j for (i, j), value in counter.items()))


C_primitive = polynomial(common)
R_primitive = polynomial(row)
A = C_primitive + R_primitive
B = C_primitive + h * R_primitive
C0 = C_primitive
R0 = R_primitive
S0 = s.Integer(0)
for pair, counter in vertical_weight.items():
    arm, b = vertical[pair]
    T = polynomial(counter)
    ah = sum(h**j for j in range(arm))
    bu = sum(u**j for j in range(b))
    A += T * h**arm * u**b
    B += T
    C0 += T * (h * u**b * ah - u * sum(u**j for j in range(b - 1)))
    R0 -= T * u**b * ah
    S0 += T * bu
A, B, C0, R0, S0 = map(s.expand, (A, B, C0, R0, S0))
assert s.expand(A - C0 - R0 - u * S0) == 0
assert s.expand(B - C0 - h * R0 - S0) == 0
assert s.Poly(C0, h, u).coeff_monomial(u) == -1
assert A.subs({h: 1, u: 1}) == B.subs({h: 1, u: 1}) == 60

# The actual endpoint vector has a positive cone after one monomial gauge move.
gauge = u
C1 = s.expand(C0 + (1 - h * u) * gauge)
R1 = s.expand(R0 - (1 - u) * gauge)
S1 = s.expand(S0 - (1 - h) * gauge)
assert s.expand(A - C1 - R1 - u * S1) == 0
assert s.expand(B - C1 - h * R1 - S1) == 0
assert all(coefficient >= 0 for value in (C1, R1, S1)
           for coefficient in s.Poly(value, h, u).coeffs())

artifact = {"partition": list(shape), "filling_count": 60,
            "canonical_negative_coefficient": {"h_degree": 0, "u_degree": 1, "value": -1},
            "positive_gauge": str(gauge)}
for name, value in zip(("A", "B", "C0", "R0", "S0", "C1", "R1", "S1"),
                       (A, B, C0, R0, S0, C1, R1, S1)):
    artifact[name] = str(value)
artifact["vertical"] = [
    {"upper_cell": list(cells[pair[0]]), "arm": vertical[pair][0],
     "leg_plus_one": vertical[pair][1], "T": str(polynomial(counter))}
    for pair, counter in vertical_weight.items()]
Path(__file__).with_suffix(".json").write_text(json.dumps(artifact, indent=2) + "\n")
print("lambda=(2,2,1): canonical [h^0 u^1] C0 = -1")
print("Complete vector identity and 60-unit filling enumeration: exact")
print("Gauge g=u: all three complete cone coefficients are nonnegative")
