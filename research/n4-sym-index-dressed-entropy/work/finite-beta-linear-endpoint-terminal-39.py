# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Exact-source and outer-residual enclosure at the final fixed endpoint."""
import hashlib
import json
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 128
ctx.threads = 1
HERE = Path(__file__).parent
SOURCE = HERE / "finite-beta-linear-endpoint-terminal-point-39.json"
record = json.loads(SOURCE.read_text())
assert record["center_parameter"] == "1"
assert arb(record["half_width_parameter"]) == 0
assert record["passed"]


def parse_complex(value):
    if value.endswith("j"):
        re, im = value.rsplit(" + ", 1)
        return acb(arb(re), arb(im[:-1]))
    return acb(arb(value))


b = acb(arb("0.7444828430811031"), arb("-0.7302720623697617"))
rho = arb(record["coefficient_radius"])
ref = [parse_complex(value) for value in record["reference_weighted_unknown"]]
eta = arb(record["center_solution_correction_bound"])
aa = [acb(2)] + [ref[j] / rho**(2*j) for j in range(1, len(ref))]
ii, pi = acb(0, 1), arb.pi()
beta, gamma = pi / arb(15).sqrt(), pi / 5
p, q = (-beta-ii*gamma).exp(), (2*ii*gamma).exp()
v = p*q*q
c1 = (1-q)*(v-p)*(2-v-p)/(1-p)**2
g0 = c1-arb(1)/4
gref = -ref[0]/(b*b)
source_error = eta/b.abs_lower()**2


def bessel_j(n):
    term = acb(1)
    for k in range(1, n+1):
        term *= b/(2*k)
    value = term
    for k in range(1, 65):
        term *= -b*b/(4*k*(n+k))
        value += term
    ratio = b.abs_upper()**2/(4*65*(n+65))
    assert ratio < 1
    return value, term.abs_upper()*ratio/(1-ratio)


moment, series_error = acb(0), arb(0)
for j, a in enumerate(aa):
    value, error = bessel_j(2*j+1)
    factor = a*(-1)**j*(2*j+1)/b
    moment += factor*value
    series_error += factor.abs_upper()*error
density_error = arb(record["density_coefficient_norm_factor"])*eta
moment_error = series_error + density_error*b.imag.abs_upper().cosh()/2
residual = gref-c1*moment
residual_error = source_error+c1.abs_upper()*moment_error
residual_lower = (residual.abs_lower()-residual_error).lower()
assert residual_lower > 0
source_separation = ((gref-g0).abs_lower()-source_error).lower()
assert source_separation > 0
result = {
    "scope": "Exact linear equilibrium at the fixed terminal endpoint, with the complete force and all coefficient tails.",
    "source_file": SOURCE.name,
    "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    "endpoint": str(b),
    "coefficient_correction": str(eta.upper()),
    "source_reference": str(gref),
    "source_error": str(source_error.upper()),
    "source_separation_from_certified_core": str(source_separation),
    "moment_reference": str(moment),
    "moment_error": str(moment_error.upper()),
    "outer_residual_reference": str(residual),
    "outer_residual_error": str(residual_error.upper()),
    "outer_residual_modulus_lower": str(residual_lower),
    "excludes_outer_stationarity": True,
    "passed": True,
}
(HERE / "finite-beta-linear-endpoint-terminal-39.json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
