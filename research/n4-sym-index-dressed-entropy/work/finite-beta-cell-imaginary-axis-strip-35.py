# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Scalar margins for arbitrary-word imaginary-axis cell continuation.

The existence and gluing proof is analytic and uses no sampled cell solutions,
period cutoff, Bloch-frequency mesh, or truncated physical source.
"""

import json
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx


strain = Fraction(1, 8)
relative_change = 1 / (1 - strain)**2 - 1
assert relative_change == Fraction(15, 49)
invariant_fraction = Fraction(2, 3) + relative_change
assert invariant_fraction == Fraction(143, 147) < 1

ctx.prec = 160
pi = arb.pi()
rho = (pi / 8).exp() / 400
source_norm = 2 * (
    8 * pi * arb(102) / 100 * rho / (1 - rho)
    + 8 * pi**2 * (arb(17) / 8 * arb(102) / 100 + arb(33) / 10)
    * rho / (1 - rho)**2
)
coercivity = arb(34) / 49 - source_norm / (2 * pi**2)
assert source_norm < arb(3411) / 1000
assert coercivity > arb(52) / 100
assert 1 / coercivity < arb(192) / 100
assert 1 / (coercivity * 2 * pi**2) < arb(98) / 1000

balanced_center_fraction = 4 * arb(2).sqrt() * pi / 30
assert balanced_center_fraction + arb(15) / 49 < 1

result = {
    "scope": "All cell periods and all color words in |Re lambda| < 1/(6l); arbitrary assemblies on real intervals. Complex coarse-tangent gluing is not claimed.",
    "cell_continuation": {
        "pair_relative_strain_cap": str(strain),
        "contraction_factor_cap": str(relative_change),
        "energy_ball_invariance_factor_cap": str(invariant_fraction),
        "vertical_strip": "abs(Re(lambda)) < 1/(6*l)",
        "balanced_word_disk_at_zero": "abs(lambda) <= 1/(30*sqrt(l))",
        "balanced_word_invariance_factor_cap": str(balanced_center_fraction + arb(15) / 49),
    },
    "complete_real_interval_assembly": {
        "complete_modular_source_norm_cap": str(source_norm),
        "energy_coercivity_lower_bound": str(coercivity),
        "energy_inverse_upper_bound": str(1 / coercivity),
        "euclidean_inverse_upper_bound": str(1 / (coercivity * 2 * pi**2)),
        "regulator": "Original delta_N = beta/N^2, every integer N >= 2.",
    },
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
