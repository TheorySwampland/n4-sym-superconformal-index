# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""New scalar transfer of the existing batch-52 point certificate.

No circle certificate, physical operator, or optimizer is rerun. The saved
point upper bounds are inputs; only the exact centering multipliers and
the fixed-height hyperbolic displacement are enclosed here.
"""

import json
import math
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 256
base = Path(__file__).parent
grid = json.loads((base / "one-nome-positive-moment-grid-52.json").read_text())
circle = json.loads((base / "one-nome-positive-moment-circle-grid-52.json").read_text())
point = json.loads((base / "one-nome-positive-moment-band-certificate-52.json").read_text())
physical = grid["physical_data"]
slopes = {row["label"]: row["lambda"] for row in circle["case"]}
point_upper = {row["label"]: arb(row["rate_upper"]) for row in point["vertex"]}

theta = arb(13) / 10
p = acb(-theta / 17, -5 * arb.pi() / 102).exp()
q = p**50
xi = acb(0, (-theta).exp())
g = 1 - (1 - xi)**3 / ((1 - p) * (1 - q))
sine_zero = (-(1 - g).arg() / 2).sin()
r0 = arb(9) / 10
height_cap = arb(49) / 100
sine_phase = sine_zero * (1 - r0**2) / (
    (1 - r0**2)**2 + (2 * r0 * sine_zero / height_cap)**2
).sqrt()
c0 = acb(r0 * (1 - sine_phase**2).sqrt(), r0 * sine_phase)
hyperbolic = c0.atanh()
s0 = hyperbolic.real
t0 = hyperbolic.imag.tan()
a0 = s0.tanh()
height = 2 * t0 / (1 - t0**2)
assert arb(97) / 200 < height < arb(49) / 100

u_integer = [99448633, 2154414, -10207616, 901492, 554717,
             -109245, -11785, 4823, -590, 209, 7, -46, 11, 2, -2]
u = [arb(k) / 10**8 for k in u_integer]
order = physical["order"]


def mobius_coefficient(m, k):
    return sum((arb(math.comb(m, j) * math.comb(m + k - j - 1, k - j))
                * (-1)**(k - j) * a0**(m + k - 2*j)
                for j in range(min(m, k) + 1)), arb(0))


uc = [sum((u[m - 1] * (arb(k) / m).sqrt() * mobius_coefficient(m, k)
           for m in range(1, 16)), arb(0)) for k in range(1, order + 1)]
B = sum((u[m - 1] * a0**m / arb(m).sqrt() for m in range(1, 16)), arb(0))
tau_first = arb(physical["tau_full1"])
H_first = [arb(v) for v in physical["H_full_row1"]]
uc_first_normalization = arb(physical["u_c_full"][0])

cases = []
for row in grid["case"]:
    yy = [acb(re, im) for re, im in zip(row["y_real"], row["y_imag"])]
    zeta = acb(*row["zeta"])
    rank_one = sum((uc[k + 1] * yy[k] for k in range(order - 1)), acb(0))
    kappa = arb(6).sqrt() * zeta.conjugate() - 6 * B - 6 * rank_one.conjugate()
    first_shift = tau_first + sum((yy[k].conjugate() * H_first[k + 1]
                                  for k in range(order - 1)), acb(0))
    first_shift += kappa * uc_first_normalization
    gamma = acb(*slopes[row["label"]]) + first_shift.conjugate()
    cases.append((row["label"], gamma, point_upper[row["label"]]))

attempt = []
for denominator in [20, 40, 80, 100, 200, 400, 1000]:
    h = arb(1) / denominator
    rates = [(label, bound + 4 * abs(gamma) * h.tanh() + arb(1) / 8)
             for label, gamma, bound in cases]
    passed = all(rate < -arb(1) / 10 for _, rate in rates)
    attempt.append({"hyperbolic_half_width": f"1/{denominator}",
                    "passed_rate_minus_one_tenth": passed})
    if passed:
        break
else:
    raise AssertionError("No candidate transfer width passed")

amin, amax = (s0 - h).tanh(), (s0 + h).tanh()
rmin = ((amin**2 + t0**2) / (1 + amin**2 * t0**2)).sqrt()
rmax = ((amax**2 + t0**2) / (1 + amax**2 * t0**2)).sqrt()
assert rmin > arb(4) / 5
assert rmin < arb(89953) / 100000
assert rmax > arb(90047) / 100000

# The unchanged auxiliary region is valid on the whole outer plateau.
M = sum((abs(u[m - 1]) / arb(m).sqrt() for m in range(1, 16)), arb(0))
assert arb(6).sqrt() * u[0] > arb(121) / 50
clearance = arb(72) / 25 - arb(6).sqrt() * M
assert clearance > arb(6) / 25
assert (-arb(36) * 9 / 625).exp() + (-arb(9) / 8).exp() < 1

result = {
    "status": "Passed new fixed-height scalar transfer using saved point bounds",
    "precision_bits": ctx.prec,
    "point_radius": "9/10",
    "reference_height": str(height),
    "reference_imaginary_center": str(t0),
    "base_hyperbolic_coordinate": str(s0),
    "hyperbolic_half_width": f"1/{denominator}",
    "radial_lower_endpoint": str(rmin),
    "radial_upper_endpoint": str(rmax),
    "clean_radial_interval": ["89953/100000", "90047/100000"],
    "clean_vertex_plus_cell_rate": "-1/10",
    "auxiliary_disk_global_clearance": str(clearance),
    "auxiliary_clearance_floor": "6/25",
    "attempt": attempt,
    "vertex": [{"label": label, "gamma": str(gamma),
                "gamma_modulus": str(abs(gamma)),
                "transferred_vertex_plus_cell_rate": str(rate)}
               for (label, gamma, _), (_, rate) in zip(cases, rates)],
    "scope": "Actual positive constrained Haar bound on the new constant-height plateau; no point or circle certificate rerun.",
}
Path(__file__).with_suffix('.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({key: result[key] for key in ["status", "hyperbolic_half_width",
                  "radial_lower_endpoint", "radial_upper_endpoint",
                  "auxiliary_disk_global_clearance"]}, indent=2))
