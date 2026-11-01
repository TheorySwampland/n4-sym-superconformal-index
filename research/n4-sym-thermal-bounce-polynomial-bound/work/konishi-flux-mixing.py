# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0"]
# ///
"""Exact Clifford contraction of the first-level constant-F5 mixing.

Run: uv run work/konishi-flux-mixing.py

Source: Bargheer--Minahan--Pereira, arXiv:1311.7461, Appendix C.4,
the V1 W2 V3 and V2 W2 V3 cubic formulas. This is a q=0 RR insertion,
not an ill-defined substitution into a nonzero-momentum scattering pole.

Conventions: alpha'=4, m=1, eta=(-,+,...,+), k_R=(-1,0,...,0),
H=i Gamma01234, t_F=zeta C^dagger H. The physical massive RR tensor is
t_R[l,j]=sqrt(2) r_l C^dagger H (delta_lj-Gamma_l Gamma_j/9), with
r_l=-1 in the four AdS directions transverse to k_R and +1 on S5.
The positive-chirality trace has dimension 16. The RR state's norm is
256, so its unit vertex is V3/16. The two unit NSNS components are
V1/sqrt(44), V2/sqrt(84); V2 includes the polarization Pi_Lambda3/6.

All reported matter cubic coefficients omit the common g_c^3 and the
one factor zeta. Conversion from zeta to a canonically normalized
spacetime F5, and from a matter cubic to a mass-squared perturbation,
is not assumed here.

TM9 below is nine times t_R/sqrt(2). All matrices used in the closure
checks have Gaussian-integer entries. Complex128 therefore performs
exact integer arithmetic for these bounded entries; no quadrature,
parameter fit, or tolerance-based zero test is used.
"""

from itertools import combinations
import json

import numpy as np

identity_2 = np.eye(2, dtype=complex)
pauli_x = np.array([[0, 1], [1, 0]], dtype=complex)
pauli_y = np.array([[0, -1j], [1j, 0]], dtype=complex)
pauli_z = np.diag([1, -1]).astype(complex)


def tensor_product(matrices):
    result = np.ones((1, 1), dtype=complex)
    for matrix in matrices:
        result = np.kron(result, matrix)
    return result


euclidean = []
for position in range(5):
    for matrix in (pauli_x, pauli_y):
        euclidean.append(tensor_product(
            [pauli_z] * position + [matrix] + [identity_2] * (4 - position)
        ))
gamma = [1j * euclidean[9], *euclidean[:9]]
identity = np.eye(32, dtype=complex)
charge = gamma[0] @ gamma[2] @ gamma[4] @ gamma[6] @ gamma[8]
charge_dagger = charge.conj().T
chirality = gamma[0]
for matrix in gamma[1:]:
    chirality = chirality @ matrix
positive = (identity + chirality) / 2
H = 1j * gamma[0] @ gamma[1] @ gamma[2] @ gamma[3] @ gamma[4]
reflection = np.array([-1] * 4 + [1] * 5)
flux = charge_dagger @ H

assert np.array_equal(charge @ charge_dagger, identity)
assert np.array_equal(chirality @ chirality, identity)
assert np.trace(positive) == 16
assert np.array_equal(H @ H, identity)
for m in range(10):
    assert np.array_equal(charge @ gamma[m] @ charge_dagger, -gamma[m].T)
    for n in range(10):
        expected = 2 * (-1 if m == 0 else 1) * identity if m == n else 0 * identity
        assert np.array_equal(gamma[m] @ gamma[n] + gamma[n] @ gamma[m], expected)

TM9 = np.array([
    [reflection[l] * charge_dagger @ H @ (
        9 * int(l == j) * identity - gamma[l + 1] @ gamma[j + 1]
    ) for j in range(9)] for l in range(9)
])
TM9_positive = np.array([
    [positive @ TM9[l, j] @ positive for j in range(9)] for l in range(9)
])
rr_norm_squared = 2 * np.vdot(TM9_positive, TM9_positive).real / 81
assert rr_norm_squared == 256
for l in range(9):
    assert np.array_equal(sum(
        (TM9_positive[l, j] @ gamma[j + 1] for j in range(9)), 0 * identity
    ), 0 * identity)
for j in range(9):
    assert np.array_equal(sum(
        (gamma[l + 1] @ charge @ TM9_positive[l, j] for l in range(9)), 0 * identity
    ), 0 * identity)

# Full 44 x 44 forward map, on an integer spanning basis of traceless
# symmetric tensors. Its Gram matrix is retained rather than pretending
# the eight diagonal basis tensors are orthonormal.
U = np.array([gamma[i] @ charge for i in range(1, 10)])
left = np.array([positive @ flux @ matrix for matrix in U])
right = np.array([
    [[TM9[l, j].T @ U[k].T for k in range(9)] for j in range(9)] for l in range(9)
])
trace_tensor = np.einsum("iab,ljkba->ijkl", left, right, optimize=True)
symmetric_basis = []
for i, j in combinations(range(9), 2):
    matrix = np.zeros((9, 9))
    matrix[i, j] = matrix[j, i] = 1
    symmetric_basis.append(matrix)
for i in range(8):
    matrix = np.zeros((9, 9))
    matrix[i, i] = 1
    matrix[8, 8] = -1
    symmetric_basis.append(matrix)
symmetric_basis = np.array(symmetric_basis)
map_44 = np.einsum(
    "aij,ijkl,bkl->ab", symmetric_basis, trace_tensor, symmetric_basis, optimize=True
)
tensor_reflection = reflection[:, None] * reflection[None, :]
expected_44 = -144 * np.einsum(
    "aij,bij->ab", symmetric_basis, symmetric_basis * tensor_reflection, optimize=True
)
assert np.array_equal(map_44, expected_44)

# Full 84 x 84 forward map. The antisymmetrized X tensor of BMP C.4 is
# X[I,r]=(sqrt(2)/2)Y[I,r] for increasing triples I.
triples = tuple(combinations(range(9), 3))
Y = np.zeros((84, 9, 32, 32), dtype=complex)
for index, (i, j, k) in enumerate(triples):
    Y[index, i] = gamma[j + 1] @ gamma[k + 1] @ gamma[0] @ charge
    Y[index, j] = gamma[k + 1] @ gamma[i + 1] @ gamma[0] @ charge
    Y[index, k] = gamma[i + 1] @ gamma[j + 1] @ gamma[0] @ charge
map_84 = np.zeros((84, 84), dtype=complex)
for a, left_indices in enumerate(triples):
    for b, right_indices in enumerate(triples):
        value = 0j
        for r in left_indices:
            first = positive @ flux @ Y[a, r]
            for s in right_indices:
                second = TM9[s, r].T @ Y[b, s].T
                value += np.einsum("ab,ba->", first, second)
        map_84[a, b] = value
form_reflection = np.array([np.prod(reflection[list(indices)]) for indices in triples])
assert np.array_equal(map_84, np.diag(-288 * form_reflection))

# Reverse source from V1+V2, before gamma-trace projection. Z18=18Z
# removes denominators; physical RR projection is performed on both legs.
Z44 = np.zeros((9, 9, 32, 32), dtype=complex)
Z84 = np.zeros_like(Z44)
diagonal_sum = sum(
    (reflection[i] * U[i].T @ flux @ U[i] for i in range(9)), 0 * identity
)
for s in range(9):
    for r in range(9):
        Z44[s, r] = (
            9 * int(s == r) * reflection[s] * diagonal_sum
            + 9 * reflection[r] * reflection[s] * U[r].T @ flux @ U[s]
            - 2 * U[s].T @ flux @ U[r]
        )
for index, indices in enumerate(triples):
    for s in indices:
        for r in indices:
            Z84[s, r] += 9 * form_reflection[index] * Y[index, s].T @ flux @ Y[index, r]


def projected_source_times_81(source):
    """81 times the physical vector-spinor projection of conjugate Z18."""
    raw = np.array([
        [positive @ source[s, r].conj() @ positive for r in range(9)] for s in range(9)
    ])
    right_projected = np.zeros_like(raw)
    for s in range(9):
        contraction = sum((raw[s, j] @ gamma[j + 1] for j in range(9)), 0 * identity)
        for r in range(9):
            right_projected[s, r] = 9 * raw[s, r] - contraction @ gamma[r + 1]
    both_projected = np.zeros_like(raw)
    for r in range(9):
        contraction = sum(
            (gamma[l + 1] @ charge @ right_projected[l, r] for l in range(9)), 0 * identity
        )
        for s in range(9):
            both_projected[s, r] = (
                9 * right_projected[s, r] - charge_dagger @ gamma[s + 1] @ contraction
            )
    return both_projected


reverse_B = projected_source_times_81(Z44 + Z84)
assert np.array_equal(reverse_B, -2592 * TM9_positive)
# D is proportional to 84 V1-44 V2. Its normalization is irrelevant for
# this zero/leakage check; no spectral assertion is inferred in advance.
reverse_D = projected_source_times_81(84 * Z44 - 44 * Z84)
assert np.count_nonzero(reverse_D) == 0

# Independent graviton--flux--flux matter trace, in the same convention.
stress = np.array([
    [-np.trace(positive @ flux @ (gamma[m] @ charge) @ flux.T
               @ (gamma[n] @ charge).T) / 2 for n in range(10)]
    for m in range(10)
])
assert np.array_equal(stress, np.diag([8, -8, -8, -8, -8, 8, 8, 8, 8, 8]))

for array in (map_44, map_84, Z44, Z84, reverse_B, reverse_D, stress):
    assert np.array_equal(array.real, np.rint(array.real))
    assert np.array_equal(array.imag, np.rint(array.imag))
    assert np.max(np.abs(array)) < 2**40

print(json.dumps({
    "positive_chirality_dimension": 16,
    "RR_vertex_norm_squared": int(rr_norm_squared),
    "forward_44_basis_pair_checks": 44**2,
    "forward_84_basis_pair_checks": 84**2,
    "reverse_B_closure_exact": True,
    "reverse_D_is_zero": bool(np.count_nonzero(reverse_D) == 0),
    "reverse_D_integer_scaled_norm_squared": int(np.vdot(reverse_D, reverse_D).real),
    "unit_44_R_matter_coupling": "sqrt(22) * zeta * g_c^3",
    "unit_84_R_matter_coupling": "sqrt(42) * zeta * g_c^3",
    "unit_B_R_matter_coupling": "8 * zeta * g_c^3",
    "B_R_block_after_stripping_zeta_g_c_cubed": [[0, 8], [8, 0]],
    "massive_channel_cubic_product_after_stripping_g_c_to_six": "-zeta/sqrt(2)",
    "flux_squared_graviton_trace_diagonal": stress.diagonal().real.astype(int).tolist(),
}, indent=2))
