"""Physical constants for the signed Laguerre bath and linear Laplace core.

Run with uv run --with python-flint==0.9.0 python <this-file>.
"""

import json
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 256
theta = arb(13) / 10
P = (-theta / 17).exp()
logp = acb(-theta / 17, -5 * arb.pi() / 102)
xi = acb(0, (-theta).exp())
tau = arb(21) / 20
cutoff = 256
f = [acb(0)]
for m in range(1, cutoff + 1):
    p, q, x = (m * logp).exp(), (50 * m * logp).exp(), xi**m
    f.append((3*x - 3*x*x - p - q + 2*p*q) / ((1-p)*(1-q)))

logK_finite = arb(0)
maximum_upper = arb(969) / 1000
for m in range(2, cutoff + 1):
    u = tau**m * abs(f[m] / (f[m] - 1))
    assert u < maximum_upper
    logK_finite += ((1 + u) / (1 - u)).log()

d = cutoff + 1
source_constant = (
    1 + 3*P**(16*d) + 3*P**(33*d) + P**(49*d) + 2*P**(50*d)
) / ((1-P**d)*(1-P**(50*d)))
assert source_constant * P**d < 1
ratio_constant = source_constant / (1 - source_constant * P**d)
geometric_ratio = tau * P
assert geometric_ratio < 1
tail_maximum = ratio_constant * geometric_ratio**d
assert tail_maximum < maximum_upper
logK_tail = 2 * tail_maximum / ((1-geometric_ratio)*(1-tail_maximum))
logK_upper = logK_finite + logK_tail
assert logK_upper < 83

angle = 5 * arb.pi() / 6
direction = acb(angle.cos(), angle.sin())
laplace_margin = (direction / f[1]).real
alpha = laplace_margin - angle.cos()
core_coefficient = tau.log() / tau
rate = alpha * core_coefficient
assert laplace_margin > 0
assert tau > alpha
assert rate > arb(4) / 100

normalized_error_constant = 1 + 2 * abs(1-f[1]) * logK_upper.exp() / (
    abs(f[1]) * (tau-alpha)
)
assert normalized_error_constant < arb(86).exp()

result = {
    "precision_bits": ctx.prec,
    "theta": "1.3",
    "tau": "21/20",
    "source_mode_cutoff": cutoff,
    "first_source": str(f[1]),
    "all_mode_weighted_laguerre_ratio_bound": str(maximum_upper),
    "finite_log_K": str(logK_finite),
    "log_K_tail_bound": str(logK_tail),
    "log_K_upper": str(logK_upper),
    "proved_log_K_bound": 83,
    "laplace_ray_angle": "5 pi / 6",
    "laplace_margin": str(laplace_margin),
    "gaussian_decay_alpha": str(alpha),
    "linear_core_coefficient": str(core_coefficient),
    "proved_exponential_rate": "0.04",
    "actual_rate_enclosure": str(rate),
    "normalized_error_constant_upper": str(normalized_error_constant),
    "proved_log_error_constant_bound": 86,
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result, indent=2) + "\n")
print("log K upper:", logK_upper)
print("core length / (N+1):", core_coefficient)
print("exponential rate:", rate)
print(destination)
