"""Focused diagnostics for the positive-mass CS contour.

Run with uv run --with mpmath python <this-file>.
These values are numerical diagnostics. The contour theorem is analytic.
"""

import json
from pathlib import Path

import mpmath as mp

mp.mp.dps = 40
rows = []


def compact(value):
    return mp.nstr(value, 28)


for d in (mp.mpf("0.05"), mp.mpf("0.005")):
    t = d - 2j*mp.pi
    kappa = d/(2*mp.pi)
    eta = mp.acosh(mp.exp(d/2))/mp.pi
    endpoint = 1 + 1j*eta

    def rho(r):
        return -2j/t * mp.acos(-mp.exp(-d/2)*mp.cos(mp.pi*r))

    def primitive(r):
        return r*mp.quad(lambda q: rho(r*q), [0, mp.mpf("0.5"), 1])

    point_rows = []
    points = []
    for raw_x in ("0.125", "0.25", "0.5", "0.75", "0.9", "0.99", "0.9999"):
        x = mp.mpf(raw_x)
        base = primitive(x)
        target = -base.imag

        def vertical_phi(y):
            return mp.quad(lambda v: rho(x+1j*v).real, [0, y]) - target

        y = mp.findroot(vertical_phi, (0, eta), solver="anderson",
                        tol=mp.mpf("1e-33"), verify=True)
        assert 0 < y < eta
        r = x+1j*y
        density = rho(r)
        slope = -density.imag/density.real
        mass_density = abs(density)**2/density.real
        cumulative = primitive(r)
        assert abs(cumulative.imag) < mp.mpf("1e-30")
        assert kappa <= slope < (1+kappa)/(1-kappa)
        assert 0 < mass_density < 3
        points.append(r)
        point_rows.append({
            "x": raw_x,
            "y": compact(y),
            "straight_y": compact(eta*x),
            "positive_half_mass": compact(cumulative.real),
            "mass_imaginary_error": compact(abs(cumulative.imag)),
            "graph_slope": compact(slope),
            "horizontal_mass_density": compact(mass_density),
        })

    symmetric = [-z for z in reversed(points)] + [mp.mpc(0)] + points
    pair_ratios = [
        abs(mp.sin(mp.pi*(symmetric[j]-symmetric[i])))
        / (d*(symmetric[j].real-symmetric[i].real)/2)
        for i in range(len(symmetric))
        for j in range(i+1, len(symmetric))
    ]
    assert min(pair_ratios) >= 1
    assert abs(primitive(endpoint)-mp.mpf("0.5")) < mp.mpf("1e-30")
    endpoint_angle = mp.pi/6 + 2*mp.atan(kappa)/3
    rows.append({
        "d": compact(d),
        "eta": compact(eta),
        "kappa": compact(kappa),
        "endpoint_mass_error": compact(abs(primitive(endpoint)-mp.mpf("0.5"))),
        "predicted_endpoint_tangent_angle": compact(endpoint_angle),
        "near_endpoint_secant_angle": compact(mp.arg(endpoint-points[-1])),
        "minimum_sampled_pair_bound_ratio": compact(min(pair_ratios)),
        "point": point_rows,
    })

result = {
    "status": "high-precision diagnostic, not an interval certificate",
    "decimal_precision": mp.mp.dps,
    "analytic_claim": "unique positive mass graph; slope and pair-divisor bounds",
    "diagnostic": rows,
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(result, indent=2)+"\n")
print("Fourteen contour points satisfy the mass, slope and density identities.")
print("All sampled reflected pair-divisor bounds passed.")
print(destination)
