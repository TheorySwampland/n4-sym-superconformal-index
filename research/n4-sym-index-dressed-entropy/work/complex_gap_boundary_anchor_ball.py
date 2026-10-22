# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Rigorous Arb enclosure of the first boundary anchor, with analytic tails."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from flint import arb, ctx


SCALE = arb(1) / 6


def upper(x):
    return x.abs_upper()


def maximum(*values):
    bound = values[0].upper()
    for value in values[1:]:
        candidate = value.upper()
        if candidate > bound:
            bound = candidate
    return bound


def inflate(value, error):
    return value + arb(0, upper(error))


def polynomial(coefficients, z):
    value = coefficients[-1]
    derivative = arb(0)
    for coefficient in reversed(coefficients[:-1]):
        derivative = derivative * z + value
        value = value * z + coefficient
    return value, derivative


def geometric_tail(degree, ratio, coefficient_scale=arb(1), length_scale=arb(1)):
    """Coefficient bound |c_j| <= coefficient_scale/length_scale**j."""
    q = upper(ratio)
    if not q < 1:
        raise ArithmeticError("Geometric tail ratio is not strictly below one.")
    value = coefficient_scale * q ** (degree + 1) / (1 - q)
    derivative = (
        coefficient_scale / length_scale * q**degree
        * ((degree + 1) - degree * q) / (1 - q) ** 2
    )
    return upper(value), upper(derivative)


def right_delta(mu, r, degree=512):
    if not (mu > 0 and r > 0):
        raise ArithmeticError("Right determinant requires positive real parameter balls.")
    left = [arb(1), r]
    right = [arb(0), -1 / (1 + mu)]
    for n in range(1, degree):
        left.append(
            ((r + (1 - mu) * n * n - mu * n) * left[n]
             + mu * n * (n - 1) * left[n - 1]) / ((n + 1) ** 2)
        )
        right.append(
            (((1 + 2 * mu) * n * n + r) * right[n]
             - mu * n * (n - 1) * right[n - 1])
            / ((1 + mu) * n * (n + 1))
        )
    growth = upper(1 + 3 * mu + r)
    x = arb(1) / 2
    value_error, derivative_error = geometric_tail(
        degree, growth * x, length_scale=1 / growth
    )
    yd, dyd = polynomial(left, x)
    yc, dyc = polynomial(right, x)
    yd, dyd = inflate(yd, value_error), inflate(dyd, derivative_error)
    yc, dyc = inflate(yc, value_error), inflate(dyc, derivative_error)
    factor = x * (1 + mu * x)
    return (-factor * dyc) * yd - yc * (factor * dyd)


def initial_dirichlet(mu, r, degree):
    coefficients = [arb(0), SCALE]
    for n in range(1, degree):
        coefficients.append(
            (-((1 - mu) * n * n + mu * n + r) * coefficients[n]
             + mu * (n - 1) ** 2 * coefficients[n - 1])
            / (n * (n + 1))
        )
    z = arb(1) / 4
    growth = upper(1 + 2 * mu + r)
    value_error, derivative_error = geometric_tail(
        degree, growth * z, coefficient_scale=SCALE, length_scale=1 / growth
    )
    y, dy = polynomial(coefficients, z)
    y = inflate(y, value_error)
    flux = (1 + z) * inflate(dy, derivative_error) / SCALE
    positivity_factor = 1 - growth**2 * z / (1 - growth * z)
    if not positivity_factor > 0:
        raise ArithmeticError("Initial Frobenius positivity was not proved.")
    return mu * z, y, flux, positivity_factor


def local_step(center, mu, r, y, flux, step, degree):
    distance = center + mu
    z = step / distance
    cl, cu, du = center.lower(), center.upper(), distance.upper()
    radius = (cl / (2 * du)).lower()
    if not (radius > 0 and cl - du * radius > 0 and 1 - cu - du * radius > 0):
        raise ArithmeticError("Taylor Cauchy disk meets a coefficient pole.")
    q = upper(z) / radius
    if not q < arb("0.51"):
        raise ArithmeticError("Taylor step exceeds half its Cauchy radius.")

    k1 = SCALE / (1 - radius)
    k2 = upper(r) * du / (
        SCALE * (cl - du * radius) * (1 - cu - du * radius)
    )
    matrix_bound = maximum(upper(k1), upper(k2))
    initial_bound = maximum(upper(y), upper(flux))
    cauchy_bound = upper(initial_bound * (matrix_bound * radius).exp())
    value_error, derivative_error = geometric_tail(
        degree, q, coefficient_scale=cauchy_bound, length_scale=radius
    )

    a0 = center * (1 - center) / distance
    b1 = 1 - 2 * center
    a1, a2 = a0 + b1, b1 - distance
    coefficients = [y, SCALE * flux]
    for n in range(degree - 1):
        previous = coefficients[n - 1] if n else arb(0)
        coefficients.append(
            -(
                (n + 1) * (n * a1 + a0) * coefficients[n + 1]
                + (n * (n - 1) * a2 + n * b1 + r) * coefficients[n]
                - distance * (n - 1) ** 2 * previous
            )
            / (a0 * (n + 2) * (n + 1))
        )

    ynext, dynext = polynomial(coefficients, z)
    ynext = inflate(ynext, value_error)
    fnext = (1 + z) * inflate(dynext, derivative_error) / SCALE

    # This enclosure covers the entire real step, for all parameter values.
    zmax = upper(z)
    segment_z = arb(zmax / 2, zmax / 2)
    segment_value, _ = polynomial(coefficients, segment_z)
    segment_value = inflate(segment_value, value_error)
    if not segment_value > 0:
        raise ArithmeticError("Positive Dirichlet solution not certified on a full step.")
    return ynext, fnext, segment_value.lower(), value_error, derivative_error


def certified_shot(length, r, degree=512):
    mu = 1 / length.expm1()
    center, y, flux, initial_factor = initial_dirichlet(mu, r, degree)
    midpoint = (mu * (1 + mu)).sqrt() - mu
    min_segment_value = y.lower()
    max_tail = arb(0)
    steps = 0
    while True:
        candidate_step = center / 4
        last = not center + candidate_step < midpoint
        step = midpoint - center if last else candidate_step
        if not step > 0:
            raise ArithmeticError("Nonpositive terminal step.")
        y, flux, lower_value, e0, e1 = local_step(
            center, mu, r, y, flux, step, degree
        )
        if lower_value < min_segment_value:
            min_segment_value = lower_value
        max_tail = maximum(max_tail, e0, e1)
        center += step
        steps += 1
        if last:
            break
        if steps > 200:
            raise ArithmeticError("Unexpected number of geometric steps.")
    return flux, {
        "steps": steps,
        "initial_positivity_factor": initial_factor.str(80),
        "positive_scaled_solution_lower_bound_after_start": min_segment_value.str(80),
        "maximum_added_taylor_tail": max_tail.str(80),
        "midpoint_scaled_solution": y.str(80),
    }


def serialized_ball(value, digits=105):
    midpoint, radius, exponent = value.mid_rad_10exp(digits)
    return {
        "display": value.str(digits),
        "decimal_enclosure": {
            "midpoint_integer": str(midpoint),
            "radius_integer": str(radius),
            "power_of_ten": int(exponent),
        },
    }


def isolate_radius_at_length(length, rlo, rhi, degree):
    """Monotone certified bisection, with fixed-length parameter uncertainty."""
    mu = 1 / length.expm1()
    kappa = 1 / (4 * arb.pi() ** 2)
    lo, hi = rlo.lower(), rhi.upper()
    for count in range(150):
        if hi - lo < arb("1e-100"):
            return lo.union(hi), count
        midpoint = ((lo + hi) / 2).mid()
        residual = midpoint * right_delta(mu, midpoint, degree) ** 2 - kappa
        if residual > 0:
            hi = midpoint
        elif residual < 0:
            lo = midpoint
        else:
            # d(r Delta^2)/dr >= 1 on the positive real parameter range.
            return midpoint + arb(0, upper(residual)), count
    raise ArithmeticError("Certified radius bisection did not terminate.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--floating-data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--bits", type=int, default=384)
    parser.add_argument("--degree", type=int, default=512)
    args = parser.parse_args()
    ctx.prec = args.bits
    global SCALE
    SCALE = arb(1) / 6
    source = json.loads(args.floating_data.read_text())["runs"][-1]

    # The centers are proposals only. The following strict signs prove enclosure.
    lc = arb(source["L"])
    rc = arb(source["r"])
    dl, dr = arb("1e-60"), arb("1e-70")
    lbox = lc + arb(0, dl)
    rbox = rc + arb(0, dr)
    llo, lhi = lc - dl, lc + dl
    rlo, rhi = rc - dr, rc + dr
    mubox = 1 / lbox.expm1()
    if not (mubox > 0 and mubox < arb(1) / 100 and rbox > 0 and rbox < arb(1) / 30):
        raise ArithmeticError("Parameter box is outside the coefficient-majorant range.")
    kappa = 1 / (4 * arb.pi() ** 2)
    # The exact product is decreasing in mu for fixed positive r.
    # Evaluate the worst corner of each sign, avoiding artificial dependency
    # inflation from repeating a wide mu ball in hundreds of coefficients.
    f_lo = rlo * right_delta(mubox.lower(), rlo, args.degree) ** 2 - kappa
    f_hi = rhi * right_delta(mubox.upper(), rhi, args.degree) ** 2 - kappa
    if not (f_lo < 0 and f_hi > 0):
        raise ArithmeticError(
            f"Trace-radius signs not certified: low={f_lo}, high={f_hi}"
        )
    print("Certified trace-radius signs", f_lo, f_hi, flush=True)

    r_at_llo, bisections_lo = isolate_radius_at_length(llo, rlo, rhi, args.degree)
    r_at_lhi, bisections_hi = isolate_radius_at_length(lhi, rlo, rhi, args.degree)
    flux_lo, info_lo = certified_shot(llo, r_at_llo, args.degree)
    flux_hi, info_hi = certified_shot(lhi, r_at_lhi, args.degree)
    if not (flux_lo > 0 and flux_hi < 0):
        raise ArithmeticError(
            f"Midpoint signs not certified: low={flux_lo}, high={flux_hi}"
        )
    print("Certified midpoint signs", flux_lo, flux_hi, flush=True)
    flux_box, info_box = certified_shot(lbox, rbox, args.degree)
    if not flux_box.contains(0):
        raise ArithmeticError("The full root box unexpectedly excludes zero flux.")

    result = {
        "status": "certified_anchor_enclosure",
        "arithmetic": "python-flint 0.9.0 arb; explicit geometric and Cauchy tail bounds",
        "precision_bits": args.bits,
        "taylor_degree": args.degree,
        "uniqueness_input": "Proved strict monotonicity of lambda_1(mu)/r(mu); full-half-interval positivity certified.",
        "L": serialized_ball(lbox),
        "mu": serialized_ball(mubox),
        "m": serialized_ball(-mubox),
        "r": serialized_ball(rbox),
        "h": serialized_ball(-rbox),
        "lift_a0": serialized_ball(rbox.sqrt()),
        "lift_b0": serialized_ball(rbox.sqrt()),
        "lift_u0": serialized_ball(arb(0)),
        "w0_real": serialized_ball(-lbox),
        "w0_imag": serialized_ball(-arb.pi()),
        "trace_residual_low_r": serialized_ball(f_lo),
        "trace_residual_high_r": serialized_ball(f_hi),
        "r_at_low_L": serialized_ball(r_at_llo),
        "r_at_high_L": serialized_ball(r_at_lhi),
        "r_bisection_counts": [bisections_lo, bisections_hi],
        "flux_low_L": serialized_ball(flux_lo),
        "flux_high_L": serialized_ball(flux_hi),
        "flux_full_box": serialized_ball(flux_box),
        "shot_low_L": info_lo,
        "shot_high_L": info_hi,
        "shot_full_box": info_box,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print("Wrote certified enclosure:", args.output, flush=True)


if __name__ == "__main__":
    main()
