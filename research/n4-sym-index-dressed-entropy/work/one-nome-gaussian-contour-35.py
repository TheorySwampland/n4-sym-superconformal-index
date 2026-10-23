"""Interval certificate for the complete physical Gaussian contour.

Run with uv run --with mpmath python <this-file>.
This certifies a fixed-rank analytic representation, not a rank asymptotic.
"""

import json

from mpmath import iv


def certificate():
    iv.dps = 90
    theta = iv.mpf(13) / 10
    radius = iv.exp(-theta / 17)
    angle = 5 * iv.pi / 102
    p = radius * iv.mpc(iv.cos(angle), -iv.sin(angle))
    q = p**50
    x = iv.mpc(0, iv.exp(-theta))
    x_radius = iv.exp(-theta)
    q_radius = radius**50
    kappa = iv.mpc(1, -1)

    data = []
    for mode, rotation, h_bound in [
        (1, kappa, iv.mpf(851) / 1000),
        (2, iv.mpc(1), iv.mpf(240) / 1000),
    ]:
        power = p**mode
        h = (3 * x**mode - 3 * x**(2 * mode)
             - q**mode * (1 - power)) / (1 - q**mode)
        b = 1 - power
        endpoint_zero = (rotation * b).real
        conjugate_h = iv.mpc(h.real, -h.imag)
        endpoint_one = (rotation * b * (1 - conjugate_h)).real
        assert abs(h).b < h_bound
        assert endpoint_zero.a > 0
        assert endpoint_one.a > 0
        minimum = min(endpoint_zero.a, endpoint_one.a)
        uniform_a_lower = minimum / (1 + h_bound)**2
        assert uniform_a_lower.a > iv.mpf(3) / 100
        gamma = (h - power) / (1 - h)
        data.append({
            "mode": mode,
            "h": str(h),
            "numerator_at_zero": str(endpoint_zero),
            "numerator_at_one": str(endpoint_one),
            "uniform_combined_real_part_lower": str(uniform_a_lower),
            "gamma_at_one": str(gamma),
            "combined_real_part_at_one": str((rotation * (1 + gamma)).real),
        })
        if mode == 1:
            assert gamma.real.b < -1
            rotated = rotation * gamma
            beta = (abs(rotated) + rotated.real) / (2 * (rotation * (1 + gamma)).real)
            assert beta.a > iv.mpf('2.9116')
            assert beta.b < iv.mpf('2.9117')
            data[-1]["positive_Haar_envelope_first_mode"] = str(beta)

    B3 = (3 * x_radius**3 + 3 * x_radius**6
          + q_radius**3 * (1 + radius**3)) / (1 - q_radius**3)
    angle_margin = (1 - radius**3) / (1 + radius**3)
    numerator_lower = 1 - radius**3 - (1 + radius**3) * B3
    tail_a_lower = numerator_lower / (1 + B3)**2
    assert B3.b < iv.mpf(62) / 1000
    assert B3.b < angle_margin.a
    assert tail_a_lower.a > iv.mpf(3) / 100
    exponent = iv.mpf(101) / 100
    moment_margin = 1 - exponent * (1 - iv.mpf(3) / 100)
    assert moment_margin.a > 0
    annulus_radius = iv.mpf(51) / 50
    assert (radius * annulus_radius**2).b < 1

    return {
        "theta": "13/10",
        "kappa_1": "1-i",
        "kappa_from_mode_two": "1",
        "mode": data,
        "all_mode_from_three_h_bound": str(B3),
        "all_mode_angle_margin": str(angle_margin),
        "all_mode_from_three_combined_real_part_lower": str(tail_a_lower),
        "all_mode_all_activity_real_part_lower": "3/100",
        "Lp_exponent": "101/100",
        "Lp_quadratic_margin": str(moment_margin),
        "annulus_outer_radius": "51/50",
        "annulus_summability_parameter": str(radius * annulus_radius**2),
        "Fredholm_minor_exchange": "not established",
        "large_rank_defect_bound": "not established",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
