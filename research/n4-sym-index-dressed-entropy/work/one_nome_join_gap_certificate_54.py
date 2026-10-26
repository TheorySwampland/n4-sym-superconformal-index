# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Scalar extension of the saved complete rank-one operator certificate.

The midpoint matrix, its LDL proof, and all source/mode tails are inputs.
No matrix, source-series, or spectral calculation is rerun.
"""

import json
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 256
base = Path(__file__).parent
old = json.loads((base / "one-nome-chiral-rank-one-certificate-51.json").read_text())


def center_imag(height):
    return height / ((1+height**2).sqrt()+1)


old_tmin = center_imag(arb(97)/200)
derivative = arb(old["full_derivative_norm_upper"])*(1+old_tmin**2)
assert derivative < 62
tmin, tmax = center_imag(arb(241)/500), center_imag(arb(49)/100)
displacement = max(abs(tmin-arb(3)/13), abs(tmax-arb(3)/13))
assert displacement < arb(47)/20000
midpoint_error = (arb(old["full_source_tail_upper"])
                  +arb(old["full_mode_compression_tail_upper"]))
assert midpoint_error < arb(1)/62500
complete_upper = arb(1)/2+arb(8)/25+midpoint_error+derivative*displacement
assert complete_upper < arb(97)/100

theta = arb(13)/10
p = acb(-theta/17, -5*arb.pi()/102).exp()
q = p**50
xi = acb(0, (-theta).exp())
g = 1-(1-xi)**3/((1-p)*(1-q))
sine = (-(1-g).arg()/2).sin()
r = arb(3)/4
join_height_lower = (arb(49)/100)/(
    1+((arb(49)/100)/(2*sine))**2*(1/r-r)**2).sqrt()
assert join_height_lower > arb(241)/500

result = {
    "status": "Passed scalar extension of saved full rank-one certificate to the actual join",
    "precision_bits": ctx.prec,
    "reference_height_interval": ["241/500", "49/100"],
    "complete_derivative_norm_upper": str(derivative),
    "maximum_reference_center_displacement": str(displacement),
    "saved_complete_midpoint_error_upper": str(midpoint_error),
    "complete_stable_operator_upper": str(complete_upper),
    "rounded_stable_operator_upper": "97/100",
    "stable_gap_lower": "3/100",
    "actual_join_radial_interval": ["3/4", "4/5"],
    "actual_join_height_lower": str(join_height_lower),
    "scope": "Full actual operator H(d)-6uu*, all physical modes and sources; no negative support-rate claim.",
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
