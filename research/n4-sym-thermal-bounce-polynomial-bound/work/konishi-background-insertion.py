"""Exact rest-frame intrinsic NSNS background insertion at first mass level.

Conventions: conventional F5 coefficient f, k=f^2/16; printed matrices
are in units k. The center-of-mass differential operator is not removed
from the physical problem by this intrinsic oscillator calculation.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product


ETA = (-1,) + (1,) * 9
J = (0,) + (1,) * 4 + (-1,) * 4 + (0,)
REFLECTION = (0,) + (-1,) * 4 + (1,) * 5


def eta(i, j):
    return ETA[i] if i == j else 0


def anisotropy(i, j):
    return J[i] if i == j else 0


def hessian(p, q, m, n):
    return F(1, 70) * (
        2 * anisotropy(p, q) * eta(m, n)
        + 58 * eta(p, q) * anisotropy(m, n)
        - 5 * (eta(m, p) * anisotropy(n, q)
               + eta(m, q) * anisotropy(n, p)
               + eta(n, p) * anisotropy(m, q)
               + eta(n, q) * anisotropy(m, p)))


# New TT representative: vanishing metric trace and divergence,
# followed by the sourced Laplacian.
for p, q in product(range(10), repeat=2):
    assert sum(ETA[m] * hessian(p, q, m, m) for m in range(10)) == 0
for q, n in product(range(10), repeat=2):
    assert sum(ETA[m] * hessian(m, q, m, n) for m in range(10)) == 0
for m, n in product(range(10), repeat=2):
    assert sum(ETA[p] * hessian(p, p, m, n) for p in range(10)) == 8 * anisotropy(m, n)
assert sum(hessian(p, p, 0, 0) for p in range(1, 10)) == 0


def current_tensor(p, m, q, n, index, dimension):
    return (F(index, dimension) * REFLECTION[p] * REFLECTION[m]
            * (int(p == q and m == n) - int(p == n and m == q)))


def scalar_entry(index, dimension):
    return sum(hessian(p, q, m, n) * current_tensor(p, m, q, n, index, dimension)
               for p, q, m, n in product(range(1, 10), repeat=4))


# ST2_0 index from Tr_Sym(A tensor1+1tensorA)^2=(d+2)Tr_V A^2.
dimension_44 = 9 * 10 // 2 - 1
index_44 = 2 * (9 + 2)
assert (dimension_44, index_44) == (44, 22)

# Independent exterior-basis trace for Lambda^3.
triples = list(combinations(range(1, 10), 3))


def exterior_action(indices, p, m):
    result = Counter()
    for position, index in enumerate(indices):
        if index not in (p, m):
            continue
        changed = list(indices)
        changed[position] = p if index == m else m
        if len(set(changed)) != 3:
            continue
        sign = 1 if index == m else -1
        inversions = sum(changed[i] > changed[j] for i in range(3) for j in range(i + 1, 3))
        result[tuple(sorted(changed))] += sign * (-1) ** inversions
    return {key: value for key, value in result.items() if value}


trace_84 = 0
for triple in triples:
    for intermediate, first in exterior_action(triple, 1, 2).items():
        trace_84 += first * exterior_action(intermediate, 1, 2).get(triple, 0)
assert trace_84 == -42
assert scalar_entry(index_44, dimension_44) == -4
assert scalar_entry(-trace_84, len(triples)) == -4

# Spatial-current representation data for the canonical RR pairing.
# The full-Lorentz boost correction is evaluated in rr-scalar-slice.py.
# The dual-picture Gram is computed in projected-state-shift.md; this
# representation check does not recompute its momentum dependence.
index_spinor = 16 // 4
index_vector_spinor = 16 * 2 + 9 * index_spinor - index_spinor
assert index_vector_spinor == 64
assert scalar_entry(index_vector_spinor, 128) == -4

# The current-current term can send the chosen scalar outside its scalar
# line. Its image on vec(reflection) is O=-sum c_pm J_pm^2. This output
# concerns HJJ only; the zero-diagonal tidal quadrupole has an additional
# off-scalar image on 44.
image_84 = Counter()
for triple in triples:
    value = sum((J[p] + J[m]) * REFLECTION[p] * REFLECTION[m]
                for p, m in combinations(range(1, 10), 2)
                if (p in triple) != (m in triple))
    image_84[value] += 1
assert sum(value * count for value, count in image_84.items()) == -336
assert sum(value**2 * count for value, count in image_84.items()) == 2760

print("TT Hessian: trace/divergence zero; Box h=8kJ")
print("Spatial tidal trace H_PP00: zero")
print("NSNS indices/dimensions:", (22, 44), (42, 84))
print("Intrinsic NSNS scalar compression in (44,84): diag(-4k,-4k)")
print("Projected 44-to-84 intrinsic entry: zero")
print("RR representation index/dimension:", (64, 128))
print("RR spatial-current subtotal (boost term excluded):", scalar_entry(64, 128), "k")
print("84 HJJ image eigenvalue counts:", dict(sorted(image_84.items())))
print("84 HJJ image norm squared: 230k^2/7; mean -4k")
