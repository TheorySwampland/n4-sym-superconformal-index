"""Outward complete physical-action derivative around actual r=9/10.

This extends an actual pointwise shape-integral bound while keeping the
original centered coarea measure fixed. No interval moment expansion is used.

Run: uv run --with python-flint python <this-file>
"""

import json
import math
import os
from pathlib import Path

for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
                 "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

from flint import acb, arb, ctx

ctx.prec = 256
P_CUTOFF = 180
SOURCE_CUTOFF = 80


def upper(value):
    return math.nextafter(float(value.upper()), math.inf)


def lower(value):
    return math.nextafter(float(value.lower()), -math.inf)


theta = arb(13) / 10
p = acb(-theta / 17, -5 * arb.pi() / 102).exp()
q = p**50
xi = acb(0, (-theta).exp())
P, Q, X = abs(p), abs(q), abs(xi)
f1 = (3 * xi - 3 * xi**2 - p - q + 2 * p * q) / ((1 - p) * (1 - q))
sine = (-(1 - f1).arg() / 2).sin()
height_cap = arb(49) / 100


def phase_at(r):
    return (sine * (1 - r**2) / ((1 - r**2)**2 + (2 * r * sine / height_cap)**2).sqrt()).asin()


r0 = arb(9) / 10
phase0 = phase_at(r0)
c0 = acb(r0 * phase0.cos(), r0 * phase0.sin())
control_half_width = arb(1) / 10**6
c = acb(arb(c0.real, control_half_width), arb(c0.imag, control_half_width))
R = abs(c).upper()
height = 2 * abs(c.imag) / (1 - R**2)
image_outer = (1 + height**2).sqrt() + height
map_derivative = 2 / (1 - R)**2
haar_derivative = 2 * R / (1 - R**2) + 2 / (1 - R)

vector_derivative = arb(0)
smallest_nested_clearance = arb(1)
factor_bounds = []
for n in range(1, P_CUTOFF + 1):
    factor = p**n
    d = c * (1 - factor) / (1 - factor * c**2)
    t = factor * (1 - c**2)**2 / (1 - factor * c**2)**2
    d_abs = abs(d).upper()
    assert d_abs < 1
    image_center = -d - t * d.conjugate() / (1 - abs(d)**2)
    image_radius = abs(t) / (1 - abs(d)**2)
    nested_outer = abs(image_center) + image_radius
    assert nested_outer < 1, (n, nested_outer)
    clearance = 1 - nested_outer
    if lower(clearance) < lower(smallest_nested_clearance):
        smallest_nested_clearance = clearance
    numerator_lower = abs(1 - factor * c**2).lower() * (1 - d_abs) * clearance.lower()
    assert numerator_lower > 0
    numerator_derivative = 2 * abs(factor) * R + 2 * abs(1 - factor) + 2 * R
    bound = numerator_derivative / numerator_lower + 2 / (1 - R)
    vector_derivative += bound
    factor_bounds.append(upper(bound))

amax = P**(P_CUTOFF + 1)
assert amax * image_outer**2 < 1
vector_tail = (amax / (1 - P)) * 2 * image_outer * map_derivative / (1 - amax * image_outer**2)


def tail0(z):
    assert z < 1
    return z**(SOURCE_CUTOFF + 1) / (1 - z)


source_sum = arb(0)
for m in range(1, SOURCE_CUTOFF + 1):
    gm = 3 * (xi**m - xi**(2 * m)) / ((1 - p**m) * (1 - q**m)) - q**m / (1 - q**m)
    source_sum += abs(gm) * image_outer**(2 * m)
source_tail = (3 * (tail0(X * image_outer**2) + tail0(X**2 * image_outer**2)) / ((1 - P**(SOURCE_CUTOFF + 1)) * (1 - Q**(SOURCE_CUTOFF + 1)))
               + tail0(Q * image_outer**2) / (1 - Q**(SOURCE_CUTOFF + 1)))
nonvector_derivative = 2 * map_derivative / image_outer * (source_sum + source_tail)
complete_derivative = haar_derivative + vector_derivative + vector_tail + nonvector_derivative

attempt = []
for power in range(7, 14):
    half_width = arb(1) / 10**power
    r = arb(r0, half_width)
    kappa = 2 * sine / height_cap
    denominator = ((1 - r**2)**2 + kappa**2 * r**2).sqrt()
    phase_sine = sine * (1 - r**2) / denominator
    phase_derivative = sine * kappa**2 * r * (1 + r**2) / (denominator**3 * (1 - phase_sine**2).sqrt())
    center_speed = (1 + (r * phase_derivative)**2).sqrt()
    center_displacement = center_speed * half_width
    loss = complete_derivative * center_displacement
    attempt.append({"radial_half_width": f"1/{10**power}", "center_speed_upper": upper(center_speed),
                    "center_displacement_upper": upper(center_displacement), "rate_loss_upper": upper(loss)})
    if center_displacement < control_half_width and loss < arb(1) / 40:
        break
else:
    raise AssertionError("No radial width passed the fixed bounded candidate list")

result = {
    "status": "Passed outward complete physical-action radial derivative bound. Combined with the actual point rate -1/8, it proves band rate -1/10.",
    "precision_bits": ctx.prec, "computation_thread_limit": 1,
    "point_radius": "9/10", "complex_control_rectangle_half_width": "1/1000000",
    "p_factor_cutoff": P_CUTOFF, "nonvector_source_cutoff": SOURCE_CUTOFF,
    "control_center_modulus_upper": upper(R), "control_image_outer_upper": upper(image_outer),
    "smallest_nested_map_clearance_lower": lower(smallest_nested_clearance),
    "haar_derivative_upper": upper(haar_derivative), "finite_vector_derivative_upper": upper(vector_derivative),
    "omitted_vector_derivative_upper": upper(vector_tail), "complete_nonvector_derivative_upper": upper(nonvector_derivative),
    "complete_complex_center_derivative_upper": upper(complete_derivative),
    "radial_half_width": f"1/{10**power}", "radial_interval_exact": [f"{9 * 10**(power-1) - 1}/{10**power}", f"{9 * 10**(power-1) + 1}/{10**power}"],
    "radial_rate_loss_upper": upper(loss), "clean_radial_rate_loss": "1/40",
    "clean_final_rate": "-1/10", "attempt": attempt,
    "pointwise_comparison": "J_N(c(r)) <= exp(N^2 L |c(r)-c(9/10)|) J_N(c(9/10)); the same positive centered coarea measure is used on both sides."
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result), flush=True)
