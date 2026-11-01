# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy>=1.13"]
# ///
"""First-massive five-point NSNS primary projection in an AdS5 subspace.

Run: uv run work/konishi-component.py

The Berends--Giele recursions are the bosonic equations (15)--(17) of
arXiv:2104.03314, with alpha'=4 and massive momentum squared -1.
The independent invariants s12=s13=s23=s24=s34=t imply s14=-1-5t.
The momentum Gram matrix is realized over complex momenta; this is not
a real Lorentzian all-soft limit.

All momenta and graviton polarizations now lie in five dimensions:
  v1=v4=k2-k3, v2=k1-k3, v3=k1-k2;
  h_i=(E tensor v_i+v_i tensor E)/sqrt(-2t).
They are transverse, symmetric, traceless and unit normalized.

The SO(9) scalar projectors are Pi_ST/sqrt(44) and Pi_Lambda3/sqrt(84).
The 3-form current is antisymmetrized with 1/3!; a 3-form tensor with
full contraction e_abc e^abc=1 is unit normalized in the raw projector.
The explicit i in BOTH Guillen chiral 3-form currents is retained.

Bargheer--Minahan--Pereira arXiv:1311.7461 Appendix C.3 calibrates the
relative raw 3-form normalization: their V1/raw44=-alpha'/16 and
V2/raw84=+3alpha'/4, apart from common external/coupling conventions.
Thus canonical84=-12*raw84 relative to raw44. Comparison also with
the canonically normalized massless cubic amplitude gives canonical44
=raw44/2 and canonical84=-6*raw84 in the common massless-amplitude
convention. The right-moving
AdS/S5 reflection gives a further minus sign on the all-AdS 3-form,
and plus on the symmetric tensor. The normalized primary therefore
has the stripped NSNS combination -(sqrt(44)*raw44+12*sqrt(84)*raw84)/32.
A common n-point string coupling and alpha' amplitude convention factor
remains stripped. One RR vertex with four gravitons
does not contribute to this genus-zero component.

The matrices and zeta(3) term are flat-string component data. They do
not by themselves specify the covariant black-brane thermal source.
"""

from functools import lru_cache
from itertools import combinations, product
import json

import sympy as sp

t = sp.Symbol("t")
dimension = 5
metric = sp.zeros(dimension)
for i in range(4):
    for j in range(i + 1, 4):
        metric[i, j] = metric[j, i] = t / 2
metric[0, 3] = metric[3, 0] = -(1 + 5 * t) / 2
metric[4, 4] = 1
basis = sp.eye(dimension)
momenta = [basis[:, i] for i in range(4)]
transverse_vector = basis[:, 4]
vectors = [
    momenta[1] - momenta[2],
    momenta[0] - momenta[2],
    momenta[0] - momenta[1],
    momenta[1] - momenta[2],
]
zero = sp.zeros(dimension, 1)
massive_momentum = -sum(momenta, zero)
transverse = sp.eye(dimension) + massive_momentum * (metric * massive_momentum).T
triples = tuple(combinations(range(dimension), 3))
form_metric = sp.Matrix([
    [metric.extract(left, right).det() for right in triples] for left in triples
])
form_transverse = sp.Matrix([
    [transverse.extract(left, right).det() for right in triples] for left in triples
])
orders = ((0, 1, 2, 3), (0, 2, 1, 3))


def simplify(matrix):
    return matrix.applyfunc(sp.factor)


def dot(left, right):
    return (left.T * metric * right)[0]


def antisymmetrized_product(first, second, third):
    matrix = sp.Matrix.hstack(first, second, third)
    return sp.Matrix([matrix.extract(indices, (0, 1, 2)).det() / 6 for indices in triples])


assert sp.factor(dot(massive_momentum, massive_momentum) + 1) == 0
for i, vector in enumerate(vectors):
    assert sp.factor(dot(vector, momenta[i])) == 0
    assert sp.factor(dot(vector, vector) + t) == 0
    assert dot(vector, transverse_vector) == 0


def massive_currents(polarization, ward_leg=None):
    @lru_cache(None)
    def momentum(word):
        return sum((momenta[i] for i in word), zero)

    @lru_cache(None)
    def current(word):
        if len(word) == 1:
            i = word[0]
            epsilon = transverse_vector if polarization[i] == 0 else vectors[i]
            if i == ward_leg:
                epsilon = momenta[i]
            strength = momentum(word) * epsilon.T - epsilon * momentum(word).T
            return epsilon, strength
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
        symmetric_source = sp.zeros(dimension)
        form_source = sp.zeros(len(triples), 1)
        for offset in range(4):
            cyclic = word[offset:] + word[:offset]
            for cut in range(1, 4):
                epsilon_left, strength_left = current(cyclic[:cut])
                epsilon_right, strength_right = current(cyclic[cut:])
                symmetric_source += 2 * strength_left * metric * strength_right
                form_source += sp.I * antisymmetrized_product(
                    epsilon_left, momentum(cyclic[cut:]), epsilon_right
                )
            for first_cut in range(1, 3):
                for second_cut in range(first_cut + 1, 4):
                    epsilon_left, _ = current(cyclic[:first_cut])
                    epsilon_middle, _ = current(cyclic[first_cut:second_cut])
                    epsilon_right, _ = current(cyclic[second_cut:])
                    form_source -= 2 * sp.I * antisymmetrized_product(
                        epsilon_left, epsilon_middle, epsilon_right
                    ) / 3
        symmetric_source = simplify(symmetric_source)
        symmetric_source = simplify(
            transverse * (symmetric_source + symmetric_source.T) * transverse.T / 2
        )
        form_source = simplify(form_transverse * form_source)
        result.append((symmetric_source, form_source))
    return result


currents = {p: massive_currents(p) for p in product((0, 1), repeat=4)}
pair_44 = sp.zeros(2)
pair_84 = sp.zeros(2)
for polarization, left in currents.items():
    right = currents[tuple(1 - choice for choice in polarization)]
    for i, (left_tensor, left_form) in enumerate(left):
        for j, (right_tensor, right_form) in enumerate(right):
            pair_44[i, j] += (
                sp.trace(left_tensor * metric * right_tensor * metric)
                - sp.trace(left_tensor * metric) * sp.trace(right_tensor * metric) / 9
            ) / (4 * t**2 * sp.sqrt(44))
            pair_84[i, j] += 6 * (left_form.T * form_metric * right_form)[0] / (
                4 * t**2 * sp.sqrt(84)
            )
pair_44 = simplify(pair_44)
pair_84 = simplify(pair_84)
primary_pair = simplify(-(sp.sqrt(44) * pair_44 + 12 * sp.sqrt(84) * pair_84) / 32)
twisted_primary_pair = simplify(-(sp.sqrt(44) * pair_44 - 12 * sp.sqrt(84) * pair_84) / 32)

ward_checks = 0
for tensor, form in massive_currents((0, 1, 0, 1), ward_leg=0):
    assert tensor.applyfunc(sp.cancel) == sp.zeros(dimension)
    assert form.applyfunc(sp.cancel) == sp.zeros(len(triples), 1)
    ward_checks += 2

kernel_0 = t**2 * sp.Matrix([[7, 2], [2, 7]]) / 15
kernel_3 = 2 * t**5 * sp.Matrix([[122, -23], [-23, 122]]) / 15


def channels(matrix):
    assert sp.factor(matrix[0, 0] - matrix[1, 1]) == 0
    assert sp.factor(matrix[0, 1] - matrix[1, 0]) == 0
    return {
        "plus": str(sp.factor(matrix[0, 0] + matrix[0, 1])),
        "minus": str(sp.factor(matrix[0, 0] - matrix[0, 1])),
    }


def cubic_calibration():
    """Physical rest-frame three-point normalization anchor, alpha'=4."""
    flat_metric = sp.diag(-1, 1, 1, 1, 1)
    flat_basis = sp.eye(5)
    half = sp.Rational(1, 2)
    light_momenta = [
        sp.Matrix([half, half, 0, 0, 0]),
        sp.Matrix([half, -half, 0, 0, 0]),
    ]
    heavy = -light_momenta[0] - light_momenta[1]
    projection = sp.eye(5) + heavy * (flat_metric * heavy).T
    triple_metric = sp.Matrix([
        [flat_metric.extract(left, right).det() for right in triples] for left in triples
    ])
    triple_projection = sp.Matrix([
        [projection.extract(left, right).det() for right in triples] for left in triples
    ])
    data = {}
    for polarization in product((2, 3), repeat=2):
        epsilon = [flat_basis[:, i] for i in polarization]
        strength = [
            momentum * vector.T - vector * momentum.T
            for momentum, vector in zip(light_momenta, epsilon)
        ]
        tensor = 2 * (
            strength[0] * flat_metric * strength[1]
            + strength[1] * flat_metric * strength[0]
        )
        tensor = projection * (tensor + tensor.T) * projection.T / 2
        form = triple_projection * sp.I * (
            antisymmetrized_product(epsilon[0], light_momenta[1], epsilon[1])
            + antisymmetrized_product(epsilon[1], light_momenta[0], epsilon[0])
        )
        data[polarization] = tensor, form
    scalar_44 = 0
    scalar_84 = 0
    for polarization, (tensor, form) in data.items():
        other_tensor, other_form = data[tuple(5 - i for i in polarization)]
        scalar_44 += (
            sp.trace(tensor * flat_metric * other_tensor * flat_metric)
            - sp.trace(tensor * flat_metric) * sp.trace(other_tensor * flat_metric) / 9
        ) / (2 * sp.sqrt(44))
        scalar_84 += 6 * (form.T * triple_metric * other_form)[0] / (2 * sp.sqrt(84))
    scalar_44 = sp.simplify(scalar_44)
    scalar_84 = sp.simplify(scalar_84)
    primary = sp.simplify(-(sp.sqrt(44) * scalar_44 + 12 * sp.sqrt(84) * scalar_84) / 16)
    assert scalar_44 == sp.sqrt(11) / 11
    assert scalar_84 == sp.sqrt(21) / 252
    assert primary == -sp.Rational(1, 4)
    # The common massless cubic convention factor at alpha'=4 is -1/2.
    return {
        "raw_44": str(scalar_44),
        "raw_84": str(scalar_84),
        "primary_raw_relative_44_convention": str(primary),
        "primary_massless_calibrated": str(primary / 2),
        "canonical_worldsheet_with_g_c_equal_1": str(-(primary / 2) / 2),
    }


output = {
    "ward_tensor_and_form_checks": ward_checks,
    "raw_44_channels": channels(pair_44),
    "raw_84_channels": channels(pair_84),
    "canonical_relative_closed_84": -12,
    "canonical_massless_comparison_closed_44": "1/2",
    "canonical_massless_comparison_closed_84": -6,
    "primary_channels_massless_calibrated": channels(primary_pair),
    "primary_amplitude_0_massless_calibrated": str(sp.factor(sp.trace(kernel_0 * primary_pair))),
    "primary_amplitude_zeta3_massless_calibrated": str(sp.factor(sp.trace(kernel_3 * primary_pair))),
    "twisted_primary_channels_massless_calibrated": channels(twisted_primary_pair),
    "twisted_primary_amplitude_0_massless_calibrated": str(sp.factor(sp.trace(kernel_0 * twisted_primary_pair))),
    "twisted_primary_amplitude_zeta3_massless_calibrated": str(sp.factor(sp.trace(kernel_3 * twisted_primary_pair))),
    "cubic_calibration": cubic_calibration(),
}
print(json.dumps(output, indent=2))
