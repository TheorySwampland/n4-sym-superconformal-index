#!/usr/bin/env python3
"""Canonical analytic-solution matching for the necessary soft-gap connection.

The slit q-domain 0 < |q| < 1, -pi < arg(q) < pi carries the continuation
of the real ordering (-1, -q, q, 1). This script does not identify another
gap contour merely because its exponential endpoint has the same q.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, root


def pair(value: complex) -> list[float]:
    return [float(value.real), float(value.imag)]


def residues(q: complex, h: complex) -> tuple[np.ndarray, np.ndarray]:
    """Use the constant conjugate [[0,F1],[h F2,0]], with h=g^2."""
    poles = np.array([-1, -q, q, 1], dtype=complex)
    upper = np.array([[0, 1], [0, 0]], dtype=complex)
    lower = np.array([[0, 0], [h, 0]], dtype=complex)
    return poles, np.array([-lower, -upper, lower, upper])


def analytic_solution(
    q: complex,
    h: complex,
    pole_index: int,
    destination: complex,
    *,
    rtol: float = 2e-10,
    order: int = 10,
) -> np.ndarray:
    """Continue the normalized nonlogarithmic germ along a straight segment."""
    poles, residue = residues(q, h)
    pole = poles[pole_index]
    other = [j for j in range(4) if j != pole_index]
    direction = destination - pole
    if direction == 0:
        raise ValueError("destination must differ from its starting pole")
    nearest = min(abs(pole - poles[j]) for j in other)
    start = min(1e-3, 1e-3 * nearest / (abs(direction) * (1 + abs(h))))
    delta = start * direction
    coefficients = [np.array([0, 1] if pole_index in (0, 2) else [1, 0], dtype=complex)]
    regular = [
        sum(
            ((-1) ** k) * residue[j] / (pole - poles[j]) ** (k + 1)
            for j in other
        )
        for k in range(order)
    ]
    for n in range(1, order + 1):
        rhs = sum(regular[k] @ coefficients[n - 1 - k] for k in range(n))
        coefficients.append((rhs + residue[pole_index] @ rhs / n) / n)
    initial = sum(coefficients[n] * delta**n for n in range(order + 1))

    def equation(t: float, vector: np.ndarray) -> np.ndarray:
        u = pole + t * direction
        f1 = (1 + q) / ((u - 1) * (u + q))
        f2 = (1 + q) / ((u - q) * (u + 1))
        return direction * np.array([f1 * vector[1], h * f2 * vector[0]])

    solution = solve_ivp(
        equation,
        (start, 1.0),
        initial,
        method="DOP853",
        rtol=rtol,
        atol=rtol * 0.02,
    )
    if not solution.success or not np.isfinite(solution.y[:, -1]).all():
        raise ArithmeticError(solution.message)
    return solution.y[:, -1]


def determinant(left: np.ndarray, right: np.ndarray) -> complex:
    return left[0] * right[1] - left[1] * right[0]


def matching(q: complex, h: complex, *, rtol: float = 2e-10) -> dict[str, complex]:
    middle = (1 + q) / 2
    fq_right = analytic_solution(q, h, 2, middle, rtol=rtol)
    f1 = analytic_solution(q, h, 3, middle, rtol=rtol)
    fminusq = analytic_solution(q, h, 1, 0, rtol=rtol)
    fq_middle = analytic_solution(q, h, 2, 0, rtol=rtol)
    right = determinant(fq_right, f1)
    central = determinant(fminusq, fq_middle)
    trace = 2 + 4 * math.pi**2 * h * central**2
    return {"right_determinant": right, "middle_determinant": central, "middle_trace": trace}


def real_spectrum(q: float, count: int, *, rtol: float = 2e-10) -> list[float]:
    """Locate low positive h-roots; this is a diagnostic, not an enclosure."""
    found: list[float] = []

    def function(g: float) -> float:
        middle = (1 + q) / 2
        fq = analytic_solution(q, g * g, 2, middle, rtol=rtol)
        f1 = analytic_solution(q, g * g, 3, middle, rtol=rtol)
        return float(determinant(fq, f1).real)

    old_g, old_value = 0.0, function(0.0)
    for g in np.arange(0.1, max(8.0, 3.0 * count), 0.1):
        value = function(float(g))
        if old_value * value < 0:
            zero = brentq(function, old_g, float(g), xtol=2e-11)
            found.append(zero * zero)
            if len(found) == count:
                return found
        old_g, old_value = float(g), value
    return found


def solve_match(q: complex, h: complex, *, rtol: float = 2e-10, maxfev: int = 100) -> dict:
    """Unconstrained local Newton diagnostic; all domain checks are reported."""
    calls = 0

    def residual(values: np.ndarray) -> np.ndarray:
        nonlocal calls
        calls += 1
        current_q = complex(values[0], values[1])
        current_h = complex(values[2], values[3])
        result = matching(current_q, current_h, rtol=rtol)
        first = result["right_determinant"]
        second = result["middle_trace"] - 1
        return np.array([first.real, first.imag, second.real, second.imag])

    try:
        result = root(residual, [q.real, q.imag, h.real, h.imag], options={"maxfev": maxfev})
        final_q = complex(result.x[0], result.x[1])
        final_h = complex(result.x[2], result.x[3])
        final = matching(final_q, final_h, rtol=rtol)
        norm = max(abs(final["right_determinant"]), abs(final["middle_trace"] - 1))
        return {
            "initial_q": pair(q),
            "initial_h": pair(h),
            "q": pair(final_q),
            "h": pair(final_h),
            "a_principal": pair(-np.log(final_q) / math.pi),
            "inside_first_strip_domain": bool(
                0 < abs(final_q) < 1 and abs(np.angle(final_q)) < math.pi
            ),
            "solver_success": bool(result.success),
            "residual": float(norm),
            "calls": calls,
            "message": str(result.message),
            "matching": {key: pair(value) for key, value in final.items()},
        }
    except (ArithmeticError, FloatingPointError, ValueError) as error:
        return {"initial_q": pair(q), "initial_h": pair(h), "calls": calls, "error": str(error)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["sample", "spectrum", "root"], default="sample")
    parser.add_argument("--q", default="0.5")
    parser.add_argument("--h", default="1")
    parser.add_argument("--count", type=int, default=3)
    parser.add_argument("--rtol", type=float, default=2e-10)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    q, h = complex(arguments.q), complex(arguments.h)
    if arguments.mode == "spectrum":
        eigenvalues = real_spectrum(float(q.real), arguments.count, rtol=arguments.rtol)
        output = {
            "q": pair(q),
            "spectrum": [
                {"h": value, **{key: pair(entry) for key, entry in matching(q, value, rtol=arguments.rtol).items()}}
                for value in eigenvalues
            ],
        }
    elif arguments.mode == "root":
        output = solve_match(q, h, rtol=arguments.rtol)
    else:
        output = {
            "q": pair(q),
            "h": pair(h),
            **{key: pair(value) for key, value in matching(q, h, rtol=arguments.rtol).items()},
        }
    encoded = json.dumps(output, indent=2)
    if arguments.output:
        arguments.output.write_text(encoded + "\n")
    print(encoded)


if __name__ == "__main__":
    main()
