# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Final bounded cubic-panel solve using one exact rational Cauchy current.

For polynomial U(r) and positive beta weight w(r), integral w/(Z-U) is
evaluated by polynomial division and root residues. Its logarithms follow
the same real mass-parameter interval for every shifted probe. Known cubic
endpoint factors cancel before the root solve; the Haar self root uses PV.
"""

import importlib.util
import json
import os
import sys
import time
from pathlib import Path

for variable in (
    "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS",
):
    os.environ[variable] = "1"
sys.dont_write_bytecode = True

import numpy as np
from numpy.polynomial import Polynomial
from numpy.polynomial.legendre import leggauss
from scipy.optimize import least_squares

BASE = Path(__file__).parent
specification = importlib.util.spec_from_file_location(
    "panel63", BASE/"full-physical-positive-cubic-panel-63.py"
)
raw = importlib.util.module_from_spec(specification)
specification.loader.exec_module(raw)


def expm1_remainder(z):
    result = np.empty(z.shape, dtype=complex)
    small = abs(z) < .01
    v = z[small]
    result[small] = -.5+v/12-v**3/720+v**5/30240-v**7/1209600
    v = z[~small]
    result[~small] = 1/np.expm1(v)-1/v
    return result


def haar_remainder(z):
    result = np.empty(z.shape, dtype=complex)
    small = abs(z) < .01
    v = z[small]
    result[small] = v/6-v**3/360+v**5/15120-v**7/604800
    v = z[~small]
    result[~small] = 1/np.tanh(v/2)-2/v
    return result


class PolynomialCauchy:
    def __init__(self, geometry, weight, endpoint, order):
        half = Polynomial([.5, .5])
        self.geometry = geometry(half)
        self.weight = .5*weight(half)
        self.endpoint = endpoint
        self.order = order

    def __call__(self, target, self_r=None):
        denominator = Polynomial([target])-self.geometry
        numerator = self.weight
        for side, point in enumerate(self.endpoint):
            if abs(target-point) < 2e-11:
                factor = Polynomial([1., 1.]) if side == 0 else Polynomial([1., -1.])
                denominator = divmod(denominator, factor**self.order[side])[0]
                numerator = divmod(numerator, factor**self.order[side])[0]
        scale = max(1., np.max(abs(denominator.coef)))
        denominator = denominator.trim(2e-13*scale)
        quotient, remainder = divmod(numerator, denominator)
        integral = quotient.integ()
        value = integral(1)-integral(-1)
        roots = denominator.roots()
        derivative = denominator.deriv()
        special = None
        self_t = None
        if self_r is not None:
            self_t = 2*self_r-1
            special = int(np.argmin(abs(roots-self_t)))
            roots[special] = self_t
        for j, z in enumerate(roots):
            residue = remainder(z)/derivative(z)
            if j == special:
                log_difference = np.log((1-self_t)/(1+self_t))
            else:
                log_difference = np.log(complex(1-z))-np.log(complex(-1-z))
            value += residue*log_difference
        return value


class CauchyFivePanel(raw.FivePanel):
    def evaluate(self, value, extra=False):
        panels, weights, geometry = self.unpack(value)
        z1, z2 = [complex(*v) for v in geometry["upper_contact"]]
        endpoint = complex(*geometry["endpoint"])
        full_panels = panels+[-panels[1], -panels[2]]
        full_weights = weights+[weights[1], weights[2]]
        end = [(-z1, z1), (z1, z2), (z2, endpoint), (-z1, -z2), (-z2, -endpoint)]
        order = [(3, 3), (3, 3), (3, 2), (3, 3), (3, 2)]
        cauchy = [PolynomialCauchy(p, w, e, o) for p, w, e, o in zip(full_panels, full_weights, end, order)]
        inner = np.concatenate([p(self.s) for p in full_panels])
        mass = np.concatenate([self.weight*w(self.s) for w in full_weights])
        outer = np.array([panels[label](r) for label, r in zip(self.outer_label, self.outer_r)])
        outer = np.concatenate([outer, [z1, z2]])
        diff = outer[:, None]-inner[None, :]
        regular = haar_remainder(diff)
        for n in range(1, 3):
            regular += expm1_remainder(n*raw.A_LOG+diff)-expm1_remainder(n*raw.A_LOG-diff)
        for n in range(3, 9):
            regular += 1/np.expm1(n*raw.A_LOG+diff)-1/np.expm1(n*raw.A_LOG-diff)
        force = regular@mass
        for i, probe in enumerate(outer):
            for j, transform in enumerate(cauchy):
                self_r = None
                if i < len(self.outer_r) and j == self.outer_label[i]:
                    self_r = self.outer_r[i]
                force[i] += 2*transform(probe, self_r)
                for n in range(1, 3):
                    force[i] += transform(probe-n*raw.A_LOG)+transform(probe+n*raw.A_LOG)
        moment = np.cosh(raw.M[:, None]*inner[None, :])@mass
        source = raw.G.copy()
        source[0] += self.tau
        force += 2*np.sinh(outer[:, None]*raw.M[None, :])@(source*moment)
        if extra:
            radius = float(np.exp(np.max(abs(inner.real))))
            geometry.update({
                "mass_quadrature_error": float(abs(np.sum(mass)-1)),
                "sampled_unfolded_radius": radius,
                "chiral_ratio": float(abs(raw.X)*radius**2),
                "far_vector_ratio": float(abs(raw.P)**9*radius**2),
                "force_max": float(np.max(abs(force))),
                "force_rms": float(np.sqrt(np.mean(abs(force)**2))),
            })
            return force, geometry
        return force


def dense_grid(model):
    model.outer_r = np.concatenate([
        .5+.5*(np.arange(12)+.37)/12,
        (np.arange(12)+.37)/12,
        (np.arange(12)+.37)/12,
    ])
    model.outer_label = np.repeat(np.arange(3), 12)


def main():
    start = time.monotonic()
    source_path = BASE/"full-physical-positive-cubic-panel-63.json"
    source = json.loads(source_path.read_text())
    model = CauchyFivePanel(quadrature=32)
    initial = np.array(source["parameter"])
    initial_force, initial_geometry = model.evaluate(initial, extra=True)
    lower = np.concatenate(([-3, .015, -2, .5, -.15, -3, -7, -7], np.full(24, -5)))
    upper = np.concatenate(([3, 4, 2, 3, 1.2, 5, 7, 7], np.full(24, 5)))
    model.started = time.monotonic()
    try:
        solution = least_squares(
            model.residual, initial, bounds=(lower, upper),
            xtol=2e-9, ftol=2e-9, gtol=2e-9,
            max_nfev=180, x_scale="jac", diff_step=3e-5,
        )
        best, message = solution.x, str(solution.message)
    except TimeoutError as error:
        best = model.best[1] if model.best is not None else initial
        message = str(error)
    force, geometry = model.evaluate(best, extra=True)
    high = CauchyFivePanel(quadrature=64)
    high_force, high_geometry = high.evaluate(best, extra=True)
    dense_grid(high)
    dense_force, dense_geometry = high.evaluate(best, extra=True)
    result = {
        "scope": "Finite bounded positive five-panel construction with one exact polynomial-parameter Cauchy current; floating-point discovery, not an existence certificate.",
        "tau": model.tau,
        "source_record": source_path.name,
        "physical_vector_strength": 1,
        "exact_logarithmic_vector_pole_pairs": 2,
        "remaining_close_vector_factors": 6,
        "all_far_vector_factors_summed_geometrically": True,
        "analytic_source_orders": 96,
        "initial": initial_geometry,
        "parameter": best.tolist(),
        "final": geometry,
        "doubled_regular_quadrature": high_geometry,
        "regular_quadrature_change_max": float(np.max(abs(force-high_force))),
        "independent_dense_force": dense_geometry,
        "solver_message": message,
        "evaluations": model.evaluations,
        "elapsed_seconds": time.monotonic()-start,
        "collocation_force_resolved": bool(
            np.max(abs(high_force)) < 2e-5
            and np.max(abs(force-high_force)) < 2e-5
        ),
        "dense_force_resolved": bool(np.max(abs(dense_force)) < 2e-5),
        "positive_current_solution_established": False,
        "physical_tau_zero_reached": False,
        "incidence_established": False,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({
        "saved": output.name, "force": geometry["force_max"],
        "dense_force": dense_geometry["force_max"],
        "quadrature_change": result["regular_quadrature_change_max"],
        "elapsed_seconds": result["elapsed_seconds"],
    }), flush=True)


if __name__ == "__main__":
    main()
