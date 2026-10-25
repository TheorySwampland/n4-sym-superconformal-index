# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certify the complete scalar covariance on the global center profile.

Run with uv. This bounds the signed Gaussian contraction of the physical
quadratic form. It does not replace the exact centered Haar shape measure
by a Gaussian measure and does not bound the physical index.
"""

import json

from flint import acb, arb, ctx


ctx.prec = 192
mode_cutoff = 512
tail_start = mode_cutoff + 1
height = arb(49) / 100
s = (-arb(13) / 170).exp()
p = acb(-arb(13) / 170, -5 * arb.pi() / 102).exp()
q = p**50
v = (-arb(13) / 10).exp()
xi = acb(0, v)
g = 1 - (1 - xi) ** 3 / ((1 - p) * (1 - q))
phase_zero = (abs(1 - g) / (1 - g)).sqrt()
sin_zero = phase_zero.imag
assert 0 < sin_zero < 1
assert phase_zero.real > 0

# a(c)=1+(1-c^2)^2 sum_{m>=1} m h_m c^(2m-2),
# h_m=(1-p^m)(1-q^m)/(1-xi^m)^3-1.
h = [
    (1 - p**m) * (1 - q**m) / (1 - xi**m) ** 3 - 1
    for m in range(1, mode_cutoff + 1)
]
polynomial = [(m + 1) * hm for m, hm in enumerate(h)]


def weighted_tail(base):
    """Exact positive sum sum_{m>=tail_start} m base^m."""
    return base**tail_start * (
        tail_start - (tail_start - 1) * base
    ) / (1 - base) ** 2


# xi^3=pq. Therefore, for m>=tail_start,
# |h_m| <= [s^m+s^(50m)+2s^(51m)+3v^m+3v^(2m)]/(1-v^tail_start)^3.
# Since |c|<=1, the omitted scalar tail is at most 4 sum m|h_m|.
scalar_tail = 4 * (
    weighted_tail(s)
    + weighted_tail(s**50)
    + 2 * weighted_tail(s**51)
    + 3 * weighted_tail(v)
    + 3 * weighted_tail(v**2)
) / (1 - v**tail_start) ** 3
assert scalar_tail < arb(1) / 10**11
tail_ball = acb(arb(0, scalar_tail), arb(0, scalar_tail))


def profile_interval(cell, depth):
    denominator = 2 ** (depth + 1)
    r = arb(2 * cell + 1) / denominator + arb(0, arb(1) / denominator)
    sine = sin_zero * (1 - r**2) / (
        (1 - r**2) ** 2 + (2 * r * sin_zero / height) ** 2
    ).sqrt()
    phase = acb((1 - sine**2).sqrt(), sine)
    c = r * phase
    z = c**2
    value = acb(0)
    for coefficient in reversed(polynomial):
        value = value * z + coefficient
    a = 1 + (1 - z) ** 2 * value + tail_ball
    return a, (phase**2 / a).real


pending = [(0, 0)]
tested = 0
accepted = 0
max_depth = 0
modulus_floor = arb(1) / 8
action_floor = arb(4) / 5
while pending:
    cell, depth = pending.pop()
    tested += 1
    a, action = profile_interval(cell, depth)
    if abs(a) > modulus_floor and action > action_floor:
        accepted += 1
        max_depth = max(max_depth, depth)
        continue
    if depth >= 24:
        raise RuntimeError(f"Interval not certified: cell={cell}, depth={depth}")
    pending.append((2 * cell + 1, depth + 1))
    pending.append((2 * cell, depth + 1))

result = {
    "status": "All adaptive Arb intervals and complete-mode tails passed",
    "precision_bits": ctx.prec,
    "finite_mode_cutoff": mode_cutoff,
    "tail_start": tail_start,
    "physical_first_source": str(g),
    "profile_height": "49/100",
    "clock_phase_exponential": str(phase_zero),
    "scalar_covariance_tail_bound": str(scalar_tail),
    "tested_interval_count": tested,
    "accepted_interval_count": accepted,
    "maximum_dyadic_depth": max_depth,
    "complete_profile_modulus_lower_bound": "1/8",
    "complete_profile_scaled_action_lower_bound": "4/5",
    "inequalities": [
        "|a(c(r))| > 1/8 for every 0<=r<=1",
        "Re(exp(2i psi(r))/a(c(r))) > 4/5 for every 0<=r<=1",
        "Re(c(r)^2/a(c(r))) > (4/5)r^2 for every 0<r<=1",
    ],
    "scope": (
        "Signed Gaussian contraction of the actual complete-source center quadratic form. "
        "No replacement of the exact centered Haar shape measure is asserted."
    ),
}
print(json.dumps(result, indent=2))
