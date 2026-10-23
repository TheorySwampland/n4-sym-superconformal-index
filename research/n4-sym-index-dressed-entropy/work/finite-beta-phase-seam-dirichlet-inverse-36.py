# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact algebra and exponent bookkeeping for the complex seam inverse.

The all-rank inverse itself is the analytic row-dominance argument in the note.
This certificate neither samples a matrix spectrum nor certifies a bulk inverse.
"""

import json
from pathlib import Path

import sympy as s


z, w, eta = s.symbols("z w eta")
phi_z = z + eta * z**2
phi_w = w + eta * w**2
a_z = s.diff(phi_z, z)
a_w = s.diff(phi_w, w)
b_z = s.diff(phi_z, z, 2)
kernel = s.log(1 + eta * (z + w))
mixed = s.diff(kernel, z, w)
diagonal = s.diff(kernel, z, 2)

assert s.factor(mixed - (a_z * a_w / (phi_z - phi_w)**2 - 1 / (z - w)**2)) == 0
assert s.factor(diagonal - (b_z / (phi_z - phi_w) - a_z**2 / (phi_z - phi_w)**2 + 1 / (z - w)**2)) == 0

alpha, beta = s.symbols("alpha beta")
delta = phi_z - phi_w
smooth_potential = alpha * delta**2 / 2 + beta * delta**4 / 4
smooth_force = alpha * delta + beta * delta**3
smooth_derivative = alpha + 3 * beta * delta**2
assert s.factor(s.diff(smooth_potential, z, 2) - a_z**2 * smooth_derivative - b_z * smooth_force) == 0
assert s.factor(s.diff(smooth_potential, z, w) + a_z * a_w * smooth_derivative) == 0

d, n = s.symbols("d n", positive=True)
log_term = 1 + s.log(2 * n / d)
tail_integral = (log_term**2 - 2 * log_term + 2) / d
assert s.simplify(s.diff(tail_integral, d) + log_term**2 / d**2) == 0

window_exponent = s.Rational(1, 4)
phase_power = window_exponent - 2
newton_power = 2 * window_exponent - 1
gap_power = window_exponent - 1
assert phase_power < 0 and newton_power < 0 and gap_power < 0

result = {
    "scope": "Exact pullback algebra, tail primitive, and sufficient asymptotic exponents only. The all-rank seam inverse is proved analytically; no global complement inverse is asserted.",
    "rational_pullback_mixed_identity": True,
    "rational_pullback_diagonal_identity": True,
    "complete_smooth_chain_rule_identity": True,
    "far_tail_integral_derivative": True,
    "window_cap": "R <= (log N)^(1/4), with any slower R tending to infinity",
    "bounded_force_exponent": {
        "phase_loss_relative_to_annulus": f"O((log log N)^2 (log N)^({phase_power}))",
        "newton_contraction_parameter": f"O((log N)^({newton_power}))",
        "displacement_relative_to_least_gap": f"O((log N)^({gap_power}))",
    },
    "conclusion_boundary": "The seam equations can be solved with the exterior fixed. The exterior force can change by O_M(R * g), and the global Schur complement is not controlled.",
}

Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
