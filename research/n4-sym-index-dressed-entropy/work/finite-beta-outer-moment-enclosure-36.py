# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""One bounded first-moment enclosure for the batch-36 conditional ball.

This does not assert existence of the equilibrium or solve the outer saddle.
"""

import hashlib
import json
import os
from decimal import Decimal
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"

from flint import acb, arb, ctx

ctx.prec = 128
ctx.threads = 1
HERE = Path(__file__).parent
source_path = HERE / "finite-beta-one-cut-continuation-33.json"
source = json.loads(source_path.read_text(), parse_float=Decimal)
ref = next(z for z in source["target_refinement"] if z["basis_size"] == 48)


def zz(pair):
    return acb(arb(str(pair[0])), arb(str(pair[1])))


b = zz(ref["endpoint"])
aa = [zz(z) for z in ref["coefficient"]]
ii = acb(0, 1)
pi = arb.pi()
beta, gamma = pi / arb(15).sqrt(), pi / 5
p = (-beta-ii*gamma).exp()
q = (2*ii*gamma).exp()
v = p*q**2
c1 = (1-q)*(v-p)*(2-v-p)/(1-p)**2
g = c1-arb(1)/4
radius = arb("0.000002")
epsilon_a = arb(36)/11*radius
series_cut = 64


def bessel_j(n):
    term = acb(1)
    for k in range(1, n+1):
        term *= b/(2*k)
    value = term
    for k in range(1, series_cut+1):
        term *= -b*b/(4*k*(n+k))
        value += term
    next_ratio = b.abs_upper()**2/(4*(series_cut+1)*(n+series_cut+1))
    assert next_ratio < 1
    tail = term.abs_upper()*next_ratio/(1-next_ratio)
    return value, tail


moment = acb(0)
series_error = arb(0)
for j, a in enumerate(aa):
    value, error = bessel_j(2*j+1)
    factor = a*((-1)**j)*(2*j+1)/b
    moment += factor*value
    series_error += factor.abs_upper()*error

ma = sum((2*j+1)*a.abs_upper() for j, a in enumerate(aa))
moment_perturbation = (epsilon_a+radius*ma)*(b.imag.abs_upper()+radius).cosh()/2
total_moment_error = series_error+moment_perturbation
residual = g-c1*moment
residual_error = c1.abs_upper()*total_moment_error
modulus_lower = residual.abs_lower()-residual_error
assert modulus_lower > arb("0.38")

result = {
    "scope": "Conditional bound throughout the radius-2e-6 complex endpoint/density ball; no existence claim.",
    "source_sha256": hashlib.sha256(source_path.read_bytes()).hexdigest(),
    "precision_bits": ctx.prec,
    "threads": ctx.threads,
    "radius": str(radius),
    "density_sup_error_upper": str(epsilon_a.upper()),
    "bessel_series_cut": series_cut,
    "moment_reference": str(moment),
    "moment_series_error_upper": str(series_error.upper()),
    "moment_perturbation_upper": str(moment_perturbation.upper()),
    "outer_residual_reference": str(residual),
    "outer_residual_error_upper": str(residual_error.upper()),
    "outer_residual_real_lower": str((residual.real.lower()-residual_error).lower()),
    "outer_residual_real_upper": str((residual.real.upper()+residual_error).upper()),
    "outer_residual_imag_lower": str((residual.imag.lower()-residual_error).lower()),
    "outer_residual_imag_upper": str((residual.imag.upper()+residual_error).upper()),
    "outer_residual_modulus_lower": str(modulus_lower.lower()),
    "excludes_outer_stationarity": True,
}
path = HERE / "finite-beta-outer-moment-enclosure-36.json"
path.write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
