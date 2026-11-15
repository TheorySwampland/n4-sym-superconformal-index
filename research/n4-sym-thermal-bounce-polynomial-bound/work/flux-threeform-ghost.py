# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0"]
# ///
"""New superghost companion of the NS84 constant-flux charge image."""

from fractions import Fraction
from itertools import combinations

import numpy as np


def tensor_product(matrices):
    result = np.ones((1, 1), dtype=complex)
    for matrix in matrices:
        result = np.kron(result, matrix)
    return result


identity_2 = np.eye(2, dtype=complex)
pauli_x = np.array([[0, 1], [1, 0]], dtype=complex)
pauli_y = np.array([[0, -1j], [1j, 0]], dtype=complex)
pauli_z = np.diag([1, -1]).astype(complex)
euclidean = [
    tensor_product([pauli_z] * n + [matrix] + [identity_2] * (4 - n))
    for n in range(5)
    for matrix in (pauli_x, pauli_y)
]
gamma = [1j * euclidean[9], *euclidean[:9]]
identity = np.eye(32, dtype=complex)
charge = gamma[0] @ gamma[2] @ gamma[4] @ gamma[6] @ gamma[8]
chirality = gamma[0]
for matrix in gamma[1:]:
    chirality = chirality @ matrix
positive = (identity + chirality) / 2
flux = charge.conj().T @ (
    1j * gamma[0] @ gamma[1] @ gamma[2] @ gamma[3] @ gamma[4]
)
reflection = (-1,) * 4 + (1,) * 5

# Only the new triple-spin ground-state contraction is tested.
total = np.zeros((32, 32), dtype=complex)
count = 0
for i, j, k in combinations(range(9), 3):
    triple = gamma[i + 1] @ gamma[j + 1] @ gamma[k + 1] @ charge
    sign = reflection[i] * reflection[j] * reflection[k]
    entry = triple.T @ positive @ flux @ triple
    assert np.array_equal(entry, sign * positive @ flux)
    total += sign * entry
    count += 1
assert count == 84
assert np.array_equal(total, 84 * positive @ flux)
norm_squared = int(np.vdot(total, total).real)
assert norm_squared == 112896

epsilon = (-1, -1, -1, 1, -1)
tau = tuple(Fraction(e, 2) + int(a < 3) for a, e in enumerate(epsilon))
matter_l1 = sum(Fraction(e, 2) * t for e, t in zip(epsilon, tau))
q = Fraction(-3, 2)
ghost_l1 = Fraction(-1, 2) * (-(q + 2))
assert matter_l1 == Fraction(-1, 4)
assert ghost_l1 == Fraction(1, 4)
assert matter_l1 + ghost_l1 == 0

print(f"L1 matter={matter_l1}; superghost={ghost_l1}; sum=0")
print(f"triple_count={count}; reflected_tensor=84*P_plus*F")
print(f"reflected_tensor_norm_squared={norm_squared}")
