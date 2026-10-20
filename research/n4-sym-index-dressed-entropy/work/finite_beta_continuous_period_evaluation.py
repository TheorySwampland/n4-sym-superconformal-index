#!/usr/bin/env python3
"""Evaluate the actual rank-three continuous trace by period and source jets.

Run with uv run --with mpmath python <this-file> [--output <path>].
This is floating-point evaluation, not an interval certificate. The elliptic
model is reused from the adjacent finite_beta_rank_two_sheet_transport.py.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import mpmath as mp

from finite_beta_rank_two_sheet_transport import PhysicalCubic


def encode(value):
    return [mp.nstr(mp.re(value), 42), mp.nstr(mp.im(value), 42)]


def evaluate():
    mp.mp.dps = 45
    beta = mp.pi / mp.sqrt(15)
    delta = beta / 9
    model = PhysicalCubic(delta)
    logarithm = model.L
    p = mp.exp(logarithm)
    t = mp.exp(-delta + 2j * mp.pi / 5)
    v = p * mp.exp(4j * mp.pi / 5 + delta / 2)
    powers = [p**k for k in range(153)]

    def log_gamma(z):
        return sum(
            (k + 1)
            * (mp.log(1 - powers[k + 2] / z)
               - mp.log(1 - powers[k] * z))
            for k in range(150)
        )

    def weight(u):
        x = mp.exp(logarithm * u)
        return mp.exp(
            log_gamma(t * x) + log_gamma(t / x)
            + 2 * log_gamma(v * x) + 2 * log_gamma(v / x)
            - log_gamma(x) - log_gamma(1 / x)
        )

    def second_log_weight(u):
        x = mp.exp(logarithm * u)

        def second_log_gamma(z):
            return logarithm**2 * sum(
                (k + 1)
                * (powers[k] * z / (1 - powers[k] * z)**2
                   - (powers[k + 2] / z) / (1 - powers[k + 2] / z)**2)
                for k in range(150)
            )

        return (
            second_log_gamma(t * x) + second_log_gamma(t / x)
            + 2 * second_log_gamma(v * x) + 2 * second_log_gamma(v / x)
            - second_log_gamma(x) - second_log_gamma(1 / x)
        )

    def derivative_at_point(x, y):
        tangent = model.slope * x + model.intercept
        tangent_derivative = model.slope * y
        y_derivative = 6 * x**2 - model.g2 / 2
        return (
            (tangent_derivative - y_derivative) / (tangent - y)
            - (tangent_derivative + y_derivative) / (tangent + y)
        )

    def log_multiplier_derivative(u):
        return derivative_at_point(*model.point(u))

    def period_height(u):
        return (
            mp.re(u)
            - mp.im(u) / mp.im(model.omega) * mp.re(model.omega)
        )

    def companion_representative(r):
        natural = -2 * r
        period_shift = -mp.floor(period_height(natural))
        representative = natural + period_shift
        representative -= (
            mp.floor(mp.im(representative) / mp.im(model.omega))
            * model.omega
        )
        return representative, int(period_shift)

    constant = (
        weight(mp.mpf("0.5"))
        * weight(model.omega / 2)
        * weight(-(1 + model.omega) / 2)
        / 4
    )
    source_constant = logarithm**2 * constant

    def source_norm(lam):
        return source_constant * (lam + 1)**2 / lam

    abelian = mp.exp(
        2 * sum(mp.log(1 - p**k) for k in range(1, 150))
        + log_gamma(t) + 2 * log_gamma(v)
    )

    slope, intercept, xa = model.slope, model.intercept, model.XA
    c1 = 6 * intercept + 2 * slope * xa
    c0 = slope * model.g2 / 2 + 6 * intercept * xa + 2 * slope * xa**2
    radical = mp.sqrt(c1**2 - 8 * slope * c0)
    critical_x = [
        (-c1 + radical) / (4 * slope),
        (-c1 - radical) / (4 * slope),
    ]
    critical = []
    starts = [
        mp.mpc(real, imag)
        for real in ["0.1", "0.3", "0.5"]
        for imag in ["0.1", "0.5", "1", "2"]
    ]
    for x in critical_x:
        root = None
        for start in starts:
            try:
                candidate = mp.findroot(
                    lambda u: model.point(u)[0] - x,
                    start,
                    df=lambda u: model.point(u)[1],
                    tol=mp.mpf("1e-38"),
                    maxsteps=60,
                )
                candidate = model.reduce(candidate)
                if abs(model.point(candidate)[0] - x) < mp.mpf("1e-32"):
                    root = candidate
                    break
            except (ValueError, ZeroDivisionError):
                continue
        if root is None:
            raise ArithmeticError("Unable to invert a critical elliptic point")
        critical.extend([root, -root])

    residue_rows = []
    alpha_residues = []
    jet_residues = []
    for r in critical:
        lam = model.multiplier(r)
        derivative = mp.diff(log_multiplier_derivative, r)
        alpha = -source_norm(lam) / derivative
        natural_jet = (
            -2 * source_norm(lam) * second_log_weight(r) / derivative**2
        )
        companion, shift = companion_representative(r)
        jet = natural_jet - shift * alpha
        alpha_residues.append(alpha)
        jet_residues.append(jet)
        residue_rows.append({
            "kind": "ordinary",
            "critical_point": encode(r),
            "critical_value": encode(lam),
            "companion_representative": encode(companion),
            "period_shift": shift,
            "adjunction_residue": encode(alpha),
            "equal_lift_source_jet": encode(natural_jet),
            "source_jet_in_period_cell": encode(jet),
        })

    quadratic_zero = mp.diff(model.multiplier, model.A, 2) / 2
    for r, alpha, label in [
        (model.A, -source_constant / (2 * quadratic_zero), "zero_base"),
        (-model.A, source_constant / (2 * quadratic_zero), "pole_base"),
    ]:
        companion, shift = companion_representative(r)
        jet = -shift * alpha
        alpha_residues.append(alpha)
        jet_residues.append(jet)
        residue_rows.append({
            "kind": label,
            "critical_point": encode(r),
            "companion_representative": encode(companion),
            "period_shift": shift,
            "adjunction_residue": encode(alpha),
            "equal_lift_source_jet": encode(0),
            "source_jet_in_period_cell": encode(jet),
        })

    def elliptic_differential_coefficient(u):
        x, y = model.point(u)
        tangent = slope * x + intercept
        lam = (tangent - y) / (tangent + y)
        h = (1 - lam) / (1 + lam)
        b2 = x - h**2 * slope**2 / 4
        b1 = (
            x**2 - h**2 * slope**2 * x / 4
            - model.g2 / 4 - h**2 * slope * intercept / 2
        )
        discriminant = mp.sqrt(b2**2 - 4 * b1)
        x2, x3 = (-b2 + discriminant) / 2, (-b2 - discriminant) / 2
        d2 = derivative_at_point(x2, h * (slope * x2 + intercept))
        d3 = derivative_at_point(x3, h * (slope * x3 + intercept))
        return -source_norm(lam) / (d2 + d3)

    start = mp.mpf("0.013") * model.omega
    period = mp.quad(
        lambda s: (
            model.omega
            * elliptic_differential_coefficient(start + s * model.omega)
        ),
        [mp.mpf(i) / 32 for i in range(33)],
    )
    period_term = 2 * period / (2j * mp.pi)
    reference_rows = []
    for a in range(3):
        for b in range(3):
            if a == b == 0:
                continue
            q = (a + b * model.omega) / 3
            residue = (
                source_norm(model.multiplier(q))
                / (3 * log_multiplier_derivative(q)**2)
            )
            reference_rows.append({"torsion_label": [a, b], "residue": residue})
    reference_trace = -sum(row["residue"] for row in reference_rows)
    jet_sum = sum(jet_residues)
    trace = reference_trace + period_term - jet_sum
    return {
        "qualification": (
            "Independent period and first-jet evaluation; "
            "floating-point output, not interval certified."
        ),
        "decimal_precision": 45,
        "gamma_product_terms": 150,
        "modular_elliptic_fourier_terms": 15,
        "delta": mp.nstr(delta, 42),
        "log_p": encode(logarithm),
        "angular_period": encode(model.omega),
        "raw_norm_constant": encode(constant),
        "physical_source_constant": encode(source_constant),
        "abelian_factor": encode(abelian),
        "residue": residue_rows,
        "adjunction_residue_sum": encode(sum(alpha_residues)),
        "source_jet_sum": encode(jet_sum),
        "elliptic_period": encode(period),
        "period_term": encode(period_term),
        "reference_torsion_residue": [
            {"torsion_label": row["torsion_label"], "residue": encode(row["residue"])}
            for row in reference_rows
        ],
        "reference_trace": encode(reference_trace),
        "continuous_trace": encode(trace),
        "physical_continuous_contribution": encode(abelian**2 * trace / 6),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    text = json.dumps(evaluate(), indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text)


if __name__ == "__main__":
    main()
