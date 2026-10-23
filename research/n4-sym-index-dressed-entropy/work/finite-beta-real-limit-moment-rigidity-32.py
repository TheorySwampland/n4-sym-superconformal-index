# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4"]
# ///
"""Check the new finite-rank moment identity and exact contraction arithmetic.

The finite source check is an algebraic diagnostic on a fixed configuration,
including positive and negative moments beyond the rank. It is not a stationary
solve or a substitute for the complete-series proof in the companion note.
"""

import json
from fractions import Fraction
from pathlib import Path

import numpy as np

from finite_beta_triangular_quantile import BETA, physical_coefficient
from finite_beta_triangular_stationary import evaluator


def main():
    rank = 7
    modes = 12
    root = np.array([
        -0.72 + 0.023j,
        -0.43 - 0.011j,
        -0.19 + 0.017j,
        0.03 - 0.029j,
        0.24 + 0.007j,
        0.47 - 0.019j,
        0.81 + 0.012j,
    ])
    root -= root.mean()
    wave = np.exp(2j * np.pi * root)
    coefficient, _, _ = physical_coefficient(BETA / rank**2, modes)
    force, _, diagnostic = evaluator(rank, modes)(root)

    def a(moment):
        return np.mean(wave**moment)

    def b(moment):
        return np.mean(root * wave**moment)

    def source_moment(moment):
        value = 0j
        for degree, c, v in coefficient:
            alpha = c / (2j * np.pi) + degree * v
            beta = degree * c
            value += alpha * (
                a(moment + degree) * a(-degree)
                - a(moment - degree) * a(degree)
            )
            value += beta * (
                b(moment + degree) * a(-degree)
                - a(moment + degree) * b(-degree)
                + b(moment - degree) * a(degree)
                - a(moment - degree) * b(degree)
            )
        return value

    check = []
    for degree in (1, 2, 6, 7, 9):
        for sign in (1, -1):
            moment = sign * degree
            convolution = sum(
                a(sign * index) * a(sign * (degree - index))
                for index in range(1, degree)
            )
            predicted = (
                b(moment)
                + sign * ((1 - degree / rank) * a(moment) + convolution)
                + source_moment(moment)
            )
            observed = np.mean(wave**moment * force) / (2j * np.pi)
            error = float(abs(predicted - observed))
            assert error < 5e-12, (moment, error)
            check.append({"moment": moment, "absolute_error": error})

    u = Fraction(347, 10000)
    v = Fraction(51, 5000)
    radius = Fraction(2)
    theta = u + v * (radius + Fraction(2, 3))
    radius_threshold = (1 - u) / v - Fraction(2, 3)
    assert theta == Fraction(619, 10000)
    assert radius_threshold == Fraction(3195, 34)
    assert theta < 1

    result = {
        "scope": "Finite-source algebra diagnostic only; the note proves the full-source limiting theorem.",
        "rank": rank,
        "source_modes_in_algebra_check": modes,
        "moment_identity_check": check,
        "maximum_moment_identity_error": max(row["absolute_error"] for row in check),
        "physical_force_tail_bound_at_check_configuration": diagnostic[
            "normalized_force_tail_bound"
        ],
        "contraction_u_exact": str(u),
        "contraction_v_exact": str(v),
        "radius_two_contraction_exact": str(theta),
        "radius_threshold_exact": str(radius_threshold),
        "triangle_second_moment_exact": "1/6",
    }
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
