"""Evaluate constants and full-kernel trial-density sums.

Run with: uv run --with mpmath python work/instanton_kernel.py
from the research unit directory. The sign obstruction uses the analytic
bounds printed here; quadrature values are illustrative.
"""

import json

import mpmath as mp


mp.mp.dps = 60


def b_even(t):
    if t == 0:
        return mp.mpf(0)
    return (-mp.expm1(-2 * t)) ** 3 / (-mp.expm1(-3 * t)) ** 2


def b_odd(t):
    return (-mp.expm1(-2 * t)) ** 3 / (1 + mp.exp(-3 * t)) ** 2


def h(t):
    return mp.mpf(2) if t == 0 else b_odd(t) / t**3


integral_i = mp.quad(h, [0, 1, 3, 10, mp.inf])
arc_lower = (
    2 * mp.sin(1) / mp.sinh(mp.mpf(3) / 2) ** 2
    + (b_even(1) + b_odd(1)) * mp.sin(1) * (1 - 2 / mp.pi)
    - 2 / mp.pi
)
sign_margin = 8 * arc_lower - 10 / mp.pi**2

samples = []
for beta_text in ("0.2", "0.1", "0.05", "0.02"):
    beta = mp.mpf(beta_text)
    cutoff = int(mp.ceil(60 / beta))
    odd_modes = range(1, cutoff + 1, 2)
    potential = -8 / mp.pi**2 * mp.fsum(
        b_odd(n * beta) / n**3 for n in odd_modes
    )
    action = 16 / mp.pi**4 * mp.fsum(
        b_odd(n * beta) / n**5 for n in odd_modes
    )
    samples.append(
        {
            "beta": beta_text,
            "cutoff": cutoff,
            "potential_pi_over_beta_squared": mp.nstr(potential / beta**2, 25),
            "potential_normalized_tail_bound": mp.nstr(
                4 / (mp.pi**2 * cutoff**2 * beta**2), 12
            ),
            "action_over_beta_cubed": mp.nstr(action / beta**3, 25),
            "action_normalized_tail_bound": mp.nstr(
                4 / (mp.pi**4 * cutoff**4 * beta**3), 12
            ),
        }
    )

result = {
    "working_decimal_digits": mp.mp.dps,
    "I_quadrature": mp.nstr(integral_i, 35),
    "triangle_potential_coefficient": mp.nstr(-4 * integral_i / mp.pi**2, 35),
    "triangle_action_coefficient": mp.nstr(4 / mp.pi**2, 35),
    "arc_constant_analytic_lower_bound": mp.nstr(arc_lower, 35),
    "c_equals_eight_sign_margin_lower_bound": mp.nstr(sign_margin, 35),
    "full_kernel_samples": samples,
}
print(json.dumps(result, indent=2))
