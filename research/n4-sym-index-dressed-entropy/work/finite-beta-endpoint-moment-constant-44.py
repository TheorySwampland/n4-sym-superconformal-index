# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Outward-rounded constants for the analytic endpoint projection theorem.

This postprocessor does not solve the density or validate a new branch.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
from flint import acb, arb, ctx

ctx.prec = 160
ctx.threads = 1
pi, ii = arb.pi(), acb(0, 1)
bv = pi / 5 - ii * pi / arb(15).sqrt()
tau = bv / (2 * pi)
bath_constant = arb(551) / 1250
moment_radius = arb(1) / 8
scalar_margin = 1 / (4 * pi) - bath_constant * moment_radius
rational_margin = arb(7) / 88 - arb(551) / 10000
denominator = 1 - bv.cos()
residual_d_coefficient = -1 / (4 * denominator)
residual_b_coefficient = pi * pi / (4 * bv * bv * denominator)
fractional_log_coefficient = (pi * tau).sin()**2 / (pi * pi)
assert scalar_margin > rational_margin > arb(3) / 125
assert denominator.abs_lower() > 0 and fractional_log_coefficient.abs_lower() > 0
assert (pi / 2).exp() < 5
result = {
    "scope": "Analytic-theorem constants only; no density solve, branch continuation, or cycle assertion.",
    "precision_bits": ctx.prec, "threads": 1,
    "projection_bath_constant": str(bath_constant), "moment_ball_radius": str(moment_radius),
    "scalar_nonstationarity_margin": str(scalar_margin),
    "rational_margin_using_pi_upper": str(rational_margin),
    "denominator_one_minus_cos_bv": str(denominator),
    "denominator_modulus_lower": str(denominator.abs_lower().lower()),
    "outer_residual_coefficient_in_d": str(residual_d_coefficient),
    "outer_residual_coefficient_in_endpoint_gap_squared": str(residual_b_coefficient),
    "bare_CS_fractional_moment_d_log_d_coefficient": str(fractional_log_coefficient),
    "passed": True,
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
