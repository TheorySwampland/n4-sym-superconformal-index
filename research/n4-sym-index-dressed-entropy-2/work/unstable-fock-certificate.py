# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Finite arithmetic certificate for the root-five first-trace exclusion.

No optimizer or finite-mode replacement of the physical source is used.
The all-mode remainder theorem is imported from the pinned old unit.
"""

import argparse
import json
from fractions import Fraction
from pathlib import Path

from flint import acb, arb, ctx


def rational(value):
    return arb(value.numerator) / value.denominator


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    ctx.prec = 256

    pi = arb.pi()
    beta = pi / arb(15).sqrt()
    zeta = acb(0, -2 * pi / 5).exp()
    angular = acb(-beta, pi / 5).exp()
    electric = zeta**2 * angular
    pressure = 3 * beta / 2
    target = pi * arb(15).sqrt() / 2

    boundary_cap = {
        1: Fraction(27352, 10000),
        2: Fraction(-24601, 10000),
        3: Fraction(-14974, 10000),
        4: Fraction(-7339, 10000),
    }
    physical_cap = {
        1: Fraction(342, 125),
        2: Fraction(-123, 50),
        3: Fraction(-1497, 1000),
        4: Fraction(-183, 250),
    }

    t = Fraction(9, 20)
    phase_width = Fraction(1, 100_000_000)
    delta_cap = Fraction(1, 10_000_000_000)
    truncation = 32
    discarded_cap = Fraction(12161, 10000)
    rest_cap = Fraction(1, 1_000_000)

    assert (-beta + rational(delta_cap) / 2).exp() < rational(t)
    assert rational(delta_cap) < beta / 100
    assert 1 - (2 * pi / 5).cos() > (
        arb(69) / 100 + 2 * rational(delta_cap) + rational(phase_width)
    )

    records = {}
    boundary_coefficient = {}
    for mode in range(1, 5):
        h = 1 - (1 - electric**mode) ** 2 / (1 - angular**mode) ** 2
        f = zeta**mode + (1 - zeta**mode) * h
        coefficient = f.real - 1
        boundary_coefficient[mode] = coefficient
        assert coefficient < rational(boundary_cap[mode])
        perturbation = (
            mode * phase_width * (1 + 508 * t**mode)
            + mode * delta_cap * (2 + 30 * t**mode)
        )
        assert boundary_cap[mode] + perturbation < physical_cap[mode]
        records[str(mode)] = {
            "boundary_coefficient": str(coefficient),
            "certified_boundary_cap": str(boundary_cap[mode]),
            "phase_and_regulator_allowance": str(perturbation),
            "uniform_physical_cap": str(physical_cap[mode]),
        }

    # Rational constants in the derivative estimates for h and g.
    h_derivative = 4 / (1 - t) ** 2 + 10 * (1 + t) ** 2 / (1 - t) ** 4
    assert h_derivative < 244
    assert 6 / (1 - t) ** 2 < 20
    assert (1 + t) / (1 - t) ** 2 < 5

    rest_allowance = (
        Fraction(611, 1000) * delta_cap**2
        + phase_width * (truncation - 4 + 508 * t**5 / (1 - t))
        + 12 * t ** (truncation + 1)
        / ((truncation + 1) * (1 - t) ** 3)
    )
    assert rest_allowance < rest_cap

    a = Fraction(342, 125)
    penalty = [
        (Fraction(123, 100), 4, 3),
        (Fraction(499, 1000), 9, 8),
        (Fraction(183, 1000), 16, 15),
    ]
    low_endpoint = Fraction(2, 3)
    high_endpoint = Fraction(49, 50)
    low_rate = a * low_endpoint**2
    high_rate = a * high_endpoint**2 - sum(
        c * (k * high_endpoint - b) ** 2 for c, k, b in penalty
    )
    high_derivative = 2 * a * high_endpoint - sum(
        2 * c * k * (k * high_endpoint - b) for c, k, b in penalty
    )
    second_derivative = 2 * a - sum(2 * c * k**2 for c, k, b in penalty)
    assert high_derivative < 0
    assert second_derivative < 0
    assert low_rate == Fraction(152, 125)
    assert high_rate == Fraction(2916089, 2500000)
    assert max(low_rate, high_rate) + rest_cap < discarded_cap

    assert pressure > arb(12167) / 10000
    assert pressure < arb(1217) / 1000
    assert pressure - rational(discarded_cap) > arb(3) / 5000
    assert 6 * beta + rational(discarded_cap) < target
    assert boundary_coefficient[1] > arb(547) / 200
    assert boundary_coefficient[2] > -arb(2461) / 1000
    trial_energy_lower = Fraction(547, 400) - Fraction(2461, 32000)
    assert trial_energy_lower == Fraction(41299, 32000)
    assert rational(trial_energy_lower) > pressure

    # Exact conjugate table for the conditional first-field bound.
    kappa = Fraction(69, 100)
    activation = [Fraction(3, 4), Fraction(8, 9), Fraction(15, 16), Fraction(1)]
    branches = []
    A, B, C = kappa, Fraction(0), Fraction(0)
    left = Fraction(0)
    for index, right in enumerate(activation):
        lower_field = 2 * A * left - B
        upper_field = 2 * A * right - B
        branches.append({
            "x_interval": [str(left), str(right)],
            "field_interval": [str(lower_field), str(upper_field)],
            "A": str(A), "B": str(B), "C": str(C),
            "formula": "(L+B)^2/(4*A)-C",
        })
        if index < len(penalty):
            c, k, b = penalty[index]
            A += c * k**2
            B += 2 * c * k * b
            C += c * b**2
        left = right
    terminal_cost = kappa + sum(c for c, _, _ in penalty)
    assert terminal_cost == Fraction(1301, 500)
    assert branches[-1]["field_interval"][1] == str(Fraction(13029, 500))

    result = {
        "status": "PASS",
        "precision_bits": ctx.prec,
        "beta": str(beta),
        "formal_pressure": str(pressure),
        "gravitational_benchmark": str(target),
        "phase_width": str(phase_width),
        "regulator_cap": str(delta_cap),
        "source_radius_cap": str(t),
        "finite_head_for_phase_continuity": truncation,
        "coefficient": records,
        "complete_rest_allowance": str(rest_allowance),
        "uniform_rest_cap": str(rest_cap),
        "low_trace_rate": str(low_rate),
        "high_trace_rate": str(high_rate),
        "high_trace_derivative_at_endpoint": str(high_derivative),
        "high_trace_second_derivative": str(second_derivative),
        "uniform_discarded_pressure_cap": str(discarded_cap),
        "pressure_gap": str(pressure - rational(discarded_cap)),
        "coefficient_upper_cap": str(6 * beta + rational(discarded_cap)),
        "degree_two_trial_energy_lower": str(trial_energy_lower),
        "degree_two_trial_energy_gap": str(rational(trial_energy_lower) - pressure),
        "conditional_conjugate_branch": branches,
        "conditional_terminal_cost": str(terminal_cost),
        "scope": (
            "Finite arithmetic certificate only. The complete old higher-mode "
            "remainder inequality is imported, not rerun or independently reviewed."
        ),
    }
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
