"""Certify the first-mode obstruction for arbitrary joint Gaussian envelopes.

Run with uv run --with mpmath python <this-file>.
The all-rank conclusion is proved in the companion Markdown note.
"""

import json

from mpmath import iv


def certify():
    iv.dps = 80
    theta = iv.mpf(13) / 10
    radius = iv.exp(-theta / 17)
    angle = 5 * iv.pi / 102
    p = radius * iv.mpc(iv.cos(angle), -iv.sin(angle))
    q = p**50
    x = iv.mpc(0, iv.exp(-theta))
    h = (3 * x - 3 * x**2 - q * (1 - p)) / (1 - q)
    slope = (h / (1 - p)).real
    intercept = (-p / (1 - p)).real
    threshold = (1 - intercept) / slope
    f = (h - p) / (1 - p)
    rate = (f.real - 1) / 4
    d = (f * (1 - f)).real
    kappa = f * (1 - f) / d
    gamma = f / (1 - f)
    t = kappa * gamma
    margin = (kappa + t).real
    beta = (abs(t) + t.real) / (2 * margin)
    assert slope.a > 0
    assert threshold.a > iv.mpf("0.62123856")
    assert threshold.b < iv.mpf("0.62123857")
    assert f.real.a > iv.mpf("2.88577749")
    assert rate.a > iv.mpf("0.47144437")
    assert d.a > iv.mpf("36.62203")
    assert margin.a > iv.mpf("0.07879894")
    assert beta.a > iv.mpf("2.88577749")
    assert beta.b < iv.mpf("2.88577750")

    rational_p = iv.mpc(iv.mpf(9) / 10, -iv.mpf(1) / 4)
    rational_x = iv.mpc(0, iv.mpf(99) / 350)
    rational_q = rational_x**3 / rational_p
    rational_f = 1 - (1 - rational_x)**3 / (
        (1 - rational_p) * (1 - rational_q)
    )
    rational_rate = (rational_f.real - 1) / 4
    assert rational_rate.a > iv.mpf("0.47486173")

    return {
        "physical_theta": "13/10",
        "physical_first_letter": str(f),
        "joint_variation_lower_rate": str(rate),
        "activity_first_mode_threshold": str(threshold),
        "optimal_paired_rotation": str(kappa),
        "rotation_admissibility_numerator": str(d),
        "combined_gaussian_margin": str(margin),
        "optimal_first_mode_envelope": str(beta),
        "rational_point": {"p": "9/10-i/4", "w": "99i/100"},
        "rational_first_letter": str(rational_f),
        "rational_joint_variation_lower_rate": str(rational_rate),
        "complete_determinant_absolute_expectation_lower_bound": False,
        "full_index_lower_bound": False,
    }


if __name__ == "__main__":
    print(json.dumps(certify(), indent=2))
