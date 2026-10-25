# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certify the complete physical signed selfweight with Arb balls.

Run:
    uv run research/n4-sym-index-dressed-entropy/work/one_nome_signed_selfweight_certificate_40.py

The finite part uses 192-bit Arb/Acb arithmetic. The infinite tail follows
from the explicit decreasing geometric majorants recorded below. This
certifies scalar input to a sector estimate, not a lower bound on the
signed sector or an infinite-sector resummation.
"""

import json

from flint import acb, arb, ctx


ctx.prec = 192
mode_cutoff = 64
tail_start = mode_cutoff + 1
a = arb(8) / 25
s = (-arb(13) / 170).exp()
p = acb(-arb(13) / 170, -5 * arb.pi() / 102).exp()
v = (-arb(13) / 10).exp()
x = acb(0, v)
q = p**50

assert 0 < v < a < s < 1
assert abs(q) < v
assert a / s < 1

mode_record = []
g_values = []
delta_values = []
for k in range(1, mode_cutoff + 1):
    pk = p**k
    delta = (1 - pk) * ((1 - q**k) / (1 - x**k) ** 3 - 1)
    eta = 2 - pk - 1 / pk
    delta_ratio = abs(delta) / a**k
    g = 2 * (pk - delta).real + a**k * abs(delta + eta)
    assert delta_ratio < 1
    if k <= 4:
        assert g > 1
    else:
        assert g < 1
    g_values.append(g)
    delta_values.append(delta)
    mode_record.append(
        {
            "mode": k,
            "delta_modulus_over_a_to_k": str(delta_ratio),
            "g": str(g),
        }
    )

# For every k >= tail_start, using |q| < v and |p| < 1,
# |delta_k| <= 2[((1+v^k)/(1-v^k)^3)-1]
#           <= 8 v^k/(1-v^k)^3.
# Dividing by a^k gives a decreasing function of k.
tail_delta_ratio = 8 * (v / a) ** tail_start / (1 - v**tail_start) ** 3
assert tail_delta_ratio < 1

# The now certified |delta_k| <= a^k implies, at every mode,
# g_k <= 2s^k + 4a^k + a^(2k) + (as)^k + (a/s)^k.
# Each base is in (0,1), hence this upper bound decreases with k.
tail_first_g_upper = (
    2 * s**tail_start
    + 4 * a**tail_start
    + a ** (2 * tail_start)
    + (a * s) ** tail_start
    + (a / s) ** tail_start
)
assert tail_first_g_upper < 1
tail_positive_sum_upper = (
    2 * s**tail_start / (1 - s)
    + 4 * a**tail_start / (1 - a)
    + a ** (2 * tail_start) / (1 - a**2)
    + (a * s) ** tail_start / (1 - a * s)
    + (a / s) ** tail_start / (1 - a / s)
)

# Exactly modes 1,2,3,4 can contribute to (g_k-1)^+.
positive_pressure = sum(((g_values[k - 1] - 1) / k for k in range(1, 5)), arb(0))
assert positive_pressure < arb(5) / 3
finite_positive_sum = sum((g.max(arb(0)) for g in g_values), arb(0))
complete_positive_sum_upper = finite_positive_sum + tail_positive_sum_upper
assert complete_positive_sum_upper < 11
assert arb(3) / 2 + complete_positive_sum_upper < 13

# With m <= 7N/10, this converts the quadratic pressure bound into
# exp(13m-mN/40), retaining the original prefactor s^(m^2) a^(mN).
sector_linear_rate_upper = a.log() + arb(7) / 10 * (arb(5) / 3 + s.log())
assert arb(5) / 3 + s.log() > 0
assert sector_linear_rate_upper < -arb(1) / 40
gauge_rank_threshold = 1040
assert 13 * 80 == gauge_rank_threshold

# A unitary density with its only nonzero Fourier moment equal to 1/2
# gives this lower pressure after adding log(s). The cross contribution
# a^k |delta_k+eta_k| is nonnegative, so this lower bound is independent
# of the chosen positive a. It is an absolute-envelope obstruction only.
self_first_mode = 2 * (p - delta_values[0]).real
envelope_rate_lower = s.log() + (self_first_mode - 1) / 4
assert envelope_rate_lower > arb(19) / 100

result = {
    "status": "all Arb interval and infinite-tail inequalities passed",
    "precision_bits": ctx.prec,
    "finite_mode_cutoff": mode_cutoff,
    "tail_start": tail_start,
    "p": str(p),
    "x": str(x),
    "q": str(q),
    "a": str(a),
    "s": str(s),
    "tail_delta_ratio_upper": str(tail_delta_ratio),
    "tail_first_g_upper": str(tail_first_g_upper),
    "tail_positive_sum_upper": str(tail_positive_sum_upper),
    "positive_pressure": str(positive_pressure),
    "positive_pressure_cap": "5/3",
    "finite_positive_sum": str(finite_positive_sum),
    "complete_positive_sum_upper": str(complete_positive_sum_upper),
    "complete_positive_sum_cap": "11",
    "finite_pressure_linear_constant": "13",
    "sector_rank_fraction": "7/10",
    "sector_linear_rate_upper": str(sector_linear_rate_upper),
    "sector_linear_rate_cap": "-1/40",
    "gauge_rank_threshold": gauge_rank_threshold,
    "large_gauge_rank_sector_bound": "exp(-mN/80) for N>=1040 and 1<=m<=7N/10",
    "self_first_mode": str(self_first_mode),
    "envelope_rate_lower": str(envelope_rate_lower),
    "envelope_rate_floor": "19/100",
    "mode": mode_record,
    "scope": "Complete physical source. The envelope lower bound is not a lower bound on a signed sector.",
}
print(json.dumps(result, indent=2))
