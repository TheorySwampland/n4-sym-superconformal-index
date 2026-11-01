# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""Exact first-massive five-point component from arXiv:2104.03314.

Run with: uv run work/first-massive-component.py

Conventions: alpha'=4, M_5^2=1, s_ij=2 k_i.k_j for massless i,j.
Set s12=s13=s23=s24=s34=t and s14=-1-5t. This is an analytic
on-shell slice; its momentum Gram matrix is not a real one-time
Lorentzian scattering configuration. The six-dimensional coordinate
basis below comprises four independent momentum vectors and two
orthonormal transverse vectors E,F. Four further spectator directions
complete the ten-dimensional spacetime.

External gravitons are h_i=(E tensor F+F tensor E)/sqrt(2).
The massive component is either T tensor T, T=(EE-FF)/sqrt(2),
or the normalized SO(9) scalar in 44 tensor 44. The latter is not
identified with the complete Konishi polarization, which can mix other
first-level tensor products. All overall string couplings follow the
source's stripped-amplitude convention.

The currents implement the bosonic parts of equations labelled
bgmassive and perturbiner-npt in the source, including their cyclic sum.
G_5=S_0+2*zeta(3)*S_0*M_3+... is evaluated on this slice.
"""

from functools import lru_cache
from itertools import product
import json

import sympy as sp

t = sp.Symbol("t")
dimension = 6
metric = sp.zeros(dimension)
for i in range(4):
    for j in range(i + 1, 4):
        metric[i, j] = metric[j, i] = t / 2
metric[0, 3] = metric[3, 0] = -(1 + 5 * t) / 2
metric[4, 4] = metric[5, 5] = 1
basis = sp.eye(dimension)
momenta = [basis[:, i] for i in range(4)]
zero = sp.zeros(dimension, 1)
massive_momentum = -sum(momenta, zero)
transverse = sp.eye(dimension) + massive_momentum * (metric * massive_momentum).T
orders = ((0, 1, 2, 3), (0, 2, 1, 3))


def simplify(matrix):
    return matrix.applyfunc(sp.factor)


def dot(left, right):
    return (left.T * metric * right)[0]


assert sp.factor(dot(massive_momentum, massive_momentum) + 1) == 0
assert simplify(transverse * transverse - transverse) == sp.zeros(dimension)


def tensor_current(polarization, ward_leg=None):
    """Return the two symmetric, massive-transverse Phi currents."""

    @lru_cache(None)
    def momentum(word):
        return sum((momenta[i] for i in word), zero)

    @lru_cache(None)
    def current(word):
        if len(word) == 1:
            i = word[0]
            epsilon = momenta[i] if i == ward_leg else basis[:, polarization[i]]
            field_strength = momentum(word) * epsilon.T - epsilon * momentum(word).T
            return epsilon, field_strength
        epsilon = sp.zeros(dimension, 1)
        for cut in range(1, len(word)):
            left, right = word[:cut], word[cut:]
            epsilon_left, strength_left = current(left)
            epsilon_right, strength_right = current(right)
            epsilon += (
                epsilon_right * dot(momentum(right), epsilon_left)
                + strength_left * metric * epsilon_right
                - epsilon_left * dot(momentum(left), epsilon_right)
                - strength_right * metric * epsilon_left
            )
        epsilon = simplify(epsilon / dot(momentum(word), momentum(word)))
        strength = momentum(word) * epsilon.T - epsilon * momentum(word).T
        for cut in range(1, len(word)):
            epsilon_left, _ = current(word[:cut])
            epsilon_right, _ = current(word[cut:])
            strength -= epsilon_left * epsilon_right.T - epsilon_right * epsilon_left.T
        return epsilon, simplify(strength)

    result = []
    for word in orders:
        source = sp.zeros(dimension)
        for offset in range(4):
            cyclic = word[offset:] + word[:offset]
            for cut in range(1, 4):
                _, strength_left = current(cyclic[:cut])
                _, strength_right = current(cyclic[cut:])
                source += 2 * strength_left * metric * strength_right  # sqrt(alpha')=2
        source = simplify(source)
        result.append(simplify(transverse * (source + source.T) * transverse.T / 2))
    return result


currents = {p: tensor_current(p) for p in product((4, 5), repeat=4)}
tensor_pair = sp.zeros(2)
scalar_pair = sp.zeros(2)
for polarization, left in currents.items():
    complement = tuple(9 - i for i in polarization)
    right = currents[complement]
    for i, left_tensor in enumerate(left):
        for j, right_tensor in enumerate(right):
            left_t = (left_tensor[4, 4] - left_tensor[5, 5]) / sp.sqrt(2)
            right_t = (right_tensor[4, 4] - right_tensor[5, 5]) / sp.sqrt(2)
            tensor_pair[i, j] += left_t * right_t / 4
            scalar_pair[i, j] += (
                sp.trace(left_tensor * metric * right_tensor * metric)
                - sp.trace(left_tensor * metric) * sp.trace(right_tensor * metric) / 9
            ) / (4 * sp.sqrt(44))
tensor_pair = simplify(tensor_pair)
scalar_pair = simplify(scalar_pair)

# Every left chiral Ward replacement is zero in the massive-transverse
# tensor current for these polarizations, before the final closed-string sum.
ward_checks = 0
for remaining in product((4, 5), repeat=3):
    for tensor in tensor_current((4, *remaining), ward_leg=0):
        assert tensor == sp.zeros(dimension)
        ward_checks += 1

kernel_0 = t**2 * sp.Matrix([[7, 2], [2, 7]]) / 15
matrix_3 = t**3 * sp.Matrix([[20, -9], [-9, 20]])
kernel_3 = simplify(2 * kernel_0 * matrix_3)  # coefficient of zeta(3)
assert simplify(kernel_0 * matrix_3 - matrix_3.T * kernel_0) == sp.zeros(2)


def expressions(matrix):
    return [[str(sp.factor(value)) for value in row] for row in matrix.tolist()]


output = {
    "ward_tensor_checks": ward_checks,
    "tensor_pair_B": expressions(tensor_pair),
    "scalar_pair_B": expressions(scalar_pair),
    "scalar_pair_B_plus": str(sp.factor(scalar_pair[0, 0] + scalar_pair[0, 1])),
    "scalar_pair_B_minus": str(sp.factor(scalar_pair[0, 0] - scalar_pair[0, 1])),
    "tensor_amplitude_0": str(sp.factor(sp.trace(kernel_0 * tensor_pair))),
    "tensor_amplitude_zeta3": str(sp.factor(sp.trace(kernel_3 * tensor_pair))),
    "scalar_amplitude_0": str(sp.factor(sp.trace(kernel_0 * scalar_pair))),
    "scalar_amplitude_zeta3": str(sp.factor(sp.trace(kernel_3 * scalar_pair))),
}
print(json.dumps(output, indent=2))
