# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Diagnostic full-product action and force on the proposed complex GWW cut.

This is numerical exploration, not a contour or saddle certificate.  The
continued theta/gamma product is evaluated directly; the divergent Fourier
bath on this cut is never used.
"""

import json
from pathlib import Path

import numpy as np


def pair_sum_and_force(x, coefficients):
    value = np.zeros_like(x, dtype=np.complex128)
    force = np.zeros_like(x, dtype=np.complex128)
    inverse = 1 / x
    for coefficient, multiplicity in coefficients:
        left = coefficient * x
        right = coefficient * inverse
        value += multiplicity * (np.log1p(-left) + np.log1p(-right))
        force += multiplicity * 1j * (
            -left / (1 - left) + right / (1 - right)
        )
    return value, force


def complex_pair(z):
    return [float(np.real(z)), float(np.imag(z))]


def evaluate(order, p, q, xi, f1, g):
    # Semicircle density on [-1,1], exactly the positive GWW cut parameter.
    j = np.arange(1, order + 1, dtype=float)
    nodes = np.cos(np.pi * j / (order + 1))
    weights = 2 * np.sin(np.pi * j / (order + 1)) ** 2 / (order + 1)
    theta = 2 * np.arcsin(nodes / np.sqrt(2 * g))
    difference = theta[:, None] - theta[None, :]
    x = np.exp(1j * difference)
    pair_weight = weights[:, None] * weights[None, :]
    p_terms = [(p**n, 1) for n in range(1, 601)]
    q_terms = [(q**n, 1) for n in range(1, 13)]
    chiral_terms = []
    for b in range(12):
        for a in range(600):
            base = p**a * q**b
            chiral_terms.extend([(xi**2 * base, 3), (xi * base, -3)])
    components = {}
    complete_value = np.zeros_like(x)
    complete_force = np.zeros_like(x)
    for name, terms in [
        ("p_vector", p_terms),
        ("q_vector", q_terms),
        ("chiral", chiral_terms),
    ]:
        value, force = pair_sum_and_force(x, terms)
        action = 0.5 * np.sum(pair_weight * value)
        row_force = force @ weights
        components[name] = {
            "action_principal_product_log": complex_pair(action),
            "force_max": float(np.max(np.abs(row_force))),
            "force_weighted_rms": float(
                np.sqrt(np.sum(weights * np.abs(row_force) ** 2))
            ),
        }
        complete_value += value
        complete_force += force
    first_value = f1 * (x + 1 / x)
    first_force = 1j * f1 * (x - 1 / x)
    correction_action = 0.5 * np.sum(
        pair_weight * (complete_value - first_value)
    )
    residual = (complete_force - first_force) @ weights
    source_force = -2 * g * np.sin(theta)
    first_moment = np.sum(weights * np.cos(theta))
    reference_action = -g**2 / f1 + 2 * g - 0.5 * np.log(2 * g) - 0.75
    log_ratio = 1j * difference
    divisor_distances = []
    for k in range(1, 12):
        target = k * np.log(p)
        for period in range(-1, 2):
            divisor_distances.append(
                np.min(np.abs(log_ratio - target - 2j * np.pi * period))
            )
    return {
        "quadrature_order": order,
        "weight_sum": float(np.sum(weights)),
        "first_moment": complex_pair(first_moment),
        "reference_first_moment": complex_pair(1 - 1 / (4 * g)),
        "theta_endpoint": complex_pair(2 * np.arcsin(1 / np.sqrt(2 * g))),
        "logarithmic_radial_span": float(2 * abs(np.imag(theta[0]))),
        "components": components,
        "bath_correction_principal_product_log": complex_pair(correction_action),
        "reference_doubletrace_action": complex_pair(reference_action),
        "full_reference_action_real": float(
            np.real(reference_action + correction_action)
        ),
        "residual_force_max": float(np.max(np.abs(residual))),
        "residual_force_weighted_rms": float(
            np.sqrt(np.sum(weights * np.abs(residual) ** 2))
        ),
        "firstmode_source_force_max": float(np.max(np.abs(source_force))),
        "p_vector_divisor_grid_distance": float(min(divisor_distances)),
    }


def main():
    theta_physical = 1.3
    ell = 50
    epsilon = 3 * theta_physical / (ell + 1)
    tilt = (np.pi / 2 + 2 * np.pi) / (3 * theta_physical)
    p = np.exp(-epsilon * (1 + 1j * tilt))
    q = p**ell
    xi = 1j * np.exp(-theta_physical)
    f1 = 1 - (1 - xi) ** 3 / ((1 - p) * (1 - q))
    g = (f1 + np.sqrt(f1**2 - f1)) / 2
    standard_gww = 2 * g
    instanton = (
        2 * np.sqrt(standard_gww * (standard_gww - 1))
        - np.arccosh(2 * standard_gww - 1)
    )
    result = {
        "status": "diagnostic; no full saddle or contour dominance claim",
        "theta": theta_physical,
        "ell": ell,
        "epsilon": epsilon,
        "tilt": tilt,
        "p": complex_pair(p),
        "q": complex_pair(q),
        "xi": complex_pair(xi),
        "balancing_residual_abs": float(abs(p * q - xi**3)),
        "f1": complex_pair(f1),
        "g": complex_pair(g),
        "gww_instanton_action": complex_pair(instanton),
        "product_cutoff": {"p": 600, "q": 12},
        "runs": [],
    }
    for order in [24, 48, 96, 160]:
        run = evaluate(order, p, q, xi, f1, g)
        result["runs"].append(run)
        print(
            f"order={order}: full Re action={run['full_reference_action_real']:.12g}; "
            f"bath={run['bath_correction_principal_product_log']}; "
            f"residual rms={run['residual_force_weighted_rms']:.12g}",
            flush=True,
        )
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
