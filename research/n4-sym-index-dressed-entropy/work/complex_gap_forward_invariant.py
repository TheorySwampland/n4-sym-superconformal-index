"""Exploratory check of the forward quadratic invariant and upper kernel.

The exterior density uses the full regular inverse kernel and the exact
Chebyshev transform of its hypersingular part. Finite quadrature and a
finite exterior cutoff are not a certified error enclosure.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.special import roots_legendre

from complex_gap_fredholm import GapEquation, regular_inverse_kernel


def pair(value: complex) -> list[float]:
    return [float(np.real(value)), float(np.imag(value))]


def midpoint_kernel(t: np.ndarray) -> np.ndarray:
    """Even part of K_+(2i-t), with its removable midpoint."""
    x = np.pi * np.asarray(t, dtype=complex) / 2
    result = np.ones_like(x)
    regular = np.abs(x) > 1e-8
    y = x[regular]
    result[regular] = 2 * y / np.tanh(y) - (y / np.sinh(y)) ** 2
    return 3j / (8 * np.pi**2) * result


def upper_kernel_check(equation: GapEquation, gap: complex) -> dict:
    operator = equation.system(gap)
    normalized = np.r_[
        1, np.linalg.solve(operator[1:, 1:], -operator[1:, 0])
    ]
    coefficient = -32 / (np.pi**2 * gap) * normalized
    intercept = 16 / (np.pi**3 * gap**2) * (operator[0] @ normalized)
    edge = (equation.degree + 1) @ normalized
    potential = equation.basis @ coefficient
    resolvent = gap * np.dot(
        equation.weight * potential, midpoint_kernel(gap * equation.node)
    ) - 6j * intercept
    derivative = -32 * edge**2 / (np.pi**3 * gap**3)
    predicted = -144 / np.pi**4 + (
        144
        / np.pi**2
        * np.sinh(np.pi * gap)
        * derivative
        / (1 - np.cosh(np.pi * gap))
    )
    result = {
        "gap": pair(gap),
        "edge_function": pair(edge),
        "upper_kernel_resolvent": pair(resolvent),
        "quadratic_invariant": pair(-resolvent**2),
        "predicted_invariant": pair(predicted),
        "relative_discrepancy": float(
            abs(-resolvent**2 - predicted) / max(1, abs(predicted))
        ),
        "weighted_last_four": float(
            np.sum(np.abs((equation.degree[-4:] + 1) * normalized[-4:]))
        ),
    }
    if gap.real == 0:
        h = gap.imag
        lower_bound = np.pi * h**3 / 32 * np.tan(np.pi * h / 2)
        result["edge_square_lower_bound"] = float(lower_bound)
        result["edge_square_margin"] = float(edge.real**2 - lower_bound)
    return result


def evaluate(
    equation: GapEquation, gap: float, exterior_nodes: int, cutoff: float
) -> dict:
    operator = equation.system(gap)
    normalized = np.r_[
        1, np.linalg.solve(operator[1:, 1:], -operator[1:, 0])
    ]
    coefficient = -32 / (np.pi**2 * gap) * normalized
    intercept = 16 / (np.pi**3 * gap**2) * (operator[0] @ normalized)
    edge = (equation.degree + 1) @ normalized
    potential = equation.basis @ coefficient

    node, weight = roots_legendre(exterior_nodes)
    # t=gap+u^2 cancels the exterior density's inverse-square-root edge.
    u = (node + 1) * np.sqrt(cutoff - gap) / 2
    t = gap + u * u
    z = t / gap
    square_root = np.sqrt(z * z - 1)
    conformal = 1 / (z + square_root)
    singular = -np.sum(
        (equation.degree + 1)
        * coefficient
        * conformal[:, None] ** (equation.degree + 1),
        axis=1,
    ) / (2 * np.pi * gap * square_root)
    density = (
        singular
        + intercept
        + gap
        * (
            regular_inverse_kernel(t[:, None] - gap * equation.node)
            @ (equation.weight * potential)
        )
    )
    c = np.pi / 6
    kernel = 1 / np.sinh(c * (2j - t)) + 1 / np.sinh(c * (2j + t))
    resolvent = np.sum(
        weight * np.sqrt(cutoff - gap) * u * density * kernel
    )
    observed = -resolvent**2
    derivative = -32 * edge**2 / (np.pi**3 * gap**3)
    predicted = -144 / np.pi**4 + (
        144
        / np.pi**2
        * np.sinh(np.pi * gap)
        * derivative
        / (1 - np.cosh(np.pi * gap))
    )
    return {
        "gap": gap,
        "intercept": pair(intercept),
        "edge_function": pair(edge),
        "resolvent_at_2i": pair(resolvent),
        "quadratic_invariant": pair(observed),
        "predicted_invariant": pair(predicted),
        "relative_discrepancy": float(
            abs(observed - predicted) / max(1, abs(predicted))
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--gap", default="0.2,0.5,0.8")
    parser.add_argument("--imaginary-height", default="0.5,0.9,0.99")
    parser.add_argument("--modes", type=int, default=32)
    parser.add_argument("--quadrature", type=int, default=192)
    parser.add_argument("--exterior-nodes", type=int, default=768)
    parser.add_argument("--cutoff", type=float, default=70)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    gaps = [float(value) for value in arguments.gap.split(",") if value]
    heights = [
        float(value)
        for value in arguments.imaginary_height.split(",")
        if value
    ]
    if any(not 0 < gap < arguments.cutoff for gap in gaps):
        parser.error("Every real gap must be positive and below the cutoff.")
    if any(not 0 < h < 1 for h in heights):
        parser.error("Every imaginary height must be strictly between zero and one.")
    equation = GapEquation(arguments.modes, arguments.quadrature)
    result = {
        "status": "exploratory, not certified",
        "modes": arguments.modes,
        "quadrature": arguments.quadrature,
        "exterior_nodes": arguments.exterior_nodes,
        "exterior_cutoff": arguments.cutoff,
        "sample": [
            evaluate(equation, gap, arguments.exterior_nodes, arguments.cutoff)
            for gap in gaps
        ],
        "upper_kernel_sample": [
            upper_kernel_check(equation, gap)
            for gap in [*gaps, *(1j * h for h in heights)]
        ],
    }
    encoded = json.dumps(result, indent=2) + "\n"
    if arguments.output:
        arguments.output.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
