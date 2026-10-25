# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Scalar border inversion from the already certified endpoint response."""
import hashlib
import json
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 128
ctx.threads = 1
HERE = Path(__file__).parent
INPUT = HERE/"finite-beta-terminal-response-41.json"
record = json.loads(INPUT.read_text())
assert record["passed"]


def parse_complex(value):
    if value.endswith("j"):
        re, im = value.rsplit(" + ", 1)
        return acb(arb(re), arb(im[:-1]))
    return acb(arb(value))


def error_box(center, radius):
    return center+acb(arb(0,radius),arb(0,radius))


b = parse_complex(record["endpoint"])
v = [parse_complex(z) for z in record["reference_weighted_response"]]
ve = arb(record["weighted_response_error"])
vnorm = sum((z.abs_upper() for z in v),arb(0))+ve
vdnorm = sum((z.abs_upper() for z in v[1:]),arb(0))+ve
inverse = arb(record["reused_inverse_norm"])
gp = error_box(parse_complex(record["source_derivative_reference"]),arb(record["source_derivative_error"]))
mp = error_box(parse_complex(record["moment_derivative_reference"]),arb(record["moment_derivative_error"]))
beta,gamma = arb.pi()/arb(15).sqrt(),arb.pi()/5
p,q = (-beta-acb(0,1)*gamma).exp(),(2*acb(0,1)*gamma).exp()
vv = p*q*q
c1 = (1-q)*(vv-p)*(2-vv-p)/(1-p)**2
swap = b*b*gp
fixed_source_bound = inverse*arb(1).max((1+vdnorm)/swap.abs_lower())
outer_b = gp-c1*mp
rho = arb("1.08")
rz_norm = (1/b.abs_lower()**2).max(c1.abs_upper()*b.imag.abs_upper().cosh()/(2*rho*rho))
border_ratio = (1+vnorm)/outer_b.abs_lower()
full_border_bound = (inverse*(1+border_ratio*rz_norm)).max(border_ratio)
susceptibility = mp/gp
outer_factor = 1-c1*susceptibility
outer_hessian = 2/c1-2*susceptibility
result = {
    "scope":"Explicit fixed-source and outer-residual bordered Jacobian bounds in the endpoint-density coefficient chart.",
    "response_sha256":hashlib.sha256(INPUT.read_bytes()).hexdigest(),
    "precision_bits":ctx.prec,"threads":1,
    "endpoint_response_norm_upper":str(vnorm.upper()),
    "density_response_norm_upper":str(vdnorm.upper()),
    "fixed_source_swap_scalar":str(swap),
    "fixed_source_swap_modulus_lower":str(swap.abs_lower().lower()),
    "fixed_source_Jacobian_inverse_norm_upper":str(fixed_source_bound.upper()),
    "outer_residual_endpoint_derivative":str(outer_b),
    "outer_residual_endpoint_derivative_modulus_lower":str(outer_b.abs_lower().lower()),
    "outer_residual_coefficient_functional_norm_upper":str(rz_norm.upper()),
    "outer_residual_bordered_inverse_norm_upper":str(full_border_bound.upper()),
    "outer_normalized_derivative":str(outer_factor),
    "outer_normalized_derivative_real_lower":str(outer_factor.real.lower()),
    "outer_symmetric_energy_Hessian":str(outer_hessian),
    "outer_symmetric_energy_Hessian_real_lower":str(outer_hessian.real.lower()),
    "passed":bool(swap.abs_lower()>0 and outer_b.abs_lower()>0 and outer_hessian.real>0),
}
(HERE/"finite-beta-terminal-response-border-41.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps(result,indent=2))
