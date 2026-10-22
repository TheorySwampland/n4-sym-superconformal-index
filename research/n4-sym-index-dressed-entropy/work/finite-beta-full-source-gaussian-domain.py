# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1"]
# ///
"""Full-source domain and product-retained response; floating-point evidence."""

import sys
sys.dont_write_bytecode = True

from pathlib import Path
import importlib.util
import json

import numpy as np
from scipy.optimize import brentq, root
from scipy.special import jv

import finite_beta_scalar_critical_curve as scalar
import finite_beta_full_source_critical_core as full

HERE = Path(__file__).parent
SPEC = importlib.util.spec_from_file_location("two_mode", HERE / "finite-beta-two-mode-resummation.py")
two = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(two)


def pair(z):
    return [float(np.real(z)), float(np.imag(z))]


def moment(b, coefficient, mode):
    z = mode * b
    degrees = 2 * np.arange(len(coefficient))
    return np.sum(coefficient * (degrees + 1) * (-1.)**(degrees // 2) * jv(degrees + 1, z) / z)


def physical_coefficient(mode):
    if mode % 5 == 0:
        return 0j
    phase = scalar.ZETA**(mode % 5)
    pm = scalar.P**mode
    vm = pm * phase**2
    return (1 - phase) * (vm - pm) * (2 - vm - pm) / ((1 - pm)**2 * mode)


def source_response(b, coefficient, quadrature):
    angle = np.arange(1, quadrature + 1) * np.pi / (quadrature + 1)
    x = np.cos(angle)
    basis = np.sin((2*np.arange(len(coefficient))[:, None] + 1)*angle) / np.sin(angle)
    weights = (coefficient @ basis) * np.sin(angle)**2 / (quadrature + 1)
    difference = b * (x[:, None] - x[None, :])
    kernel = .5 * (full.regular_source(1j*difference) + full.regular_source(-1j*difference))
    kernel -= two.G1*np.cos(difference) + two.C2*np.cos(2*difference)
    return weights @ kernel @ weights


def logarithm_domain(b):
    # A principal logarithm can cross its cut only when Q*p**k*exp(i*b*s)
    # is real and at least one, with -2 <= s <= 2. All k >= 2 are in the
    # unit disk by the saved strict modulus bound.
    crossing_radii = []
    for base in full.BASE:
        for k in [0, 1]:
            value = base*scalar.P**k
            for winding in range(-2, 3):
                s = (2*np.pi*winding-np.angle(value))/b.real
                if -2 <= s <= 2:
                    crossing_radii.append(float(abs(value)*np.exp(-b.imag*s)))
    return {"largest_radius_at_positive_real_crossing": max(crossing_radii),
            "modulus_bound_for_every_k_at_least_2": float(max(abs(full.BASE))*abs(scalar.P)**2*np.exp(-2*b.imag))}


def retained_force(b, x, size, quadrature, coupling):
    _, y, weight, basis = full.collocation(size, quadrature)
    difference = b * (x[:, None] - y[None, :])
    scalar_matrix = scalar.force_matrix(b, x, size, quadrature)
    mode_two = (-4*two.C2*np.sin(2*difference)) @ (basis*weight).T
    if coupling == 0:
        return scalar_matrix + mode_two
    return (1-coupling)*(scalar_matrix + mode_two) + coupling*full.force_matrix(b, x, size, quadrature)


def retained_state(b, coupling, size):
    x, _, _, _ = full.collocation(size, 8*size)
    matrix = retained_force(b, x, size, 8*size, coupling)
    linear = np.column_stack((-matrix[:, 1:], 2*np.sin(b*x)))
    solution = np.linalg.solve(linear, 2*matrix[:, 0])
    coefficient = np.r_[2+0j, solution[:-1]]
    return {"b": b, "c": solution[-1], "coefficient": coefficient,
            "condition": float(np.linalg.cond(linear))}


def retained_stationary(coupling, guess, size=32):
    def residual(vector):
        item = retained_state(complex(*vector), coupling, size)
        value = item["c"] - two.G1*moment(item["b"], item["coefficient"], 1)
        return [value.real, value.imag]
    answer = root(residual, [guess.real, guess.imag], tol=1e-10)
    item = retained_state(complex(*answer.x), coupling, size)
    item["endpoint_residual"] = float(np.linalg.norm(residual(answer.x)))
    x = np.cos((np.arange(127)+.231)*np.pi/(2*127))
    actual = retained_force(item["b"], x, size, 16*size, coupling) @ item["coefficient"]
    target = 2*item["c"]*np.sin(item["b"]*x)
    item["force_residual"] = float(np.max(abs(actual-target))/max(1., np.max(abs(target))))
    return item


def main():
    final = two.stationary(1., .7146080744-.5131321507j, 48)
    b, coefficient = final["b"], final["coefficient"]
    edge = np.dot(coefficient, 2*np.arange(len(coefficient))+1)
    leading = edge/(np.sqrt(2*np.pi)*(1j*b)**1.5)
    crossing = brentq(lambda t: -2*two.stationary(t, .74-.41j)["b"].imag-scalar.BETA, .5, 1., xtol=1e-12)
    crossing_state = two.stationary(crossing, .74-.41j, 48)
    asymptotic = []
    for m in [41, 81, 161, 321, 481]:
        mm = moment(b, coefficient, m)
        asymptotic.append({"mode": m, "scaled_moment_ratio": pair(mm*np.exp(-1j*m*b)*m**1.5/leading),
                           "log_absolute_source_action_term": float(np.log(abs(physical_coefficient(m)))+2*np.log(abs(mm)))})
    partial = []
    running = 0j
    for m in range(3, 402):
        running += physical_coefficient(m)*moment(b, coefficient, m)**2
        if m in [11, 21, 41, 81, 161, 321, 401]:
            partial.append({"cutoff": m, "bare_tail_action_sum": pair(running)})
    response = [{"quadrature": q, "product_retained_tail_derivative": pair(source_response(b, coefficient, q))}
                for q in [64, 128, 256]]
    branch = []
    guess = b
    for coupling in [0., .025, .05, .1, .2, .4, .6, .8, .9, .95, .975, .99]:
        resolution = []
        for size in [32, 48, 64, 96]:
            item = retained_stationary(coupling, guess, size)
            guess = item["b"]
            resolution.append({"size": size, "endpoint": pair(guess),
                               "force_residual": item["force_residual"]})
            if item["force_residual"] < 1e-9:
                break
        guess = item["b"]
        m1, m2 = [moment(guess, item["coefficient"], m) for m in [1, 2]]
        tail = source_response(guess, item["coefficient"], 128)
        real_action = scalar.real_action(item["c"], guess, item["coefficient"], 128)
        real_action -= (item["c"]**2/two.G1).real
        real_action += (two.C2*m2*m2 + coupling*tail).real
        record = {"tail_coupling": coupling, "endpoint": pair(guess), "first_field": pair(item["c"]),
                  "first_moment": pair(m1), "second_moment": pair(m2), "condition_number": item["condition"],
                  "endpoint_residual": item["endpoint_residual"], "independent_force_residual": item["force_residual"],
                  "product_retained_tail_derivative": pair(tail), "candidate_real_action": float(real_action),
                  "product_logarithm_domain": logarithm_domain(guess),
                  "basis_resolution": resolution,
                  "accepted_as_resolved_numerical_branch": bool(item["force_residual"] < 1e-9 and item["endpoint_residual"] < 1e-8)}
        branch.append(record)
        print(json.dumps(record), flush=True)
        if not record["accepted_as_resolved_numerical_branch"]:
            record["candidate_real_action"] = None
            break
    result = {"status": "Floating-point continuum diagnostic; no interval or saddle-participation theorem.",
              "two_mode_endpoint": pair(b), "edge_polynomial": pair(edge), "moment_leading_coefficient": pair(leading),
              "moment_action_growth_exponent": float(-2*b.imag-scalar.BETA),
              "bare_abel_radius": float(np.exp(scalar.BETA+2*b.imag)),
              "product_logarithm_domain": logarithm_domain(b),
              "two_mode_admissibility_crossing": {"coupling": float(crossing), "endpoint": pair(crossing_state["b"])},
              "moment_asymptotic": asymptotic, "bare_tail_partial_sum": partial, "product_retained_response": response,
              "auxiliary_product_tail_bound": full.product_tail(float(-2*b.imag)),
              "represented_measure_variation_bound": float(.5*np.dot(abs(coefficient), 2*np.arange(len(coefficient))+1)),
              "full_tail_stationary_branch": branch}
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"file": destination.name, "gaussian_domain_crossing": crossing,
                      "two_mode_abel_radius": result["bare_abel_radius"], "tail_response": response[-1]}), flush=True)


if __name__ == "__main__":
    main()
