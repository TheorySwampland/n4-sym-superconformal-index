"""Certify the finite-Schur forward projection at the complete physical source.

Run with: uv run --with python-flint python <this-file>
The fixed rational trigonometric polynomials were proposed by linear programming;
every claim below is checked with exact rational arithmetic or Arb intervals.
"""

from fractions import Fraction as F
from pathlib import Path
import json

from flint import arb, ctx

from global_fredholm_reverse_profile_40 import (
    add, sub, mul, inv, norm2, sqrt_upper, geometric_sum, source_tail,
)


def ball(value):
    value = F(value)
    return arb(value.numerator) / arb(value.denominator)


def trigonometric_upper(coefficients, nodes=8192):
    """Enclose a cosine polynomial on the whole real circle, not only a grid."""
    coefficients_ball = [ball(v) for v in coefficients]
    grid_max = arb(-1000)
    for j in range(nodes + 1):
        cosine = (arb.pi() * j / nodes).cos()
        previous, current = arb(1), cosine
        value = coefficients_ball[0] * current
        for k in range(2, len(coefficients) + 1):
            previous, current = current, 2 * cosine * current - previous
            value += coefficients_ball[k - 1] * current
        if value.upper() > grid_max.upper():
            grid_max = value
    second_derivative = sum(
        (k * k * abs(v) for k, v in enumerate(coefficients, 1)), F(0)
    )
    interpolation_error = ball(second_derivative) * arb.pi() ** 2 / (8 * nodes**2)
    return grid_max + interpolation_error, grid_max, interpolation_error


def main():
    ctx.prec = 128
    one = F(1), F(0)
    p = F(9, 10), -F(1, 4)
    x = F(0), F(99, 350)
    q = mul(mul(mul(x, x), x), inv(p))
    radius, epsilon = F(99, 350), F(1, 1000000)
    radius_plus, radius_minus = radius + epsilon, radius - epsilon
    disk_radius, forward_radius = F(2, 7), F(81, 100)
    s_lower, s_upper = F(93, 100), F(187, 200)
    assert radius_plus < disk_radius
    assert s_lower**2 < norm2(p) < s_upper**2
    reverse_radius = radius_plus / forward_radius
    assert reverse_radius < s_lower
    cutoff = 80
    pk = xk = qk = one
    forward, reverse, point_residual = [], [], []
    for k in range(1, cutoff + 1):
        pk, xk, qk = mul(pk, p), mul(xk, x), mul(qk, q)
        denominator_base = sub(one, xk)
        denominator = mul(mul(denominator_base, denominator_base), denominator_base)
        residual = mul(sub(one, pk), sub(mul(sub(one, qk), inv(denominator)), one))
        reverse_source = add(residual, sub(sub((F(2), F(0)), pk), inv(pk)))
        residual_upper = sqrt_upper(norm2(residual))
        reverse_upper = sqrt_upper(norm2(reverse_source))
        p_difference = sqrt_upper(norm2(sub(one, pk)))
        derivative_upper = p_difference * (
            3 * k * disk_radius ** (3 * k - 1)
            / (s_lower**k * (1 - disk_radius**k) ** 3)
            + (1 + (disk_radius**3 / s_lower) ** k)
            * 3 * k * disk_radius ** (k - 1) / (1 - disk_radius**k) ** 4
        )
        variation = epsilon * derivative_upper
        forward.append((forward_radius / radius_minus) ** k * (residual_upper + variation))
        reverse.append(
            2 * (pk[0] - residual[0]) + 2 * variation
            + reverse_radius**k * (reverse_upper + variation)
        )
        point_residual.append(residual)

    # The new radius is beyond the old uncompressed operator-norm barrier.
    assert norm2(point_residual[2]) * (forward_radius / radius) ** 6 > F(1)

    first = cutoff + 1
    a = forward_radius * radius_plus / radius_minus
    b = forward_radius * radius_plus**3 / (s_lower * radius_minus)
    assert a < 1 and b < 1
    forward_tail = 2 / (1 - radius_plus**first) ** 3 * (
        3 * geometric_sum(a, first) + geometric_sum(b, first)
    )
    reverse_tail = source_tail(first, radius_plus, reverse_radius, s_lower, s_upper)
    # Each omitted mode is below one; the same sums bound the positive mass.
    assert forward_tail < 1 and reverse_tail < 1
    forward_mass = sum(forward, F(0)) + forward_tail
    reverse_mass = sum((max(F(0), v) for v in reverse), F(0)) + reverse_tail
    assert forward_mass < 11
    assert reverse_mass < F(21, 2)

    polynomial_path = Path(__file__).with_name("global-fredholm-forward-projection-41-polynomial.json")
    proposals = json.loads(polynomial_path.read_text())
    certificates = []
    sources = {"forward": forward, "reverse": reverse}
    expected_targets = {"forward": F(1, 20), "reverse": F(279, 200)}
    for proposal in proposals:
        label = proposal["label"]
        coefficients = [F(v, proposal["scale"]) for v in proposal["numerators"]]
        assert len(coefficients) == cutoff
        coefficient_margins = [
            h - (g - 1) / k
            for k, (h, g) in enumerate(zip(coefficients, sources[label]), 1)
        ]
        assert all(margin > 0 for margin in coefficient_margins)
        upper, grid, error = trigonometric_upper(coefficients)
        target = expected_targets[label]
        assert upper < ball(target)
        certificates.append({
            "label": label,
            "pressure_bound": str(target),
            "minimum_coefficient_margin": float(min(coefficient_margins)),
            "grid_upper_ball": str(grid),
            "interpolation_error_ball": str(error),
            "whole_circle_upper_ball": str(upper),
        })
    assert {item["label"] for item in certificates} == set(sources)

    log_s_upper = -sum((F(51, 400) ** k / (2 * k) for k in range(1, 7)), F(0))
    assert log_s_upper < -F(3409, 50000)
    log_argument = (forward_radius - radius_plus) / (forward_radius + radius_plus)
    charge_log_lower = 2 * sum(
        (log_argument ** (2 * k + 1) / (2 * k + 1) for k in range(12)), F(0)
    )
    assert charge_log_lower > F(21, 20)
    aspect = F(19, 25)
    quadratic = F(1, 20) + F(279, 200) - F(3409, 50000)
    rate = -F(21, 20) + aspect * quadratic
    assert rate < -F(1, 300)
    assert F(3, 2) + 11 + F(3, 2) + F(21, 2) < 25
    assert F(15000, 600) == 25
    jet_rate = 24 * F(5, 9) - F(25, 2) * aspect**2
    assert jet_rate == F(917, 150) > 6

    result = {
        "status": "passed; rational mode bounds and Arb whole-circle polynomial certificates",
        "physical_point": "p=9/10-i/4, x*=99i/350",
        "neighborhood_radius": "1/1000000",
        "forward_trace_radius": str(forward_radius),
        "beyond_uncompressed_spectral_barrier": True,
        "mode_cutoff_for_certificate_only": cutoff,
        "forward_source_sum_upper": float(forward_mass),
        "reverse_positive_source_sum_upper": float(reverse_mass),
        "forward_tail_sum_upper": float(forward_tail),
        "reverse_tail_sum_upper": float(reverse_tail),
        "polynomial_certificate": certificates,
        "linear_cost": 25,
        "aspect_upper": str(aspect),
        "rate_upper": str(rate),
        "complete_sector_bound": "exp(25m-mN/300), m<=19N/25, uniformly on the physical neighborhood",
        "large_rank_sector_bound": "exp(-mN/600), N>=15000",
        "individual_full_jet_remainder": "(4/3) 2^128 exp(-6N^2), degree cutoff24N^2",
        "jet_rate_before_rounding": str(jet_rate),
        "scope": "Complete physical sectors and complete finite jets locally; no full-sector-tail or entropy theorem.",
    }
    output_path = Path(__file__).with_name("global-fredholm-forward-projection-41.json")
    output_path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
