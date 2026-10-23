# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Enclose the sharp folded-grid difference constant by its defining series."""

from pathlib import Path
import json
import math

from flint import arb, ctx

ctx.prec = 192
pi = arb.pi()
x = 2 * pi
count = 48
partial = arb(0)
for k in range(1, count + 1):
    term = x ** (2 * k) / ((2 * k) * math.factorial(2 * k))
    partial += term if k % 2 else -term
next_k = count + 1
next_term = x ** (2 * next_k) / ((2 * next_k) * math.factorial(2 * next_k))
# The absolute terms decrease from k = 2 onward. A symmetric enclosure is
# deliberately used, retaining the next-term alternating-series guarantee.
next_ratio = x*x*(2*count) / ((2*count+2)**2*(2*count+1))
assert next_ratio < 1
integral = partial + arb(0, next_term.upper())
constant = 2 * integral / (pi*pi)
gap_constant = pi * constant
assert constant < arb("0.494")
assert constant > arb("0.4939")
assert gap_constant > arb("1.55")
assert gap_constant < arb("1.552")
data = {
    "status": "Outward-rounded enclosure of an analytically proved all-rank sharp kernel constant; no finite-rank stationary solve.",
    "precision_bits": ctx.prec,
    "series_terms": count,
    "alternating_remainder_upper": str(next_term.upper()),
    "integral": str(integral),
    "sharp_uniform_N_second_difference_inverse_norm": str(constant),
    "gap_constant_for_unit_discrepancy_oscillation": str(gap_constant),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2) + "\n")
print(json.dumps(data, indent=2))
