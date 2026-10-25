"""Exact algebra and labeled diagnostics for the regularized CS density.

Run with uv run --with sympy --with mpmath python <this-file>.
The analytic inequalities are proved in the companion note. Quadrature and
physical-source evaluations below are diagnostics, not interval certificates.
"""

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import sympy as sp


d, a, A, B = sp.symbols("d a A B", positive=True, real=True)
t0 = -sp.I * a
t = t0 + d
scalar = A * (t0 + 2*d) / (t0*t**2) - d*B/(t0*t) - d**2/(6*t0)
real_formula = -(A-d*B)/(a*a+d*d) - 2*d*d*A/(a*a+d*d)**2
assert sp.simplify(sp.re(scalar) - real_formula) == 0
source_bound = Fraction(369, 3200)/24 + Fraction(51, 128000)/24
assert source_bound == Fraction(14811, 3072000)
assert source_bound < Fraction(1, 200)
assert Fraction(5, 164) - Fraction(1, 200) > Fraction(1, 40)
assert Fraction(5, 8)*Fraction(320, 171)*Fraction(20, 39) < Fraction(3, 5)
assert Fraction(10, 97) < Fraction(1, 8)

local_t0 = -2*sp.pi*sp.I
local_t = local_t0 + d
local_a = sp.pi**2*d/6 + d**2*sp.log(d)/2 - 3*d**2/4 - d**3/12
local_b = sp.pi**2/6 + d*sp.log(d) - d - d**2/4
local_g = (local_a*(local_t0+2*d)/(local_t0*local_t**2)
           - d*local_b/(local_t0*local_t) - d**2/(6*local_t0))
local_expected = d**2*(sp.log(d)/(8*sp.pi**2) - 1/(16*sp.pi**2)
                      - 5*sp.I/(48*sp.pi))
assert sp.simplify(sp.series(local_g, d, 0, 3).removeO() - local_expected) == 0

mp.mp.dps = 65
pi = mp.pi
t0_num = -2*pi*1j
beta = pi/mp.sqrt(15)
tau = -mp.mpf(1)/10 + 1j/(2*mp.sqrt(15))
source_cutoff = 24


def scalar_data(delta):
    coupling = t0_num + delta
    aa = mp.zeta(3) - mp.polylog(3, mp.exp(-delta))
    bb = mp.polylog(2, mp.exp(-delta))
    fp = bb/coupling**2 - 2*aa/coupling**3 + mp.mpf(1)/6 + pi*pi/(6*coupling**2)
    g = aa*(t0_num+2*delta)/(t0_num*coupling**2)
    g -= delta*bb/(t0_num*coupling) + delta**2/(6*t0_num)
    return coupling, fp, g


def moments(delta, cutoff):
    coupling = t0_num + delta
    v = [mp.mpf(1), -mp.expm1(delta)]
    logv = [mp.mpf(0), v[1]]
    for n in range(2, cutoff+1):
        v.append(v[n-1] - sum(v[j]*v[n-j] for j in range(1, n)))
        logv.append(v[n] - sum(j*logv[j]*v[n-j] for j in range(1, n))/n)
    periodic = [-value/coupling for value in logv]
    lifted = [mp.mpf(0)]
    for n in range(1, cutoff+1):
        lifted.append(-coupling/t0_num*(periodic[n] + sum(
            periodic[j]*periodic[n-j] for j in range(1, n)
        )))
    return periodic, lifted


def source_coefficients(regulator, cutoff):
    flavors = [mp.mpf(1)/5 + 1j*regulator/(2*pi)]
    flavors += [mp.mpf(3)/10 + 1j*(beta-regulator/2)/(2*pi)]*2
    nome = mp.exp(-2*pi*1j/tau)
    left = [mp.exp(-2*pi*1j*value/tau) for value in flavors]
    right = [nome/value for value in left]
    cs, vs = [], []
    for m in range(1, cutoff+1):
        am = sum(value**m for value in left)
        bm = sum(value**m for value in right)
        qm = nome**m
        cs.append((am-bm)/(m*(1-qm)))
        numerator = sum(
            (1-flavors[j]/tau)*left[j]**m
            + (1+(1-flavors[j])/tau)*right[j]**m for j in range(3)
        ) - 2*qm
        vs.append(numerator/(m*(1-qm))
                  + (bm-am)/(2*pi*1j*m*m*(1-qm))
                  + qm*(bm-am)/(tau*m*(1-qm)**2))
    return cs, vs


def compact(value):
    if isinstance(value, mp.mpc):
        return {"real": mp.nstr(value.real, 35), "imag": mp.nstr(value.imag, 35)}
    return mp.nstr(value, 35)


rows = []
for delta in [mp.mpf(1)/20, mp.mpf(1)/100, mp.mpf(1)/1000]:
    coupling, fp, g = scalar_data(delta)
    endpoint = 2*mp.acosh(mp.exp(delta/2)) - 2*pi*1j
    dilation = endpoint/t0_num

    def density(x):
        return endpoint/(pi*coupling)*mp.acos(
            -mp.exp(-delta/2)*mp.cosh(endpoint*x/2)
        )

    breaks = [0, mp.sqrt(delta)/2, mp.sqrt(delta), mp.mpf("0.5"), 1]
    mass = 2*mp.quad(density, breaks)
    p1 = 2*mp.quad(lambda x: density(x)*mp.cos(2*pi*dilation*x), breaks)
    l1 = 2j*mp.quad(lambda x: density(x)*dilation*x*mp.sin(2*pi*dilation*x), breaks)
    m2 = 2*mp.quad(lambda x: density(x)*(dilation*x)**2, breaks)
    periodic, lifted = moments(delta, source_cutoff)
    errors = {
        "mass": abs(mass-1),
        "first_periodic_moment": abs(p1-periodic[1]),
        "first_lifted_moment": abs(l1-lifted[1]),
        "second_coordinate_moment": abs(m2+coupling**2*fp/(2*pi*pi)),
    }
    assert max(errors.values()) < mp.mpf("1e-50")
    source_rows = []
    for regulator in [mp.mpf(0), beta/100, beta/4]:
        cs, vs = source_coefficients(regulator, source_cutoff)
        correction = sum(
            2*cs[m-1]*periodic[m]*lifted[m] + vs[m-1]*periodic[m]**2
            for m in range(1, source_cutoff+1)
        )
        ratio = mp.mpf(1)/25
        omitted_bound = delta**2*ratio**(source_cutoff+1)/(1-ratio)*(
            mp.mpf(369)/(3200*(source_cutoff+1)) + mp.mpf(51)/128000
        )
        source_rows.append({
            "physical_regulator": compact(regulator),
            "source_value_diagnostic": compact(correction),
            "analytic_omitted_mode_bound": compact(omitted_bound),
            "complete_real_difference_divided_by_d_squared_diagnostic": compact(
                (g+correction).real/delta**2
            ),
        })
        assert (g+correction).real + omitted_bound < -delta**2/40
    rows.append({
        "d": compact(delta),
        "dilation": compact(dilation),
        "density_identity_absolute_errors_diagnostic": {
            key: compact(value) for key, value in errors.items()
        },
        "bare_real_difference_divided_by_d_squared_diagnostic": compact(g.real/delta**2),
        "source": source_rows,
    })

output = {
    "symbolic_real_part_identity": "passed",
    "symbolic_fixed_level_endpoint_expansion": "passed",
    "exact_source_bound": str(source_bound),
    "exact_source_bound_below": "1/200",
    "exact_bare_bound": "-5/164",
    "proved_complete_real_action_bound_divided_by_d_squared": "-1/40",
    "quadrature_and_physical_value_status": "high-precision diagnostics, not interval certificates",
    "decimal_precision": mp.mp.dps,
    "source_mode_cutoff": source_cutoff,
    "diagnostic": rows,
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(output, indent=2) + "\n")
print("Symbolic identity and rational bounds passed.")
print("Density moment diagnostics passed at three positive d values.")
print("Nine complete-source diagnostics passed with analytic tail bounds.")
print(destination)
