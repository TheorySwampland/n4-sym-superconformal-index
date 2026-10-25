"""Exact spline algebra and high-precision dilation-action diagnostics.

Run with uv run --with sympy --with mpmath python <this-file> --output <json>.
The proof and uniform infinite-mode bound are in the companion Markdown note.
"""

import argparse
import json
from pathlib import Path

import mpmath as mp
import sympy as sp


def exact_algebra():
    x, z, t = sp.symbols("x z t", nonzero=True)
    c0 = sp.Rational(2, 3) - x**2 + x**3 / 2
    c1 = (2 - x) ** 3 / 6
    transform = sp.integrate(c0 * sp.exp(z * x), (x, 0, 1))
    transform += sp.integrate(c1 * sp.exp(z * x), (x, 1, 2))
    formula = -sp.Rational(2, 3) / z + 2 / z**3
    formula += (sp.exp(2 * z) - 4 * sp.exp(z) + 3) / z**4
    assert sp.simplify(transform - formula) == 0
    assert sp.integrate(c0, (x, 0, 1)) + sp.integrate(c1, (x, 1, 2)) == sp.Rational(1, 2)
    assert sp.integrate(x * c0, (x, 0, 1)) + sp.integrate(x * c1, (x, 1, 2)) == sp.Rational(7, 30)
    a, z0 = 1 + t, 2 * sp.pi * sp.I
    d3 = -2 * z0 * sp.zeta(4) * t + sp.Rational(2, 3) * z0**3 * sp.zeta(2) * t**3
    bare = sp.I * sp.pi / 2 - 7 * sp.pi * sp.I * a / 15 + sp.I * sp.pi * a**2 / 6
    bare += 4 * sp.zeta(2) / (3 * z0 * a) - 4 * sp.zeta(4) / (z0 * a) ** 3
    bare -= 2 * d3 / (z0 * a) ** 4
    jet = sp.series(bare, t, 0, 5).removeO().expand()
    expected = sp.I * sp.pi / 12 + sp.I * sp.pi * t**3 / 3 - 3 * sp.I * sp.pi * t**4 / 4
    assert sp.simplify(jet - expected) == 0
    return {
        "spline_transform": str(formula),
        "bare_analytic_jet_before_logarithmic_quartic": str(expected),
        "cubic_source_deviation_bound": "17/9975 < 1/500",
        "symbolic_assertions_passed": True,
    }


def coefficients(delta, modes=40):
    beta = mp.pi / mp.sqrt(15)
    tau = -mp.mpf(1) / 10 + 1j / (2 * mp.sqrt(15))
    ds = [mp.mpf(1) / 5 + 1j * delta / (2 * mp.pi)]
    ds += [mp.mpf(3) / 10 + 1j * (beta - delta / 2) / (2 * mp.pi)] * 2
    q = mp.exp(-2j * mp.pi / tau)
    aa = [mp.exp(-2j * mp.pi * d / tau) for d in ds]
    bb = [q / a for a in aa]
    values = []
    for m in range(1, modes + 1):
        am = sum(a**m for a in aa)
        bm = sum(b**m for b in bb)
        qm = q**m
        c = (am - bm) / (m * (1 - qm))
        numer = sum((1 - d / tau) * a**m + (1 + (1 - d) / tau) * b**m for d, a, b in zip(ds, aa, bb)) - 2 * qm
        v = numer / (m * (1 - qm))
        v += (bm - am) / (2j * mp.pi * m**2 * (1 - qm))
        v += qm * (bm - am) / (tau * m * (1 - qm) ** 2)
        values.append((m, c, v))
    return values


def bare_action(a):
    z = 2j * mp.pi * a
    d = mp.polylog(5, mp.exp(2 * z)) - 4 * mp.polylog(5, mp.exp(z)) + 3 * mp.zeta(5)
    return (
        1j * mp.pi / 2 - 7j * mp.pi * a / 15 + 1j * mp.pi * a**2 / 6
        + 4 * mp.zeta(2) / (3 * z) - 4 * mp.zeta(4) / z**3 - 2 * d / z**4
    )


def source_action(a, values):
    result = 0j
    for m, c, v in values:
        angle = mp.pi * m * a
        h = (mp.sin(angle) / angle) ** 4
        derivative = 4 * h * (mp.pi * a * mp.cot(angle) - 1 / mp.mpf(m))
        result += c * derivative / (2j * mp.pi) + v * h
    return result


def encode(z):
    return {"real": mp.nstr(mp.re(z), 45), "imag": mp.nstr(mp.im(z), 45)}


def numerical_diagnostic():
    mp.mp.dps = 90
    beta = mp.pi / mp.sqrt(15)
    records = []
    for fraction in [0, mp.mpf(1) / 4]:
        delta = beta * fraction
        values = coefficients(delta)
        csum = sum(c / m for m, c, _ in values)
        vsum = sum(v for _, _, v in values)
        kappa = mp.pi / 3 - 2 * csum / mp.pi
        quartic = -mp.mpf(25) / 12 + 4 * mp.log(2) / 3 - 3j * mp.pi / 4
        quartic += 8j * csum / mp.pi + vsum
        samples = []
        for e in [mp.mpf(1) / 100, mp.mpf(1) / 1000, mp.mpf(1) / 10000]:
            a = mp.exp(1j * e)
            t = a - 1
            difference = bare_action(a) - 1j * mp.pi / 12 + source_action(a, values)
            approximation = 1j * kappa * t**3 + t**4 * (mp.log(-2j * mp.pi * t) + quartic)
            samples.append({
                "tilt": mp.nstr(e, 12),
                "action_difference": encode(difference),
                "real_action_over_tilt_cubed": mp.nstr(mp.re(difference) / e**3, 45),
                "error_over_t5_log": mp.nstr(abs(difference - approximation) / (abs(t)**5 * (1 + abs(mp.log(abs(t))))), 45),
            })
        records.append({
            "delta_over_beta": str(fraction),
            "kappa": encode(kappa),
            "quartic_constant": encode(quartic),
            "samples": samples,
        })
    return {"working_decimal_precision": mp.mp.dps, "retained_modes": 40, "diagnostic_only": True, "records": records}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = {"exact_algebra": exact_algebra(), "numerical_diagnostic": numerical_diagnostic()}
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(args.output), "exact_algebra_passed": True, "diagnostic_records": 2}))


if __name__ == "__main__":
    main()
