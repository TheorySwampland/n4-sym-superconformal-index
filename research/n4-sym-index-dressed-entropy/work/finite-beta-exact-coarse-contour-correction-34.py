# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Arithmetic for the analytic coarse-contour proof; no particle solve.

All margin checks use rational pi bounds 3 < pi < 4. The two elementary
exponential inequalities are displayed separately as floating diagnostics.
"""

import json
import math
from fractions import Fraction as F
from pathlib import Path


def reciprocal_nonzero(value):
    return F(1, value) if value else F(0)


def main():
    stage = 4
    epsilon = F(1, stage)
    geometric = F(1, 400**stage)
    operator_bound = 8 * geometric / (1 - geometric)
    logarithmic_bound = 100 * geometric / (1 - 5 * geometric) ** 2
    allowed_error = epsilon**2 / 1000
    assert logarithmic_bound < allowed_error
    assert 1 + epsilon**2 / 12 < 4 * (1 - operator_bound) ** 2

    # The strongest allowed source error is used, rather than its much smaller
    # actual upper bound, so these margins cover every stage M >= 4.
    margins = {
        "rotated_constant": F(4, 9) - F(9, 4) * allowed_error - F(1, 3),
        "rotated_log_coefficient": F(1, 6) - allowed_error - F(1, 8),
        "upper_constant_over_epsilon": (
            F(19, 48) - F(81, 32) * allowed_error / epsilon - F(1, 3)
        ),
        "upper_log_coefficient_over_epsilon": (
            F(1, 4) - F(9, 8) * allowed_error - F(1, 8)
        ),
        "lower_constant_over_epsilon": (
            F(35, 48) - F(45, 16) * allowed_error - F(2, 3)
        ),
        "lower_log_coefficient_over_epsilon_squared": (
            F(1, 16) - F(5, 4) * allowed_error - F(1, 32)
        ),
    }
    assert all(value > 0 for value in margins.values())

    finite_rank_coefficient = (
        F(1, 6) + F(1000, 36) * stage * geometric / (1 - geometric) ** 2
    )
    assert finite_rank_coefficient < F(1, 5)
    assert F((stage + 1) ** 2, stage**2 * 400) < 1

    # Exact Fourier coefficient check of pi * H[(y-1/2) cos(2 pi l y)].
    hilbert_checks = 0
    for degree in range(1, 7):
        for moment in range(-12, 13):
            sign = (moment > 0) - (moment < 0)
            left = F(sign, 4) * (
                reciprocal_nonzero(moment - degree)
                + reciprocal_nonzero(moment + degree)
            )
            right = F(1, 4) * (
                reciprocal_nonzero(abs(moment - degree))
                + reciprocal_nonzero(abs(moment + degree))
            )
            for index in range(1, degree):
                if abs(moment) == degree - index:
                    right -= F(1, 2 * index)
            if moment == 0:
                right -= F(1, 2 * degree)
            assert left == right, (degree, moment, left, right)
            hilbert_checks += 1

    # Exact harmonic identity behind the quadratic bare-moment cancellation.
    for degree in range(1, 25):
        convolution = sum(
            (F(1, index * (degree - index)) for index in range(1, degree)),
            F(0),
        )
        harmonic = sum((F(1, index) for index in range(1, degree)), F(0))
        assert convolution == 2 * harmonic / degree

    geometric_diagnostics = {
        "two_cosh_pi_over_four": 2 * math.cosh(math.pi / 4),
        "e": math.e,
        "exp_pi_over_two": math.exp(math.pi / 2),
        "maximum_vertex_modulus_at_M4": abs(1 + 1 / 16 + 0.25j),
    }
    assert geometric_diagnostics["two_cosh_pi_over_four"] < math.e
    assert geometric_diagnostics["exp_pi_over_two"] < 5
    assert geometric_diagnostics["maximum_vertex_modulus_at_M4"] < 9 / 8

    result = {
        "scope": "Analytic-proof arithmetic only; no finite-particle or continuum stationary solve.",
        "base_stage": stage,
        "operator_bound_at_M4": float(operator_bound),
        "weighted_log_error_at_M4": float(logarithmic_bound),
        "allowed_weighted_log_error_at_M4": float(allowed_error),
        "boundary_margin_exact": {key: str(value) for key, value in margins.items()},
        "finite_rank_coefficient_upper_bound": float(finite_rank_coefficient),
        "finite_rank_target_exact": "1/5",
        "hilbert_identity_exact_checks": hilbert_checks,
        "bare_convolution_exact_checks": 24,
        "geometric_float_diagnostic": geometric_diagnostics,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
