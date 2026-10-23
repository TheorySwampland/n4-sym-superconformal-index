# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Arb bounds for localized forcing at the repeated grouped cell.

This uses the Bloch certificate from batch 29 and verifies only the new
scalar consequences. It does not recertify that unchanged Bloch calculation.
"""

import json
from pathlib import Path

from flint import arb, ctx


ctx.prec = 160
pi = arb.pi()
alpha = 4 * pi / 7
eigenvalues = [arb(19) / 100, arb(3) / 250, arb(37) / 500]
shifted = [value / (1 - alpha * value) for value in eigenvalues]
row_cap = shifted[0]
entry_cap = (shifted[0] + 2 * shifted[1] + shifted[2]) / 4
assert row_cap < arb(289) / 1000
assert entry_cap < arb(1) / 10

bare_cap = arb(178161) / 1000000
source_cap = arb(2781958) / 1000000
neumann_cap = 1 / (1 - bare_cap * source_cap)
assert neumann_cap < 2

optical_cap = arb(662) / 1000
scaled_zero_cap = 4 * optical_cap / (32 - 2 * pi * optical_cap)
assert scaled_zero_cap < arb(1) / 10
assert arb(4).log() > arb(1) / 2

# The function (1 + log N)/sqrt(N) decreases for N >= 32.
neighbor_cap = 4 * pi / 10 + (
    2 * pi * arb(289) / 1000 * source_cap
    * arb(2) / 5 * (1 + arb(32).log()) / arb(32).sqrt()
)
assert neighbor_cap < 3

result = {
    "scope": "Full physical Jacobian at repeated period-four lifted pattern; N >= 32 divisible by four. No nonlinear or variable-cell conclusion.",
    "dependency": "finite_beta_grouped_cell_bloch.json",
    "gaussian_shifted_symbol_row_cap": str(row_cap),
    "gaussian_shifted_symbol_max_entry_cap": str(entry_cap),
    "source_neumann_factor_cap": str(neumann_cap),
    "zero_mode_scaled_entry_cap_at_N_32": str(scaled_zero_cap),
    "full_l1_to_linf_bound": "0.4 * (1 + log(N)) / N",
    "full_cell_difference_l1_to_linf_constant_cap": str(neighbor_cap),
    "full_cell_difference_l1_to_linf_bound": "3 / N",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
