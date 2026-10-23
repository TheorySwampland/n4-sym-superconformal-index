# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0", "numpy==2.3.5"]
# ///
"""Dipole and nonperiodic-interface bounds, plus a labeled density probe.

The Arb part certifies new scalar consequences of the existing period-four
Bloch certificate. The NumPy part is exploratory finite-rank evidence only.
"""

import json
from pathlib import Path

import numpy as np
import sympy as sp
from flint import acb, arb, ctx


ctx.prec = 160
theta = sp.symbols("theta", real=True)
roots = [1 + 3 * sp.I, 1 - 3 * sp.I, -5 + 15 * sp.I, -5 - 15 * sp.I]
D, C = sp.zeros(4), sp.zeros(4)
for i in range(4):
    for j in range(4):
        if i != j:
            D[i, j] = sp.cancel(-roots[i] * roots[j] / (2 * (roots[i] - roots[j]) ** 2))
            C[i, j] = sp.cancel(roots[j] / (2 * (roots[i] - roots[j])))
    D[i, i] = -sum(D[i, j] for j in range(4) if i != j)

s = theta * (1 - theta)
R = (81 * s**3 + 324 * s**2 + 540 * s + 400) / 20736
adjugate = (D + theta * C - s * sp.eye(4) / 4).adjugate().applyfunc(sp.expand)


def coefficients(expression):
    result = []
    for value in sp.Poly(expression, theta).all_coeffs():
        numerator, denominator = sp.fraction(value)
        result.append(arb(int(numerator)) / int(denominator))
    return result


def evaluate(poly, value):
    result = arb(0)
    for coefficient in poly:
        result = result * value + coefficient
    return result


poly = []
for i in range(4):
    for j in range(4):
        value = adjugate[i, j]
        derivative = sp.diff(value, theta)
        poly.append((
            coefficients(sp.re(value)), coefficients(sp.im(value)),
            coefficients(sp.re(derivative)), coefficients(sp.im(derivative)),
        ))
r_poly, dr_poly = coefficients(R), coefficients(sp.diff(R, theta))
pi = arb.pi()
a, h = 2 * arb(3).atan() / pi, arb(5).log() / pi
q = [acb(a, h), acb(-a, h), acb(2 - a, -h), acb(-2 + a, -h)]
assert 2 - 2 * a > arb(2) / 5

subdivision = 512
observed_derivative_upper = 0.0
for interval in range(subdivision):
    t = arb(2 * interval + 1) / (2 * subdivision) + arb(0, 1) / (2 * subdivision)
    r, dr = evaluate(r_poly, t), evaluate(dr_poly, t)
    assert r > 0
    for entry, (real, imag, d_real, d_imag) in enumerate(poly):
        i, j = divmod(entry, 4)
        p = acb(evaluate(real, t), evaluate(imag, t))
        dp = acb(evaluate(d_real, t), evaluate(d_imag, t))
        gauge_exponent = acb(0, 1) * pi * (q[i] - q[j]) / 2
        derivative = (gauge_exponent * t).exp() * (
            (dp + gauge_exponent * p) * r - p * dr
        ) / (pi**2 * r**2)
        derivative_bound = abs(derivative)
        assert derivative_bound < arb(2) / 5
        observed_derivative_upper = max(observed_derivative_upper, float(derivative_bound.upper()))

beta = 1 / (1 - 4 * pi * arb(19) / 700)
c0 = arb(662) / 1000
optical_dipole_cap = 4 * beta * arb(2) / 5 + 2 * c0 / (1 - 2 * pi * c0 / 32)
dipole_cap = 2 * optical_dipole_cap + arb(8) / 5 * (1 + arb(2).log())
assert dipole_cap < 12

rho = (pi / 8).exp() / 400
source_second_derivative = (
    24 * pi**2 * arb(102) / 100 * rho / (1 - rho)**2
    + 16 * pi**3 * (arb(17) / 8 * arb(102) / 100 + arb(33) / 10)
    * rho * (1 + rho) / (1 - rho)**3
)
assert source_second_derivative < 20
relative_defect_cap = (
    8 * arb(12) / (arb(3) / 10)**3 * (2 + 3 * arb(2).log())
    + arb(36) / 100 * 40 / 32
)
assert relative_defect_cap < 15000
assert arb(353237) / 1000000 / (1 - arb(15) / 100) < arb(42) / 100
assert arb(4) / 10 / (1 - arb(15) / 100) < arb(48) / 100

# This calculation is exploratory; it is not an interval certificate or an
# all-rank inverse theorem for the two different-density bulks.
q4 = np.array([
    2 / np.pi * np.arctan(3) + 1j * np.log(5) / np.pi,
    -2 / np.pi * np.arctan(3) + 1j * np.log(5) / np.pi,
    2 - 2 / np.pi * np.arctan(3) - 1j * np.log(5) / np.pi,
    -2 + 2 / np.pi * np.arctan(3) - 1j * np.log(5) / np.pi,
]) + 2
q4 = q4[np.argsort(q4.real)]
five_a = np.sqrt(52) / 7
five_roots = np.r_[np.roots([1, five_a, 1]), np.roots([1, -3.5 * five_a, 7, -1029 * five_a / 26])]
q5 = 5 * np.log(five_roots.astype(complex)) / (2j * np.pi)
q5.real[:] %= 5
q5 = q5[np.argsort(q5.real)]
q5 -= 1j * q5.imag.mean()
probe = []
for rank in [40, 80, 160, 320]:
    half = rank // 2
    position = np.r_[
        np.concatenate([4 * k + q4 for k in range(half // 4)]),
        half + np.concatenate([5 * k + q5 + 0.13j for k in range(half // 5)]),
    ] / rank
    difference = position[:, None] - position[None, :]
    np.fill_diagonal(difference, 1 / (2 * rank))
    weight = 2 * np.pi**2 / rank / np.sin(np.pi * difference)**2
    np.fill_diagonal(weight, 0)
    jacobian = weight - np.diag(weight.sum(axis=1)) + 2j * np.pi * np.eye(rank)
    inverse = np.linalg.inv(jacobian) - np.ones((rank, rank)) / (2j * np.pi * rank)
    probe.append({
        "rank": rank,
        "bare_inverse_maximum_row_sum": float(np.abs(inverse).sum(axis=1).max()),
        "bare_inverse_maximum_entry_times_N_over_logN": float(rank * np.abs(inverse).max() / np.log(rank)),
    })

result = {
    "scope": "Rigorous dipole response and small-total-variation nonperiodic perturbations of the period-four array; separate floating density-interface probe.",
    "rigorous_arithmetic": {
        "frequency_interval_count": subdivision,
        "scaled_inverse_entry_derivative_cap": "0.4",
        "observed_interval_derivative_upper": observed_derivative_upper,
        "unrounded_dipole_constant_cap": str(dipole_cap),
        "full_dipole_bound": "12 * (1 + log(1 + circular_index_distance)) / N",
        "complete_source_second_derivative_cap": str(source_second_derivative),
        "relative_global_jacobian_defect_per_total_variation": str(relative_defect_cap),
        "allowed_microscopic_total_variation": "0.00001",
        "full_nonperiodic_inverse_linf_bound": "0.42",
        "full_nonperiodic_inverse_l1_to_linf_bound": "0.48 * (1 + log(N)) / N",
    },
    "floating_density_interface_probe": {
        "status": "Exploratory float64 calculation, not a certificate or an all-rank theorem.",
        "left_bulk": "period four, color fraction 1/2",
        "right_bulk": "period five, color fraction 3/5, microscopic imaginary shift 0.13",
        "data": probe,
    },
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
