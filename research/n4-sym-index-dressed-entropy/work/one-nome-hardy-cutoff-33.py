"""Interval author calculation for the positive Hardy trial quotient.

Run with uv run --with mpmath python <this-file>.
The operator lower bound discussed in the note remains unproved.
"""

import json

from mpmath import iv


def certificate():
    iv.dps = 60
    theta = iv.mpf(13) / 10
    radius = iv.exp(-theta / 17)
    angle = 5 * iv.pi / 102
    p = radius * iv.mpc(iv.cos(angle), -iv.sin(angle))
    trial = iv.mpf(97) / 100
    maximum = 400
    constant = iv.mpf(0)
    potential = iv.mpf(0)
    positive_mass = iv.mpf(0)
    for mode in range(1, maximum + 1):
        power = p**mode
        raw = 1 / abs(1 - power) - 1
        if raw.a > 0:
            positive = raw
        elif raw.b < 0:
            positive = iv.mpf(0)
        else:
            positive = iv.mpf([0, raw.b])
        reference = -power / (1 - power)
        constant += positive / mode
        positive_mass += positive
        potential += (2 * positive + reference.real) * trial**(2 * mode) / mode

    next_power = radius**(maximum + 1)
    constant_tail = next_power / ((maximum + 1) * (1 - radius) * (1 - next_power))
    weighted_radius = radius * trial**2
    potential_tail = (3 * weighted_radius**(maximum + 1)
                      / ((maximum + 1) * (1 - weighted_radius) * (1 - next_power)))
    midpoint_interval = potential + iv.log(1 - trial**2) - constant
    margin = midpoint_interval + iv.mpf([-potential_tail.b - constant_tail.b,
                                        potential_tail.b])
    assert margin.a > iv.mpf('0.4940031')
    assert margin.b < iv.mpf('0.4940032')
    mass_tail = next_power / ((1 - radius) * (1 - next_power))
    cutoff_threshold = 2 * (positive_mass + iv.mpf([0, mass_tail.b]))

    return {
        "theta": "13/10",
        "trial_moment": "97/100",
        "mode_cutoff": maximum,
        "positive_trial_margin": str(margin),
        "small_annulus_cutoff_threshold_2_sum_c_plus": str(cutoff_threshold),
        "physical_damped_operator_lower_bound": "not established",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
