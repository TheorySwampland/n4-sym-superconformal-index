# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1"]
# ///
"""New endpoint-period identity on frozen full-source stationary endpoints.

No stationary solve is performed. The analytic theorem retains all modes;
these floating-point diagnostics retain 24 rapidly decaying modular modes.
"""

import sys
sys.dont_write_bytecode = True

from pathlib import Path
import importlib.util
import json

import numpy as np
from numpy.polynomial.legendre import leggauss

import finite_beta_triangular_quantile as affine
import finite_beta_scalar_critical_curve as scalar


HERE = Path(__file__).parent
SPEC = importlib.util.spec_from_file_location("source_domain", HERE / "finite-beta-full-source-gaussian-domain.py")
source = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(source)

L = -scalar.BETA-1j*np.pi/5
B_TRIANGLE = np.pi/5-1j*scalar.BETA
T0 = -2j*np.pi


def pair(z):
    return [float(np.real(z)), float(np.imag(z))]


def polynomial_period(eta, count):
    z = np.cosh(eta)
    logarithm = T0+2*np.log(np.cosh(eta/2))
    p = [1+0j, z]
    r = [0j, z-1]
    for n in range(1, count):
        p.append(((2*n+1)*z*p[n]-n*p[n-1])/(n+1))
        r.append(((2*n+1)*z*r[n]-n*r[n-1]
                  +2*z*p[n]-p[n-1]-p[n+1])/(n+1))
    odd = []
    affine_odd = []
    for m in range(1, count+1):
        difference = p[m]-p[m-1]
        odd.append(difference/2)
        affine_odd.append((difference*logarithm+r[m]-r[m-1])/2)
    return np.array(odd), np.array(affine_odd)


def period_grid(alpha, quadrature=512):
    nodes, weights = leggauss(quadrature)
    y, weights = (nodes+1)/2, weights/2
    x = 1-y*y
    a = 2j*np.pi*alpha
    weight = 4*a*y/np.pi*np.sinh(a*x/2)/np.sqrt(2*(np.cosh(a)-np.cosh(a*x)))
    return x, weights*weight


def represented_measure(coefficient, quadrature=1024):
    angle = np.arange(1, quadrature+1)*np.pi/(quadrature+1)
    x = np.cos(angle)
    degrees = 2*np.arange(len(coefficient))+1
    basis = np.sin(degrees[:, None]*angle)/np.sin(angle)
    weight = (coefficient @ basis)*np.sin(angle)**2/(quadrature+1)
    return x, weight


def lower_force_trace(alpha, coefficient, probes, quadrature=1024):
    y, weight = represented_measure(coefficient, quadrature)
    d = alpha*(probes[:, None]-y[None, :])
    x = np.exp(L*d)
    regular = L/np.tanh(L*d/2)-2/d
    regular += L*(scalar.ZETA*x/(1-scalar.ZETA*x)
                  -scalar.ZETA/x/(1-scalar.ZETA/x))
    degrees = 2*np.arange(len(coefficient))+1
    pv = 2/alpha*np.cos(np.arccos(probes[:, None])*degrees) @ coefficient
    force = pv+regular @ weight
    for m, coupling in [(1, source.two.G1), (2, source.two.C2)]:
        moment = weight @ np.cosh(m*L*alpha*y)
        force += 2*coupling*m*L*moment*np.sinh(m*L*alpha*probes)
    return force


def frozen_endpoint_period(row, modes=24):
    coupling = row["tail_coupling"]
    b = complex(*row["endpoint"])
    size = row["basis_resolution"][-1]["size"]
    # Reconstruct the linear density at the saved endpoint. No root finder.
    item = source.retained_state(b, coupling, size)
    coefficient = item["coefficient"]
    alpha = b/B_TRIANGLE
    eta = 2j*np.pi*(alpha-1)
    y, weight = represented_measure(coefficient)
    mode_data, _, _ = affine.physical_coefficient(0., modes)
    odd, affine_odd = polynomial_period(eta, modes)
    source_period = 0j
    limiting_source_coefficient = 0j
    for index, (m, c, v) in enumerate(mode_data):
        wave = np.exp(2j*np.pi*m*alpha*y)
        moment = weight @ wave
        lift_moment = weight @ (alpha*y*wave)
        source_period += (
            2*m*c*moment*affine_odd[index]
            +(2*c*moment+4j*np.pi*m*(c*lift_moment+v*moment))*odd[index]
        )
        limiting_source_coefficient += m*c*moment+1j*np.pi*m*m*(c*lift_moment+(v-c)*moment)
    resolutions = []
    for q in [256, 512]:
        probes, period_weight = period_grid(alpha, q)
        lower_period = period_weight @ lower_force_trace(alpha, coefficient, probes)
        residual = 2*np.log(np.cosh(eta/2))+source_period+(1-coupling)/coupling*lower_period
        resolutions.append({
            "endpoint_period_quadrature": q,
            "lower_mode_period": pair(lower_period),
            "actual_endpoint_condition_residual": pair(residual),
            "actual_endpoint_condition_absolute_residual": float(abs(residual)),
        })
    return {
        "tail_coupling": coupling,
        "saved_basis_size": size,
        "endpoint": pair(b),
        "period_endpoint": pair(alpha),
        "eta": pair(eta),
        "retained_modular_modes": modes,
        "complete_affine_period_truncated": pair(source_period),
        "affine_period_over_eta_squared": pair(source_period/(eta*eta)),
        "affine_quadratic_coefficient_at_current_measure": pair(limiting_source_coefficient),
        "period_resolution": resolutions,
    }


def main():
    checks = []
    for scale in [.1, .03, .01]:
        alpha = 1+(-.33+.35j)*scale
        eta = 2j*np.pi*(alpha-1)
        probes, weight = period_grid(alpha, 512)
        u = 2j*np.pi*alpha*probes
        odd, affine_odd = polynomial_period(eta, 4)
        checks.append({
            "scale": scale,
            "linear_period_error": float(abs(weight @ u-(T0+2*np.log(np.cosh(eta/2))))),
            "integer_odd_period_max_error": float(max(abs(weight @ np.sinh(m*u)-odd[m-1]) for m in range(1,5))),
            "integer_affine_period_max_error": float(max(abs(weight @ (u*np.cosh(m*u))-affine_odd[m-1]) for m in range(1,5))),
        })
    frozen = json.loads((HERE / "finite-beta-full-source-gaussian-domain.json").read_text())
    selected = [row for row in frozen["full_tail_stationary_branch"]
                if row["tail_coupling"] in [.4, .8, .9, .95]]
    records = [frozen_endpoint_period(row) for row in selected]
    output = {
        "status": "Floating-point check of a new exact identity on frozen endpoints; no new stationary solve or interval proof.",
        "period_identity_diagnostic": checks,
        "frozen_stationary_endpoint": records,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(output, indent=2)+"\n")
    print(json.dumps(output, indent=2), flush=True)


if __name__ == "__main__":
    main()
