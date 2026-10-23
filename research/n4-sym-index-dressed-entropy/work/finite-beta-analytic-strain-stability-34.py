# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Scalar certificate for analytic-strain stability and regularization.

No particle matrix, rank sample, or Fourier truncation is used. The full-source
bounds 2.26 and 20 are the previously established real-source Jacobian norm
and complex-tube pair-source second-derivative bound, respectively.
"""

import json
from pathlib import Path

from flint import arb, ctx


ctx.prec = 160
pi = arb.pi()
coefficient_factor = 1 + arb(102) / 40000
amplitude_constant = coefficient_factor / (12 * arb(99) / 100)
strain_constant = coefficient_factor / (pi * arb(99) / 100)
regularization_difference_constant = coefficient_factor / (2 * pi**2 * arb(99) / 100)
model_residual_constant = 2 * coefficient_factor * arb(2).log().sqrt()
assert amplitude_constant < arb(85) / 1000
assert strain_constant < arb(323) / 1000
assert regularization_difference_constant < arb(52) / 1000
assert model_residual_constant < arb(167) / 100

stage = 16
cutoff = arb(stage).sqrt().exp()
strain = arb(323) / (1000 * stage) * (1 + 2 * cutoff).log()
amplitude = arb(85) / (1000 * stage**2)
cotangent_relative_change = 1 / (1 - strain)**2 - 1
source_relative_change = 4 * 20 * amplitude / (2 * pi**2)
coercivity = 1 - arb(226) / (100 * 2 * pi**2) - cotangent_relative_change - source_relative_change
assert strain < arb(95) / 1000
assert coercivity > arb(66) / 100
inverse_l2 = 1 / (coercivity * 2 * pi**2)
assert 1 / coercivity < arb(1508) / 1000
assert inverse_l2 < arb(77) / 1000

# On a thin staged array with pair height at most 1/32, the general absolute
# comparison graph has minimum eigenvalue at least 2048/257 on trace zero.
general_source_constant = 4 * 20 * arb(85) / 1000 * arb(257) / 2048
assert general_source_constant < arb(86) / 100

result = {
    "scope": "Exact finite-rank energy-form comparison for arbitrary base arrays, plus an all-rank coercive deformed balanced-grid corollary. No force-zero or staged-complement claim.",
    "regularized_corrector": {
        "amplitude_constant": str(amplitude_constant),
        "strain_constant": str(strain_constant),
        "difference_from_unsmoothed_corrector_constant": str(regularization_difference_constant),
        "continuum_acoustic_L2_residual_constant": str(model_residual_constant),
        "analytic_half_strip": "abs(Im z) <= 1 / (4*pi*M*K)",
        "cutoff_choice": "K = exp(sqrt(M))",
    },
    "deformed_balanced_grid_all_rank": {
        "minimum_stage": stage,
        "maximum_strain_cap_at_minimum_stage": str(strain),
        "cotangent_relative_form_change_cap": str(cotangent_relative_change),
        "complete_source_relative_form_change_cap": str(source_relative_change),
        "complete_energy_coercivity_lower_bound": str(coercivity),
        "complete_energy_inverse_upper_bound": str(1 / coercivity),
        "complete_inverse_l2_upper_bound": str(inverse_l2),
        "rank_scope": "Every integer N >= 2, with the original regulator beta/N^2.",
    },
    "general_thin_array_source_change_constant_over_M_squared": str(general_source_constant),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
