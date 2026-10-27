# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Outward certificates for actual vector-zero intersections of proposed cuts.

This certifies the geometric obstruction, not a saddle or a pressure.
"""

import json
import math
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 256


def bounds(value):
    return [
        math.nextafter(float(value.lower()), -math.inf),
        math.nextafter(float(value.upper()), math.inf),
    ]


def complex_bounds(value):
    return {"real": bounds(value.real), "imaginary": bounds(value.imag)}


def intersect(name, p, d, factor, description):
    v = p**factor
    k = ((1 - v) / (1 + v))**2
    coefficients = [
        k,
        2 * k * (1 - d) / d,
        k * ((1 - d) / d)**2 - (1 - v)**2 / (4 * v * d**2),
    ]
    aa, bb, cc = [value.imag for value in coefficients]
    assert not aa.contains(0)
    discriminant = bb**2 - 4 * aa * cc
    assert discriminant > 0
    accepted = []
    for sign in [-1, 1]:
        midpoint = (-bb + sign * discriminant.sqrt()) / (2 * aa)
        square = (
            coefficients[0] * midpoint**2
            + coefficients[1] * midpoint + coefficients[2]
        )
        if not (square.real > 0 and square.imag.contains(0)):
            continue
        half = square.real.sqrt()
        t, s = midpoint + half, midpoint - half
        if t > -1 and t < 1 and s > -1 and s < 1:
            accepted.append({
                "quadratic_root_sign": sign,
                "midpoint_interval": bounds(midpoint),
                "half_difference_squared_interval": bounds(square.real),
                "t_interval": bounds(t), "s_interval": bounds(s),
                "distance_to_parameter_boundary_lower": min(
                    bounds(1 - abs(t))[0], bounds(1 - abs(s))[0]
                ),
            })
    assert accepted, name
    return {
        "name": name, "description": description, "vector_factor": factor,
        "p_interval": complex_bounds(p), "endpoint_d_interval": complex_bounds(d),
        "quadratic_discriminant_interval": bounds(discriminant),
        "intersection": accepted,
    }


def strong_jump_certificate(p, d):
    v = p
    k = ((1 - v) / (1 + v))**2
    coefficients = [
        k, 2 * k * (1 - d) / d,
        k * ((1 - d) / d)**2 - (1 - v)**2 / (4 * v * d**2),
    ]
    aa, bb, cc = [value.imag for value in coefficients]
    midpoint = (-bb - (bb**2 - 4 * aa * cc).sqrt()) / (2 * aa)
    square = (
        coefficients[0] * midpoint**2
        + coefficients[1] * midpoint + coefficients[2]
    ).real
    half = square.sqrt()
    t, s = midpoint + half, midpoint - half
    x, y = 1 - d + d * t, 1 - d + d * s
    dx = 8 * v**2 * x - 4 * v * (1 + v**2) * y
    dy = 8 * v**2 * y - 4 * v * (1 + v**2) * x
    derivative = -dx / dy
    assert not derivative.imag.contains(0)
    assert 1 + s > 0
    focal = abs(d) + abs(1 - d)
    radius = focal + (focal**2 - 1).sqrt()
    assert abs(p)**7 * radius**2 < 1
    exclusion = []
    root_x = (x**2 - 1).sqrt()
    primary_count = 0
    for factor in range(1, 7):
        a = p**factor
        for sign in [-1, 1]:
            pole = ((1 + a**2) * x + sign * (1 - a**2) * root_x) / (2 * a)
            parameter = (pole - (1 - d)) / d
            if factor == 1 and (parameter - s).contains(0):
                primary_count += 1
                continue
            separated = (
                parameter.imag > 0 or parameter.imag < 0
                or parameter.real > 1 or parameter.real < -1
            )
            assert separated, (factor, sign, str(parameter))
            exclusion.append({
                "factor": factor, "branch_sign": sign,
                "inner_parameter_interval": complex_bounds(parameter),
            })
    assert primary_count == 1
    return {
        "status": "Isolated transverse nonzero-density vector contact certified.",
        "outer_t_interval": bounds(t), "inner_s_interval": bounds(s),
        "pole_derivative_interval": complex_bounds(derivative),
        "transversality_imaginary_interval": bounds(derivative.imag),
        "pure_density_numerator_interval": bounds(1 + s),
        "whole_cut_radius_interval": bounds(radius),
        "all_factors_from_seven_zero_free_ratio": bounds(abs(p)**7 * radius**2),
        "other_retained_pole_exclusion": exclusion,
        "implication": (
            "The isolated-contact jump lemma applies to the ordinary reference "
            "force: an analytic-density bath perturbation omitting inherited "
            "sheet/contact terms cannot satisfy stationarity on both sides. "
            "This is not an obstruction to the original finite-rank integrand."
        ),
    }


def main():
    p_gravity = acb(-arb(1) / 17, arb("-0.3209109977740862961")).exp()
    d_gravity = acb(
        arb("0.1025933664 +/- 0.0000001"),
        arb("-0.0384408397 +/- 0.0000001"),
    )
    gravity = intersect(
        "gravity_matrix_endpoint_box", p_gravity, d_gravity, 2,
        "Every endpoint in this explicit box intersects a retained p^2 vector-zero "
        "surface. The box surrounds an unresolved finite-matrix root; no existence "
        "of an actual saddle in the box is asserted.",
    )
    p_strong = acb(-arb(1) / 17, -arb(1) / 10).exp()
    x_strong = acb(-1, arb(17) / 10).exp()
    q_strong = x_strong**3 / p_strong
    f = 1 - (1 - x_strong)**3 / ((1 - p_strong) * (1 - q_strong))
    d_strong = 1 / (f + f.sqrt() * (f - 1).sqrt())
    strong = intersect(
        "strong_phase_exact_first_mode_cut", p_strong, d_strong, 1,
        "The exactly specified pure-first-mode branch at the selected physical "
        "phase already intersects the p vector-zero surface of the full source. "
        "This is a geometric obstruction to a protected bath perturbation, "
        "not a pure-model rank test.",
    )
    result = {
        "status": "Passed outward vector-zero intersection certificates.",
        "precision_bits": ctx.prec, "case": [gravity, strong],
        "strong_phase_local_jump": strong_jump_certificate(p_strong, d_strong),
        "method": (
            "Set r=(t+s)/2 and h=(t-s)/2. The exact equation D_v=0 is "
            "h^2=k*r^2+2*k*(1-d)/d*r+k*((1-d)/d)^2"
            "-(1-v)^2/(4*v*d^2), k=((1-v)/(1+v))^2. "
            "Solve its imaginary-part quadratic by outward arithmetic; the "
            "positive real h^2 and interior t,s bounds give actual zeros for "
            "every enclosed parameter value."
        ),
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
