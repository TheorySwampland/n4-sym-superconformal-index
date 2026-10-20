#!/usr/bin/env python3
# /// script
# dependencies = ["python-flint>=0.8"]
# ///
"""Certified finite-rank scalar conditional values from cylindrical Toda.

The source is w=N^2*y*g_1(beta/N^2), with every higher linear source zero.
Arb propagates the finite Taylor polynomial; a separate Haar majorant bounds
the entire omitted source tail.  This is a scalar computation, not the full
physical higher-mode average or an asymptotic theorem.
"""

from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path

from flint import acb, acb_poly, acb_series, arb, ctx


def physical_parameter(n: int, y: str):
    beta = arb.pi() / arb(15).sqrt()
    delta = beta / n**2
    root = acb(0, 2 * arb.pi() / 5).exp()
    q = root * (-delta).exp()
    p = acb(-beta, -arb.pi() / 5).exp()
    electric = p * root**2 * (delta / 2).exp()
    g = (1 - q) * (1 - (1 - electric)**2 / (1 - p)**2)
    w = n**2 * arb(y) * g
    return q, w, g, delta


def source_series(n: int, q: acb, w: acb, cutoff: int):
    """Return (q;q)_N H_N(w*x;q), through x^cutoff.

    E(s,x)=exp(sum c_k*l_k(x)*s^k), where l_k is the normalized
    grand determinant's rank cumulant.  The Bell recurrence computes E_n
    without l_n, then the linear Bessel recurrence determines l_n.
    A_n is the coefficient of the unnormalized grand determinant.
    """
    ctx.cap = cutoff + 1
    one = acb_series([1])
    ell = [acb_series([])]
    exponential = [one]
    canonical = [one]
    c = [acb(0)]
    vacuum_log = [acb(0)]
    d = 1 - q
    q_pochhammer = acb(1)

    for rank in range(1, n + 1):
        c.append(q**rank + q**(-rank) - 2)
        spectral = q * c[rank] / d**2
        lower = acb_series([])
        for k in range(1, rank):
            lower += k * c[k] * ell[k] * exponential[rank-k]
        lower /= rank
        alternating = acb_series([])
        for k in range(rank):
            alternating += (-1)**(rank-k-1) * exponential[k]
        forcing = (q * lower + d * alternating) / d**2
        coefficient = [acb(0)]
        for k in range(cutoff):
            coefficient.append(w * (spectral * coefficient[k] + forcing[k]) / (k+1)**2)
        ell.append(acb_series(coefficient))
        exponential.append(lower + c[rank] * ell[rank])
        vacuum_log.append((-1)**(rank+1) / (rank * (1-q**rank)))
        value = acb_series([])
        for k in range(1, rank+1):
            value += k * (ell[k] + vacuum_log[k]) * canonical[rank-k]
        canonical.append(value / rank)
        q_pochhammer *= 1 - q**rank
        print(json.dumps({"stage": "rank", "rank": rank, "target_rank": n,
                          "cutoff": cutoff, "bits": ctx.prec}), flush=True)

    normalization = q_pochhammer / q**(n*(n-1)//2)
    return canonical[n] * normalization, q_pochhammer


def tail_bound(n: int, q: acb, w: acb, q_pochhammer: acb, cutoff: int):
    """Bound value and x-derivative tails at x=1 by a positive Haar integral."""
    radius = abs(q)
    vacuum = arb(1)
    for k in range(1, n+1):
        vacuum *= 1-radius**k
    variation = abs(q_pochhammer) / vacuum
    x = n**2 * abs(w)
    ratio = x / (cutoff+2)**2
    assert ratio < 1
    term = variation * (x.log()*(cutoff+1) - 2*arb(cutoff+2).lgamma()).exp()
    tail = term / (1-ratio)
    derivative_tail = term * ((cutoff+1)/(1-ratio) + ratio/(1-ratio)**2)
    return tail, derivative_tail, variation


def inflate(z: acb, radius: arb):
    # A square enclosure contains the complex disk of the same radius.
    error = arb(0, radius.upper())
    return z + acb(error, error)


def text(z, digits=35):
    return z.str(digits, radius=True)


def zero_disk(n, q, w, q_pochhammer, polynomial, cutoff, radius, order):
    """Certify a complex disk using a locally exponential-normalized series.

    The disk is |w/w0-1| <= radius.  Cauchy's estimate on the circle of
    twice that radius bounds the omitted centered series.  The original
    entire source remainder is bounded separately on the larger disk.
    """
    radius = arb(radius)
    outer = 2*radius
    shifted = acb_poly(polynomial.coeffs())(acb_poly([1, 1]))
    center = shifted[0]
    lam_ball = shifted[1]/center
    lam = acb(lam_ball.real.mid(), lam_ball.imag.mid())
    previous_cap = ctx.cap
    ctx.cap = order+1
    local = acb_series(shifted.coeffs())/center * acb_series([0, -lam]).exp()
    deviation = abs(local[0]-1)
    for k in range(1, order+1):
        deviation += abs(local[k])*radius**k
    majorant = arb(0)
    for k in reversed(range(len(shifted))):
        majorant = outer*majorant + abs(shifted[k]/center)
    majorant *= (abs(lam)*outer).exp()
    local_tail = majorant * (radius/outer)**(order+1)/(1-radius/outer)
    source_tail, _, _ = tail_bound(n, q, w*(1+radius), q_pochhammer, cutoff)
    source_tail *= (abs(lam)*radius).exp()/abs(center)
    total = deviation + local_tail + source_tail
    ctx.cap = previous_cap
    return {
        "relative_radius": text(radius), "centered_order": order,
        "polynomial_deviation": text(deviation),
        "centered_tail": text(local_tail), "source_tail": text(source_tail),
        "total_deviation_from_one": text(total),
        "certified_zero_free": bool(total < 1),
        "domain": "|w/w0 - 1| <= relative_radius, with q fixed",
    }


def compute(n: int, y: str, cutoff: int | None, bits: int | None,
            disk_ratio=None, disk_order=160):
    ctx.prec = 80
    _, estimate, _, _ = physical_parameter(n, y)
    peak = n * math.sqrt(float(abs(estimate).upper()))
    cutoff = cutoff or math.ceil(3.2*peak + 20*n*math.log(n+1))
    bits = bits or math.ceil((6*peak + 20*n*math.log(n+1))/math.log(2) + 128)
    ctx.prec = bits
    q, w, g, delta = physical_parameter(n, y)
    started = time.monotonic()
    polynomial, q_pochhammer = source_series(n, q, w, cutoff)
    coefficient = polynomial.coeffs()
    value = sum(coefficient, acb(0))
    derivative = sum((k*z for k, z in enumerate(coefficient)), acb(0))
    tail, derivative_tail, variation = tail_bound(n, q, w, q_pochhammer, cutoff)
    full_value = inflate(value, tail)
    full_derivative = inflate(derivative, derivative_tail)
    scalar = full_value/q_pochhammer
    nonzero = not full_value.contains(0)
    result = {
        "rank": n, "y": y, "cutoff": cutoff, "bits": bits,
        "seconds": time.monotonic()-started,
        "delta": text(delta), "q": text(q), "g1": text(g), "w": text(w),
        "source_c": text(w.sqrt()/n),
        "normalized_value": text(full_value),
        "normalized_accuracy_bits": full_value.rel_accuracy_bits(),
        "certified_nonzero": nonzero,
        "polynomial_accuracy_bits": value.rel_accuracy_bits(),
        "tail_log": text(tail.log()), "variation_log": text(variation.log()),
        "normalized_log_absolute_per_n2": text(abs(full_value).log()/n**2),
        "scalar_log_absolute_per_n2": text(abs(scalar).log()/n**2),
        "scalar_principal_argument": text(scalar.arg()),
        "normalized_principal_argument": text(full_value.arg()),
    }
    if nonzero:
        result["source_moment"] = text(full_derivative/(n*w.sqrt()*full_value))
        result["tail_relative_upper"] = text(tail/abs(value))
    if disk_ratio is not None:
        result["zero_disk"] = zero_disk(n, q, w, q_pochhammer, polynomial,
                                         cutoff, disk_ratio, disk_order)
        result["seconds"] = time.monotonic()-started
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rank", type=int, nargs="+", default=[5])
    parser.add_argument("--y", nargs="+", default=["0.25", "1"])
    parser.add_argument("--cutoff", type=int)
    parser.add_argument("--bits", type=int)
    parser.add_argument("--disk-ratio", help="Certify |w/w0-1| <= this radius.")
    parser.add_argument("--disk-order", type=int, default=160)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = []
    for n in args.rank:
        for y in args.y:
            record = compute(n, y, args.cutoff, args.bits, args.disk_ratio,
                             args.disk_order)
            result.append(record)
            args.output.write_text(json.dumps(result, indent=2)+"\n")
            print(json.dumps({"stage": "result", **record}), flush=True)


if __name__ == "__main__":
    main()
