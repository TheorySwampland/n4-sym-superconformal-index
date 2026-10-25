# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""One existing-L right-hand side for the trace and odd Gaussian borders."""
import hashlib
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

os.environ["OMP_NUM_THREADS"]="1"
os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.dont_write_bytecode=True
from flint import acb,acb_mat,arb,ctx

ctx.prec=128
ctx.threads=1
HERE=Path(__file__).parent
ENGINE=HERE/"finite-beta-linear-endpoint-continuation-39.py"
INVERSE=HERE/"finite-beta-linear-endpoint-terminal-point-39.json"
MOMENT=HERE/"finite-beta-linear-endpoint-terminal-39.json"
spec=importlib.util.spec_from_file_location("force39_odd_response",ENGINE)
force=importlib.util.module_from_spec(spec)
spec.loader.exec_module(force)
inverse=json.loads(INVERSE.read_text())
moment=json.loads(MOMENT.read_text())
assert inverse["passed"] and moment["passed"]
assert inverse["center_parameter"]=="1"
assert arb(inverse["half_width_parameter"])==0 and arb(inverse["padding"])==0


def parse_complex(value):
    if value.endswith("j"):
        re,im=value.rsplit(" + ",1)
        return acb(arb(re),arb(im[:-1]))
    return acb(arb(value))


def box(center,error):
    return center+acb(arb(0,error),arb(0,error))


def l1(values):
    return sum((z.abs_upper() for z in values),arb(0))


started=time.monotonic()
b,rho,rout,ry=force.b1,force.rho,force.rout,force.ry
ii,pi=force.ii,force.pi
BG,MR,YG=force.BG,force.MR,force.YG
L,NX,J,NY=128,1024,384,160
rplus,rminus=rho/rout,1/(rho*rout)
alias=2*J/rho*(rplus**(NX+1)/(1-rplus**NX)+rminus**(NX-(2*J-1))/(1-rminus**NX))
tail=2/rout*rplus**(2*J)/(1-rplus*rplus)
ratio=force.p.abs_upper()**3*YG.exp()
constant=8*(6+4*force.p.abs_upper())/(1-force.p.abs_upper())**2
smooth_tail=constant*ratio**65/(1-ratio)
majorant=[5+BG*MR*(2*j+1)/4 for j in range(L)]
sample_error=[BG*MR*(2*j+1)*ry**(2*j-2*NY)/(1-1/ry)+BG*(2*j+1)*smooth_tail/4 for j in range(L)]
nodes,basis_rows=[],[]
for k in range(1,NY+1):
    theta=pi*k/(NY+1)
    nodes.append(theta.cos())
    basis_rows.append([acb(theta.sin()*((2*j+1)*theta).sin()/(NY+1)) for j in range(L)])
basis=acb_mat(basis_rows)
cauchy,smooth,source=[],[],[]
for k in range(NX//2):
    w=rho*(ii*2*pi*k/NX).exp()
    x=(w+1/w)/2
    column=[acb(0) for _ in range(L)]
    for pole,residue in force.POLES:
        z=x-pole/b
        root=(z-1).sqrt()*(z+1).sqrt()
        qq=1/(z+root)
        assert qq.abs_upper()<1
        for j in range(L):
            column[j]+=residue*qq**(2*j+1)/2
    cauchy.append(column)
    smooth.append([b*force.smooth(b*(x-y))[0]/2 for y in nodes])
    source.append((b*x).sin()/b)
    if (k+1)%128==0:
        print(json.dumps({"sample":k+1,"total":NX//2,"elapsed_seconds":round(time.monotonic()-started,2)}),flush=True)
integral=acb_mat(smooth)*basis
source += [-z for z in source]
ff=acb.dft(source)
columns=[[2*ff[2*i+1]/(NX*rho) for i in range(J)]]
for j in range(1,L):
    cc=[cauchy[k][j]+integral[k,j] for k in range(NX//2)]
    cc += [-z for z in cc]
    ff=acb.dft(cc)
    columns.append([2*ff[2*i+1]/(NX*rho*rho**(2*j)) for i in range(J)])
errors=[arb("1.438")*(alias+tail)]
errors += [(majorant[j]*(alias+tail)+2*J*sample_error[j]/rho)/rho**(2*j) for j in range(1,L)]
block=acb_mat([[columns[j][i]+(1 if i==j and j else 0) for j in range(L)] for i in range(L)])
central=acb_mat([[block[i,j].mid() for j in range(L)] for i in range(L)])
preconditioner=central.inv()
reference=[preconditioner[j,0].mid() for j in range(L)]
residual=[acb(-1)]+[acb(0) for _ in range(J-1)]
for j,z in enumerate(reference):
    for i in range(J):
        residual[i]+=z*columns[j][i]
    if j:
        residual[j]+=z
representation_error=sum((z.abs_upper()*error for z,error in zip(reference,errors)),arb(0))
residual_bound=l1(residual)+representation_error
response_error=arb(inverse["uniform_inverse_norm"])*residual_bound
w0=box(reference[0],response_error)
g=box(parse_complex(moment["source_reference"]),arb(moment["source_error"]))
mu=box(parse_complex(moment["moment_reference"]),arb(moment["moment_error"]))
trace_response=w0/g
cross=1/g
sin_response=mu/g
assert trace_response.abs_lower()>0
fixed_trace_response=sin_response-cross*cross/trace_response
outer_odd=2/force.c1-2*sin_response
outer_fixed_trace=2/force.c1-2*fixed_trace_response
normal_odd=1-force.c1*sin_response
normal_fixed_trace=1-force.c1*fixed_trace_response
result={
    "scope":"One same-L RHS T1 certifies the trace susceptibility and the trace-corrected odd Gaussian Schur.",
    "inverse_sha256":hashlib.sha256(INVERSE.read_bytes()).hexdigest(),
    "moment_sha256":hashlib.sha256(MOMENT.read_bytes()).hexdigest(),
    "force_engine_sha256":hashlib.sha256(ENGINE.read_bytes()).hexdigest(),
    "precision_bits":ctx.prec,"threads":1,"block":L,"fft":NX,"output":J,"quadrature":NY,
    "represented_residual":str(l1(residual)),"representation_error":str(representation_error.upper()),
    "complete_residual_bound":str(residual_bound.upper()),"weighted_response_error":str(response_error.upper()),
    "reference_weighted_T1_response":[str(z) for z in reference],
    "source_modulus_lower":str(g.abs_lower().lower()),
    "T1_source_coordinate":str(w0),
    "trace_linear_source_susceptibility":str(trace_response),
    "trace_susceptibility_modulus_lower":str(trace_response.abs_lower().lower()),
    "trace_sine_cross_susceptibility":str(cross),
    "sine_source_susceptibility":str(sin_response),
    "trace_constrained_sine_susceptibility":str(fixed_trace_response),
    "odd_outer_energy_Schur":str(outer_odd),
    "odd_outer_energy_Schur_modulus_lower":str(outer_odd.abs_lower().lower()),
    "trace_constrained_odd_outer_energy_Schur":str(outer_fixed_trace),
    "trace_constrained_odd_outer_energy_Schur_real_lower":str(outer_fixed_trace.real.lower()),
    "trace_constrained_odd_outer_energy_Schur_modulus_lower":str(outer_fixed_trace.abs_lower().lower()),
    "odd_outer_normalized_Schur":str(normal_odd),
    "trace_constrained_odd_outer_normalized_Schur":str(normal_fixed_trace),
    "elapsed_seconds":round(time.monotonic()-started,2),
    "passed":bool(trace_response.abs_lower()>0 and outer_fixed_trace.abs_lower()>0),
}
(HERE/"finite-beta-terminal-odd-response-41.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="reference_weighted_T1_response"},indent=2),flush=True)
