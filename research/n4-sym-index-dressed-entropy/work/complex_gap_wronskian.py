"""Exploratory full-kernel moment/Wronskian diagnostic.

This evaluates the new invariant and differential equation at regular gaps.
It does not find a soft gap or certify a physical integration contour.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from complex_gap_fredholm import GapEquation


def pair(value: complex) -> list[float]:
    return [float(np.real(value)), float(np.imag(value))]


def quadratic(vector: np.ndarray) -> complex:
    return vector[1] ** 2 - vector[0] * vector[2]


def moment_jet(
    equation: GapEquation,
    gap: complex,
    coefficient: np.ndarray,
    intercept: complex,
    point: complex,
) -> np.ndarray:
    t = gap * equation.node
    measure = gap * equation.weight * (equation.basis @ coefficient)
    scale = np.pi / 2
    coth = 1 / np.tanh(scale * (point - t))
    inverse_square = coth * coth - 1
    derivative = np.array(
        [
            coth,
            -scale * inverse_square,
            2 * scale**2 * coth * inverse_square,
            -2 * scale**3 * inverse_square * (3 * coth**2 - 1),
        ]
    )
    moment = np.array(
        [derivative @ (measure * t**m) for m in range(3)]
    )
    jet = np.zeros((4, 3), dtype=complex)
    b_zero = 16 * np.pi * intercept
    for order in range(4):
        jet[order, 0] = moment[0, order]
        jet[order, 1] = moment[1, order] - point * moment[0, order]
        jet[order, 2] = (
            moment[2, order]
            - 2 * point * moment[1, order]
            + (point**2 - 4) * moment[0, order]
        )
        if order >= 1:
            jet[order, 1] -= order * moment[0, order - 1]
            jet[order, 2] += (
                -2 * order * moment[1, order - 1]
                + 2 * order * point * moment[0, order - 1]
            )
        if order >= 2:
            jet[order, 2] += (
                order * (order - 1) * moment[0, order - 2]
            )
    jet[0, 1] += b_zero
    jet[0, 2] -= 2 * b_zero * point
    jet[1, 2] -= 2 * b_zero
    return jet


def evaluate(equation: GapEquation, gap: complex) -> dict:
    matrix = equation.system(gap)
    normalized = np.r_[
        1, np.linalg.solve(matrix[1:, 1:], -matrix[1:, 0])
    ]
    coefficient = -32 / (np.pi**2 * gap) * normalized
    intercept = 16 / (np.pi**3 * gap**2) * (matrix[0] @ normalized)
    edge = (equation.degree + 1) @ normalized
    mass = -16 / np.pi
    moment_two = gap**3 * np.dot(
        equation.weight * equation.node**2, equation.basis @ coefficient
    )
    invariant = (
        256 * np.pi**2 * intercept**2 - mass * moment_two + 4 * mass**2
    )
    c_gap = np.cosh(np.pi * gap)
    intercept_derivative = -32 * edge**2 / (np.pi**3 * gap**3)
    xi = c_gap + np.pi**2 * np.sinh(np.pi * gap) * intercept_derivative
    points = [1.4 + 0.3j, 1.7 + 0.2j, 1.3 + 0.5j]
    jets = [
        moment_jet(equation, gap, coefficient, intercept, point)
        for point in points
    ]
    fitted = []
    for point, jet in zip(points, jets):
        z = np.exp(np.pi * point)
        end = np.exp(np.pi * gap)
        # All sample points have Re(s)>|Re(a)|. Each factor has its
        # analytic square root continued from z=infinity.
        root = z * np.sqrt(1 - end / z) * np.sqrt(1 - 1 / (end * z))
        determinant = np.linalg.det(jet[:3].T)
        nu = (
            z**2
            + 1
            + determinant * root**3 / (2 * mass**3 * (z + 1))
        ) / (2 * z)
        fitted.append(nu)
    nu = fitted[0]
    sample = []
    for point, jet, local_nu in zip(points, jets, fitted):
        zeta = np.cosh(np.pi * point)
        zeta_prime = np.pi * np.sinh(np.pi * point)
        zeta_second = np.pi**2 * zeta
        denominator = zeta - c_gap
        delta = c_gap - xi
        energy = mass**2 * (zeta - xi) / denominator
        energy_prime = -mass**2 * delta * zeta_prime / denominator**2
        energy_second = mass**2 * delta * (
            2 * zeta_prime**2 / denominator**3
            - zeta_second / denominator**2
        )
        determinant_square = (
            4
            * mass**6
            * (zeta + 1)
            * (zeta - nu) ** 2
            / denominator**3
        )
        gamma = zeta_prime * (
            1 / (2 * (zeta + 1))
            + 1 / (zeta - nu)
            - 3 / (2 * denominator)
        )
        alpha = (gamma * energy - 1.5 * energy_prime) / invariant
        beta = (
            energy_second / (2 * energy)
            - energy_prime**2 / (4 * energy**2)
            - energy / invariant
            + determinant_square / (4 * invariant * energy**2)
            - gamma * energy_prime / (2 * energy)
        )
        residual = jet[3] - alpha * jet[0] - beta * jet[1] - gamma * jet[2]
        scale = max(
            1,
            np.linalg.norm(jet[3]),
            abs(alpha) * np.linalg.norm(jet[0]),
            abs(beta) * np.linalg.norm(jet[1]),
            abs(gamma) * np.linalg.norm(jet[2]),
        )
        observed_square = np.linalg.det(jet[:3].T) ** 2
        sample.append(
            {
                "point": pair(point),
                "fitted_nu": pair(local_nu),
                "nu_relative_spread": float(
                    abs(local_nu - nu) / max(1, abs(nu))
                ),
                "constant_invariant_error": float(
                    abs(quadratic(jet[0]) - invariant)
                    / max(1, abs(invariant))
                ),
                "derivative_invariant_error": float(
                    abs(quadratic(jet[1]) - energy) / max(1, abs(energy))
                ),
                "wronskian_square_error": float(
                    abs(observed_square - determinant_square)
                    / max(1, abs(determinant_square))
                ),
                "differential_equation_residual": float(
                    np.linalg.norm(residual) / scale
                ),
            }
        )
    return {
        "gap": pair(gap),
        "intercept": pair(intercept),
        "edge_function": pair(edge),
        "constant_invariant": pair(invariant),
        "xi": pair(xi),
        "nu": pair(nu),
        "weighted_last_four": float(
            np.sum(np.abs((equation.degree[-4:] + 1) * normalized[-4:]))
        ),
        "sample": sample,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--modes", type=int, default=64)
    parser.add_argument("--quadrature", type=int, default=320)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    equation = GapEquation(arguments.modes, arguments.quadrature)
    result = {
        "status": "exploratory, not certified",
        "modes": arguments.modes,
        "quadrature": arguments.quadrature,
        "gap": [
            evaluate(equation, gap)
            for gap in [0.2 + 0j, 0.5 + 0j, 0.8 + 0j, 0.3 + 0.7j]
        ],
    }
    encoded = json.dumps(result, indent=2) + "\n"
    if arguments.output:
        arguments.output.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
