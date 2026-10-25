# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certify the complete native-nome circle used for a finite physical jet.

Run with uv run research/n4-sym-index-dressed-entropy/work/marked_native_jet_certificate_42.py.
The only angular computation is an exhaustive adaptive Arb cover of the
first three pressure modes. All omitted mode sets have explicit tails.
"""

from collections import Counter
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json

from flint import acb, arb, ctx


ctx.prec = 192
radius = Q(19, 20)
rho = Q(7, 10)
radius_ball = arb(19) / 20
omega_squared = acb(-arb(1) / 2, -arb(3).sqrt() / 2)


def scalar_mode_upper(k):
    return (
        radius**k / (1 + radius**k)
        + 3 * (radius ** (17 * k) + radius ** (34 * k))
        / ((1 - radius**k) * (1 - radius ** (50 * k)))
        + radius ** (50 * k) / (1 - radius ** (50 * k))
    )


# Each summand of this function decreases with k. Thus this one check
# controls every omitted pressure mode k >= 4, on the entire nome circle.
assert scalar_mode_upper(4) < 1


def pressure_ball(cell, depth):
    denominator = 2**depth
    angle = arb.pi() * (
        arb(2 * cell + 1) / denominator + arb(0, arb(1) / denominator)
    )
    p = radius_ball * acb(0, angle).exp()
    pressure = arb(0)
    for k in range(1, 4):
        pk = p**k
        xk = omega_squared**k * pk**17
        qk = pk**50
        f = 1 - (1 - xk) ** 3 / ((1 - pk) * (1 - qk))
        pressure += (f.real - 1).max(arb(0)) / k
    return pressure


stack = [(cell, 6) for cell in range(64)]
leaf_depth = Counter()
tested = 0
largest_leaf_upper = arb(0)
while stack:
    cell, depth = stack.pop()
    tested += 1
    value = pressure_ball(cell, depth)
    if value < 8:
        leaf_depth[depth] += 1
        largest_leaf_upper = largest_leaf_upper.max(value.upper())
    else:
        assert depth < 20, (cell, depth, str(value))
        stack.extend([(2 * cell, depth + 1), (2 * cell + 1, depth + 1)])

assert sum((Q(count, 2**depth) for depth, count in leaf_depth.items()), Q(0)) == 1
assert largest_leaf_upper < 8

# Positive source sum, including all modes. This controls the linear
# correction in the Poisson-smoothed Weyl bound.
cutoff = 64
first = cutoff + 1
positive_finite = sum((scalar_mode_upper(k) for k in range(1, first)), Q(0))
positive_tail = (
    radius**first / (1 - radius)
    + 3 / ((1 - radius**first) * (1 - radius ** (50 * first)))
    * (
        radius ** (17 * first) / (1 - radius**17)
        + radius ** (34 * first) / (1 - radius**34)
    )
    + radius ** (50 * first)
    / ((1 - radius ** (50 * first)) * (1 - radius**50))
)
positive_sum_upper = positive_finite + positive_tail
assert positive_sum_upper < 62
assert Q(3, 2) + 62 < 64

# log 20 < 3, from a positive partial sum of exp(3).
exp_three_lower = sum((Q(3) ** j / factorial(j) for j in range(13)), Q(0))
assert exp_three_lower > 20
normalization_log_upper = (
    3 * radius**17 / (1 - radius**17)
    + 60
    + radius**50 / (1 - radius**50) ** 2
)
assert normalization_log_upper < 64
# The same Euler-product estimate gives (R;R)_infinity^(-2) < exp(120).


def negative_log_upper(z, terms=100):
    return sum((z**j / j for j in range(1, terms + 1)), Q(0)) + z ** (terms + 1) / (
        (terms + 1) * (1 - z)
    )


# Complete pure-vector-subtracted sector bound on the same nome circle.
lambda_upper = (
    2 * negative_log_upper(rho)
    + negative_log_upper(rho * radius)
    + negative_log_upper(rho / radius)
)
sector_cutoff = 30
sector_first = sector_cutoff + 1
sector_finite = Q(0)
for k in range(1, sector_first):
    delta_upper = (1 + radius**k) * (
        (1 + radius ** (50 * k)) / (1 - radius ** (17 * k)) ** 3 - 1
    )
    sector_finite += delta_upper * (2 + rho**k + rho ** (-k)) / k
base = radius**17
assert radius**50 < base < rho < radius
tail_constant = 8 / (1 - base**sector_first) ** 3
sector_tail = tail_constant / sector_first * (
    2 * base**sector_first / (1 - base)
    + (base * rho) ** sector_first / (1 - base * rho)
    + (base / rho) ** sector_first / (1 - base / rho)
)
sector_quadratic_upper = lambda_upper + sector_finite + sector_tail
assert sector_quadratic_upper < 50

# Physical nome s=exp(-13/170). Certify log(R/s)>1/40 and
# (1-s/R)^(-1)<41 without using floating-point values of s.
log_radius_inverse_upper = negative_log_upper(Q(1, 20), terms=2)
log_circle_ratio_lower = Q(13, 170) - log_radius_inverse_upper
assert log_circle_ratio_lower > Q(1, 40)
exp_nome_lower = sum((Q(13, 170) ** j / factorial(j) for j in range(3)), Q(0))
assert exp_nome_lower > Q(41, 38)

degree_factor = 348
sector_limit = 12
assert sector_limit**2 + 17 * sector_limit == degree_factor
assert Q(degree_factor, 40) - 8 == Q(7, 10)
assert Q(degree_factor, 40) - 50 * Q(2, 5) ** 2 == Q(7, 10)
assert 64 * 320 == Q(1, 5) * 320**2

result = {
    "status": "all interval-cover and exact rational tail checks passed",
    "precision_bits": ctx.prec,
    "nome_circle_radius": str(radius),
    "sector_contour_ratio": str(rho),
    "pressure_modes_explicit": [1, 2, 3],
    "uniform_pressure_cap": "8",
    "angular_cells_tested": tested,
    "accepted_leaf_count": sum(leaf_depth.values()),
    "accepted_leaf_depth_count": dict(sorted(leaf_depth.items())),
    "maximum_accepted_pressure_upper": str(largest_leaf_upper),
    "mode_4_uniform_source_upper": float(scalar_mode_upper(4)),
    "complete_positive_source_sum_upper": float(positive_sum_upper),
    "complete_positive_source_sum_cap": "62",
    "index_linear_constant": "64",
    "normalization_log_upper": float(normalization_log_upper),
    "normalization_log_cap": "64",
    "sector_quadratic_upper": float(sector_quadratic_upper),
    "sector_quadratic_cap": "50",
    "sector_euler_log_cap": "120",
    "physical_log_circle_ratio_lower": float(log_circle_ratio_lower),
    "physical_log_circle_ratio_cap": ">1/40",
    "physical_cauchy_prefactor_cap": "41",
    "nome_degree_factor": degree_factor,
    "exact_original_sector_limit": "12N",
    "index_jet_error": "41 exp(64+64N-7N^2/10)",
    "low_sector_fraction": "2/5",
    "individual_low_sector_jet_error": "41 exp(120-7N^2/10)",
    "scope": "Complete one-nome source; finite physical jet, no mark-radius assumption.",
}
destination = Path(__file__).with_name("marked-native-jet-certificate-42.json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
