# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Bounded interval Newton test for endpoint plus analytic density coefficients.

The tested Banach norm is |db| + sum_{j>=1}|da_j| (6/5)^(2j).
No solver or parameter scan is used. A failed inequality is recorded as such.
"""

import importlib.util
import json
from pathlib import Path

from flint import acb, acb_mat, arb

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("residual35", HERE / "finite-beta-one-cut-residual-enclosure-35.py")
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
L, NX, NY, J = 48, c.NX, c.NY, c.J
rho, rout, ry = c.rho, c.rout, c.ry
radius = arb("0.00001")
extension = arb("0.001")
bb = acb(c.b.real+arb(0, radius), c.b.imag+arb(0, radius))
be = acb(c.b.real+arb(0, extension), c.b.imag+arb(0, extension))
gap = extension-radius
beabs = be.abs_upper()
ary, bry = c.ellipse(ry)
assert arb(2).sqrt()*extension*ary/c.b.abs_lower() < c.bsm*(1-ary/c.asm)
for pole, _ in c.poles:
    assert (pole/be).imag.abs_lower() > c.bout


def smooth_with_derivative(d):
    def rz(z):
        sine, cosine = (z/2).sin(), (z/2).cos()
        return cosine/sine-2/z, -1/(2*sine*sine)+2/(z*z)

    value, deriv = rz(d)
    for shift in (c.alpha, -c.alpha):
        vv, dd = rz(d+shift)
        value -= vv/2
        deriv -= dd/2
    for n in (-2, -1, 1, 2):
        vv, dd = rz(d-n*c.bv)
        value += vv
        deriv += dd
    ep = (c.ii*d).exp()
    em = 1/ep
    for a, exponent in c.factors:
        rp, rm = a*ep, a*em
        dp, dm = 1-rp, 1-rm
        value -= c.ii*exponent*(rp/dp-rm/dm)
        deriv += exponent*(rp/(dp*dp)+rm/(dm*dm))
    return value+2*c.c1*d.sin(), deriv+2*c.c1*d.cos()


basis_weight = []
for k in range(1, NY+1):
    theta = c.pi*k/(NY+1)
    basis_weight.append([theta.sin()*((2*j+1)*theta).sin()/(NY+1) for j in range(L)])

# Uniform quadrature and product errors for each smooth column on the b extension.
sample_error = []
column_majorant = []
for j in range(L):
    uj = (2*j+1)*ry**(2*j)
    quad = beabs*c.msm*uj*ry**(-2*NY)/(1-1/ry)
    prod = beabs*(2*j+1)*c.tail/4
    sample_error.append((quad+prod).upper())
    column_majorant.append((5+beabs*c.msm*(2*j+1)/4).upper())

source_majorant = (be*c.g).abs_upper()*(be.imag.abs_upper()*c.aout+be.real.abs_upper()*c.bout).cosh()
force_majorant = sum(a.abs_upper()*rout**(2*j+1) for j, a in enumerate(c.aa))
force_majorant += sum(a.abs_upper()*column_majorant[j] for j, a in enumerate(c.aa))+source_majorant
endpoint_majorant = force_majorant/gap
endpoint_sample_error = sum(a.abs_upper()*sample_error[j] for j, a in enumerate(c.aa))/gap

samples = [[] for _ in range(L)]
derivative_samples = [[] for _ in range(L)]
endpoint_samples = []
print("Newton radius", radius, "extension", extension, flush=True)
for k in range(NX):
    w = rho*(c.ii*2*c.pi*k/NX).exp()
    x = (w+1/w)/2
    cols, dcols = [acb(0) for _ in range(L)], [acb(0) for _ in range(L)]
    for pole, residue in c.poles:
        z = x-pole/bb
        root = (z*z-1).sqrt()
        small = z-root
        if not small.abs_upper() < 1:
            small = z+root
        assert small.abs_upper() < 1
        root = z-small
        logarithmic_derivative = -pole/(bb*bb*root)
        power, square = small, small*small
        for j in range(L):
            term = arb(residue)*power/2
            cols[j] += term
            dcols[j] += (2*j+1)*term*logarithmic_derivative
            power *= square
    for y, weights in zip(c.nodes, basis_weight):
        h = x-y
        rv, rd = smooth_with_derivative(bb*h)
        rv, rd = bb*rv/2, rv/2+bb*h*rd/2
        for j in range(L):
            cols[j] += weights[j]*rv
            dcols[j] += weights[j]*rd
    endpoint = sum(a*dc for a, dc in zip(c.aa, dcols))
    endpoint -= c.g*(bb*x).sin()+bb*c.g*x*(bb*x).cos()
    endpoint_samples.append(endpoint)
    for j in range(L):
        samples[j].append(cols[j])
        derivative_samples[j].append(dcols[j])
    if (k+1) % 16 == 0:
        print("derivative sample", k+1, "of", NX, flush=True)

rplus, rminus = rho/rout, 1/(rho*rout)
alias_unit = 2*J/rho*(rplus**(NX+1)/(1-rplus**NX)
                           +rminus**(NX-(2*J-1))/(1-rminus**NX))
tail_unit = (2/rout)*rplus**(2*J)/(1-rplus**2)
norm_unit = (2/rout)/(1-rplus**2)


def fourier_column(values):
    ff = acb.dft(values)
    return [2*ff[2*j+1]/(NX*rho) for j in range(J)]


endpoint = fourier_column(endpoint_samples)
columns = [fourier_column(s) for s in samples]
dcolumns = [fourier_column(s) for s in derivative_samples]
for j in range(L):
    scale = rho**(2*j)
    columns[j] = [z/scale for z in columns[j]]
    dcolumns[j] = [z/scale for z in dcolumns[j]]

# B is an exact dyadic matrix (the midpoints); P denotes its exact inverse.
block = acb_mat([[endpoint[i] if j == 0 else columns[j][i]+(1 if i == j else 0)
                  for j in range(L)] for i in range(L)])
central = acb_mat([[block[i,j].mid() for j in range(L)] for i in range(L)])
preconditioner = central.inv()
pnorm = max((sum(preconditioner[i,j].abs_upper() for i in range(L)) for j in range(L)),
            key=lambda z: float(z.mid()))
anorm = pnorm if pnorm > 1 else arb(1)
defect = acb_mat(L, L)-preconditioner*block
for j in range(L):
    defect[j,j] += 1

zcol = []
for j in range(L):
    low = sum(defect[i,j].abs_upper() for i in range(L))
    if j == 0:
        high = sum(endpoint[i].abs_upper() for i in range(L, J))
        error = endpoint_majorant*(alias_unit+tail_unit)+2*J*endpoint_sample_error/rho
    else:
        high = sum(columns[j][i].abs_upper() for i in range(L, J))
        error = (column_majorant[j]*(alias_unit+tail_unit)+2*J*sample_error[j]/rho)/rho**(2*j)
    zcol.append(low+high+anorm*error)

# Every unrepresented density column has the identity principal term plus K_j.
tail_column_majorant = (5+beabs*c.msm*(2*L+1)/4)/rho**(2*L)
assert (2*L+3)/(arb(2*L+1)*rho*rho) < 1
ztail = anorm*norm_unit*tail_column_majorant

# Density variation in the endpoint derivative is bounded in operator norm.
density_derivative = []
for j in range(1,L):
    value = sum(z.abs_upper() for z in dcolumns[j])
    value += (column_majorant[j]*(alias_unit+tail_unit)+2*J*sample_error[j]/rho)/(gap*rho**(2*j))
    density_derivative.append(value)
density_derivative.append(norm_unit*tail_column_majorant/gap)
dnorm = max(density_derivative, key=lambda z: float(z.mid()))
zcol[0] += anorm*dnorm*radius
zbound = max(zcol+[ztail], key=lambda z: float(z.mid())).upper()
ybound = (anorm*arb("0.000001318")).upper()
left = (ybound+zbound*radius).upper()
passed = bool(zbound < 1 and left < radius)
record = {
    "status": "Banach Newton existence and uniqueness certified" if passed else "bounded Newton test did not certify existence",
    "precision_bits": c.ctx.prec, "radius": str(radius),
    "finite_block_size": L, "retained_output_size": J,
    "norm": "abs(db)+sum_{j>=1}abs(da_j)*(6/5)^(2*j)",
    "preconditioner_norm": str(anorm), "residual_image_Y": str(ybound),
    "derivative_defect_Z": str(zbound), "Y_plus_Z_radius": str(left),
    "density_endpoint_derivative_norm": str(dnorm),
    "unrepresented_input_defect": str(ztail),
    "represented_column_defect": [str(z) for z in zcol],
    "passed": passed,
}
(HERE / "finite-beta-one-cut-newton-enclosure-35.json").write_text(json.dumps(record, indent=2)+"\n")
print(json.dumps(record, indent=2), flush=True)
