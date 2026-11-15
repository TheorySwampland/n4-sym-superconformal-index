# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""C^4 second-curvature-jet and volume piece for the compact k=3 lift.

This deliberately excludes the 6*C0^2*C1^2 term, computed with the complete
linear supercurvature elsewhere, and excludes nonlinear KK tadpole conversion.
All arithmetic after common-denominator scaling is integer/Fraction arithmetic.
External orthonormal signature is Euclidean; directions 0,1 are time/radial.
"""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import importlib.util
import json
from math import lcm
import sys

import numpy as np

spec = importlib.util.spec_from_file_location(
    "kk_sphere_jet", Path(__file__).with_name("kk-sphere-jet.py"))
sphere = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = sphere
spec.loader.exec_module(sphere)

DIM = 10
DELTA = np.eye(DIM, dtype=np.int64)


def section(tensor, a, b, value):
    tensor[a, b, a, b] = tensor[b, a, b, a] = value
    tensor[a, b, b, a] = tensor[b, a, a, b] = -value


def background(w):
    r = np.zeros((DIM,) * 4, dtype=np.int64)
    c = np.zeros_like(r)
    for a, b in combinations(range(5), 2):
        v = 3 if (a, b) == (0, 1) else (-1 if a < 2 or b < 2 else 1)
        section(c, a, b, w * v)
        section(r, a, b, -1 + w * v)
    for a, b in combinations(range(5, 10), 2):
        section(r, a, b, 1)
    return r, c


def weyl72(r):
    ric = np.einsum('cacb->ab', r)
    scal = int(np.trace(ric))
    out = 72 * r.copy()
    out -= 9 * (
        np.einsum('ac,bd->abcd', DELTA, ric)
        - np.einsum('ad,bc->abcd', DELTA, ric)
        - np.einsum('bc,ad->abcd', DELTA, ric)
        + np.einsum('bd,ac->abcd', DELTA, ric))
    out += scal * (
        np.einsum('ac,bd->abcd', DELTA, DELTA)
        - np.einsum('ad,bc->abcd', DELTA, DELTA))
    return out


_, CUNIT = background(1)
C4 = [(-1, 'abcd,abef,cegh,dgfh'), (2, 'abcd,aecf,bgeh,dgfh')]
GRAD2 = np.zeros_like(CUNIT)
for coefficient, expression in C4:
    labels = expression.split(',')
    for slot in range(4):
        others = [label for i, label in enumerate(labels) if i != slot]
        GRAD2 += coefficient * np.einsum(
            ','.join(others) + '->' + labels[slot], CUNIT, CUNIT, CUNIT,
            optimize='greedy')
assert sum(int(a) * int(b) for a, b in zip(GRAD2.flat, CUNIT.flat)) == 8 * 180


def compact_jets(q, dq, hq, sj):
    h = np.zeros((DIM, DIM), dtype=object)
    dh = np.zeros((DIM,) * 3, dtype=object)  # h_ab;c
    ddh = np.zeros((DIM,) * 4, dtype=object)  # nabla_c nabla_d h_ab
    for a, b in product(range(5), repeat=2):
        de = int(a == b)
        h[a, b] = -3 * q * sj.y * de
        for c in range(5):
            dh[a, b, c] = -3 * dq[c] * sj.y * de
        for c in range(5):
            dh[a, b, c + 5] = -3 * q * sj.d1[c] * de
        for c, d in product(range(5), repeat=2):
            ddh[a, b, c, d] = -3 * hq[c, d] * sj.y * de
            ddh[a, b, c, d + 5] = ddh[a, b, d + 5, c] = -3 * dq[c] * sj.d1[d] * de
            ddh[a, b, c + 5, d + 5] = -3 * q * sj.d2[c, d] * de
    for a, b in product(range(5), repeat=2):
        h[a + 5, b + 5] = q * sj.h[a, b]
        for c in range(5):
            dh[a + 5, b + 5, c] = dq[c] * sj.h[a, b]
            dh[a + 5, b + 5, c + 5] = q * sj.dh[c, a, b]
        for c, d in product(range(5), repeat=2):
            ddh[a + 5, b + 5, c, d] = hq[c, d] * sj.h[a, b]
            ddh[a + 5, b + 5, c, d + 5] = ddh[a + 5, b + 5, d + 5, c] = dq[c] * sj.dh[d, a, b]
            ddh[a + 5, b + 5, c + 5, d + 5] = q * sj.ddh[c, d, a, b]
    denom = 1
    for tensor in (h, dh, ddh):
        for x in tensor.flat:
            denom = lcm(denom, F(x).denominator)
    tensors = tuple(np.array([int(F(x) * denom) for x in tensor.flat], dtype=np.int64).reshape(tensor.shape)
                    for tensor in (h, dh, ddh))
    return denom, tensors


def remaining_density(q, dq, hq, sj, w, prepared=None):
    denominator, (h, dh, ddh) = compact_jets(q, dq, hq, sj) if prepared is None else prepared
    r0, c0 = background(w)
    assert np.array_equal(weyl72(r0), 72 * c0)
    assert np.array_equal(h, np.diag(np.diag(h)))
    # The ordinary RNC metric jet is g_ab,cd = -(R_acbd+R_adbc)/3.
    g2num = -(r0.transpose(0, 2, 1, 3) + r0.transpose(0, 2, 3, 1))
    # Six times partial_c Gamma^e_da.
    gd6 = np.zeros((DIM,) * 4, dtype=np.int64)
    for e, d, a, c in product(range(DIM), repeat=4):
        gd6[e, d, a, c] = g2num[e, a, d, c] + g2num[e, d, a, c] - g2num[d, a, e, c]
    coord6 = 6 * ddh.copy()
    for a, b, c, d in product(range(DIM), repeat=4):
        coord6[a, b, c, d] += gd6[b, d, a, c] * h[b, b] + gd6[a, d, b, c] * h[a, a]
    assert np.array_equal(coord6, coord6.transpose(0, 1, 3, 2))
    r1num = np.zeros_like(r0)  # 12*D times lower-index R1
    for a, b, c, d in product(range(DIM), repeat=4):
        r1num[a, b, c, d] = coord6[a, d, b, c] + coord6[b, c, a, d] - coord6[a, c, b, d] - coord6[b, d, a, c]
    gamma2 = np.zeros((DIM,) * 3, dtype=np.int64)  # 2D times lowered Gamma1
    for e, a, b in product(range(DIM), repeat=3):
        gamma2[e, a, b] = dh[e, b, a] + dh[e, a, b] - dh[a, b, e]
    r2num = np.einsum('ebc,ead->abcd', gamma2, gamma2) - np.einsum('ebd,eac->abcd', gamma2, gamma2)
    hd = np.diag(h)
    sums = hd[:, None, None, None] + hd[None, :, None, None] + hd[None, None, :, None] + hd[None, None, None, :]
    sums2 = hd[:, None, None, None]**2 + hd[None, :, None, None]**2 + hd[None, None, :, None]**2 + hd[None, None, None, :]**2
    orth1 = r1num - 6 * sums * r0  # denominator12D
    orth2 = 6 * r2num - sums * r1num + 3 * (sums**2 + 2 * sums2) * r0  # denominator24D²
    c1num, c2num = weyl72(orth1), weyl72(orth2)
    dot1 = sum(int(a) * int(b) for a, b in zip(GRAD2.flat, c1num.flat)) * w**3
    dot2 = sum(int(a) * int(b) for a, b in zip(GRAD2.flat, c2num.flat)) * w**3
    linear = F(dot1, 2 * 12 * denominator * 72)
    quadratic_jet = F(dot2, 2 * 24 * denominator**2 * 72)
    trace = sum(int(x) for x in hd)
    trace2 = sum(int(x)**2 for x in hd)
    volume1, volume2 = F(trace, 2 * denominator), F(trace**2 - 2 * trace2, 8 * denominator**2)
    return quadratic_jet + volume1 * linear + volume2 * 180 * w**4


def average(q, dq, hq, w):
    values = [remaining_density(q, dq, hq, sphere.zonal_jet(t, v), w)
              for t, v, _ in sphere.RATIONAL_RULE]
    # The zonal harmonic has normalized sphere mean Y²=1/128.
    return 128 * sphere.mean_quadratic_samples(values)


def coefficient_at(w):
    zero = np.zeros(5, dtype=object)
    hzero = np.zeros((5, 5), dtype=object)
    gA, gB = zero.copy(), zero.copy()
    gA[0], gB[2] = 1, 1
    cA = average(0, gA, hzero, w)
    cB = average(0, gB, hzero, w)
    hbase = np.eye(5, dtype=object) * -F(3, 5)
    shifted = hbase.copy()
    shifted[0, 0] += 1
    shifted[2, 2] -= 1
    baseline = average(1, zero, hbase, w)
    b = average(1, zero, shifted, w) - baseline
    a = baseline + F(6, 5) * b
    return dict(q2=a, q_hess_A=b, grad_A2=cA, grad_B2=cB)


def main():
    conformal = (1, (np.eye(10, dtype=np.int64),
                     np.zeros((10,) * 3, dtype=np.int64),
                     np.zeros((10,) * 4, dtype=np.int64)))
    for w in (1, 2):
        # sqrt(g)W scales as (1+epsilon) in ten dimensions. Its full
        # quadratic coefficient is zero; the excluded C1-square is +6W0.
        assert remaining_density(None, None, None, None, w, conformal) == -1080*w**4
    data = {w: coefficient_at(w) for w in (1, 2, 3)}
    result = {}
    for key in data[1]:
        a = 2 * data[1][key] - data[2][key] / 8
        b = data[2][key] / 8 - data[1][key]
        assert data[3][key] == 27 * a + 81 * b
        result[key] = dict(w3=str(a), w4=str(b))
    print(json.dumps({"compact_metric_second_jet_and_volume": result,
                      "scope": "Excludes C1-squared, five-form, and nonlinear KK tadpole terms"}, indent=2))


if __name__ == '__main__':
    main()
