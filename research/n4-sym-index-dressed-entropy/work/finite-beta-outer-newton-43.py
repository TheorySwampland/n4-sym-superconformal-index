# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1"]
# ///
"""Bounded full-product outer Newton diagnostic from the certified endpoint.

Floating-point evidence only. No equilibrium or root certificate is claimed.
"""
from __future__ import annotations

import importlib.util
import json
import os
import sys
import time
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True
import numpy as np

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("continuation33", HERE / "finite-beta-one-cut-continuation-33.py")
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)
kernel = engine.Kernel()
bv = np.pi / 5 - 1j * engine.BETA
b = .7444828430811031 - .7302720623697617j
started = time.monotonic()
rows = []


def evaluate(endpoint, size):
    source, density, condition = kernel.state(endpoint, size)
    moment = engine.scalar.first_moment(endpoint, density)
    return source - kernel.head * moment, source, moment, density, condition


for iteration in range(9):
    size = 32 if iteration < 3 else 64
    residual, source, moment, density, condition = evaluate(b, size)
    step_size = min(1e-5, abs(b - bv) / 100)
    plus, minus = evaluate(b + step_size, size), evaluate(b - step_size, size)
    derivative = (plus[0] - minus[0]) / (2 * step_size)
    source_derivative = (plus[1] - minus[1]) / (2 * step_size)
    moment_derivative = (plus[2] - minus[2]) / (2 * step_size)
    step = -residual / derivative
    row = {
        "iteration": iteration, "size": size, "endpoint": engine.pair(b),
        "source": engine.pair(source), "moment": engine.pair(moment),
        "outer_residual": engine.pair(residual), "outer_derivative": engine.pair(derivative),
        "source_derivative": engine.pair(source_derivative),
        "moment_derivative": engine.pair(moment_derivative),
        "reduced_action_endpoint_derivative": engine.pair(-2 * residual * source_derivative / kernel.head),
        "physical_action_endpoint_derivative": engine.pair(-2 * residual * moment_derivative),
        "outer_residual_over_endpoint_gap_squared": engine.pair(residual / (b - bv)**2),
        "newton_step": engine.pair(step), "distance_to_vector_endpoint": float(abs(b - bv)),
        "normalized_vector_transverse_distance": float(abs(np.imag(bv / b))),
        "linear_condition": condition,
        "edge_density": engine.pair(np.dot(density, 2 * np.arange(size) + 1)),
        "first_eight_density": [engine.pair(z) for z in density[:8]],
        "last_four_density": [engine.pair(z) for z in density[-4:]],
        "elapsed_seconds": round(time.monotonic() - started, 2),
    }
    rows.append(row)
    print(json.dumps(row), flush=True)
    if abs(b - bv) < 1e-4 or abs(step) > .2:
        break
    b += step

result = {"status": "Diagnostic only; complete-product force with product cutoff 64, no physical-mode cutoff.",
          "vector_endpoint": engine.pair(bv), "rows": rows, "threads": 1}
(HERE / "finite-beta-outer-newton-43.json").write_text(json.dumps(result, indent=2) + "\n")
