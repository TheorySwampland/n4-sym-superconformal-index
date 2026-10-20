"""Full-kernel Chebyshev calculation for a straight complex boundary-layer gap.

This is an exploratory discretization, not a truncation of the original
Fourier moment series and not a certified saddle construction.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh, solve
from scipy.optimize import brentq


def regular_inverse_kernel(z: np.ndarray) -> np.ndarray:
    """Evaluate G(z)+1/(2*pi**2*z**2), including the removable diagonal."""
    z = np.asarray(z, dtype=complex)
    value = np.empty_like(z)
    small = np.abs(z) < 0.04
    t = z[small] ** 2
    p = np.pi
    coefficient = [
        1 / 24 - 1 / (16 * p**2),
        -p**2 / 480 - 1 / 64,
        p**2 / 2304 + p**4 / 12096,
        -p**6 / 345600 - p**4 / 69120,
        p**6 / 2150400 + p**8 / 10644480,
        -691 * p**10 / 237758976000 - p**8 / 69672960,
    ]
    value[small] = np.polynomial.polynomial.polyval(t, coefficient)
    t = z[~small]
    value[~small] = (
        (t * t - 8) / (64 * np.sinh(p * t / 2) ** 2)
        - t / (16 * p * np.tanh(p * t / 2))
        + 1 / (2 * p**2 * t * t)
    )
    return value


class GapEquation:
    def __init__(self, modes: int, quadrature: int):
        self.degree = 2 * np.arange(modes)
        angle = np.pi * np.arange(1, quadrature + 1) / (quadrature + 1)
        self.node = np.cos(angle)
        self.weight = np.pi / (quadrature + 1) * np.sin(angle) ** 2
        self.basis = np.sin(np.outer(angle, self.degree + 1)) / np.sin(
            angle[:, None]
        )
        self.weighted_basis = self.weight[:, None] * self.basis
        self.difference = self.node[:, None] - self.node[None, :]

    def matrix(self, gap: complex) -> np.ndarray:
        regular = regular_inverse_kernel(gap * self.difference)
        return 2 / np.pi * (
            self.weighted_basis.T @ regular @ self.weighted_basis
        )

    def system(self, gap: complex) -> np.ndarray:
        matrix = self.matrix(gap)
        return np.eye(len(self.degree), dtype=complex) + (
            2 * np.pi * gap**2 / (self.degree[:, None] + 1)
        ) * matrix

    def first_eigenvalue(self, height: float) -> float:
        matrix = self.matrix(1j * height).real
        scale = np.sqrt(self.degree + 1)
        symmetric = np.eye(len(scale)) - (
            2 * np.pi * height**2 * matrix / np.outer(scale, scale)
        )
        return float(eigvalsh(symmetric[1:, 1:], subset_by_index=[0, 0])[0])

    def evaluate(self, gap: complex, spectral: bool = False) -> dict:
        operator = self.system(gap)
        coefficient = np.ones(len(self.degree), dtype=complex)
        coefficient[1:] = solve(operator[1:, 1:], -operator[1:, 0])
        edge = np.dot(self.degree + 1, coefficient)
        c_zero = -32 / (np.pi**2 * gap)
        intercept = -c_zero / (2 * np.pi * gap) * (
            operator[0] @ coefficient
        )
        result = {
            "gap": [gap.real, gap.imag],
            "edge_function": [edge.real, edge.imag],
            "intercept": [intercept.real, intercept.imag],
            "last_coefficient": [
                coefficient[-1].real,
                coefficient[-1].imag,
            ],
            "condition": float(np.linalg.cond(operator[1:, 1:])),
            "weighted_last_four": float(
                np.sum(np.abs((self.degree[-4:] + 1) * coefficient[-4:]))
            ),
        }
        if spectral and gap.real == 0:
            result["first_eigenvalue"] = self.first_eigenvalue(gap.imag)
        return result

    def edge(self, h: float) -> float:
        return self.evaluate(1j * h)["edge_function"][0]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--modes", type=int, default=48)
    parser.add_argument("--quadrature", type=int, default=192)
    parser.add_argument(
        "--height",
        default="0.1,0.3,0.5,0.7,0.8,0.9,0.95,0.98,0.99,0.995,0.999",
    )
    parser.add_argument("--bracket", default="")
    parser.add_argument("--pole-bracket", default="")
    parser.add_argument("--intercept-bracket", default="")
    parser.add_argument("--spectral", action="store_true")
    parser.add_argument("--derivative-step", type=float, default=0)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    equation = GapEquation(arguments.modes, arguments.quadrature)
    result = {
        "modes": arguments.modes,
        "quadrature": arguments.quadrature,
        "sample": [
            equation.evaluate(1j * float(h), arguments.spectral)
            for h in arguments.height.split(",")
            if h
        ],
    }
    if arguments.bracket:
        lower, upper = map(float, arguments.bracket.split(","))
        root = brentq(equation.edge, lower, upper, xtol=2e-14)
        result["candidate_root"] = equation.evaluate(1j * root)
        # A sign change may be a resolvent pole, not a zero.
        result["candidate_root"]["residual_accepted"] = bool(
            abs(result["candidate_root"]["edge_function"][0]) < 1e-6
        )
    if arguments.pole_bracket:
        lower, upper = map(float, arguments.pole_bracket.split(","))
        pole = brentq(equation.first_eigenvalue, lower, upper, xtol=2e-14)
        result["candidate_pole"] = {
            "height": pole,
            "eigenvalue_residual": equation.first_eigenvalue(pole),
        }
    if arguments.intercept_bracket:
        lower, upper = map(float, arguments.intercept_bracket.split(","))
        root = brentq(
            lambda h: equation.evaluate(1j * h)["intercept"][0],
            lower,
            upper,
            xtol=2e-14,
        )
        result["zero_intercept"] = equation.evaluate(1j * root)
    if arguments.derivative_step:
        step = arguments.derivative_step
        for sample in result["sample"]:
            height = sample["gap"][1]
            upper = equation.evaluate(1j * (height + step))["intercept"][0]
            lower = equation.evaluate(1j * (height - step))["intercept"][0]
            predicted = (
                32 * sample["edge_function"][0] ** 2 / (np.pi**3 * height**3)
            )
            observed = (upper - lower) / (2 * step)
            sample["intercept_derivative"] = {
                "step": step,
                "finite_difference": observed,
                "shape_identity": predicted,
                "relative_discrepancy": abs(observed - predicted)
                / max(1, abs(predicted)),
            }
    if arguments.output:
        arguments.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
