"""Complete analytic support-circle discovery for finite stable moment witnesses.

This first stage evaluates full generating functions, rather than discarding
their coefficient tail. Floating circle samples are discovery only. The
physical factor/source truncations have separate analytic bounds.

Run: uv run --with numpy --with scipy --with python-flint python <this-file>
"""

import json
import math
import os
import sys
from pathlib import Path

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np
from flint import acb, arb, ctx
from scipy.optimize import linprog

BASE = Path(__file__).parent
INPUT_NAME = "one-nome-positive-moment-grid-52.json" if "--grid" in sys.argv else "one-nome-positive-moment-discovery-52.json"
DATA = json.loads((BASE / INPUT_NAME).read_text())
PHYSICAL = DATA["physical_data"]
ORDER = PHYSICAL["order"]
P_CUTOFF = 260
SOURCE_CUTOFF = 100
ANGLE_COUNT = 4096
ctx.prec = 256

theta = arb(13) / 10
p_ball = acb(-theta / 17, -5 * arb.pi() / 102).exp()
q_ball = p_ball**50
xi_ball = acb(0, (-theta).exp())
f1 = (3 * xi_ball - 3 * xi_ball**2 - p_ball - q_ball + 2 * p_ball * q_ball) / ((1 - p_ball) * (1 - q_ball))
phase0 = -(1 - f1).arg() / 2
radius = arb(9) / 10
phase = (phase0.sin() * (1 - radius**2) / ((1 - radius**2)**2 + (2 * radius * phase0.sin() / (arb(49) / 100))**2).sqrt()).asin()
c_ball = acb(radius * phase.cos(), radius * phase.sin())


def mid_complex(value):
    return complex(float(value.real.mid()), float(value.imag.mid()))


c = mid_complex(c_ball)
p = mid_complex(p_ball)
q = mid_complex(q_ball)
xi = mid_complex(xi_ball)
a = PHYSICAL["automorphism_a"]
B = PHYSICAL["B"]
ks = np.arange(1, ORDER + 1)
sqrt_k = np.sqrt(ks)
angle = 2 * np.pi * np.arange(ANGLE_COUNT) / ANGLE_COUNT
circle = np.exp(1j * angle)
monomial = circle[:, None] ** ks[None, :] / sqrt_k[None, :]
tau_function = np.zeros(ANGLE_COUNT, complex)
H_function = np.zeros((ANGLE_COUNT, ORDER), complex)

# Arb supplies the non-p source coefficients once. The circle evaluation
# below is vectorized floating discovery, and is not labelled a certificate.
source_ball = []
coefficient_ball = []
for m in range(1, SOURCE_CUTOFF + 1):
    source_ball.append(3 * (xi_ball**m - xi_ball**(2 * m)) / ((1 - p_ball**m) * (1 - q_ball**m)) - q_ball**m / (1 - q_ball**m))
    previous = c_ball**m
    current = m * (1 - c_ball**2) * previous / c_ball
    row = []
    for k in range(1, ORDER + 1):
        row.append(arb(k).sqrt() * current)
        following = ((m * (1 - c_ball**2) - k * (1 + c_ball**2)) * current - c_ball * (k - 1) * previous) / (c_ball * (k + 1))
        previous, current = current, following
    coefficient_ball.append(row)
source = np.array([mid_complex(value) for value in source_ball])
coefficient = np.array([[mid_complex(value) for value in row] for row in coefficient_ball])

for conjugate in (False, True):
    cc = c.conjugate() if conjugate else c
    pp = p.conjugate() if conjugate else p
    gg = source.conjugate() if conjugate else source
    vv = coefficient.conjugate() if conjugate else coefficient
    # Entrywise real part of the coefficient array, not pointwise real
    # part of the analytic generating function.
    local_tau = -np.log(1 + cc * circle)
    local_H = np.zeros_like(H_function)
    for n in range(1, P_CUTOFF + 1):
        factor = pp**n
        d = cc * (1 - factor) / (1 - factor * cc**2)
        t = factor * (1 - cc**2)**2 / (1 - factor * cc**2)**2
        mapped = -d + t * circle / (1 + d * circle)
        local_H -= (mapped[:, None] ** ks[None, :] - (-d) ** ks[None, :]) / sqrt_k[None, :]
        local_tau += np.log(1 + d * circle) - np.log(1 + cc * circle)
    mapped = (circle + cc) / (1 + cc * circle)
    orders = np.arange(1, SOURCE_CUTOFF + 1)
    differences = mapped[:, None] ** orders[None, :] - cc ** orders[None, :]
    local_H += (differences * (gg / orders)[None, :]) @ vv
    local_tau += differences @ (gg * cc**orders / orders)
    H_function += local_H / 2
    tau_function += local_tau / 2

direction = json.loads((BASE / "one-nome-chiral-rank-one-certificate-51.json").read_text())
u = np.array(direction["fixed_direction_numerator"][:15], float) / direction["fixed_direction_denominator"]
mapped = (circle + a) / (1 + a * circle)
u_function = (mapped[:, None] ** np.arange(1, 16)[None, :] - a ** np.arange(1, 16)[None, :]) @ (u / np.sqrt(np.arange(1, 16)))

# Remove the first harmonic because the actual shape is centered.
tau_function -= PHYSICAL["tau_full1"] * circle
H_function -= circle[:, None] * np.array(PHYSICAL["H_full_row1"])[None, :]
u_function -= PHYSICAL["u_c_full"][0] * circle
H_function = H_function[:, 1:]
monomial = monomial[:, 1:]
A = np.array(PHYSICAL["A"])
uc = np.array(PHYSICAL["u_c"])
retained = np.arange(2, ORDER + 1)
recovered_H = np.fft.fft(H_function, axis=0)[retained] / ANGLE_COUNT * np.sqrt(retained)[:, None]
recovered_tau = np.fft.fft(tau_function)[retained] / ANGLE_COUNT * np.sqrt(retained)
recovered_uc = np.fft.fft(u_function)[retained] / ANGLE_COUNT * np.sqrt(retained)
coefficient_comparison = {
    "H_max_absolute_difference": float(np.max(np.abs(recovered_H - np.array(PHYSICAL["H"])))),
    "tau_max_absolute_difference": float(np.max(np.abs(recovered_tau - np.array(PHYSICAL["tau"])))),
    "uc_max_absolute_difference": float(np.max(np.abs(recovered_uc - uc))),
}
print(json.dumps({"coefficient_comparison": coefficient_comparison}), flush=True)

rows = []
for row in DATA["case"]:
    zeta = complex(*row["zeta"])
    y0 = np.array(row["y_real"]) + 1j * np.array(row["y_imag"])
    residual = (tau_function + (H_function - monomial) @ y0.conjugate()
                + (math.sqrt(6) * zeta.conjugate() - 6 * B - 6 * np.dot(uc, y0.conjugate())) * u_function)
    # r + 2 Re(conj(lambda) w) >= 2 Re residual(w).
    fit = linprog([1., 0., 0.], A_ub=np.column_stack([-np.ones(ANGLE_COUNT), -2 * circle.real, -2 * circle.imag]),
                  b_ub=-2 * residual.real, bounds=[(None, None)] * 3, method="highs")
    assert fit.success
    support, lambda_real, lambda_imag = fit.x
    sigma = (PHYSICAL["scalar_real"] - abs(zeta)**2 + 2 * math.sqrt(6) * B * zeta.real - 6 * B**2)
    quadratic = float(np.vdot(y0, A @ y0).real)
    maximum_index = int(np.argmax(2 * residual.real - 2 * (lambda_real * circle.real + lambda_imag * circle.imag)))
    result = {"label": row["label"], "zeta": row["zeta"], "finite_action": row["finite_action"],
              "complete_sampled_support": float(support), "lambda": [float(lambda_real), float(lambda_imag)],
              "sampled_complete_rate": float(sigma + quadratic + support),
              "maximum_angle": float(angle[maximum_index]), "finite_quadratic": quadratic,
              "scalar": float(sigma)}
    rows.append(result)
    print(json.dumps(result), flush=True)

OUTPUT_NAME = "one-nome-positive-moment-circle-grid-52.json" if "--grid" in sys.argv else Path(__file__).with_suffix('.json').name
(BASE / OUTPUT_NAME).write_text(json.dumps({
    "status": "Floating complete analytic support-circle discovery; circle intervals and physical tails not yet certified.",
    "angle_count": ANGLE_COUNT, "p_factor_cutoff": P_CUTOFF, "source_cutoff": SOURCE_CUTOFF,
    "coefficient_comparison": coefficient_comparison, "case": rows}, indent=2) + '\n')
