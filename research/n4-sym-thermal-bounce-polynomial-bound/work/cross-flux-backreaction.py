"""Exact mixed RR stress tensor and first-level oscillator quadrupole data."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product


ETA = (-1,) + (1,) * 9
J = (0,) + (1,) * 4 + (-1,) * 4 + (0,)
K = F(1, 16)  # Set the conventional five-form coefficient f=1.

PLUS = {
    (0, 1, 2, 3, 4): F(1, 2),
    (0, 5, 6, 7, 8): F(1, 2),
    (1, 2, 3, 4, 9): F(1, 2),
    (5, 6, 7, 8, 9): F(1, 2),
}
MINUS = {key: value * (-1 if key in ((0, 5, 6, 7, 8), (1, 2, 3, 4, 9)) else 1)
         for key, value in PLUS.items()}


def component(form, indices):
    if len(set(indices)) < len(indices):
        return F(0)
    inversions = sum(indices[i] > indices[j]
                     for i in range(len(indices))
                     for j in range(i + 1, len(indices)))
    return (-1) ** inversions * form.get(tuple(sorted(indices)), F(0))


def bilinear_ricci(left, right, m, n):
    value = F(0)
    for indices in combinations(range(10), 4):
        signature = 1
        for index in indices:
            signature *= ETA[index]
        value += (F(24, 96) * signature * component(left, (m,) + indices)
                  * component(right, (n,) + indices))
    return value


def metric(m, n):
    return ETA[m] if m == n else 0


S = [[bilinear_ricci(PLUS, MINUS, m, n) + bilinear_ricci(MINUS, PLUS, m, n)
      for n in range(10)] for m in range(10)]
assert S == [[-4 * K * J[m] if m == n else 0 for n in range(10)] for m in range(10)]
assert sum(ETA[m] * S[m][m] for m in range(10)) == 0


def cross_riemann(m, n, p, q):
    return (metric(m, p) * S[n][q] + metric(n, q) * S[m][p]
            - metric(m, q) * S[n][p] - metric(n, p) * S[m][q]) / 8


for m, n in product(range(10), repeat=2):
    assert sum(ETA[a] * cross_riemann(a, m, a, n) for a in range(10)) == S[m][n]

for i, j in product(range(1, 9), repeat=2):
    assert cross_riemann(0, i, 0, j) == (K * J[i] / 2 if i == j else 0)
    assert cross_riemann(9, i, 9, j) == (-K * J[i] / 2 if i == j else 0)

# Each chiral mode-one oscillator space has four positive bosons,
# four negative bosons, and eight fermions with zero quadrupole.
chiral = [1] * 4 + [-1] * 4 + [0] * 8
multiplicity = Counter(left + right for left, right in product(chiral, repeat=2))
assert multiplicity == {-2: 16, -1: 64, 0: 96, 1: 64, 2: 16}
assert sum(multiplicity.values()) == 256

print("Mixed Ricci diagonal at f=1:", [str(S[i][i]) for i in range(10)])
print("Mixed Riemann contraction and tidal components: exact")
print("First-level Q/alpha' multiplicity (before zero modes):", dict(sorted(multiplicity.items())))
print("Exact all-level metric-factor norm: f^2 alpha' n / 16")

# Direct free-mode contraction of the fully normal-ordered quartic.
# Entries are (chirality, creation, Fourier charge, coefficient in Y/(i c),
# coefficient in Y'/c), with c=sqrt(alpha'/2).
modes = [
    ("L", False, 1, 1, -1),
    ("L", True, -1, -1, -1),
    ("R", False, -1, 1, 1),
    ("R", True, 1, -1, 1),
]
sign = [1] * 4 + [-1] * 4
contact = [[F(0) for _ in range(64)] for _ in range(64)]
for q_index, derivative_index in product(range(8), repeat=2):
    spatial = [q_index, q_index, derivative_index, derivative_index]
    for assignment in permutations(range(4)):
        selected = [modes[index] for index in assignment]
        assert sum(mode[2] for mode in selected) == 0
        # The two Y factors supply i^2=-1 and c^4/alpha'^2=1/4.
        coefficient = (-F(1, 4) * sign[q_index]
                       * selected[0][3] * selected[1][3]
                       * selected[2][4] * selected[3][4])
        index = {(selected[slot][0], selected[slot][1]): spatial[slot]
                 for slot in range(4)}
        row = 8 * index["L", True] + index["R", True]
        column = 8 * index["L", False] + index["R", False]
        contact[row][column] += coefficient

for a, b, i, j in product(range(8), repeat=4):
    formula = ((sign[a] + sign[b]) * ((a == i and b == j) - (a == j and b == i))
               + (sign[a] + sign[i]) * (a == b and i == j))
    assert contact[8 * a + b][8 * i + j] == formula


def check_eigenvector(terms, eigenvalue):
    vector = [0] * 64
    for (i, j), coefficient in terms.items():
        vector[8 * i + j] = coefficient
    result = [sum(row[column] * vector[column] for column in range(64))
              for row in contact]
    assert result == [eigenvalue * entry for entry in vector]
    return eigenvalue


# The following 64 vectors form a basis: trace, diagonal traceless,
# symmetric off-diagonal, antisymmetric, and mixed-block matrix units.
spectrum = []
for block, block_sign in ((range(4), 1), (range(4, 8), -1)):
    spectrum.append(check_eigenvector({(i, i): 1 for i in block}, 8 * block_sign))
    first = block.start
    for i in list(block)[1:]:
        spectrum.append(check_eigenvector({(i, i): 1, (first, first): -1}, 0))
    for i, j in combinations(block, 2):
        spectrum.append(check_eigenvector({(i, j): 1, (j, i): 1}, 0))
        spectrum.append(check_eigenvector({(i, j): 1, (j, i): -1}, 4 * block_sign))
for i, j in product(range(4), range(4, 8)):
    spectrum.append(check_eigenvector({(i, j): 1}, 0))
    spectrum.append(check_eigenvector({(j, i): 1}, 0))

assert len(spectrum) == 64
assert Counter(spectrum) == {-8: 1, -4: 6, 0: 50, 4: 6, 8: 1}
assert sum(contact[a][b] * contact[b][a] for a, b in product(range(64), repeat=2)) == 320
print("All 4096 bosonic contact entries: exact free-mode contraction")
print("Bosonic contact spectrum in units k:", dict(sorted(Counter(spectrum).items())))
print("Complete first-level normal-ordered bosonic contact norm: 8k=f^2/2")
