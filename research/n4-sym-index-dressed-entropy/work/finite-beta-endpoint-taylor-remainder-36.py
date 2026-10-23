# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""One bounded certificate for the b-disk and correlated degree-four tail."""

import json
from pathlib import Path
from flint import arb, acb, ctx

ctx.prec = 128
ctx.threads = 1
HERE = Path(__file__).parent
source = json.loads((HERE / "finite-beta-one-cut-continuation-33.json").read_text(), parse_float=str)
ref = next(row for row in source["target_refinement"] if row["basis_size"] == 48)
b = acb(*[arb(s) for s in ref["endpoint"]])
aa = [acb(*[arb(s) for s in v]) for v in ref["coefficient"]]
pi, ii = arb.pi(), acb(0, 1)
beta, gamma = pi/arb(15).sqrt(), pi/5
alpha, bv = 2*gamma, gamma-ii*beta
p, q = (-beta-ii*gamma).exp(), (ii*alpha).exp()
v = p*q*q
c1 = (1-q)*(v-p)*(2-v-p)/(1-p)**2
g = c1-arb(1)/4
d, r = arb("0.005"), arb("0.000002")
rho, ro, ry, rs = [arb(s) for s in ["1.2", "1.3", "1.5", "1.55"]]

def ellipse(s):
    return (s+1/s)/2, (s-1/s)/2

ay, by = ellipse(ry)
as_, bs = ellipse(rs)
ao, bo = ellipse(ro)
inclusion = ay/as_ + d*ay/(b.abs_lower()*bs)
assert inclusion < 1
pole_margin = []
for pole in [alpha, -alpha, bv, -bv, 2*bv, -2*bv]:
    error = pole.abs_upper()*d/(b.abs_lower()*(b.abs_lower()-d)) if isinstance(pole, acb) else abs(pole)*d/(b.abs_lower()*(b.abs_lower()-d))
    margin = (acb(pole)/b).imag.abs_lower()-error-bo
    assert margin > 0
    pole_margin.append(margin.lower())
B, MR = b.abs_upper()+d, arb(791)
ma = sum(a.abs_upper()*(2*j+1) for j, a in enumerate(aa))
source_bound = B*g.abs_upper()*((b.imag.abs_upper()+d)*ao+(b.real.abs_upper()+d)*bo).cosh()
MF = sum(a.abs_upper()*ro**(2*j+1) for j, a in enumerate(aa))
MF += 5*sum(a.abs_upper() for a in aa)+B*MR*ma/4+source_bound
norm_factor = 2/(ro*(1-(rho/ro)**2))
MY = norm_factor*MF
column_bounds = [(5+B*MR*(2*j+1)/4)/rho**(2*j) for j in [1, 2, 3]]
assert arb(9)/(7*rho*rho) < 1
assert all(bound < 515 for bound in column_bounds)
MK = norm_factor*515
s = r/d
tail0 = s**5/(1-s)
tail1 = s**4*(5-4*s)/(1-s)**2/d
endpoint_tail = MY*tail1
density_tail = MK*tail0
mixed_tail = MK*tail1
jacobian_tail = endpoint_tail+r*mixed_tail+density_tail
record = {
    "status": "Certified endpoint disk and analytic Taylor remainder; no Newton existence assertion.",
    "precision_bits": ctx.prec, "b_disk_radius": "0.005", "newton_radius": "0.000002",
    "smooth_domain_gauge_upper": str(inclusion.upper()),
    "six_cauchy_cut_margin_lower": [str(z) for z in pole_margin],
    "existing_smooth_majorant_used": "791", "source_majorant": str(source_bound.upper()),
    "force_majorant_on_E1.3": str(MF.upper()), "weighted_force_majorant": str(MY.upper()),
    "weighted_compact_density_operator_majorant": str(MK.upper()),
    "degree_four_force_endpoint_derivative_tail": str(endpoint_tail.upper()),
    "degree_four_density_column_tail": str(density_tail.upper()),
    "degree_four_mixed_derivative_tail": str(mixed_tail.upper()),
    "full_derivative_remainder_upper": str(jacobian_tail.upper()),
    "preconditioned_remainder_if_preconditioner_norm_at_most_three": str((3*jacobian_tail).upper()),
}
(HERE / "finite-beta-endpoint-taylor-remainder-36.json").write_text(json.dumps(record, indent=2)+"\n")
print(json.dumps(record, indent=2), flush=True)
