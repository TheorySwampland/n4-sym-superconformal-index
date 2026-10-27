# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""One bounded preimage diagnostic, without a source scan or endpoint solve.

Read the accepted tau=124 polynomial. The rejected tau=122 row did not save
its polynomial, so reconstruct it once at its stored endpoint and stored
reference contour by one linear density solve. Never invoke endpoint Newton,
the earlier continuation main functions, or the force/certification runners.
Then locate the actual p-contact preimages on those positive mass curves.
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
from numpy.polynomial.chebyshev import chebder, chebval
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

BASE = Path(__file__).parent
specification = importlib.util.spec_from_file_location(
    "current62", BASE/"full-physical-common-current-continuation-62.py"
)
old = importlib.util.module_from_spec(specification)
specification.loader.exec_module(old)
A = complex(-1/17, -.1)
BETA = .1


def pair(value):
    return [float(np.real(value)), float(np.imag(value))]


class PositiveGraph:
    def __init__(self, d, curve):
        self.d, self.curve = d, curve
        self.sqrt_d = np.sqrt(d)
        self.q_derivative = chebder(curve.q)
        self.endpoint = 2j*np.arcsin(self.sqrt_d)
        self.theta_end = float(self.endpoint.imag)
        v = np.linspace(1e-6, np.pi, 1025)
        u, velocity, _ = self.at_mass(v)
        theta = u.imag[::-1]
        if np.any(np.diff(theta) <= 0) or np.any(velocity.imag >= 0):
            raise ValueError("The stored positive curve is not a monotone angular graph.")
        self.inverse_seed = CubicSpline(theta, v[::-1], extrapolate=True)

    def at_mass(self, v):
        v = np.asarray(v, dtype=float)
        u, derivative, _ = self.curve.map(v)
        density = self.curve.density(u)
        density_prime = np.sin(u)*chebval(-np.cos(u), self.q_derivative)
        second = (np.sin(v)-density_prime*derivative**2)/density
        cosine, sine = np.cos(u/2), np.sin(u/2)
        square = np.sqrt(1-self.d*cosine**2)
        position = 2j*np.arcsin(self.sqrt_d*cosine)
        first_u = -1j*self.sqrt_d*sine/square
        second_u = -1j*self.sqrt_d*(1-self.d)*cosine/(2*square**3)
        velocity = first_u*derivative
        acceleration = second_u*derivative**2+first_u*second
        return position, velocity, acceleration

    def at_angle(self, theta):
        theta = np.atleast_1d(np.asarray(theta, dtype=float))
        positive = abs(theta)
        endpoint = positive >= self.theta_end-5e-14
        safe = np.minimum(positive, self.theta_end-1e-10)
        v = np.clip(self.inverse_seed(safe), 1e-8, np.pi)
        for _ in range(5):
            position, velocity, _ = self.at_mass(v)
            step = (position.imag-safe)/velocity.imag
            v = np.clip(v-step, 1e-8, np.pi)
            if np.max(abs(step)) < 2e-13:
                break
        position, velocity, acceleration = self.at_mass(v)
        slope = velocity.real/velocity.imag
        curvature = (
            acceleration.real*velocity.imag-velocity.real*acceleration.imag
        )/velocity.imag**3
        sign = np.where(theta < 0, -1., 1.)
        position *= sign
        position[endpoint] = sign[endpoint]*self.endpoint
        curvature *= sign
        cumulative_positive = 1-(v-np.sin(v))/(2*np.pi)
        cumulative = np.where(theta < 0, 1-cumulative_positive, cumulative_positive)
        cumulative[endpoint] = np.where(theta[endpoint] < 0, 0., 1.)
        angular_density = -(1-np.cos(v))/(2*np.pi*velocity.imag)
        return {
            "position": position, "v": v, "slope": slope,
            "curvature": curvature, "mass": cumulative,
            "angular_density": angular_density,
            "angle_inverse_error": abs(position.imag-theta),
        }

    def difference(self, theta, derivative=0):
        left = self.at_angle(np.atleast_1d(theta)-BETA)
        right = self.at_angle(theta)
        if derivative == 0:
            return left["position"].real-right["position"].real+1/17
        if derivative == 1:
            return left["slope"]-right["slope"]
        return left["curvature"]-right["curvature"]


def bracket_roots(function, grid):
    values = function(grid)
    roots = []
    for j in range(len(grid)-1):
        if values[j] == 0:
            roots.append(float(grid[j]))
        elif values[j]*values[j+1] < 0:
            roots.append(float(brentq(
                lambda value: float(function(value)[0]), grid[j], grid[j+1],
                xtol=5e-15, rtol=1e-13, maxiter=50,
            )))
    if values[-1] == 0:
        roots.append(float(grid[-1]))
    unique = []
    for value in sorted(roots):
        if not unique or abs(value-unique[-1]) > 1e-10:
            unique.append(value)
    return unique


def diagnose(d, curve, tau):
    graph = PositiveGraph(d, curve)
    lo, hi = -graph.theta_end+BETA, graph.theta_end
    grid = np.linspace(lo, hi, 2049)
    center = BETA/2
    roots = bracket_roots(graph.difference, grid)
    # Endpoints themselves are separately checked; no endpoint derivative is
    # needed for this interior contact critical-point diagnostic.
    critical_grid = grid[1:-1]
    critical = bracket_roots(lambda z: graph.difference(z, 1), critical_grid)
    central = graph.at_angle(center)
    left = graph.difference(grid[grid < center-1e-8], 1)
    right = graph.difference(grid[grid > center+1e-8], 1)
    contact = []
    for theta in roots:
        upper, lower = graph.at_angle(theta), graph.at_angle(theta-BETA)
        tangent_upper = upper["slope"][0]+1j
        tangent_lower = lower["slope"][0]+1j
        angle = abs(np.angle(tangent_upper/tangent_lower))
        angle = min(angle, np.pi-angle)
        contact.append({
            "upper_angle": theta,
            "lower_angle": theta-BETA,
            "upper_logarithm": pair(upper["position"][0]),
            "lower_logarithm": pair(lower["position"][0]),
            "upper_mass": float(upper["mass"][0]),
            "lower_mass": float(lower["mass"][0]),
            "upper_positive_line_density": float(upper["angular_density"][0]/abs(tangent_upper)),
            "lower_positive_line_density": float(lower["angular_density"][0]/abs(tangent_lower)),
            "translated_tangent_angle_radian": float(angle),
            "translated_tangent_angle_degree": float(angle*180/np.pi),
            "contact_residual": float(abs(lower["position"][0]-upper["position"][0]-A)),
            "mass_parameter_v_upper": float(upper["v"][0]),
            "mass_parameter_v_lower": float(lower["v"][0]),
            "minimum_angular_distance_to_support_endpoint": float(min(
                graph.theta_end-abs(theta), graph.theta_end-abs(theta-BETA)
            )),
        })
    minimum_candidates = [lo, hi]+critical
    minimum_values = graph.difference(np.array(minimum_candidates))
    minimum_index = int(np.argmin(minimum_values))
    result = {
        "tau": tau,
        "endpoint_d": pair(d),
        "support_angular_interval": [-graph.theta_end, graph.theta_end],
        "contact_test_interval": [lo, hi],
        "central_difference": float(graph.difference(center)[0]),
        "central_first_derivative": float(graph.difference(center, 1)[0]),
        "central_second_derivative": float(graph.difference(center, 2)[0]),
        "central_graph_slope": float(central["slope"][0]),
        "central_graph_curvature": float(central["curvature"][0]),
        "central_mass": float(central["mass"][0]),
        "central_angular_density": float(central["angular_density"][0]),
        "endpoint_difference": graph.difference([lo, hi]).tolist(),
        "detected_interior_critical_angle": critical,
        "minimum_among_detected_critical_points": {
            "angle": float(minimum_candidates[minimum_index]),
            "value": float(minimum_values[minimum_index]),
        },
        "sampled_derivative_left_range": [float(np.min(left)), float(np.max(left))],
        "sampled_derivative_right_range": [float(np.min(right)), float(np.max(right))],
        "inversion_difference_symmetry_error": float(np.max(abs(
            graph.difference(grid)-graph.difference(BETA-grid)
        ))),
        "positive_curve_inverse_angle_error": float(np.max(graph.at_angle(grid)["angle_inverse_error"])),
        "contact": contact,
        "scope": "Roots refined on the actual inverse-positive-mass curve. Critical-point completeness is a finite sampled diagnostic, not an interval proof.",
    }
    if len(contact) == 2:
        mass = sorted([v["upper_mass"] for v in contact]+[v["lower_mass"] for v in contact])
        result["ordered_contact_mass"] = mass
        result["physical_panel_mass"] = [mass[0], mass[1]-mass[0], mass[2]-mass[1], mass[3]-mass[2], 1-mass[3]]
        result["contact_pairing_in_ordered_vertex"] = [[1, 3], [2, 4]]
        result["pairing_inversion_mass_error"] = float(max(abs(mass[0]+mass[3]-1), abs(mass[1]+mass[2]-1)))
        result["root_inversion_angle_error"] = abs(sum(roots)-BETA)
        offset = (roots[1]-roots[0])/2
        kappa = -float(central["curvature"][0])
        epsilon = -result["central_difference"]
        result["central_birth_normal_form"] = {
            "observed_root_offset": offset,
            "quadratic_prediction": float(np.sqrt(epsilon/kappa)) if epsilon > 0 and kappa > 0 else None,
            "leading_tangent_angle_prediction": float(2*kappa*offset/(1+central["slope"][0]**2)),
            "leading_each_bridge_mass_prediction": float(2*central["angular_density"][0]*offset),
        }
    return result


def main():
    start = time.monotonic()
    source_path = BASE/"full-physical-common-current-feedback-63.json"
    source = json.loads(source_path.read_text())
    accepted = source["accepted"][-1]
    reference = old.PositiveCurve([complex(*value) for value in accepted["coefficients"]])
    accepted_d = complex(*accepted["endpoint_d"])
    failed = source["attempted"][0]["iteration"][0]
    failed_d = complex(*failed["endpoint_d"])
    model = old.ExactCurrentCut(reference, degree=96, quadrature=256)
    # The sole density reconstruction: endpoint and reference are frozen data.
    coefficient, endpoint, _, information = model.density(failed_d, 122)
    candidate = old.PositiveCurve(coefficient)
    result = {
        "source_record": source_path.name,
        "scope": "One bounded first-contact preimage diagnostic; no source scan, endpoint Newton, force solve, or old certificate rerun.",
        "reconstruction": {
            "reason": "The saved rejected tau=122 row omitted its coefficients. One fixed-endpoint linear density reconstruction recovers that row for the new geometric observable.",
            "linear_density_solves": model.evaluations,
            "endpoint_d": pair(failed_d),
            "endpoint_residual": float(abs(endpoint)),
            "stored_endpoint_residual": failed["endpoint_residual"],
            "reference_current": information,
            "coefficients": [pair(value) for value in candidate.coefficients],
        },
        "accepted_tau124": diagnose(accepted_d, reference, 124),
        "rejected_tau122_proposal": diagnose(failed_d, candidate, 122),
        "elapsed_seconds": time.monotonic()-start,
        "new_stationary_solution_claimed": False,
        "transition_parameter_certified": False,
        "incidence_established": False,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({
        "saved": output.name,
        "elapsed_seconds": result["elapsed_seconds"],
        "accepted_contact_count": len(result["accepted_tau124"]["contact"]),
        "rejected_contact_count": len(result["rejected_tau122_proposal"]["contact"]),
        "rejected_contact_mass": result["rejected_tau122_proposal"].get("ordered_contact_mass"),
    }), flush=True)


if __name__ == "__main__":
    main()
