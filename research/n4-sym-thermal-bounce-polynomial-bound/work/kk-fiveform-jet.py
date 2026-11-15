# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""Exact local k=3 metric/five-form jet in the Paulos eight-derivative invariant.

The local metric has eta=(-,+,...,+), external directions 0..4, and
internal directions 5..9. Unit-radius black-brane Weyl curvature is C=w*C0.
Choose q=dq=Y=0, H11=1, H22=-1, d5Y=1, Hess(Y)=third(q)=0.
All arrays and contractions use integers. The completion tensor is
T1=i*Tnum/3; Cquad=Cquad48/48 is the epsilon^2 curvature coefficient.
This computes the direct local invariant Hessian, not a reduced two-point
kernel and not its background-shift term.
"""

from fractions import Fraction
from itertools import combinations, permutations
import json

import numpy as np


def parity(values):
    return (-1) ** sum(
        values[i] > values[j]
        for i in range(len(values))
        for j in range(i + 1, len(values))
    )


def epsilon(indices, base):
    if len(set(indices)) != len(indices) or set(indices) != set(base):
        return 0
    return parity([base.index(index) for index in indices])


H = {1: 1, 2: -1}


def covariant_flux_jet(a, indices):
    """D[a;bcdef]=delta(nabla_a F_bcdef), before the triple projection."""
    if len(set(indices)) < 5 or a not in H:
        return 0
    external = [index for index in indices if index < 5]
    internal = [index for index in indices if index >= 5]
    ordered = external + internal
    sign = parity([ordered.index(index) for index in indices])
    if len(external) == 4 and internal == [5]:
        return 2 * sign * epsilon(external + [a], list(range(5))) * H[a]
    if len(external) == 1 and len(internal) == 4 and a == external[0]:
        return -2 * sign * H[a] * epsilon(internal + [5], list(range(5, 10)))
    return 0


perms = list(permutations(range(3)))
Tnum = np.zeros((10,) * 6, dtype=np.int64)
for left in combinations(range(10), 3):
    for right in combinations(range(10), 3):
        numerator = sum(
            parity(p) * parity(q)
            * covariant_flux_jet(
                a[p[0]], [a[p[1]], a[p[2]], b[q[0]], b[q[1]], b[q[2]]]
            )
            for a, b in [(left, right), (right, left)]
            for p in perms
            for q in perms
        )
        # Triple antisymmetrization and pair symmetry divide D by 72;
        # Tnum is three times this real projected tensor.
        entry = Fraction(numerator, 24)
        assert entry.denominator == 1
        if entry:
            for p in perms:
                for q in perms:
                    indices = tuple(left[i] for i in p) + tuple(right[i] for i in q)
                    Tnum[indices] = int(entry) * parity(p) * parity(q)

eta = np.ones(10, dtype=np.int64)
eta[0] = -1
assert Tnum[0, 1, 3, 2, 4, 5] == -2
assert not np.any(np.einsum("a,abcaef->bcef", eta, Tnum))


def set_section(array, a, b, value):
    array[a, b, a, b] = array[b, a, b, a] = value
    array[a, b, b, a] = array[b, a, a, b] = -value


C0 = np.zeros((10,) * 4, dtype=np.int64)
for a, b in combinations(range(5), 2):
    section = 3 if (a, b) == (0, 4) else (-1 if 0 in (a, b) or 4 in (a, b) else 1)
    set_section(C0, a, b, section * eta[a] * eta[b])

# The only metric first jet is d_5 h_munu=H_munu. The coefficient of
# epsilon^2 in R_abab is 1/4 for (a,b)=(1,2),(1,5),(2,5).
Rquad48 = np.zeros_like(C0)
for a, b in [(1, 2), (1, 5), (2, 5)]:
    set_section(Rquad48, a, b, 12)
Ricquad48 = np.zeros(10, dtype=np.int64)
Ricquad48[[1, 2, 5]] = 24
scalarquad48 = 72
Cquad48 = np.zeros_like(C0)
for a, b in combinations(range(10), 2):
    section = (
        Fraction(int(Rquad48[a, b, a, b]))
        - Fraction(int(eta[a] * Ricquad48[b] + eta[b] * Ricquad48[a]), 8)
        + Fraction(int(scalarquad48 * eta[a] * eta[b]), 72)
    )
    assert section.denominator == 1
    set_section(Cquad48, a, b, int(section))


def contract(expression, raw_arrays):
    """Contract lower-index orthonormal tensors using one eta per label."""
    arrays, used = [], set()
    for labels, raw in zip(expression.split(","), raw_arrays):
        array = raw
        for axis, label in enumerate(labels):
            if label not in used:
                shape = [1] * array.ndim
                shape[axis] = 10
                array = array * eta.reshape(shape)
                used.add(label)
        arrays.append(array)
    return int(np.einsum(expression + "->", *arrays, optimize="greedy"))


# Paulos 0804.0763v2, section 4, including its parity completion.
c4_terms = [
    (-43008, "abcd,abef,cegh,dgfh"),
    (86016, "abcd,aecf,bgeh,dgfh"),
]
c2t2_terms = [
    (30240, "abcd,abce,dfghij,efhgij"),
    (7392, "abcd,abef,cdghij,efghij"),
    (-4032, "abcd,aecf,beghij,dfghij"),
    (-4032, "abcd,aecf,bghdij,eghfij"),
    (-118272, "abcd,aefg,bcehij,dfhgij"),
    (-26880, "abcd,aefg,bcehij,dhifgj"),
    (112896, "abcd,aefg,bcfhij,dehgij"),
    (-96768, "abcd,aefg,bcheij,dfhgij"),
]

background = Fraction(
    sum(coefficient * contract(expression, [C0] * 4) for coefficient, expression in c4_terms),
    86016,
)
c4_quadratic = Fraction(
    sum(
        coefficient
        * sum(
            contract(expression, [Cquad48 if j == i else C0 for j in range(4)])
            for i in range(4)
        )
        for coefficient, expression in c4_terms
    ),
    48 * 86016,
)
raw_terms = [
    contract(expression, [C0, C0, Tnum, Tnum])
    for _, expression in c2t2_terms
]
c2t2_quadratic = -Fraction(
    sum(coefficient * value for (coefficient, _), value in zip(c2t2_terms, raw_terms)),
    9 * 86016,
)
assert background == 180
assert c4_quadratic == 10
assert c2t2_quadratic == 24
print(json.dumps({
    "T1_013_245_divided_by_i": "-2/3",
    "background_W_divided_by_w4": str(background),
    "integer_C2T2_contractions": raw_terms,
    "C2T2_epsilon2_divided_by_w2": str(c2t2_quadratic),
    "C4_epsilon2_divided_by_w3": str(c4_quadratic),
    "full_direct_W_epsilon2": "24*w^2 + 10*w^3",
    "scope": "A local on-shell scalar jet; no background-shift or integrated kernel claim",
}, indent=2))
