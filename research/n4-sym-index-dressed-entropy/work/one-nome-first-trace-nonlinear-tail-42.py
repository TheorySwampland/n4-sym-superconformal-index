"""Certify a nonlinear first-trace tail bound for the complete physical source.

Run: uv run --with python-flint==0.9.0 python <this-file>
"""

import json
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 256
theta = arb(13) / 10
logp = acb(-theta / 17, -5 * arb.pi() / 102)
P = (-theta / 17).exp()
xi = acb(0, (-theta).exp())
f = [acb(0)]
for m in range(1, 33):
    p, q, x = (m * logp).exp(), (50 * m * logp).exp(), xi**m
    f.append((3 * x - 3 * x*x - p - q + 2 * p*q)
             / ((1 - p) * (1 - q)))

alpha = arb(1) / 4
source_radius = arb(255) / 256
assert all(f[m].real < alpha * source_radius**m for m in range(2, 33))
tail_constant = (
    1 + 3 * P**(16 * 33) + 3 * P**(33 * 33)
    + P**(49 * 33) + 2 * P**(50 * 33)
) / ((1 - P**33) * (1 - P**(50 * 33)))
tail_bound = tail_constant * (P / source_radius)**33
assert P < source_radius
assert tail_bound < alpha
assert all(f[m].real < 0 for m in range(2, 6))

rank_threshold = 512
radius = 1 - arb(1) / rank_threshold
trace_threshold = arb(99) / 100
x0 = trace_threshold * radius.sqrt()
b = f[1].real / radius
assert x0 > arb(98) / 100
assert b < 3
assert (arb.pi() / 10).cos() < arb(98) / 100

chebyshev = [arb(1), x0]
for m in range(2, 6):
    chebyshev.append(2 * x0 * chebyshev[-1] - chebyshev[-2])

haar_rate = arb(1) / 4 - (2 * (1 - x0)).log() / 2
baseline_rate = (1 - alpha) * haar_rate + alpha * x0*x0
retained_mode_gain = sum(
    (alpha - f[m].real) * chebyshev[m]**2 / m
    for m in range(2, 6)
)
gap = baseline_rate + retained_mode_gain - b * x0*x0
uniform_rate = gap - arb(3) / (2 * rank_threshold)
claimed_rate = arb(14) / 1000
assert uniform_rate > claimed_rate
bath_tail_rate = baseline_rate + retained_mode_gain - arb(3) / (2 * rank_threshold)
assert bath_tail_rate > arb(284) / 100

output = {
    "precision_bits": ctx.prec,
    "theta": "1.3",
    "source_radius": str(source_radius),
    "higher_mode_relative_real_bound": str(alpha),
    "infinite_source_tail_bound": str(tail_bound),
    "rank_threshold": rank_threshold,
    "trace_threshold": "0.99 N",
    "smoothed_trace_threshold": str(x0),
    "rescaled_first_real_source": str(b),
    "retained_mode": [
        {"mode": m, "source": str(f[m])} for m in range(1, 6)
    ],
    "nonlinear_baseline_rate": str(baseline_rate),
    "retained_negative_mode_gain": str(retained_mode_gain),
    "tail_gap_before_volume": str(gap),
    "uniform_tail_rate_after_volume": str(uniform_rate),
    "proved_tail_rate": str(claimed_rate),
    "bath_only_tail_rate": str(bath_tail_rate),
    "full_total_variation_pressure_lower_bound": str((f[1].real - 1) / 4),
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(output, indent=2) + "\n")
print("uniform tail rate:", uniform_rate)
print("total variation pressure lower bound:", (f[1].real - 1) / 4)
print(destination)
