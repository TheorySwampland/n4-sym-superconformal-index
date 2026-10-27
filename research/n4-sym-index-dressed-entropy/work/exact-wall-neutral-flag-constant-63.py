"""Certify the new neutral-flag oscillator constant with Arb balls."""

import json
from pathlib import Path

from flint import arb, ctx


ctx.prec = 256
pi = arb.pi()
kappa_negative = sum(
    3 / (3 - 4 * (pi * j / 100).sin() ** 2) - 1
    for j in range(1, 34)
) / 50
divisor_coefficient = arb(33) / 68
beta = pi * (divisor_coefficient * kappa_negative / 24).sqrt()
alpha = 4913 * pi * arb(17).sqrt() / 34025

assert kappa_negative < 3
assert beta < arb("0.759")
assert alpha + beta < arb("2.63")

result = {
    "precision_bits": ctx.prec,
    "kappa_negative": kappa_negative.str(70),
    "divisor_coefficient": divisor_coefficient.str(70),
    "beta": beta.str(70),
    "alpha": alpha.str(70),
    "neutral_seedless_pressure_upper": (alpha + beta).str(70),
    "proved_strict_bounds": {
        "kappa_negative": "< 3",
        "beta": "< 0.759",
        "neutral_seedless_pressure_upper": "< 2.63",
    },
    "scope": "Constants in the analytic neutral-flag theorem; no full-index pressure claim.",
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
