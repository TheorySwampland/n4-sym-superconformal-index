# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Continue the certified terminal density to E1.11 via its complete force."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True
from flint import acb, arb, ctx

ctx.prec = 128
ctx.threads = 1
HERE = Path(__file__).parent
ENGINE = HERE / "finite-beta-linear-endpoint-continuation-39.py"
SOURCE = HERE / "finite-beta-linear-endpoint-terminal-point-39.json"
spec = importlib.util.spec_from_file_location("force39", ENGINE)
force = importlib.util.module_from_spec(spec)
spec.loader.exec_module(force)
record = json.loads(SOURCE.read_text())
assert record["passed"] and record["center_parameter"] == "1"
assert record["half_width_parameter"] == "0" and record["padding"] == "0"


def parse_complex(value):
    if value.endswith("j"):
        re, im = value.rsplit(" + ", 1)
        return acb(arb(re), arb(im[:-1]))
    return acb(arb(value))


def horner(coefficient, x):
    value = acb(0)
    for a in reversed(coefficient):
        value = value*x+a
    return value


parser = argparse.ArgumentParser()
parser.add_argument("--refine",action="store_true")
args = parser.parse_args()
started = time.monotonic()
b = force.b1
rho0 = force.rho
rho, outer, target = arb("1.12"), arb("1.14"), arb("1.11")
NX, J, NY, RECONSTRUCT = (4096,1792,160,384) if args.refine else (2048,896,160,256)
reference = [parse_complex(z) for z in record["reference_weighted_unknown"]]
aa = [acb(2)] + [reference[j]/rho0**(2*j) for j in range(1,len(reference))]
eta = arb(record["center_solution_correction_bound"])
minimum_branch_margin = None
for pole, residue in force.POLES:
    margin = (pole/b).imag.abs_lower()-(outer-1/outer)/2
    assert margin > 0
    minimum_branch_margin = margin if minimum_branch_margin is None else minimum_branch_margin.min(margin)

u, v = rho/outer, 1/(rho*outer)
alias = 2*J/rho*(u**(NX+1)/(1-u**NX)+v**(NX-(2*J-1))/(1-v**NX))
tail = 2/outer*u**(2*J)/(1-u*u)
fourier_ratio = force.p.abs_upper()**3*force.YG.exp()
fourier_constant = 8*(6+4*force.p.abs_upper())/(1-force.p.abs_upper())**2
fourier_tail = fourier_constant*fourier_ratio**65/(1-fourier_ratio)
sample_error = sum((a.abs_upper()*(force.BG*force.MR*(2*j+1)*force.ry**(2*j-2*NY)/(1-1/force.ry)
                                    +force.BG*(2*j+1)*fourier_tail/4)
                    for j,a in enumerate(aa)),arb(0))
compact_majorant = 5+force.BG*force.MR/4
imag_span = ((b.imag.abs_upper()*(outer+1/outer)/2)**2
             +(b.real.abs_upper()*(outer-1/outer)/2)**2).sqrt()
reference_majorant = sum((a.abs_upper()*(outer**(2*j+1)+outer**(-(2*j+1)))/2
                         for j,a in enumerate(aa)),arb(0))
reference_majorant += compact_majorant*sum((a.abs_upper() for a in aa),arb(0))
reference_majorant += reference[0].abs_upper()*imag_span.cosh()/b.abs_lower()

nodes, weights = [], []
for k in range(1,NY+1):
    theta = force.pi*k/(NY+1)
    nodes.append(theta.cos())
    weights.append(sum((a*theta.sin()*((2*j+1)*theta).sin()/(NY+1)
                        for j,a in enumerate(aa)),acb(0)))

values = []
for k in range(NX//2):
    w = rho*(force.ii*2*force.pi*k/NX).exp()
    x = (w+1/w)/2
    principal = (w*horner(aa,w*w)+horner(aa,1/(w*w))/w)/2
    cauchy = acb(0)
    for pole,residue in force.POLES:
        z = x-pole/b
        root = (z-1).sqrt()*(z+1).sqrt()
        q = 1/(z+root)
        assert q.abs_upper() < 1
        cauchy += residue*q*horner(aa,q*q)/2
    smooth = acb(0)
    for y,weight in zip(nodes,weights):
        value,_ = force.smooth(b*(x-y))
        smooth += weight*b*value/2
    values.append(principal+cauchy+smooth+reference[0]*(b*x).sin()/b)
    if (k+1)%64 == 0:
        print(json.dumps({"sample":k+1,"total":NX//2,"elapsed_seconds":round(time.monotonic()-started,2)}),flush=True)
values += [-z for z in values]
transformed = acb.dft(values)
residual_coefficient = [2*transformed[2*j+1]/(NX*rho**(2*j+1)) for j in range(J)]
coefficient_sum = sum((z.abs_upper()*rho**(2*j) for j,z in enumerate(residual_coefficient)),arb(0))
analytic_error = reference_majorant*(alias+tail)+2*J*sample_error/rho
residual_sup = (rho*(coefficient_sum+analytic_error)).upper()

operator_constant = (compact_majorant/(rho0*rho0)).max(arb("1.438"))
force_difference = (residual_sup+operator_constant*eta).upper()
conversion = 2*rho*(rho*rho+1)/((rho*rho-target*target)*(rho*rho-1/(target*target)))-2/rho
old_density_error = (conversion*force_difference).upper()
def u_bound(j):
    return (target**(2*j+1)-target**(-(2*j+1)))/(target-1/target)
new_reference = [acb(2)]
rounding_error = arb(0)
rounding_error_weighted = arb(0)
for j in range(1,RECONSTRUCT):
    coefficient = (aa[j] if j < len(aa) else acb(0))-residual_coefficient[j]
    center = coefficient.mid()
    new_reference.append(center)
    rounding_error += (coefficient-center).abs_upper()*u_bound(j)
    rounding_error_weighted += (coefficient-center).abs_upper()*rho0**(2*j)
reconstruction_tail = sum((residual_coefficient[j].abs_upper()*u_bound(j)
                           for j in range(RECONSTRUCT,J)),arb(0))
norm_conversion = 1/(1-1/(target*target))
reconstruction_error = (reconstruction_tail+norm_conversion*analytic_error+rounding_error).upper()
density_error = (conversion*operator_constant*eta+reconstruction_error).upper()
refinement = {}
if args.refine:
    # The same certified inverse applies at this unchanged fixed endpoint.
    # Bound the new residual after cancelling the represented principal part.
    a0,b0 = rho0/outer,rho0*outer
    positive = 2/outer*(1-a0**(2*J))/(1-a0*a0)*u**NX/(1-u**NX)
    negative = 2/rho0*b0*(b0**(2*J)-1)/(b0*b0-1)*v**NX/(1-v**NX)
    output_tail = 2/outer*a0**(2*J)/(1-a0*a0)
    ratio = rho0/rho
    sample_factor = 2/rho*(1-ratio**(2*J))/(1-ratio*ratio)
    transform_error = reference_majorant*(positive+negative+output_tail)+sample_factor*sample_error
    principal_tail = sum((residual_coefficient[j].abs_upper()*rho0**(2*j)
                          for j in range(RECONSTRUCT,J)),arb(0))
    correction_sum = sum(((new_reference[j]-(aa[j] if j < len(aa) else acb(0))).abs_upper()
                          for j in range(1,RECONSTRUCT)),arb(0))
    compact_output_factor = 2/(force.rout*(1-(rho0/force.rout)**2))
    new_residual = (residual_coefficient[0].abs_upper()+principal_tail+transform_error
                    +rounding_error_weighted+compact_output_factor*compact_majorant*correction_sum).upper()
    new_eta = (arb(record["uniform_inverse_norm"])*new_residual).upper()
    density_error = (conversion*(operator_constant*new_eta+compact_majorant*correction_sum)
                     +reconstruction_error).upper()
    refinement = {"same_endpoint_inverse_bound":record["uniform_inverse_norm"],
                  "new_weighted_residual":str(new_residual),
                  "new_weighted_solution_correction":str(new_eta),
                  "weighted_transform_error":str(transform_error.upper()),
                  "weighted_principal_tail":str(principal_tail.upper()),
                  "unweighted_reference_correction_sum":str(correction_sum.upper()),
                  "weighted_rounding_error":str(rounding_error_weighted.upper())}
result = {
    "scope":"Exact certified terminal density minus a force-reconstructed polynomial on the full E1.11.",
    "source_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "engine_sha256":hashlib.sha256(ENGINE.read_bytes()).hexdigest(),
    "precision_bits":ctx.prec,"threads":ctx.threads,
    "source_coefficient_radius":str(rho0),"force_residual_radius":str(rho),
    "force_outer_radius":str(outer),"density_radius":str(target),
    "fft_size":NX,"output_size":J,"quadrature_size":NY,
    "cauchy_branch_margin_lower":str(minimum_branch_margin.lower()),
    "reference_force_majorant":str(reference_majorant.upper()),
    "sample_error":str(sample_error.upper()),
    "represented_residual_coefficient_norm":str(coefficient_sum.upper()),
    "analytic_residual_error":str(analytic_error.upper()),
    "complete_residual_sup":str(residual_sup),
    "weighted_solution_correction":str(eta.upper()),
    "compact_perturbation_constant":str(operator_constant.upper()),
    "force_difference_sup":str(force_difference),
    "T_to_U_conversion":str(conversion.upper()),
    "old_polynomial_density_error":str(old_density_error),
    "reconstruction_size":RECONSTRUCT,
    "reconstruction_tail":str(reconstruction_tail.upper()),
    "reconstruction_rounding_error":str(rounding_error.upper()),
    "reconstruction_error":str(reconstruction_error),
    "density_sup_error":str(density_error),
    "reconstructed_coefficient":[str(z) for z in new_reference],
    "inverse_refinement":refinement,
    "elapsed_seconds":round(time.monotonic()-started,2),"passed":bool(density_error < arb("0.0002")),
}
destination = HERE/("finite-beta-terminal-density-refined-40.json" if args.refine else "finite-beta-terminal-density-bootstrap-40.json")
destination.write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="reconstructed_coefficient"},indent=2),flush=True)
