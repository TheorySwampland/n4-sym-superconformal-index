# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Bounded five-panel positive-current construction at the first vector contact.

The actual measure is parametrized with positive beta weights. Cubic contact
geometry, equal positive contact amplitude, reciprocal p incidence, and the
physical vector residue one are built into the unknown contour. The original
full bath is retained. No finite root is a proof of a continuum saddle.
"""

import json
import math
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
from numpy.polynomial import Polynomial, Legendre
from numpy.polynomial.legendre import leggauss
from scipy.optimize import least_squares

BASE = Path(__file__).parent
R = Polynomial([0, 1])
S = Polynomial([1, -1])
A_LOG = complex(-1 / 17, -.1)
P = np.exp(A_LOG)
X = np.exp(-1 + 1.7j)
Q = X**3 / P
M = np.arange(1, 97)
G = (
    3 * (X**M - X**(2*M)) / ((1-P**M)*(1-Q**M))
    - Q**M / (1-Q**M) - P**(9*M)/(1-P**M)
)


def pair(z):
    return [float(np.real(z)), float(np.imag(z))]


def bernstein(coefficient):
    n = len(coefficient) - 1
    answer = Polynomial([0j])
    for j, value in enumerate(coefficient):
        answer += value * math.comb(n, j) * R**j * S**(n-j)
    return answer


def contact_panel(left, right, vl, vr):
    return bernstein([left, left, left, left+vl/35, right-vr/35, right, right, right])


def legendre_in_r(order):
    return Legendre.basis(order).convert(kind=Polynomial)(2*R-1)


class FivePanel:
    def __init__(self, tau=122., quadrature=48, shape_count=4):
        self.tau = tau
        self.quadrature = quadrature
        self.shape_count = shape_count
        node, weight = leggauss(quadrature)
        self.s, self.weight = (node+1)/2, weight/2
        self.basis_middle = [256*R**4*S**4*legendre_in_r(2*j+1) for j in range(shape_count)]
        self.basis_bridge = [256*R**4*S**4*legendre_in_r(j) for j in range(shape_count)]
        self.basis_outer = [729/16*R**4*S**2*legendre_in_r(j) for j in range(shape_count)]
        self.contact_weight = 140*R**3*S**3
        self.outer_weight = 60*R**3*S**2
        # Four midpoint-half probes, five bridge probes, five outer probes,
        # and two exact contact probes: 16 complex equations / 32 real unknowns.
        nc = [4, 5, 5]
        self.outer_r = []
        self.outer_label = []
        for label, count in enumerate(nc):
            v, _ = leggauss(count)
            v = (v+1)/2
            if label == 0:
                v = (v+1)/2
            self.outer_r.extend(v)
            self.outer_label.extend([label]*count)
        self.outer_r = np.array(self.outer_r)
        self.outer_label = np.array(self.outer_label)
        self.evaluations = 0
        self.started = time.monotonic()
        self.best = None

    def unpack(self, value):
        c = .01*complex(value[0], value[1])
        endpoint = .1*complex(value[2], value[3])
        tangent = np.exp(1j*value[4])
        amplitude = 30*np.exp(value[5])
        logits = np.array([value[6], value[7], 0.])
        soft = np.exp(logits-np.max(logits))
        soft /= np.sum(soft)
        mass = np.array([soft[0], soft[1]/2, soft[2]/2])
        z1, z2 = -A_LOG/2-c, -A_LOG/2+c
        vm = tangent*(140*mass[0]/(3*amplitude))**.75
        vb1 = tangent*(140*mass[1]/(3*amplitude))**.75
        vb2 = 1j*vb1
        vo = 1j*tangent*(20*mass[2]/amplitude)**.75
        middle = contact_panel(-z1, z1, vm, vm)
        bridge = contact_panel(z1, z2, vb1, vb2)
        outer = bernstein([z2, z2, z2, z2+vo/10, endpoint, endpoint])
        free = value[8:].reshape(3, self.shape_count, 2)
        panels = [middle, bridge, outer]
        for k, basis in enumerate([self.basis_middle, self.basis_bridge, self.basis_outer]):
            for j, term in enumerate(basis):
                panels[k] += .02*complex(*free[k, j])*term
        weights = [mass[0]*self.contact_weight, mass[1]*self.contact_weight, mass[2]*self.outer_weight]
        return panels, weights, {
            "c": pair(c), "upper_contact": [pair(z1), pair(z2)],
            "endpoint": pair(endpoint), "tangent_angle": float(value[4]),
            "contact_amplitude": float(amplitude), "independent_panel_mass": mass.tolist(),
            "total_mass": float(mass[0]+2*mass[1]+2*mass[2]),
        }

    @staticmethod
    def meromorphic_kernel(difference):
        value = 1/np.tanh(difference/2)
        for n in range(1, 9):
            value += 1/np.expm1(n*A_LOG+difference)-1/np.expm1(n*A_LOG-difference)
        return value

    def evaluate(self, value, extra=False):
        panels, weights, geometry = self.unpack(value)
        nodes = [panel(self.s) for panel in panels]
        mass = [self.weight*w(self.s) for w in weights]
        full_nodes = np.concatenate([nodes[0], nodes[1], nodes[2], -nodes[1], -nodes[2]])
        full_mass = np.concatenate([mass[0], mass[1], mass[2], mass[1], mass[2]])
        outer = np.array([panels[label](r) for label, r in zip(self.outer_label, self.outer_r)])
        contact = np.array([complex(*v) for v in geometry["upper_contact"]])
        outer = np.concatenate([outer, contact])
        diff = outer[:, None]-full_nodes[None, :]
        finite = self.meromorphic_kernel(diff)@full_mass
        for index, (label, r) in enumerate(zip(self.outer_label, self.outer_r)):
            coefficient = 2*weights[label](r)/panels[label].deriv()(r)
            finite[index] += coefficient*(
                np.log(r/(1-r))-np.sum(self.weight/(r-self.s))
            )
        moments = np.cosh(M[:, None]*full_nodes[None, :])@full_mass
        source = G.copy()
        source[0] += self.tau
        force = finite+2*np.sinh(outer[:, None]*M[None, :])@(source*moments)
        if extra:
            radius = float(np.exp(np.max(abs(full_nodes.real))))
            geometry.update({
                "mass_quadrature_error": float(abs(np.sum(full_mass)-1)),
                "sampled_unfolded_radius": radius,
                "chiral_ratio": float(abs(X)*radius**2),
                "far_vector_ratio": float(abs(P)**9*radius**2),
                "minimum_pair_denominator": float(min(
                    np.min(abs(np.expm1(n*A_LOG+diff))) for n in range(1, 9)
                )),
                "force_max": float(np.max(abs(force))),
                "force_rms": float(np.sqrt(np.mean(abs(force)**2))),
            })
            return force, geometry
        return force

    def residual(self, value):
        if time.monotonic()-self.started > 110:
            raise TimeoutError("110-second single-thread construction budget reached.")
        self.evaluations += 1
        try:
            force = self.evaluate(value)
            residual = np.concatenate([force.real, force.imag])/30
            cost = float(np.linalg.norm(residual))
            if self.best is None or cost < self.best[0]:
                self.best = (cost, value.copy())
                if self.evaluations % 25 == 1 or cost < .01:
                    print(json.dumps({"evaluation": self.evaluations, "residual_norm": cost}), flush=True)
            return residual
        except (FloatingPointError, ValueError):
            return np.full(32, 1e5)


def main():
    start = time.monotonic()
    model = FivePanel()
    source_path = BASE/"full-physical-common-current-feedback-63.json"
    previous = json.loads(source_path.read_text())["accepted"][-1]
    d = complex(*previous["endpoint_d"])
    endpoint = 2j*np.arcsin(np.sqrt(d))
    initial = np.zeros(32)
    initial[:8] = [.3, .7, endpoint.real/.1, endpoint.imag/.1, .175, 0, np.log(.5/.42), np.log(.08/.42)]
    lower = np.concatenate(([-3, .015, -2, .5, -.15, -3, -7, -7], np.full(24, -5)))
    upper = np.concatenate(([3, 4, 2, 3, 1.2, 5, 7, 7], np.full(24, 5)))
    initial_force, initial_geometry = model.evaluate(initial, extra=True)
    message = ""
    solution = None
    try:
        solution = least_squares(
            model.residual, initial, bounds=(lower, upper),
            xtol=2e-10, ftol=2e-10, gtol=2e-10,
            max_nfev=160, x_scale="jac", diff_step=2e-6,
        )
        best = solution.x
        message = str(solution.message)
    except TimeoutError as error:
        best = model.best[1] if model.best is not None else initial
        message = str(error)
    force, geometry = model.evaluate(best, extra=True)
    high = FivePanel(quadrature=96)
    high_force, high_geometry = high.evaluate(best, extra=True)
    result = {
        "scope": "New five-panel positive-current cubic contact construction, floating-point discovery only.",
        "tau": 122,
        "physical_tau_zero_reached": False,
        "source_record": source_path.name,
        "source_tau": previous["tau"],
        "physical_vector_strength": 1,
        "close_vector_factors": 8,
        "all_far_vector_factors_summed_geometrically": True,
        "analytic_source_orders": 96,
        "topology": "Five panels, inversion-paired transverse p contacts, common positive amplitude and perpendicular translated tangents.",
        "initial": initial_geometry,
        "parameter": best.tolist(),
        "final": geometry,
        "doubled_quadrature": high_geometry,
        "quadrature_change_max": float(np.max(abs(force-high_force))),
        "solver_message": message,
        "evaluations": model.evaluations,
        "elapsed_seconds": time.monotonic()-start,
        "resolved_positive_current_solution": bool(
            np.max(abs(high_force)) < 2e-5
            and np.max(abs(force-high_force)) < 2e-5
            and high_geometry["chiral_ratio"] < .9
            and high_geometry["far_vector_ratio"] < .9
        ),
        "incidence_established": False,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({
        "saved": output.name, "force": geometry["force_max"],
        "quadrature_change": result["quadrature_change_max"],
        "elapsed_seconds": result["elapsed_seconds"],
        "resolved": result["resolved_positive_current_solution"],
    }), flush=True)


if __name__ == "__main__":
    main()
