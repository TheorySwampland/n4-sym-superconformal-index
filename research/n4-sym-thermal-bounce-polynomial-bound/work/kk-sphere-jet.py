# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""Ordered S5 jets of the zonal k=3 harmonic and compact metric lift.

All derivative slots are ordered from outermost to innermost:
    d3[c,a,b] = nabla_c nabla_a nabla_b Y
    d4[d,c,a,b] = nabla_d nabla_c nabla_a nabla_b Y.

Give rational t and v0 with t*t+v0*v0=1 for exact Fraction tensors.
For ordinary floating evaluation, omit v0 and it is sqrt(1-t*t).
No coordinate derivatives of a moving orthonormal frame are taken: the
arrays are covariant tensor components at one point in a frame with
grad(t)=(v0,0,0,0,0).  The formulas retain curvature commutators.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
import json
import math

import numpy as np


DIM = 5
RATIONAL_RULE = (
    (F(0), F(1), F(7145, 13824)),
    (F(3, 5), F(4, 5), F(53125, 96768)),
    (F(4, 5), F(3, 5), -F(3125, 32256)),
    (F(1), F(0), F(143, 4608)),
)


@dataclass
class SphereJet:
    y: object
    d1: np.ndarray
    d2: np.ndarray
    d3: np.ndarray
    d4: np.ndarray
    h: np.ndarray
    dh: np.ndarray
    ddh: np.ndarray


def zonal_jet(t, v0=None):
    """Return Y=t^3-3t/8 and all ordered jets through degree four.

    h[a,b]=6Y delta[a,b]+d2[a,b] is the angular coefficient in the
    compact-gauge internal metric lift.  dh[c,a,b] and ddh[d,c,a,b]
    are its covariant derivatives in that order.  Tensors use object
    dtype to retain exact rational or symbolic scalars supplied by callers.
    """
    if v0 is None:
        v0 = math.sqrt(1 - t * t)
    v = [v0, 0, 0, 0, 0]
    delta = lambda a, b: int(a == b)
    y = t**3 - F(3, 8) * t
    f1 = 3 * t * t - F(3, 8)
    f2 = 6 * t
    f3 = 6
    d1 = np.empty((DIM,), dtype=object)
    d2 = np.empty((DIM, DIM), dtype=object)
    d3 = np.empty((DIM,) * 3, dtype=object)
    d4 = np.empty((DIM,) * 4, dtype=object)
    for a in range(DIM):
        d1[a] = f1 * v[a]
    for a, b in product(range(DIM), repeat=2):
        d2[a, b] = f2 * v[a] * v[b] - t * f1 * delta(a, b)
    for c, a, b in product(range(DIM), repeat=3):
        d3[c, a, b] = (
            f3 * v[c] * v[a] * v[b]
            - (t * f2 + f1) * v[c] * delta(a, b)
            - t * f2 * (delta(c, a) * v[b] + delta(c, b) * v[a])
        )
    for d, c, a, b in product(range(DIM), repeat=4):
        d4[d, c, a, b] = (
            -t * f3 * (
                delta(d, c) * v[a] * v[b]
                + delta(d, a) * v[c] * v[b]
                + delta(d, b) * v[c] * v[a]
            )
            - (t * f3 + 2 * f2) * v[d] * v[c] * delta(a, b)
            - (f2 + t * f3) * v[d]
            * (delta(c, a) * v[b] + delta(c, b) * v[a])
            + t * (t * f2 + f1) * delta(d, c) * delta(a, b)
            + t * t * f2
            * (delta(c, a) * delta(d, b) + delta(c, b) * delta(d, a))
        )
    h = np.empty_like(d2)
    dh = np.empty_like(d3)
    ddh = np.empty_like(d4)
    for a, b in product(range(DIM), repeat=2):
        h[a, b] = 6 * y * delta(a, b) + d2[a, b]
    for c, a, b in product(range(DIM), repeat=3):
        dh[c, a, b] = 6 * d1[c] * delta(a, b) + d3[c, a, b]
    for d, c, a, b in product(range(DIM), repeat=4):
        ddh[d, c, a, b] = 6 * d2[d, c] * delta(a, b) + d4[d, c, a, b]
    return SphereJet(y, d1, d2, d3, d4, h, dh, ddh)


def sphere_jets(t, v=None):
    """Tuple interface: Y, gradY, HessY, ordered third, ordered fourth.

    The fourth array entry [c,d,a,b] is nabla_c nabla_d nabla_a nabla_b Y.
    Give v explicitly for rational inputs.  For the compact metric lift,
    nabla_c nabla_d h_ab = 6*d2[c,d]*delta_ab + d4[c,d,a,b].
    """
    j = zonal_jet(t, v)
    return j.y, j.d1, j.d2, j.d3, j.d4


def sphere_even_moment(n):
    """Normalized S5 average of t^(2n), as an exact Fraction."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("n must be a nonnegative integer")
    result = F(1)
    for j in range(n):
        result *= F(2 * j + 1, 2 * j + 6)
    return result


def mean_even_polynomial(coefficients):
    """Average sum_j coefficients[j] * (t*t)^j over unit S5."""
    return sum(c * sphere_even_moment(j) for j, c in enumerate(coefficients))


def mean_quadratic_samples(values):
    """Exact mean from the four RATIONAL_RULE samples, degree <=3 in t^2.

    This interpolation rule has one negative weight.  It computes an
    integral exactly; it is not a positivity or absolute-value estimate.
    Multiply the returned mean by pi^3 for the sphere integral.
    """
    values = tuple(values)
    if len(values) != len(RATIONAL_RULE):
        raise ValueError("exactly four samples are required")
    return sum(value * weight for value, (_, _, weight) in zip(values, RATIONAL_RULE))


def gauss_two_rule():
    """Positive two-node rule (x=t^2, weight), returned as floats.

    Exact expressions are x_±=(6±sqrt(21))/20 and
    w_±=1/2∓4sqrt(21)/63.  It is exact for degree <=3 in x.
    """
    root = math.sqrt(21)
    return (((6 - root) / 20, 0.5 + 4 * root / 63),
            ((6 + root) / 20, 0.5 - 4 * root / 63))


def _norm2(array):
    return sum(x * x for x in array.flat)


def check():
    """Verify ordered curvature identities and angular moments exactly."""
    delta = lambda a, b: int(a == b)
    jets = []
    for t, v0, _ in RATIONAL_RULE:
        assert t * t + v0 * v0 == 1
        j = zonal_jet(t, v0)
        jets.append(j)
        assert sum(j.d2[a, a] for a in range(DIM)) == -21 * j.y
        for c in range(DIM):
            assert sum(j.d3[c, a, a] for a in range(DIM)) == -21 * j.d1[c]
            assert sum(j.d3[a, a, c] for a in range(DIM)) == -17 * j.d1[c]
        for c, a, b in product(range(DIM), repeat=3):
            assert j.d3[c, a, b] == j.d3[c, b, a]
            assert j.d3[c, a, b] - j.d3[a, c, b] == (
                delta(c, b) * j.d1[a] - delta(a, b) * j.d1[c]
            )
        for d, c, a, b in product(range(DIM), repeat=4):
            assert j.d4[d, c, a, b] == j.d4[d, c, b, a]
            assert j.d4[d, c, a, b] - j.d4[c, d, a, b] == (
                delta(d, a) * j.d2[c, b] - delta(c, a) * j.d2[d, b]
                + delta(d, b) * j.d2[a, c] - delta(c, b) * j.d2[a, d]
            )
            assert j.d4[d, c, a, b] - j.d4[d, a, c, b] == (
                delta(c, b) * j.d2[d, a] - delta(a, b) * j.d2[d, c]
            )
        for a, b in product(range(DIM), repeat=2):
            assert sum(j.d4[c, c, a, b] for c in range(DIM)) == (
                -11 * j.d2[a, b] + 42 * j.y * delta(a, b)
            )
            assert sum(j.d4[a, b, c, c] for c in range(DIM)) == -21 * j.d2[a, b]
        # Normal-coordinate conversion must restore commuting partial jets.
        def dgamma(c, e, d, a):
            return F(1, 3) * (
                2 * delta(e, c) * delta(d, a)
                - delta(e, d) * delta(c, a)
                - delta(e, a) * delta(c, d)
            )

        def partial_ddh(c, d, a, b):
            return j.ddh[c, d, a, b] + sum(
                dgamma(c, e, d, a) * j.h[e, b]
                + dgamma(c, e, d, b) * j.h[a, e]
                for e in range(DIM)
            )

        for c, d, a, b in product(range(DIM), repeat=4):
            assert partial_ddh(c, d, a, b) == partial_ddh(d, c, a, b)
    for n in range(4):
        assert mean_quadratic_samples(t ** (2 * n) for t, _, _ in RATIONAL_RULE) == sphere_even_moment(n)
    # Exact Q(sqrt(21)) arithmetic checks the positive Gaussian rule too.
    def qmul(a, b):
        return (a[0] * b[0] + 21 * a[1] * b[1],
                a[0] * b[1] + a[1] * b[0])

    for n in range(4):
        total = (F(0), F(0))
        for sign in (-1, 1):
            x = (F(3, 10), F(sign, 20))
            w = (F(1, 2), -F(4 * sign, 63))
            power = (F(1), F(0))
            for _ in range(n):
                power = qmul(power, x)
            term = qmul(w, power)
            total = (total[0] + term[0], total[1] + term[1])
        assert total == (sphere_even_moment(n), 0)
    invariants = {
        "Y2": mean_quadratic_samples(j.y * j.y for j in jets),
        "dY2": mean_quadratic_samples(_norm2(j.d1) for j in jets),
        "ddY2": mean_quadratic_samples(_norm2(j.d2) for j in jets),
        "dddY2": mean_quadratic_samples(_norm2(j.d3) for j in jets),
        "ddddY2": mean_quadratic_samples(_norm2(j.d4) for j in jets),
        "h2": mean_quadratic_samples(_norm2(j.h) for j in jets),
        "dh2": mean_quadratic_samples(_norm2(j.dh) for j in jets),
        "ddh2": mean_quadratic_samples(_norm2(j.ddh) for j in jets),
    }
    assert invariants["Y2"] == F(1, 128)
    assert invariants["dY2"] == F(21, 128)
    assert invariants["ddY2"] == F(357, 128)
    assert invariants["h2"] == F(285, 128)
    return invariants


if __name__ == "__main__":
    values = check()
    print(json.dumps({
        "ordered_jet_check": "passed",
        "sphere_mean": {key: str(value) for key, value in values.items()},
        "integral_conversion": "multiply every mean by pi^3",
        "unit_tensor_conversion": "multiply quadratic outputs by 8/5",
    }, indent=2))
