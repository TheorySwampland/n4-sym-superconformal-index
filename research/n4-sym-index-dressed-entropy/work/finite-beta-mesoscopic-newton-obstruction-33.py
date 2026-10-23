# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Constants in the stage-force obstruction and acoustic model inverse."""

import json
from fractions import Fraction
from pathlib import Path

from flint import arb, ctx


ctx.prec = 160
pi = arb.pi()
epsilon = arb(1)/400
kc, kv = arb(102)/100, arb(33)/10
relative_margin = arb(99)/100

# Fourier normalization: q_M(x)=x-(p+1/2)/M on its p-th interval,
# hence b_{kM}=1/(2*pi*i*k*M). The four-/five-site coarse law has
# |b_1|=(4/5)/(2*pi), after the trace-centering rotation.
joined_force_lower = Fraction(4, 5)*(1-Fraction(102, 100*400))
assert joined_force_lower == Fraction(19949, 25000)

# Complete continuum acoustic inverse: the derivative differs from
# i/(pi*M) log(2|sin(pi*M*x)|) by at most derivative_remainder/M^2.
gaussian_remainder = 1/(12*relative_margin)
modular_remainder = (
    (kc+kv)/(relative_margin*pi)
    + kc/(relative_margin*pi*pi)
)*epsilon/(1-epsilon)
derivative_remainder = gaussian_remainder+modular_remainder
assert derivative_remainder < arb(1)/10
displacement_cap = (1+kc*epsilon)/(12*relative_margin)
assert displacement_cap < arb(85)/1000

result = {
    "scope": "Necessary correction scale for the staged triangular array; exact coarse moment and bounds for its continuum acoustic model. Not a finite-rank inverse theorem.",
    "coarse_stage_moment": "b_(k*M) = 1/(2*pi*i*k*M), k nonzero; other nonzero moments vanish",
    "minimal_force_after_o_M_minus_2_correction": "liminf M * mean_abs_force >= 1",
    "joined_four_five_force_lower_rational": str(joined_force_lower),
    "joined_four_five_force_lower_decimal": float(joined_force_lower),
    "continuum_acoustic_displacement_cap_times_M_squared": str(displacement_cap),
    "continuum_acoustic_derivative_remainder_cap_times_M_squared": str(derivative_remainder),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
