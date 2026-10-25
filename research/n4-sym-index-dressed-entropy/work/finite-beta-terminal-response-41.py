# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Endpoint derivatives through the existing terminal infinite operator inverse."""
from __future__ import annotations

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
from flint import acb, acb_mat, arb, ctx

ctx.prec = 128
ctx.threads = 1
HERE = Path(__file__).parent
ENGINE = HERE / "finite-beta-linear-endpoint-continuation-39.py"
INPUT = HERE / "finite-beta-linear-endpoint-terminal-point-39.json"
spec = importlib.util.spec_from_file_location("endpoint_force39", ENGINE)
force = importlib.util.module_from_spec(spec)
spec.loader.exec_module(force)
record = json.loads(INPUT.read_text())
assert record["passed"] and record["center_parameter"] == "1"
assert arb(record["half_width_parameter"]) == 0 and arb(record["padding"]) == 0


def parse_complex(value):
    if value.endswith("j"):
        re, im = value.rsplit(" + ", 1)
        return acb(arb(re), arb(im[:-1]))
    return acb(arb(value))


def l1(values):
    return sum((z.abs_upper() for z in values), arb(0))


def maximum(values):
    answer = arb(0)
    for value in values:
        answer = answer.max(value)
    return answer.upper()


def error_box(center, radius):
    return center + acb(arb(0, radius), arb(0, radius))


started = time.monotonic()
L, NX, J, NY = 128, 1024, 384, 160
b, rho, rout, ry = force.b1, force.rho, force.rout, force.ry
ii, pi = force.ii, force.pi
BG, MR, YG, gap = force.BG, force.MR, force.YG, force.DISK
assert record["block_size"] == L and record["fft_size"] == NX
assert record["output_size"] == J and record["quadrature_size"] == NY
inverse_norm = arb(record["uniform_inverse_norm"])
eta = arb(record["center_solution_correction_bound"])
reference = [parse_complex(value) for value in record["reference_weighted_unknown"]]
rplus, rminus = rho/rout, 1/(rho*rout)
alias_unit = 2*J/rho*(rplus**(NX+1)/(1-rplus**NX)
                      + rminus**(NX-(2*J-1))/(1-rminus**NX))
tail_unit = 2/rout*rplus**(2*J)/(1-rplus**2)
norm_unit = (2/rout)/(1-rplus**2)
ratio = force.p.abs_upper()**3*YG.exp()
constant = 8*(6+4*force.p.abs_upper())/(1-force.p.abs_upper())**2
smooth_tail = constant*ratio**65/(1-ratio)
majorant = [5+BG*MR*(2*j+1)/4 for j in range(L)]
sample_error = [BG*MR*(2*j+1)*ry**(2*j-2*NY)/(1-1/ry)
                + BG*(2*j+1)*smooth_tail/4 for j in range(L)]
nodes, basis_rows = [], []
for k in range(1, NY+1):
    theta = pi*k/(NY+1)
    nodes.append(theta.cos())
    basis_rows.append([acb(theta.sin()*((2*j+1)*theta).sin()/(NY+1))
                       for j in range(L)])
basis = acb_mat(basis_rows)
cauchy, cauchy_d, smooth, smooth_d, source, source_d = [], [], [], [], [], []
for k in range(NX//2):
    w = rho*(ii*2*pi*k/NX).exp()
    x = (w+1/w)/2
    column, derivative = [acb(0) for _ in range(L)], [acb(0) for _ in range(L)]
    for pole, residue in force.POLES:
        z = x-pole/b
        root = (z-1).sqrt()*(z+1).sqrt()
        qq = 1/(z+root)
        assert qq.abs_upper() < 1
        logder = -pole/(b*b*root)
        for j in range(L):
            term = residue*qq**(2*j+1)/2
            column[j] += term
            derivative[j] += (2*j+1)*term*logder
    cauchy.append(column)
    cauchy_d.append(derivative)
    sc, sd = [], []
    for y in nodes:
        h = x-y
        value, derivative = force.smooth(b*h, True)
        sc.append(b*value/2)
        sd.append((value+b*h*derivative)/2)
    smooth.append(sc)
    smooth_d.append(sd)
    source.append((b*x).sin()/b)
    source_d.append(x*(b*x).cos()/b-(b*x).sin()/(b*b))
    if (k+1)%64 == 0:
        print(json.dumps({"sample":k+1,"total":NX//2,
                          "elapsed_seconds":round(time.monotonic()-started,2)}), flush=True)
integral, integral_d = acb_mat(smooth)*basis, acb_mat(smooth_d)*basis
columns_k, derivatives_k = [], []
for j in range(L):
    cc = [cauchy[k][j]+integral[k,j] for k in range(NX//2)]
    dd = [cauchy_d[k][j]+integral_d[k,j] for k in range(NX//2)]
    cc += [-z for z in cc]
    dd += [-z for z in dd]
    ff, fd = acb.dft(cc), acb.dft(dd)
    columns_k.append([2*ff[2*i+1]/(NX*rho) for i in range(J)])
    derivatives_k.append([2*fd[2*i+1]/(NX*rho) for i in range(J)])
source += [-z for z in source]
source_d += [-z for z in source_d]
ff, fd = acb.dft(source), acb.dft(source_d)
columns = [[2*ff[2*i+1]/(NX*rho) for i in range(J)]]
derivatives = [[2*fd[2*i+1]/(NX*rho) for i in range(J)]]
columns += [[z/rho**(2*j) for z in columns_k[j]] for j in range(1,L)]
derivatives += [[z/rho**(2*j) for z in derivatives_k[j]] for j in range(1,L)]
column_error = [arb("1.438")*(alias_unit+tail_unit)]
column_error += [(majorant[j]*(alias_unit+tail_unit)+2*J*sample_error[j]/rho)
                 /rho**(2*j) for j in range(1,L)]
constant_error = 2*(majorant[0]*(alias_unit+tail_unit)+2*J*sample_error[0]/rho)
tail_column = (5+BG*MR*(2*L+1)/4)/rho**(2*L)
assert (2*L+3)/(arb(2*L+1)*rho*rho) < 1
derivative_norm = maximum([l1(derivatives[j])+column_error[j]/gap for j in range(L)]
                          + [norm_unit*tail_column/gap])
block = acb_mat([[columns[j][i]+(1 if i == j and j else 0)
                 for j in range(L)] for i in range(L)])
central = acb_mat([[block[i,j].mid() for j in range(L)] for i in range(L)])
preconditioner = central.inv()
fb = [2*z for z in derivatives_k[0]]
for j, value in enumerate(reference):
    for i in range(J):
        fb[i] += value*derivatives[j][i]
vmat = -preconditioner*acb_mat([[z] for z in fb[:L]])
vref = [vmat[j,0].mid() for j in range(L)]
residual = fb.copy()
for j, value in enumerate(vref):
    for i in range(J):
        residual[i] += value*columns[j][i]
    if j:
        residual[j] += value
fb_error = (constant_error+sum((z.abs_upper()*e for z,e in zip(reference,column_error)),arb(0)))/gap
v_error = sum((z.abs_upper()*e for z,e in zip(vref,column_error)),arb(0))
unknown_error = derivative_norm*eta
residual_bound = l1(residual)+fb_error+v_error+unknown_error
derivative_error = inverse_norm*residual_bound
gprime_ref = -vref[0]/(b*b)+2*reference[0]/(b*b*b)
gprime_error = derivative_error/b.abs_lower()**2+2*eta/b.abs_lower()**3
gprime = error_box(gprime_ref,gprime_error)


def bessel_j(n):
    term = acb(1)
    for k in range(1,n+1):
        term *= b/(2*k)
    result = term
    for k in range(1,65):
        term *= -b*b/(4*k*(n+k))
        result += term
    ratio = b.abs_upper()**2/(4*65*(n+65))
    assert ratio < 1
    return result, term.abs_upper()*ratio/(1-ratio)


bessel = [bessel_j(n) for n in range(2*L+1)]
moment, moment_prime, series_error = acb(0), acb(0), arb(0)
for j in range(L):
    n = 2*j+1
    a = acb(2) if j == 0 else reference[j]/rho**(2*j)
    ap = acb(0) if j == 0 else vref[j]/rho**(2*j)
    jj, je = bessel[n]
    jp = (bessel[n-1][0]-bessel[n+1][0])/2
    jpe = (bessel[n-1][1]+bessel[n+1][1])/2
    mj = (-1)**j*n*jj/b
    mp = (-1)**j*n*(jp/b-jj/(b*b))
    moment += a*mj
    moment_prime += ap*mj+a*mp
    series_error += ap.abs_upper()*n*je/b.abs_lower()
    series_error += a.abs_upper()*n*(jpe/b.abs_lower()+je/b.abs_lower()**2)
# Orthogonality gives integral |U_(2j)| sqrt(1-x^2) dx/pi <= 1/2.
moment_functional = b.imag.abs_upper().cosh()/(2*rho*rho)
moment_prime_error = series_error+moment_functional*(derivative_error+eta)
moment_prime_ball = error_box(moment_prime,moment_prime_error)
assert gprime.abs_lower() > 0
susceptibility = moment_prime_ball/gprime
outer_factor = 1-force.c1*susceptibility
outer_energy_hessian = 2/force.c1-2*susceptibility
result = {
    "scope":"Scalar response of the exact even terminal conditional equilibrium; no new path or CDF calculation.",
    "input_sha256":hashlib.sha256(INPUT.read_bytes()).hexdigest(),
    "force_engine_sha256":hashlib.sha256(ENGINE.read_bytes()).hexdigest(),
    "precision_bits":ctx.prec,"threads":1,"block":L,"fft":NX,"output":J,"quadrature":NY,
    "endpoint":str(b),"reused_inverse_norm":str(inverse_norm),"input_solution_error":str(eta),
    "force_operator_derivative_norm":str(derivative_norm),
    "represented_derivative_residual":str(l1(residual)),
    "force_derivative_representation_error":str(fb_error.upper()),
    "response_operator_representation_error":str(v_error.upper()),
    "unknown_equilibrium_derivative_error":str(unknown_error.upper()),
    "derivative_residual_bound":str(residual_bound.upper()),
    "weighted_response_error":str(derivative_error.upper()),
    "reference_weighted_response":[str(z) for z in vref],
    "source_derivative_reference":str(gprime_ref),"source_derivative_error":str(gprime_error.upper()),
    "source_derivative":str(gprime),"source_derivative_modulus_lower":str(gprime.abs_lower().lower()),
    "moment_derivative_reference":str(moment_prime),"moment_derivative_error":str(moment_prime_error.upper()),
    "moment_derivative":str(moment_prime_ball),"moment_source_susceptibility":str(susceptibility),
    "outer_stationarity_derivative":str(outer_factor),
    "outer_stationarity_derivative_modulus_lower":str(outer_factor.abs_lower().lower()),
    "outer_energy_hessian":str(outer_energy_hessian),
    "elapsed_seconds":round(time.monotonic()-started,2),
    "passed":bool(gprime.abs_lower()>0 and outer_factor.abs_lower()>0),
}
(HERE/"finite-beta-terminal-response-41.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="reference_weighted_response"},indent=2),flush=True)
