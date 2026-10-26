"""Certify the complete physical pair product on its annulus.

Run: uv run --with python-flint python <this-file>

All infinite products are summed into exact Fourier coefficients. The only
truncation is in Fourier order, with an explicit complete geometric tail.
"""

import json
import math
import time
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 192
START = time.monotonic()
ORDER = 640
ARC_COUNT = 4096
INVERTED = 12
BASE = Path(__file__).parent


def upper(value):
    return math.nextafter(float(value.upper()), math.inf)


def lower(value):
    return math.nextafter(float(value.lower()), -math.inf)


def interval(value):
    return [lower(value), upper(value)]


def geometric_log_tail(radius):
    assert radius >= 0 and radius < 1
    return radius**(ORDER + 1) / ((ORDER + 1) * (1 - radius))


theta = arb(13) / 10
p = acb(-theta / 17, -5 * arb.pi() / 102).exp()
q = p**50
xi = acb(0, (-theta).exp())
P, Q, X = abs(p), abs(q), abs(xi)
Y = arb(49) / 100
A = (2 * Y.asinh()).exp()
assert A * P**INVERTED > 1
assert A * P**(INVERTED + 1) < 1
assert A * Q < 1 and A * X < 1

inverted = [(A * p**n)**-1 for n in range(1, INVERTED + 1)]
bases = [A * p**(INVERTED + 1), p / A, A * q, q / A,
         A * xi, A * xi**2, xi / A, xi**2 / A]
coefficient = []
second_derivative = arb(0)
constant = INVERTED * A.log() + INVERTED * (INVERTED + 1) * P.log() / 2

for m in range(1, ORDER + 1):
    pm, qm = p**m, q**m
    # Binary powers avoid rectangular-ball wrapping under repeated rotation.
    power = [base**m for base in bases]
    inverted_power = [base**m for base in inverted]
    denominator = (1 - pm) * (1 - qm)
    plus = (-power[0] / (1 - pm) - power[2] / (1 - qm)
            + 3 * (power[4] - power[5]) / denominator)
    minus = (-sum(inverted_power, acb(0)) - power[1] / (1 - pm)
             - power[3] / (1 - qm)
             + 3 * (power[6] - power[7]) / denominator)
    current = plus + minus.conjugate()
    coefficient.append(current)
    second_derivative += m * abs(current)

tail = sum((geometric_log_tail(abs(value)) for value in inverted), arb(0))
tail += (geometric_log_tail(A * P**(INVERTED + 1))
         + geometric_log_tail(P / A)) / (1 - P)
tail += (geometric_log_tail(A * Q) + geometric_log_tail(Q / A)) / (1 - Q)
tail += 3 * sum((geometric_log_tail(value) for value in
                 [A * X, A * X**2, X / A, X**2 / A]), arb(0)) / ((1 - P) * (1 - Q))

half_width = arb.pi() / ARC_COUNT
quadratic_error = half_width**2 * second_derivative / 2
largest = arb(-1000)
largest_midpoint = arb(-1000)
largest_arc = None
rows = []
value_coefficient = [acb(0)] + [value / m for m, value in enumerate(coefficient, 1)]
derivative_coefficient = [acb(0)] + coefficient
BLOCK = 32
for j in range(ARC_COUNT):
    angle = (2 * j + 1) * arb.pi() / ARC_COUNT
    z = acb(0, angle).exp()
    polynomial = acb(0)
    derivative = acb(0)
    z_block = z**BLOCK
    # A two-level Horner scheme bounds wrapping depth by 32 + 21, rather
    # than the full Fourier order. Both polynomials keep exact Arb balls.
    for start in reversed(range(0, ORDER + 1, BLOCK)):
        value_block = acb(0)
        derivative_block = acb(0)
        for m in range(min(start + BLOCK, ORDER + 1) - 1, start - 1, -1):
            value_block = value_block * z + value_coefficient[m]
            derivative_block = derivative_block * z + derivative_coefficient[m]
        polynomial = polynomial * z_block + value_block
        derivative = derivative * z_block + derivative_block
    midpoint = constant + polynomial.real
    derivative_real = -derivative.imag
    bound = midpoint + half_width * abs(derivative_real) + quadratic_error + tail
    assert bound < arb(239) / 10, (j, midpoint, bound, second_derivative, tail)
    if upper(bound) > upper(largest):
        largest = bound
        largest_midpoint = midpoint
        largest_arc = j
    rows.append(upper(bound))

f1 = (3 * xi - 3 * xi**2 - p - q + 2 * p * q) / ((1 - p) * (1 - q))
phase = -(1 - f1).arg() / 2
geometric_cost = (1 + Y**2).log() / 2 + 2 * (Y / (2 * (phase / 2).cos())).asinh()
B = geometric_cost + arb(239) / 20
assert B < arb(63) / 5

# The Cartan factor is kept explicitly in the theorem and also bounded here.
cartan = acb(0)
CARTAN_ORDER = 200
for m in range(1, CARTAN_ORDER + 1):
    pm, qm, xm = p**m, q**m, xi**m
    fm = -pm / (1 - pm) - qm / (1 - qm) + 3 * (xm - xm**2) / ((1 - pm) * (1 - qm))
    cartan += fm / m


def cartan_tail(radius):
    return radius**(CARTAN_ORDER + 1) / ((CARTAN_ORDER + 1) * (1 - radius))


cartan_error = cartan_tail(P) / (1 - P) + cartan_tail(Q) / (1 - Q)
cartan_error += 3 * (cartan_tail(X) + cartan_tail(X**2)) / ((1 - P) * (1 - Q))
cartan_upper = cartan.real + cartan_error
assert cartan_upper < 3

delta = arb(2)**-74
rate = arb(63) / 5 + ((2 * delta).log() - (1 - delta)**2) / 4
assert rate < -arb(1) / 4
rank64_prefactor_log = (arb(1024).log() + 3 + 2 * arb(64).log()
                       + 222 * arb(2).log() + 3 * 64)
assert rank64_prefactor_log < arb(64)**2 / 8

result = {
    "status": "certified",
    "precision_bits": ctx.prec,
    "fourier_order": ORDER,
    "arc_count": ARC_COUNT,
    "inverted_outer_p_factors": INVERTED,
    "A": interval(A),
    "constant": interval(constant),
    "complete_fourier_tail": interval(tail),
    "retained_second_derivative_bound": interval(second_derivative),
    "quadratic_arc_error": interval(quadratic_error),
    "largest_arc_upper": upper(largest),
    "largest_arc_index": largest_arc,
    "largest_arc_midpoint_value": interval(largest_midpoint),
    "log_pair_bound_rational": "239/10",
    "geometric_cost": interval(geometric_cost),
    "B_using_pair_bound": interval(B),
    "B_bound_rational": "63/5",
    "cartan_real_part_upper": upper(cartan_upper),
    "cartan_tail": interval(cartan_error),
    "delta_exact": "2^-74",
    "delta": interval(delta),
    "quadratic_rate_using_B_bound": interval(rate),
    "finite_rank_exponential_bound": "TV_out(2^-74) <= exp(-N^2/8) for N >= 64; J_sharp <= 2",
    "rank64_prefactor_log_upper": upper(rank64_prefactor_log),
    "arc_upper": rows,
    "elapsed_seconds": time.monotonic() - START,
}
destination = BASE / "one-nome-complete-pair-boundary-certificate-54.json"
destination.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({key: value for key, value in result.items() if key != "arc_upper"}, indent=2))
