"""Exact scalar certificate for the quadratic marked nome-layer window.

Run with uv run python research/n4-sym-index-dressed-entropy/work/marked_layer_window_certificate_40.py.
The coefficient majorant itself is derived in the companion batch-40 note.
No gauge-rank truncation or floating-point assumption enters this certificate.
"""

from fractions import Fraction as Q
from math import factorial
import json


def record(value):
    return {"fraction": str(value), "decimal": float(value)}


z = Q(1, 100)
u = z**17

# D(z) = (1+z)[(1+z^50)/(1-z^17)^3 - 1].
# Its coefficientwise positive remainder obeys
# B(z) = D(z)-3z^17 <= 3z^18 + 8z^34 on 0 <= z <= 1/100.
binomial_remainder_factor = (1 + z) * (6 + z**16) / (1 - u) ** 3
assert binomial_remainder_factor < 8
assert 3 + 3 * z + 8 * z**17 < 4

# The non-leading logarithmic terms of F are bounded separately.
# These constants multiply t^17, t^17, t^16, t^17, t^18, t^34.
remainder_checks = {
    "self_delta": (8 / (1 - z**17), Q(9)),
    "negative_delta_correction": (Q(8, 3) / (1 - z**17 / 3), Q(3)),
    "L_degree_16": (3 / (1 - 3 * z**16), Q(4)),
    "L_degree_17": (6 / (1 - 3 * z**17), Q(7)),
    "L_degree_18": (3 / (1 - 3 * z**18), Q(4)),
    "positive_delta": (12 / (1 - 3 * z**34), Q(13)),
}
for lower, upper in remainder_checks.values():
    assert lower < upper

remainder_factor = 4 + 19 * z + 4 * z**2 + 13 * z**18
assert remainder_factor < 5

# Therefore F(t) <= -2 log(1-t)-3 log(1-t/3)+5t^16.
# Bound -log(1-x) <= x/(1-x) at t=1/300.
t = Q(1, 300)
majorant_bound = 2 * t / (1 - t) + t / (1 - t / 3) + 5 * t**16
assert majorant_bound == Q(2695, 268801) + Q(5, 300**16)
assert majorant_bound < Q(101, 10000)

# A positive partial sum of exp(23/4) already exceeds 300.
log_upper = Q(23, 4)
exp_partial_sum = sum((log_upper**j / factorial(j) for j in range(21)), Q(0))
assert exp_partial_sum > 300

window = Q(1, 100)
nome_decay = Q(13, 170)
certified_decay = Q(1, 125)
quadratic_exponent_bound = -nome_decay + Q(101, 10000) + window * log_upper
assert quadratic_exponent_bound < -certified_decay

# Q0=3 exp(-13/10) is strictly below one.
q_exp_partial_sum = sum((Q(13, 10) ** j / factorial(j) for j in range(5)), Q(0))
assert q_exp_partial_sum > 3

# Strengthened window floor(m^2/100 + mN/30). The strict logarithmic
# inequalities imply the actual linear exponent is below -1/120;
# its rational upper bound is exactly -1/120.
log_3_upper = Q(11, 10)
log_3_exp_partial_sum = sum((log_3_upper**j / factorial(j) for j in range(11)), Q(0))
assert log_3_exp_partial_sum > 3
linear_window = Q(1, 30)
linear_exponent_bound = -Q(13, 10) + log_3_upper + linear_window * log_upper
assert linear_exponent_bound == -Q(1, 120)

result = {
    "status": "all exact rational inequalities passed",
    "t": record(t),
    "window_fraction": record(window),
    "D_remainder_factor_upper": record(binomial_remainder_factor),
    "F_remainder_factor_upper": record(remainder_factor),
    "F_upper": record(majorant_bound),
    "F_simplified_upper": record(Q(101, 10000)),
    "log_300_upper": record(log_upper),
    "exp_23_over_4_positive_partial_sum": record(exp_partial_sum),
    "quadratic_exponent_upper": record(quadratic_exponent_bound),
    "certified_quadratic_decay": record(certified_decay),
    "exp_13_over_10_positive_partial_sum": record(q_exp_partial_sum),
    "linear_window_fraction": record(linear_window),
    "log_3_upper": record(log_3_upper),
    "exp_11_over_10_positive_partial_sum": record(log_3_exp_partial_sum),
    "linear_exponent_upper": record(linear_exponent_bound),
    "certified_linear_decay": record(Q(1, 120)),
}
print(json.dumps(result, indent=2))
