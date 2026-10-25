# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Saved-data action derivative and exact boundary geometry; no new solve."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import sys
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True
from flint import acb, arb, ctx

ctx.prec = 160
ctx.threads = 1
HERE = Path(__file__).parent
engine_path = HERE / "finite-beta-linear-endpoint-continuation-39.py"
spec = importlib.util.spec_from_file_location("force39", engine_path)
force = importlib.util.module_from_spec(spec)
spec.loader.exec_module(force)
ctx.prec = 160
names = ["finite-beta-linear-endpoint-terminal-39.json", "finite-beta-terminal-response-41.json"]
records = [json.loads((HERE / name).read_text()) for name in names]
assert all(record["passed"] for record in records)


def complex_ball(value):
    if value.endswith("j"):
        re, im = value.rsplit(" + ", 1)
        return acb(arb(re), arb(im[:-1]))
    return acb(arb(value))


def error_ball(center, radius):
    return center + acb(arb(0, radius), arb(0, radius))


moment, response = records
residual = error_ball(complex_ball(moment["outer_residual_reference"]), arb(moment["outer_residual_error"]))
gp = complex_ball(response["source_derivative"])
mup = complex_ball(response["moment_derivative"])
phi_prime = -2 * residual * gp / force.c1
physical_prime = -2 * residual * mup
triangle_moment = (2 * (force.bv / 2).sin() / force.bv)**2
triangle_source = force.c1 * triangle_moment
# This decimal is a test location only, never an asserted equilibrium.
test_b = acb(arb("0.6865419267567425"), arb("-0.7739617771022639"))
branch_point = force.bv / test_b - 1
rho = arb("1.08")
semi_real, semi_imag = (rho + 1 / rho) / 2, (rho - 1 / rho) / 2
ellipse_quadratic = (branch_point.real / semi_real)**2 + (branch_point.imag / semi_imag)**2
assert ellipse_quadratic.upper() < 1
root = (branch_point - 1).sqrt() * (branch_point + 1).sqrt()
radius = (branch_point + root).abs_upper()
if radius < 1:
    radius = (branch_point - root).abs_upper()
assert radius > 1 and radius < rho
result = {
    "scope": "Outward-rounded postprocessing only: exact boundary target, saved terminal derivatives, and a force-column branch point at a test endpoint.",
    "input_sha256": {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest() for name in names},
    "force_engine_sha256": hashlib.sha256(engine_path.read_bytes()).hexdigest(),
    "precision_bits": ctx.prec, "threads": 1,
    "triangular_endpoint": str(force.bv), "triangular_first_moment": str(triangle_moment),
    "triangular_stationary_source": str(triangle_source),
    "terminal_reduced_action_endpoint_derivative": str(phi_prime),
    "terminal_reduced_action_endpoint_derivative_modulus_lower": str(phi_prime.abs_lower().lower()),
    "terminal_physical_action_endpoint_derivative": str(physical_prime),
    "test_endpoint_exact_decimal": ["0.6865419267567425", "-0.7739617771022639"],
    "first_vector_force_branch_point": str(branch_point),
    "branch_point_ellipse_quadratic": str(ellipse_quadratic),
    "branch_point_ellipse_radius_upper": str(radius),
    "branch_point_inside_coefficient_ellipse": True,
    "passed": bool(phi_prime.abs_lower() > 0 and ellipse_quadratic.upper() < 1),
}
(HERE / "finite-beta-outer-boundary-geometry-43.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
