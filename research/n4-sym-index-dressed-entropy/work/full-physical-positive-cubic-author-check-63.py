# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Finite author checks of the new panel current; no saddle solve or rerun.

Read only the new batch-63 candidate. Compare its rational Cauchy transform
with ordinary positive quadrature at separated probes, check its current
jump and inversion, and bound the complete omitted analytic source tail.
"""

import importlib.util
import json
import math
import os
import sys
from fractions import Fraction
from pathlib import Path

for variable in (
    "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS",
):
    os.environ[variable] = "1"
sys.dont_write_bytecode = True

import numpy as np
from numpy.polynomial.legendre import leggauss

BASE = Path(__file__).parent
specification = importlib.util.spec_from_file_location(
    "cauchy63", BASE/"full-physical-positive-cubic-cauchy-63.py"
)
module = importlib.util.module_from_spec(specification)
specification.loader.exec_module(module)


def bernstein_real_bound(poly):
    n = poly.degree()
    coefficients = [Fraction(float(value.real)) for value in poly.coef]
    bound = Fraction(0)
    for k in range(n+1):
        value = sum(
            coefficients[j]*Fraction(math.comb(k, j), math.comb(n, j))
            for j in range(k+1)
        )
        bound = max(bound, abs(value))
    return math.nextafter(float(bound), math.inf)


def main():
    source_path = BASE/"full-physical-positive-cubic-cauchy-63.json"
    source = json.loads(source_path.read_text())
    model = module.CauchyFivePanel()
    parameters = np.array(source["parameter"])
    panels, weights, geometry = model.unpack(parameters)
    z1, z2 = [complex(*v) for v in geometry["upper_contact"]]
    endpoint = complex(*geometry["endpoint"])
    ends = [(-z1, z1), (z1, z2), (z2, endpoint)]
    orders = [(3, 3), (3, 3), (3, 2)]
    node, quad = leggauss(256)
    r, quad = (node+1)/2, quad/2
    rows = []
    for j, (panel, weight, edge, order) in enumerate(zip(panels, weights, ends, orders)):
        transform = module.PolynomialCauchy(panel, weight, edge, order)
        inverted = module.PolynomialCauchy(-panel, weight, tuple(-v for v in edge), order)
        difference, inversion = [], []
        for probe in [.23+.21j, -.17+.31j, .19-.24j]:
            direct = np.sum(quad*weight(r)/(probe-panel(r)))
            exact = transform(probe)
            difference.append(float(abs(exact-direct)))
            inversion.append(float(abs(inverted(probe)+transform(-probe))))
        r0 = .37
        point, tangent = panel(r0), panel.deriv()(r0)
        expected = -2j*np.pi*weight(r0)/tangent
        bank = []
        for epsilon in [1e-4, 1e-6, 1e-7]:
            observed = transform(point+1j*epsilon*tangent)-transform(point-1j*epsilon*tangent)
            bank.append({"epsilon": epsilon, "relative_jump_error": float(abs(observed-expected)/max(1., abs(expected)))})
        rows.append({
            "panel": j,
            "separated_positive_quadrature_difference_max": max(difference),
            "inversion_difference_max": max(inversion),
            "current_bank_jump": bank,
            "bernstein_real_logarithm_bound": bernstein_real_bound(panel),
        })
    real_bound = max(row["bernstein_real_logarithm_bound"] for row in rows)
    radius = math.exp(real_bound)
    scale = radius**2
    p, x, q = abs(module.raw.P), abs(module.raw.X), abs(module.raw.Q)
    ratios = [x*scale, x*x*scale, q*scale, p**9*scale]
    if max(ratios) < 1:
        tail = lambda a: a**97/(1-a)
        omitted = 2*(
            3*(tail(ratios[0])+tail(ratios[1]))/((1-p**97)*(1-q**97))
            + tail(ratios[2])/(1-q**97)
            + tail(ratios[3])/(1-p**97)
        )
    else:
        omitted = None
    sample = np.linspace(0, 1, 129)
    result = {
        "source_record": source_path.name,
        "scope": "Finite author check of new represented polynomial current. No endpoint solve, old rerun, or root-existence claim.",
        "panel": rows,
        "middle_inversion_error": float(np.max(abs(panels[0](sample)+panels[0](1-sample)))),
        "contact_constraint_error": float(abs(z1+z2+module.raw.A_LOG)),
        "positive_mass_sum_error": float(abs(geometry["total_mass"]-1)),
        "bernstein_unfolded_radius_bound": radius,
        "analytic_source_tail_ratios": ratios,
        "complete_omitted_force_tail_bound": omitted,
        "tail_scope": "Bernstein range bound is exact rational arithmetic on stored binary-float polynomial coefficients. Exponential and geometric-tail evaluation uses ordinary floating point; this is not an outward existence certificate.",
        "positive_current_saddle_established": False,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({
        "saved": output.name,
        "separated_cauchy_error": max(row["separated_positive_quadrature_difference_max"] for row in rows),
        "inversion_error": max(row["inversion_difference_max"] for row in rows),
        "complete_tail_bound": omitted,
    }), flush=True)


if __name__ == "__main__":
    main()
