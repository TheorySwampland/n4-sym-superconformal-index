# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Arithmetic majorants for the full-source balanced-fold linear step."""

from pathlib import Path
import json

from flint import arb, ctx

ctx.prec = 128
pi = arb.pi()
e = arb(1)/400
q = e**5
a_sum = 1+4*e
b_sum = 3*e**3+2*e**2
c_bound = (a_sum+b_sum)/(1-q)
v_bound = (3*a_sum+8*b_sum+2*e**4)/(1-q)
v_bound += (a_sum+b_sum)/(2*pi*(1-q))
v_bound += 7*q*(a_sum+b_sum)/(1-q)**2
assert c_bound < arb("1.02")
assert v_bound < arb("3.3")
source_derivative = 8*pi*arb("1.02")*e/(1-e)
source_derivative += (16*pi*pi*arb("1.02")+8*pi*pi*arb("3.3"))*e/(1-e)**2
bare_inverse = 1/(2*pi*(arb(3).sqrt()-1))
perturbation = 2*source_derivative*bare_inverse
full_inverse = bare_inverse/(1-perturbation)
offconstant = 2*c_bound*e/(1-e)
step_constant = 2*(1+2*offconstant)/((1-perturbation)*(1-1/arb(3).sqrt()))
assert source_derivative < arb("1.13")
assert perturbation < arb("0.5")
assert full_inverse < arb("0.43")
assert step_constant < 10
data = {
    "status": "Arb bounds for the exact linear theorem; no nonlinear Newton iteration.",
    "precision_bits": ctx.prec,
    "C_coefficient_majorant": str(c_bound),
    "V_coefficient_majorant": str(v_bound),
    "affine_force_derivative_bound_on_real_difference_interval": str(source_derivative),
    "bare_trace_inverse_infinity_norm_bound": str(bare_inverse),
    "full_source_neumann_ratio_bound": str(perturbation),
    "full_trace_inverse_infinity_norm_bound": str(full_inverse),
    "balanced_first_step_constant": str(step_constant),
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(data, indent=2)+"\n")
print(json.dumps(data, indent=2))
