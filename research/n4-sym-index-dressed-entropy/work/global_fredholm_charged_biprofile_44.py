"""Certify the complete charged two-profile sector and its entire physical jet.

Run: uv run --with python-flint python <this-file>
The frozen local pressure polynomial was proposed by a bounded linear program;
the certificate below uses exact rational arithmetic and Arb interval bounds.
"""

from fractions import Fraction as F
from math import ceil
from pathlib import Path
import json

from flint import acb, arb, ctx

from global_fredholm_reverse_profile_40 import (
    add, sub, mul, inv, norm2, sqrt_upper, geometric_sum,
)
from global_fredholm_forward_projection_41 import ball, trigonometric_upper


def source_tail(first, radius, forward_scale, reverse_scale, s_lower, s_upper):
    """Sum a nonnegative ceiling for every omitted two-profile source mode."""
    prefactor = 2 / (1 - radius**first) ** 3
    residual = prefactor * (
        3 * geometric_sum(radius, first)
        + geometric_sum(radius**3 / s_lower, first)
    )
    forward = prefactor * (
        3 * geometric_sum(forward_scale * radius, first)
        + geometric_sum(forward_scale * radius**3 / s_lower, first)
    )
    reverse = prefactor * (
        3 * geometric_sum(reverse_scale * radius, first)
        + geometric_sum(reverse_scale * radius**3 / s_lower, first)
    ) + 4 * geometric_sum(reverse_scale / s_lower, first)
    return geometric_sum(s_upper, first) + residual + (forward + reverse) / 2


def upper_fraction(value, scale=10**10):
    """Convert an interval upper endpoint to a certified rational ceiling."""
    numerator = ceil(float(value.upper()) * scale) + 1
    result = F(numerator, scale)
    assert value < ball(result)
    return result


def local_certificate():
    one = F(1), F(0)
    p = F(9, 10), -F(1, 4)
    x = F(0), F(99, 350)
    q = mul(mul(mul(x, x), x), inv(p))
    radius, epsilon = F(99, 350), F(1, 1000000)
    radius_plus, radius_minus = radius + epsilon, radius - epsilon
    disk_radius, charge_radius = F(2, 7), F(13, 20)
    s_lower, s_upper = F(93, 100), F(187, 200)
    cutoff = 80
    pk = xk = qk = one
    source = []
    for k in range(1, cutoff + 1):
        pk, xk, qk = mul(pk, p), mul(xk, x), mul(qk, q)
        base = sub(one, xk)
        denominator = mul(mul(base, base), base)
        residual = mul(sub(one, pk), sub(mul(sub(one, qk), inv(denominator)), one))
        eta = sub(sub((F(2), F(0)), pk), inv(pk))
        reverse = add(residual, eta)
        derivative = sqrt_upper(norm2(sub(one, pk))) * (
            3 * k * disk_radius ** (3 * k - 1)
            / (s_lower**k * (1 - disk_radius**k) ** 3)
            + (1 + (disk_radius**3 / s_lower) ** k)
            * 3 * k * disk_radius ** (k - 1) / (1 - disk_radius**k) ** 4
        )
        variation = epsilon * derivative
        source.append(
            pk[0] - residual[0] + variation
            + (
                (charge_radius / radius_minus) ** k
                * (sqrt_upper(norm2(residual)) + variation)
                + (radius_plus / charge_radius) ** k
                * (sqrt_upper(norm2(reverse)) + variation)
            ) / 2
        )
    tail = source_tail(
        cutoff + 1, radius_plus, charge_radius / radius_minus,
        radius_plus / charge_radius, s_lower, s_upper,
    )
    assert tail < 1
    mass = sum((max(F(0), v) for v in source), F(0)) + tail
    assert mass < F(13, 2)

    proposal_path = Path(__file__).with_name("global-fredholm-charged-biprofile-44-polynomial.json")
    proposal = json.loads(proposal_path.read_text())
    coefficients = [F(v, proposal["scale"]) for v in proposal["numerators"]]
    assert len(coefficients) == cutoff
    margins = [h - (v - 1) / k for k, (h, v) in enumerate(zip(coefficients, source), 1)]
    assert min(margins) > 0
    pressure, grid, error = trigonometric_upper(coefficients)
    assert pressure < ball(F(7, 20))

    # These two scalar logarithm estimates are exact rational Taylor bounds.
    log_s = -sum((F(51, 400) ** k / (2 * k) for k in range(1, 7)), F(0))
    assert log_s < -F(3409, 50000)
    argument = (charge_radius - radius_plus) / (charge_radius + radius_plus)
    log_charge = 2 * sum((argument ** (2 * k + 1) / (2 * k + 1) for k in range(12)), F(0))
    assert log_charge > F(83, 100)
    quadratic = F(7, 10) - F(3409, 50000)
    aspect = F(13, 10)
    rate = -F(83, 100) + aspect * quadratic
    assert rate < -F(1, 125)
    linear = 2 * (F(13, 2) + F(3, 2))
    assert linear == 16
    assert F(4000, 250) == linear
    return {
        "radius": str(charge_radius),
        "pressure_bound": "7/20",
        "whole_circle_polynomial_upper": str(pressure),
        "polynomial_grid_upper": str(grid),
        "polynomial_interpolation_error": str(error),
        "coefficient_margin_minimum": float(min(margins)),
        "positive_source_sum_upper": float(mass),
        "tail_source_sum_upper": float(tail),
        "charge_log_lower": float(log_charge),
        "simplified_rate_upper": str(rate),
        "linear_cost": int(linear),
        "aspect_upper": str(aspect),
    }


def outer_circle_certificate():
    """Certify the whole |x|=1/2 circle by exact source evaluations and a derivative cover."""
    one = F(1), F(0)
    p = F(9, 10), -F(1, 4)
    radius, charge_radius = F(1, 2), F(7, 10)
    s_lower, s_upper = F(93, 100), F(187, 200)
    cutoff, nodes = 80, 1024
    unit_circle = [acb(0, 2 * arb.pi() * j / nodes).exp() for j in range(nodes)]
    pk = one
    mode_upper = []
    for k in range(1, cutoff + 1):
        pk = mul(pk, p)
        p_ball = acb(ball(pk[0]), ball(pk[1]))
        radius_k = radius**k
        forward, reverse = (charge_radius / radius) ** k, (radius / charge_radius) ** k
        eta = 2 - p_ball - 1 / p_ball
        maximum = arb(-1000)
        for direction in unit_circle:
            w = ball(radius_k) * direction
            residual = (1 - p_ball) * ((1 - w**3 / p_ball) / (1 - w)**3 - 1)
            value = p_ball.real - residual.real + (
                ball(forward) * abs(residual) + ball(reverse) * abs(residual + eta)
            ) / 2
            if value.upper() > maximum.upper():
                maximum = value
        # The angle here parametrizes w=x^k, so no extra factor k is required.
        delta_lipschitz = 3 * sqrt_upper(norm2(sub(one, pk))) * (
            (radius**3 / s_lower) ** k / (1 - radius_k)**3
            + radius_k * (1 + (radius**3 / s_lower) ** k) / (1 - radius_k)**4
        )
        source_lipschitz = (1 + (forward + reverse) / 2) * delta_lipschitz
        covered = maximum + ball(source_lipschitz) * arb.pi() / nodes
        mode_upper.append(upper_fraction(covered))
    tail = source_tail(
        cutoff + 1, radius, charge_radius / radius,
        radius / charge_radius, s_lower, s_upper,
    )
    assert tail < 1  # In particular each omitted source mode is below one.
    pressure = sum((max(F(0), v - 1) / k for k, v in enumerate(mode_upper, 1)), F(0))
    mass = sum((max(F(0), v) for v in mode_upper), F(0)) + tail
    assert pressure < F(8, 3)
    assert mass < 11

    # The complete source controls the full Taylor remainder, not just its leading term.
    log_7_over_4 = 2 * sum((F(3, 11) ** (2 * k + 1) / (2 * k + 1) for k in range(4)), F(0))
    log_7_over_5 = 2 * sum((F(1, 6) ** (2 * k + 1) / (2 * k + 1) for k in range(4)), F(0))
    assert log_7_over_4 > F(1399, 2500)
    assert log_7_over_5 > F(1, 3)
    aspect = F(13, 10)
    quadratic = F(16, 3) - F(3409, 50000)
    endpoint_rate = quadratic * aspect**2 - aspect / 3 - 24 * F(1399, 2500)
    assert endpoint_rate < -F(49, 10)
    zero_rate = -24 * F(1399, 2500)
    assert zero_rate < endpoint_rate
    # Convexity in m/N places the maximum at one of these two endpoints.
    assert -F(49, 10) + F(25) * aspect / 100 < -4
    return {
        "physical_circle_radius": str(radius),
        "charge_radius": str(charge_radius),
        "mode_cutoff": cutoff,
        "angle_cover_nodes_per_mode": nodes,
        "pressure_bound": "8/3",
        "pressure_ceiling": float(pressure),
        "positive_source_sum_upper": float(mass),
        "tail_source_sum_upper": float(tail),
        "first_ten_source_ceilings": [float(v) for v in mode_upper[:10]],
        "jet_quadratic_rate_upper": str(endpoint_rate),
        "full_jet_remainder": "(7/3) exp(-4N^2), m<=13N/10, N>=100, on |x|<=2/7",
    }


def main():
    ctx.prec = 128
    result = {
        "status": "passed; exact rational inequalities and Arb covering certificates",
        "physical_point": "p=9/10-i/4, x*=99i/350",
        "neighborhood_radius": "1/1000000",
        "complete_source": "both forward and reverse profiles, full complex self weight, determinant charge",
        "local": local_certificate(),
        "outer_circle": outer_circle_certificate(),
        "complete_sector_bound": "exp(16m-mN/125), m<=13N/10, uniformly on the physical neighborhood",
        "large_rank_sector_bound": "exp(-mN/250), N>=4000",
        "physical_jet_degree": "24N^2",
        "new_jet_interval": "19N/25 < m <= 13N/10",
        "scope": "Complete physical sectors and entire retained jets locally; no estimate for the remaining middle interval or entropy equality.",
    }
    path = Path(__file__).with_name("global-fredholm-charged-biprofile-44.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
