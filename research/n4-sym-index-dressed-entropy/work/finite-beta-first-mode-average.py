#!/usr/bin/env python3
# /// script
# dependencies = ["python-flint>=0.8"]
# ///
"""Enclose the complete first-mode Gaussian average at the actual coupling.

The frozen scalar Toda recurrence supplies conditional Taylor coefficients.
Multiplication by k! performs the Gaussian average coefficientwise.  A
separate Poisson-series majorant encloses the entire omitted averaged tail.
This is a finite-rank first-mode certificate, not a higher-mode estimate.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import math
import time
from pathlib import Path

from flint import acb, arb, ctx


def load_toda():
    path = Path(__file__).with_name("finite-beta-scalar-toda.py")
    spec = importlib.util.spec_from_file_location("frozen_scalar_toda", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def averaged_tail(n, q, gamma, q_pochhammer, cutoff):
    radial_vacuum = arb(1)
    for j in range(1, n + 1):
        radial_vacuum *= 1 - abs(q)**j
    variation = abs(q_pochhammer) / radial_vacuum
    mu = n**2 * abs(gamma)
    ratio = mu / (cutoff + 2)
    assert ratio < 1
    first = variation * ((cutoff + 1) * mu.log()
                         - arb(cutoff + 2).lgamma()).exp()
    value_tail = first / (1 - ratio)
    derivative_tail = first * ((cutoff + 1) / (1 - ratio)
                               + ratio / (1 - ratio)**2)
    return value_tail, derivative_tail, variation


def perturbation_ball(n, q, gamma, log_absolute, log_variation):
    """A sufficient ball for arbitrary additional quadratic Fourier modes."""
    toda = load_toda()
    log_condition = log_variation + n**2 * gamma.real - log_absolute
    radius = (-log_condition).exp().log1p() / n**2
    beta = arb.pi() / arb(15).sqrt()
    root = acb(0, 2 * arb.pi() / 5).exp()
    p = acb(-beta, -arb.pi() / 5).exp()
    electric = p * root**2 * (beta / (2 * n**2)).exp()
    c2 = (1 - q**2) * (1 - (1 - electric**2)**2 / (1 - p**2)**2) / 2
    return {
        "tilted_variation_upper_log": toda.text(log_condition),
        "sufficient_extra_mode_l1_radius": toda.text(radius),
        "actual_second_mode_absolute": toda.text(abs(c2)),
        "actual_second_mode_inside_sufficient_ball": bool(abs(c2) < radius),
    }


def compute(n, cutoff=None, bits=None):
    toda = load_toda()
    ctx.prec = 80
    _, _, estimate, _ = toda.physical_parameter(n, "0")
    mu = n**2 * float(abs(estimate).upper())
    cutoff = cutoff or math.ceil(3.5 * mu + 20 * n * math.log(n + 1))
    bits = bits or math.ceil((3 * mu + 40 * n * math.log(n + 1))
                            / math.log(2)) + 256
    ctx.prec = bits
    q, _, gamma, delta = toda.physical_parameter(n, "0")
    started = time.monotonic()
    polynomial, q_pochhammer = toda.source_series(n, q, gamma, cutoff)
    value = acb(0)
    derivative = acb(0)
    factorial = arb(1)
    for k, coefficient in enumerate(polynomial.coeffs()):
        if k:
            factorial *= k
        term = coefficient * factorial
        value += term
        derivative += k * term
    tail, derivative_tail, variation = averaged_tail(
        n, q, gamma, q_pochhammer, cutoff)
    full_value = toda.inflate(value, tail)
    full_derivative = toda.inflate(derivative, derivative_tail)
    rooted = (-gamma).exp() * full_value
    nonzero = not full_value.contains(0)
    result = {
        "rank": n, "cutoff": cutoff, "bits": bits,
        "seconds": time.monotonic() - started,
        "q": toda.text(q), "delta": toda.text(delta),
        "gamma1": toda.text(gamma),
        "a1": toda.text(gamma / (1 - q)),
        "normalized_first_mode": toda.text(full_value),
        "rooted_first_mode": toda.text(rooted),
        "certified_nonzero": nonzero,
        "accuracy_bits": full_value.rel_accuracy_bits(),
        "polynomial_accuracy_bits": value.rel_accuracy_bits(),
        "tail_log": toda.text(tail.log()),
        "variation_log": toda.text(variation.log()),
        "normalized_log_absolute_per_n2": toda.text(abs(full_value).log()/n**2),
        "rooted_log_absolute_per_n2": toda.text(abs(rooted).log()/n**2),
        "pair_ratio_log_absolute_per_n2": toda.text(
            abs(full_value).log()/n**2 - gamma.real/n),
        "normalized_principal_argument": toda.text(full_value.arg()),
        "rooted_principal_argument": toda.text(rooted.arg()),
    }
    if nonzero:
        result["relative_tail_bound"] = toda.text(tail/abs(value))
        result["logarithmic_coupling_derivative_per_n2"] = toda.text(
            full_derivative/full_value/n**2)
        result["remaining_mode_certificate"] = perturbation_ball(
            n, q, gamma, abs(full_value).log(), variation.log())
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rank", nargs="+", type=int, default=[5, 10, 15])
    parser.add_argument("--cutoff", type=int)
    parser.add_argument("--bits", type=int)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    records = []
    for rank in args.rank:
        record = compute(rank, args.cutoff, args.bits)
        records.append(record)
        args.output.write_text(json.dumps(records, indent=2) + "\n")
        print(json.dumps({"stage": "averaged_result", **record}), flush=True)


if __name__ == "__main__":
    main()
