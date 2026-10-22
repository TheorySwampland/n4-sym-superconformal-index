# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1"]
# ///
"""Full second-mode continuum resummation; not an interval certificate.

Run with uv run research/n4-sym-index-dressed-entropy/work/finite-beta-two-mode-resummation.py.
The original scalar kernel is retained. This is not a compact-strip model.
"""

import sys
sys.dont_write_bytecode = True

from functools import cache
from pathlib import Path
import json

import numpy as np
from scipy.integrate import simpson
from scipy.optimize import root

import finite_beta_scalar_critical_curve as scalar


G1 = scalar.SQRT_G1**2
V = scalar.P * scalar.ZETA**2
C2 = (1 - scalar.ZETA**2) * (1 - (1 - V**2)**2 / (1 - scalar.P**2)**2) / 2


def pair(value):
    return [float(np.real(value)), float(np.imag(value))]


def matrix_pairs(value):
    return [[pair(x) for x in row] for row in value]


@cache
def moment_basis(size, odd=False, quadrature=512):
    angle = np.arange(1, quadrature + 1) * np.pi / (quadrature + 1)
    degrees = 2 * np.arange(size) + int(odd)
    basis = np.sin((degrees[:, None] + 1) * angle) / np.sin(angle)
    return np.cos(angle), basis * (np.sin(angle)**2 / (quadrature + 1))


def moment(b, coefficient, mode):
    nodes, weighted = moment_basis(len(coefficient))
    return coefficient @ (weighted @ np.cos(mode * b * nodes))


def linear_response(b, size=32):
    nodes = np.cos((np.arange(size) + .5) * np.pi / (2 * size))
    force = scalar.force_matrix(b, nodes, size, 8 * size)
    operator = np.column_stack((-force[:, 1:], 2 * np.sin(b * nodes)))
    solution = np.linalg.solve(
        operator, np.column_stack((2 * force[:, 0], -4 * np.sin(2 * b * nodes)))
    )
    baseline = np.r_[2 + 0j, solution[:-1, 0]]
    response = np.r_[0j, solution[:-1, 1]]
    return {
        "c0": solution[-1, 0],
        "cd": solution[-1, 1],
        "baseline": baseline,
        "response": response,
        "m0": np.array([moment(b, baseline, m) for m in [1, 2]]),
        "md": np.array([moment(b, response, m) for m in [1, 2]]),
        "condition": float(np.linalg.cond(operator)),
    }


def state(b, coupling, size=32):
    response = linear_response(b, size)
    denominator = 1 - coupling * C2 * response["md"][1]
    d = coupling * C2 * response["m0"][1] / denominator
    coefficient = response["baseline"] + d * response["response"]
    c = response["c0"] + d * response["cd"]
    moments = response["m0"] + d * response["md"]
    return {
        "b": b, "c": c, "d": d, "coefficient": coefficient,
        "moment": moments, "denominator": denominator, "response": response,
    }


def stationary(coupling, guess, size=32):
    def residual(vector):
        item = state(complex(*vector), coupling, size)
        value = item["c"] - G1 * item["moment"][0]
        return [value.real, value.imag]

    answer = root(residual, [guess.real, guess.imag], tol=1e-10)
    item = state(complex(*answer.x), coupling, size)
    error = abs(item["c"] - G1 * item["moment"][0])
    if error > 1e-9:
        raise RuntimeError(f"Signed endpoint solve failed: {answer.message}; {error=}")
    item["endpoint_residual"] = float(error)
    return item


def force_residual(item):
    b, c, d, coefficient = (item[k] for k in ["b", "c", "d", "coefficient"])
    nodes = np.cos((np.arange(257) + .231) * np.pi / (2 * 257))
    actual = scalar.force_matrix(b, nodes, len(coefficient), 16 * len(coefficient)) @ coefficient
    target = 2 * c * np.sin(b * nodes) + 4 * d * np.sin(2 * b * nodes)
    return float(np.max(abs(actual - target)) / max(1., np.max(abs(target))))


def real_stationary_action(item, quadrature=128):
    c, d, b, coefficient = (item[k] for k in ["c", "d", "b", "coefficient"])
    return scalar.real_action(c, b, coefficient, quadrature) - (c*c/G1).real + (d*item["moment"][1]).real


def fixed_external_state(b, d, size=48):
    response = linear_response(b, size)
    return (
        response["c0"] + d * response["cd"],
        response["m0"] + d * response["md"],
        response,
    )


def hessian(item, coupling, size=48, step=1e-5):
    b, d = item["b"], item["d"]
    c, moments, response = fixed_external_state(b, d, size)
    cp, mp, _ = fixed_external_state(b + step, d, size)
    cm, mm, _ = fixed_external_state(b - step, d, size)
    cb = (cp - cm) / (2 * step)
    mb = (mp - mm) / (2 * step)
    even = np.column_stack((mb/cb, response["md"] - mb*response["cd"]/cb))

    nodes = np.cos((np.arange(size) + .5) * np.pi / (2 * size))
    quadrature = 8 * size
    angle = np.arange(1, quadrature + 1) * np.pi / (quadrature + 1)
    y = np.cos(angle)
    weight = np.sin(angle)**2 / (quadrature + 1)
    degrees = 2 * np.arange(size - 1) + 1
    basis = np.sin((degrees[:, None] + 1) * angle) / np.sin(angle)
    difference = b * (nodes[:, None] - y)
    regular = scalar.regular_cot(difference)
    regular -= .5 / np.tan((difference + scalar.ALPHA) / 2)
    regular -= .5 / np.tan((difference - scalar.ALPHA) / 2)
    odd_force = 2/b * np.cos(np.arccos(nodes[:, None]) * (degrees + 1))
    odd_force += regular @ (basis * weight).T
    shift = 2*c*np.cos(b*nodes) + 8*d*np.cos(2*b*nodes)
    response_odd = np.linalg.solve(
        np.column_stack((odd_force, -shift)),
        np.column_stack((-2*np.cos(b*nodes), -4*np.cos(2*b*nodes))),
    )
    odd = []
    for mode in [1, 2]:
        vector = (basis * weight) @ np.sin(mode*b*y)
        odd.append(vector @ response_odd[:-1] + mode*moments[mode-1]*response_odd[-1])
    odd = np.array(odd)
    couplings = np.diag([G1, coupling*C2])
    even_jacobian = np.eye(2) - couplings @ even
    odd_jacobian = np.eye(2) - couplings @ odd
    output = {
        "even_response": matrix_pairs(even),
        "even_reciprocity_residual": float(abs(even[0, 1] - even[1, 0])),
        "even_stationary_jacobian": matrix_pairs(even_jacobian),
        "even_stationary_determinant": pair(np.linalg.det(even_jacobian)),
        "odd_response": matrix_pairs(odd),
        "odd_reciprocity_residual": float(abs(odd[0, 1] - odd[1, 0])),
        "odd_rotation_null_residual": float(np.linalg.norm(odd_jacobian @ np.array([c, 2*d]))),
        "endpoint_derivative_step": step,
    }
    if coupling:
        output["even_HS_hessian"] = matrix_pairs(2*even - 2*np.diag([1/G1, 1/(coupling*C2)]))
        output["relative_phase_HS_curvature"] = pair(2*odd[1, 1] - 2/(coupling*C2))
    else:
        denominator = 1 - G1*even[0, 0]
        y = c*c/G1
        output["scalar_moment_derivative"] = pair(even[0, 0])
        output["scalar_D1"] = pair(denominator)
        output["scalar_source_order_variance"] = pair(y*(1+G1*even[0, 0])/denominator)
    return output


def saved_state(item, coupling, quadrature=128):
    return {
        "coupling": float(coupling),
        "endpoint": pair(item["b"]),
        "first_field": pair(item["c"]),
        "second_field": pair(item["d"]),
        "first_moment": pair(item["moment"][0]),
        "second_moment": pair(item["moment"][1]),
        "rank_one_denominator": pair(item["denominator"]),
        "endpoint_condition_number": item["response"]["condition"],
        "endpoint_residual": item["endpoint_residual"],
        "stationary_real_action": real_stationary_action(item, quadrature),
        "action_coupling_derivative": pair(C2*item["moment"][1]**2),
    }


def main():
    grid = np.linspace(0, 1, 21)
    branch = []
    guess = .753091106078534 - .288616257870192j
    states = []
    for coupling in grid:
        item = stationary(coupling, guess)
        guess = item["b"]
        states.append(item)
        branch.append(saved_state(item, coupling))

    final = states[-1]
    resolution = []
    for size in [24, 32, 48]:
        item = stationary(1., final["b"], size)
        resolution.append({
            "size": size,
            "endpoint": pair(item["b"]),
            "endpoint_distance_from_size_32": float(abs(item["b"] - final["b"])),
            "independent_force_residual": force_residual(item),
            "rank_one_denominator": pair(item["denominator"]),
        })
        if size == 48:
            final48 = item

    curve, curve_diagnostic = scalar.critical_curve(final48["b"], final48["coefficient"], count=180)
    if final48["b"].real > scalar.ALPHA/2:
        curve_diagnostic["fifth_shift_radial_jump"] = float(
            2*np.interp(scalar.ALPHA/2, curve.real, -curve.imag)
        )
    action_resolution = [
        {"quadrature": q, "real_action": real_stationary_action(final48, q)}
        for q in [128, 256, 512]
    ]
    envelope = simpson([complex(*v["action_coupling_derivative"]) for v in branch], x=grid)
    output = {
        "status": "continuum floating-point calculation, not interval certification",
        "kernel": "canonical scalar Cauchy kernel; not a compact strip",
        "first_physical_coupling": pair(G1),
        "second_physical_coupling": pair(C2),
        "branch": branch,
        "sampled_min_rank_one_denominator": min(abs(item["denominator"]) for item in states),
        "sampled_max_feedback_modulus": max(abs(1-item["denominator"]) for item in states),
        "endpoint_resolution": resolution,
        "final_action_resolution": action_resolution,
        "integrated_action_shift_simpson": pair(envelope),
        "direct_real_action_shift": branch[-1]["stationary_real_action"] - branch[0]["stationary_real_action"],
        "final_curve_diagnostic": curve_diagnostic,
        "scalar_endpoint_hessian": hessian(states[0], 0),
        "two_mode_endpoint_hessian": hessian(final48, 1),
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({
        "file": destination.name,
        "final_action": action_resolution[-1]["real_action"],
        "minimum_sampled_denominator": output["sampled_min_rank_one_denominator"],
        "maximum_sampled_feedback": output["sampled_max_feedback_modulus"],
    }), flush=True)


if __name__ == "__main__":
    main()
