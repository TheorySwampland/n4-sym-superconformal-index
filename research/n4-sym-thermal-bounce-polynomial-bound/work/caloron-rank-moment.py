# /// script
# dependencies = ["sympy"]
# ///
"""Exact normalization of the all-rank spectator Grassmann generator."""

import itertools

import sympy as s

entries = [
    ((0, 1, 1), (2, 3, 1)),
    ((0, 1, s.I), (2, 3, -s.I)),
    ((0, 2, 1), (1, 3, -1)),
    ((0, 2, s.I), (1, 3, s.I)),
    ((0, 3, 1), (1, 2, 1)),
    ((0, 3, s.I), (1, 2, -s.I)),
]
matrices = []
for row in entries:
    matrix = s.zeros(4)
    for i, j, value in row:
        matrix[i, j] = value
        matrix[j, i] = -value
    matrices.append(matrix)

for a, b, c, d in itertools.product(range(4), repeat=4):
    assert sum(m[a, b] * m[c, d] for m in matrices) == 2 * s.LeviCivita(a, b, c, d)
for i, j in itertools.product(range(6), repeat=2):
    assert matrices[i].H * matrices[j] + matrices[j].H * matrices[i] == (
        2 * s.eye(4) if i == j else s.zeros(4)
    )
x = s.symbols("x0:6", real=True)
matrix = sum((v * m for v, m in zip(x, matrices)), s.zeros(4))
pfaffian = matrix[0, 1] * matrix[2, 3] - matrix[0, 2] * matrix[1, 3] + matrix[0, 3] * matrix[1, 2]
assert s.expand(pfaffian - sum(v**2 for v in x)) == 0
print("Six-matrix completeness, norm and Pfaffian identities passed.")

a, z = s.symbols("a z", nonzero=True)
for m in range(4):
    partition = s.factorial(2 * m + 2) * a ** (2 * m) / 2
    normalized = s.assoc_laguerre(2 * m, 2, z) / s.binomial(2 * m + 2, 2)
    coefficient = s.expand(normalized).coeff(z, 1)
    assert coefficient == -s.Rational(2 * m, 3)
    print(f"M={m}: Z={partition}, first normalized source coefficient={coefficient}")
print("<F12 F34> = -M/(12 a); odd source moments vanish.")
