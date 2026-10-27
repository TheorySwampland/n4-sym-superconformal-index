# /// script
# dependencies = ["numpy", "scipy", "python-flint"]
# ///
"""Contact and complete-force diagnostics for the already saved 59 curve.

Only endpoint signs and derivative signs of listed contact brackets are
certified. Force quadrature is a discovery diagnostic, not an error enclosure.
No optimization, phase scan, or previous certificate is run here.
"""

import json
import math
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from flint import arb, ctx


def exact(value):
    value = Fraction(str(value))
    return arb(value.numerator) / value.denominator


def main():
    start = time.monotonic()
    base = Path(__file__).parent
    data = json.loads((base / "one-nome-shaped-hybrid-discovery-59.json").read_text())
    coefficients = np.asarray(data["final_coefficients"])
    modes = np.arange(1, len(coefficients) + 1)
    alpha = data["phase"]["alpha"]
    beta = np.asarray(data["phase"]["betas"])
    theta = np.asarray(data["theta"])
    weights = np.maximum(np.asarray(data["final_weights"]), 0)
    weights /= weights.sum()
    width = 2 * np.pi / len(theta)
    active = weights > 1e-7
    support = theta[active]
    ctx.prec = 192

    def height(t):
        return np.sin(np.asarray(t)[..., None] * modes) @ coefficients

    def height_prime(t):
        return np.cos(np.asarray(t)[..., None] * modes) @ (modes * coefficients)

    def certified_height(t):
        return sum((exact(c) * (int(m) * t).sin() for m, c in zip(modes, coefficients)), arb(0))

    def certified_prime(t):
        return sum((int(m) * exact(c) * (int(m) * t).cos() for m, c in zip(modes, coefficients)), arb(0))

    height_bound = sum((abs(Fraction(str(c))) for c in coefficients), Fraction(0))
    assert 2 * height_bound < 1
    max_order = math.floor(34 * float(height_bound))
    sample = np.linspace(-np.pi, np.pi, 8193)
    contacts = []
    for n in range(1, max_order + 1):
        delta = n * alpha
        fun = lambda t: height(t) - height(t - delta) - n / 17
        values = fun(sample)
        brackets = np.flatnonzero(values[:-1] * values[1:] < 0)
        for index in brackets:
            root = brentq(fun, sample[index], sample[index + 1], xtol=1e-14)
            left, right = root - 1e-7, root + 1e-7
            aa, bb = exact(left), exact(right)
            dd = n * exact(alpha)
            value_left = certified_height(aa) - certified_height(aa - dd) - arb(n) / 17
            value_right = certified_height(bb) - certified_height(bb - dd) - arb(n) / 17
            interval = aa.union(bb)
            derivative = certified_prime(interval) - certified_prime(interval - dd)
            opposite = (value_left < 0 and value_right > 0) or (value_left > 0 and value_right < 0)
            transverse = derivative > 0 or derivative < 0
            assert opposite and transverse
            partner = (root - delta + np.pi) % (2 * np.pi) - np.pi
            point_bin = int(np.floor((root + np.pi) / width)) % len(theta)
            partner_bin = int(np.floor((partner + np.pi) / width)) % len(theta)
            contacts.append({
                "order": n, "t": root, "s": partner,
                "root_bracket": [left, right],
                "left_value_enclosure": str(value_left),
                "right_value_enclosure": str(value_right),
                "derivative_enclosure": str(derivative),
                "certified_existence_and_transversality": True,
                "both_in_active_cells": bool(active[point_bin] and active[partner_bin]),
                "cell_weights": [float(weights[point_bin]), float(weights[partner_bin])],
            })

    p = np.exp(-1 / 17 + 1j * alpha)
    xs = np.exp(-1 + 1j * beta)
    q = np.prod(xs) / p
    mm = np.arange(1, 257)
    pp, qq = p**mm, q**mm
    xx = xs[:, None]**mm
    pairs = (xs[[0, 0, 1]] * xs[[1, 2, 2]])[:, None]**mm
    gg = -qq / (1 - qq) + (xx.sum(axis=0) - pairs.sum(axis=0)) / ((1 - pp) * (1 - qq))

    def complete_force(order):
        nodes, quadrature = np.polynomial.legendre.leggauss(order)
        source_angles = (theta[:, None] + width * nodes / 2).ravel()
        source_weights = (weights[:, None] * quadrature / 2).ravel()
        target = support + 1j * height(support)
        source_curve = source_angles + 1j * height(source_angles)
        difference = target[:, None] - source_curve[None, :]
        z = np.exp(1j * difference)
        kernel = 1 / np.tan(difference / 2)
        minimum_vector_factor = math.inf
        for first in range(1, 513, 16):
            kk = np.arange(first, min(first + 16, 513))
            powers = p**kk[:, None, None]
            forward, backward = powers * z, powers / z
            minimum_vector_factor = min(minimum_vector_factor, float(np.abs(1 - forward).min()), float(np.abs(1 - backward).min()))
            kernel += (1j * (backward / (1 - backward) - forward / (1 - forward))).sum(axis=0)
        for first in range(1, 257, 16):
            modes_fast = np.arange(first, min(first + 16, 257))
            zm = np.exp(1j * modes_fast[:, None, None] * difference)
            kernel += (1j * gg[modes_fast - 1, None, None] * (zm - 1 / zm)).sum(axis=0)
        return kernel @ source_weights, minimum_vector_factor

    force64, minimum64 = complete_force(64)
    force128, minimum128 = complete_force(128)
    mass_active = weights[active].sum()
    normalized_active = weights[active] / mass_active
    source_tail_width = 2 * exact(height_bound)
    pmod = (-arb(1) / 17).exp()
    fast_ratio = (-1 + source_tail_width).exp()
    vector_tail = 2 * source_tail_width.exp() * pmod**513 / ((1 - pmod) * (1 - source_tail_width.exp() * pmod**513))
    fast_tail = 260 * fast_ratio**257 / (1 - fast_ratio)
    payload = {
        "status": "listed vector-contact brackets are outward certified; force quadrature remains a numerical diagnostic",
        "input": "one-nome-shaped-hybrid-discovery-59.json",
        "phase": data["phase"],
        "curve_coefficients_as_exact_decimals": coefficients.tolist(),
        "pole_free_pair_height_bound": str(2 * height_bound),
        "contacts": contacts,
        "contact_listing_scope": "all detected sign-changing roots; no exhaustive root-count claim",
        "active_support_centers": support.tolist(),
        "active_support_outer_endpoints": [float(support.min() - width / 2), float(support.max() + width / 2)],
        "active_mass": float(mass_active),
        "force64_real": force64.real.tolist(), "force64_imaginary": force64.imag.tolist(),
        "force128_real": force128.real.tolist(), "force128_imaginary": force128.imag.tolist(),
        "force_quadrature_difference_max": float(np.max(np.abs(force128 - force64))),
        "force128_imaginary_rms": float(np.sqrt(normalized_active @ force128.imag**2)),
        "force128_imaginary_max": float(np.max(np.abs(force128.imag))),
        "minimum_sampled_vector_factor64": minimum64,
        "minimum_sampled_vector_factor128": minimum128,
        "complete_vector_force_tail_enclosure": str(vector_tail),
        "complete_fast_force_tail_enclosure": str(fast_tail),
        "force_scope": "Even Gauss rules cancel the diagonal principal singularity; close vector contacts can still prevent convergence. No quadrature error certificate or saddle equation is asserted.",
        "elapsed_seconds": time.monotonic() - start,
    }
    output = base / "one-nome-shaped-contact-diagnostic-59.json"
    output.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({
        "contacts": len(contacts),
        "contacts_in_active_cells": sum(c["both_in_active_cells"] for c in contacts),
        "force_quadrature_difference_max": payload["force_quadrature_difference_max"],
        "force128_imaginary_rms": payload["force128_imaginary_rms"],
        "force128_imaginary_max": payload["force128_imaginary_max"],
        "seconds": payload["elapsed_seconds"],
        "output": str(output),
    }), flush=True)


if __name__ == "__main__":
    main()
