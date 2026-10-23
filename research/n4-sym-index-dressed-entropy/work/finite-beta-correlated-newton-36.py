# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.8.0"]
# ///
"""Correlated endpoint Taylor-jet Newton certificate for the complete force.

The common Taylor coefficients pass through the DFT and preconditioner before
absolute values are taken. The infinite b remainder uses a certified disk.
"""

import importlib.util
import json
from pathlib import Path

from flint import acb, acb_mat, acb_series, arb, ctx

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location("residual35", HERE / "finite-beta-one-cut-residual-enclosure-35.py")
c = importlib.util.module_from_spec(spec)
spec.loader.exec_module(c)
ctx.cap = 5
L, NX, NY, J = 48, c.NX, c.NY, c.J
rho, rout, ry = c.rho, c.rout, c.ry
radius, disk = arb("0.000002"), arb("0.005")
bseries = acb_series([c.b, 1])
beabs = c.b.abs_upper()+disk
ary, bry = c.ellipse(ry)
domain_inclusion = ary/c.asm+(disk/c.b.abs_lower())*ary/c.bsm
assert domain_inclusion < 1
cut_margin = []
for pole, _ in c.poles:
    margin = (pole/c.b).imag.abs_lower()-pole.abs_upper()*disk/(c.b.abs_lower()*(c.b.abs_lower()-disk))-c.bout
    assert margin > 0
    cut_margin.append(margin)


def smooth_jet(d):
    def rz(z):
        return 1/(z/2).tan()-2/z

    value = rz(d)-(rz(d+c.alpha)+rz(d-c.alpha))/2
    for n in (-2,-1,1,2):
        value += rz(d-n*c.bv)
    ep = (c.ii*d).exp()
    em = 1/ep
    for a, exponent in c.factors:
        rp, rm = a*ep, a*em
        value -= c.ii*exponent*(rp/(1-rp)-rm/(1-rm))
    return value+2*c.c1*d.sin()


basis_weight = []
for k in range(1, NY+1):
    theta = c.pi*k/(NY+1)
    basis_weight.append([theta.sin()*((2*j+1)*theta).sin()/(NY+1) for j in range(L)])

column_error, column_majorant = [], []
for j in range(L):
    uj = (2*j+1)*ry**(2*j)
    quad = beabs*c.msm*uj*ry**(-2*NY)/(1-1/ry)
    product = beabs*(2*j+1)*c.tail/4
    column_error.append((quad+product).upper())
    column_majorant.append((5+beabs*c.msm*(2*j+1)/4).upper())

source_majorant = beabs*c.g.abs_upper()*((c.b.imag.abs_upper()+disk)*c.aout+(c.b.real.abs_upper()+disk)*c.bout).cosh()
force_majorant = sum(a.abs_upper()*rout**(2*j+1) for j,a in enumerate(c.aa))
force_majorant += sum(a.abs_upper()*column_majorant[j] for j,a in enumerate(c.aa))+source_majorant
force_error = sum(a.abs_upper()*column_error[j] for j,a in enumerate(c.aa))

force_samples = [[] for _ in range(5)]
column_samples = [[[] for _ in range(3)] for _ in range(L)]
print("Correlated jet radius", radius, "analytic b disk", disk, "domain inclusion", domain_inclusion, flush=True)
for k in range(NX):
    w = rho*(c.ii*2*c.pi*k/NX).exp()
    x = (w+1/w)/2
    cols = [acb_series([]) for _ in range(L)]
    for pole, residue in c.poles:
        z = x-pole/bseries
        root = (z*z-1).sqrt()
        small = z-root
        if not small[0].abs_upper() < 1:
            small = z+root
        assert small[0].abs_upper() < 1
        power, square = small, small*small
        for j in range(L):
            cols[j] += arb(residue)*power/2
            power *= square
    for y, weights in zip(c.nodes, basis_weight):
        integral_jet = bseries*smooth_jet(bseries*(x-y))/2
        for j in range(L):
            cols[j] += weights[j]*integral_jet
    principal = sum(a*(w**(2*j+1)+w**(-(2*j+1)))/2 for j,a in enumerate(c.aa))
    force = principal+sum(a*col for a,col in zip(c.aa,cols))-bseries*c.g*(bseries*x).sin()
    for ell in range(5):
        force_samples[ell].append(force[ell])
    for j in range(L):
        for ell in range(3):
            column_samples[j][ell].append(cols[j][ell])
    if (k+1) % 16 == 0:
        print("jet sample", k+1, "of", NX, flush=True)

rplus, rminus = rho/rout, 1/(rho*rout)
alias_unit = 2*J/rho*(rplus**(NX+1)/(1-rplus**NX)
                           +rminus**(NX-(2*J-1))/(1-rminus**NX))
tail_unit = (2/rout)*rplus**(2*J)/(1-rplus**2)
norm_unit = (2/rout)/(1-rplus**2)


def fourier_column(values):
    ff = acb.dft(values)
    return [2*ff[2*j+1]/(NX*rho) for j in range(J)]


force = [fourier_column(values) for values in force_samples]
columns = [[fourier_column(values) for values in levels] for levels in column_samples]
for j in range(L):
    scale = rho**(2*j)
    columns[j] = [[z/scale for z in level] for level in columns[j]]

block = acb_mat([[force[1][i] if j == 0 else columns[j][0][i]+(1 if i == j else 0)
                 for j in range(L)] for i in range(L)])
central = acb_mat([[block[i,j].mid() for j in range(L)] for i in range(L)])
preconditioner = central.inv()
pnorm = max((sum(preconditioner[i,j].abs_upper() for i in range(L)) for j in range(L)),
            key=lambda z: float(z.mid()))
anorm = pnorm if pnorm > 1 else arb(1)


def precondition(vec):
    low = preconditioner*acb_mat([[z] for z in vec[:L]])
    return [low[i,0] for i in range(L)]+vec[L:]


def l1(vec):
    return sum(z.abs_upper() for z in vec)


force_err0 = force_majorant*(alias_unit+tail_unit)+2*J*force_error/rho
force_err = [force_err0/disk**ell for ell in range(5)]
pforce = [precondition(vec) for vec in force]
y_computed = l1(pforce[0])
ybound = (y_computed+anorm*force_err[0]).upper()

endpoint_defect = [-z for z in pforce[1]]
endpoint_defect[0] += 1
endpoint_constant = l1(endpoint_defect)+anorm*force_err[1]
endpoint_terms = [endpoint_constant]
for ell in range(1,4):
    endpoint_terms.append((ell+1)*radius**ell*(l1(pforce[ell+1])+anorm*force_err[ell+1]))
s = radius/disk
endpoint_remainder = anorm*norm_unit*force_majorant/disk*s**4*(5-4*s)/(1-s)**2
# This already-certified norm from batch35 holds on the larger b-ball 1e-5.
density_dependence = anorm*arb("8.312")*radius
endpoint_z = sum(endpoint_terms)+endpoint_remainder+density_dependence

density_z = []
for j in range(1,L):
    jets = [precondition(level) for level in columns[j]]
    # A acts on the principal unit density column as well.
    principal = [acb(0) for _ in range(J)]
    principal[j] = 1
    principal = precondition(principal)
    defect = [-jets[0][i]-principal[i] for i in range(J)]
    defect[j] += 1
    value = l1(defect)
    err0 = (column_majorant[j]*(alias_unit+tail_unit)+2*J*column_error[j]/rho)/rho**(2*j)
    value += anorm*err0
    for ell in (1,2):
        value += radius**ell*(l1(jets[ell])+anorm*err0/disk**ell)
    value += anorm*norm_unit*column_majorant[j]/rho**(2*j)*s**3/(1-s)
    density_z.append(value)

tail_column_majorant = (5+beabs*c.msm*(2*L+1)/4)/rho**(2*L)
assert (2*L+3)/(arb(2*L+1)*rho*rho) < 1
tail_z = anorm*norm_unit*tail_column_majorant
zbound = max([endpoint_z,tail_z]+density_z, key=lambda z: float(z.mid())).upper()
newton_left = (ybound+zbound*radius).upper()
passed = bool(zbound < 1 and newton_left < radius)
density_radius = radius/(1-rho**(-2))
coercivity_compatible = bool(density_radius < arb("0.000008") and radius < arb("0.000008"))
record = {
    "status": "exact endpoint-and-density equilibrium certified" if passed else "correlated jet test did not certify existence",
    "precision_bits": ctx.prec, "force_jet_degree": 4, "density_column_jet_degree": 2,
    "finite_block_size": L, "retained_output_size": J, "fft_size": NX,
    "radius": str(radius), "analytic_endpoint_disk": str(disk),
    "smooth_domain_inclusion": str(domain_inclusion),
    "minimum_shifted_cut_margin": str(min(cut_margin,key=lambda z: float(z.mid()))),
    "preconditioner_norm": str(anorm), "actual_computed_preconditioned_residual": str(y_computed),
    "residual_image_Y": str(ybound), "derivative_defect_Z": str(zbound),
    "Y_plus_Z_radius": str(newton_left),
    "endpoint_jet_terms": [str(z) for z in endpoint_terms],
    "endpoint_analytic_remainder": str(endpoint_remainder),
    "endpoint_density_dependence": str(density_dependence),
    "endpoint_column_defect": str(endpoint_z),
    "unrepresented_input_defect": str(tail_z),
    "density_column_defect": [str(z) for z in density_z],
    "density_sup_radius_E1_2": str(density_radius),
    "coercivity_allowance_compatible": coercivity_compatible,
    "passed": passed,
}
(HERE / "finite-beta-correlated-newton-36.json").write_text(json.dumps(record, indent=2)+"\n")
print(json.dumps(record, indent=2), flush=True)
