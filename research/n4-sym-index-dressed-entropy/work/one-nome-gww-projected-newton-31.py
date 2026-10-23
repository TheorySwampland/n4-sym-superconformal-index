# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Small exploratory Newton solve inside the one-parameter GWW cut family."""

import importlib.util
import json
from pathlib import Path

import numpy as np

source = Path(__file__).with_name("one-nome-gww-full-bath-31.py")
spec = importlib.util.spec_from_file_location("bath", source)
bath = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bath)

theta_physical = 1.3
epsilon = 3 * theta_physical / 51
tilt = (np.pi / 2 + 2 * np.pi) / (3 * theta_physical)
p = np.exp(-epsilon * (1 + 1j * tilt))
q = p**50
xi = 1j * np.exp(-theta_physical)
f1 = 1 - (1 - xi) ** 3 / ((1 - p) * (1 - q))
g0 = (f1 + np.sqrt(f1**2 - f1)) / 2

terms = [(p**n, 1) for n in range(1, 401)]
terms += [(q**n, 1) for n in range(1, 9)]
for b in range(8):
    for a in range(400):
        base = p**a * q**b
        terms.extend([(xi**2 * base, 3), (xi * base, -3)])

order = 48
j = np.arange(1, order + 1, dtype=float)
nodes = np.cos(np.pi * j / (order + 1))
weights = 2 * np.sin(np.pi * j / (order + 1)) ** 2 / (order + 1)
pair_weight = weights[:, None] * weights[None, :]


def evaluate(g):
    theta = 2 * np.arcsin(nodes / np.sqrt(2 * g))
    endpoint = 2 * np.arcsin(1 / np.sqrt(2 * g))
    if g.real <= 0.1 or 2 * abs(endpoint.imag) >= 1.25 or abs(g) >= 100:
        return None
    difference = theta[:, None] - theta[None, :]
    x = np.exp(1j * difference)
    value, force = bath.pair_sum_and_force(x, terms)
    row_force = force @ weights
    theta_prime = -np.tan(theta / 2) / g
    gradient = -0.5 / g + np.sum(weights * theta_prime * row_force)
    residual = row_force + 2 * g * np.sin(theta)
    real_action = -0.5 * np.log(abs(2 * g)) - 0.25
    real_action += 0.5 * np.real(np.sum(pair_weight * value))
    return {
        "g": bath.complex_pair(g),
        "projected_gradient": bath.complex_pair(gradient),
        "projected_gradient_abs": float(abs(gradient)),
        "full_reference_action_real": float(real_action),
        "residual_force_weighted_rms": float(
            np.sqrt(np.sum(weights * np.abs(residual) ** 2))
        ),
        "residual_force_max": float(np.max(np.abs(residual))),
        "endpoint": bath.complex_pair(endpoint),
        "chiral_radial_margin": float(1.3 - 2 * abs(endpoint.imag)),
    }


def main():
    points = []
    g = g0
    step_size = 0.01
    for iteration in range(8):
        current = evaluate(g)
        if current is None:
            break
        current["iteration"] = iteration
        points.append(current)
        print(
            f"iter={iteration} g={g} gradient={current['projected_gradient']} "
            f"ReS={current['full_reference_action_real']:.10g} "
            f"rms={current['residual_force_weighted_rms']:.10g}",
            flush=True,
        )
        gradient = complex(*current["projected_gradient"])
        if abs(gradient) < 1e-7:
            break
        increment = step_size * max(1, abs(g))
        plus, minus = evaluate(g + increment), evaluate(g - increment)
        if plus is None or minus is None:
            break
        derivative = (
            complex(*plus["projected_gradient"])
            - complex(*minus["projected_gradient"])
        ) / (2 * increment)
        if abs(derivative) < 1e-8:
            break
        newton_step = -gradient / derivative
        accepted = False
        for power in range(7):
            candidate_g = g + newton_step / 2**power
            candidate = evaluate(candidate_g)
            if candidate is not None and candidate["projected_gradient_abs"] < abs(gradient):
                g = candidate_g
                accepted = True
                break
        if not accepted:
            break
    output = {
        "status": "diagnostic projected shape solve, not a full-density saddle",
        "quadrature_order": order,
        "product_cutoff": {"p": 400, "q": 8},
        "finite_difference_relative_step": step_size,
        "points": points,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
