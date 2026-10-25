# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy"]
# ///
"""Diagnostic continuation of every particle coordinate from the GWW saddle.

This is not a saddle enclosure or a physical contour-incidence computation.
The continued physical products are used beyond the Fourier annulus.
"""

import json
from pathlib import Path

import numpy as np

THETA = 1.3
P = np.exp(-THETA / 17 - 5j * np.pi / 102)
Q = P**50
XI = 1j * np.exp(-THETA)
F1 = 1 - (1 - XI)**3 / ((1 - P) * (1 - Q))
COEFFICIENT_FLOOR = 1e-16

terms = [(P**n, 1) for n in range(1, 501)]
terms += [(Q**n, 1) for n in range(1, 11)]
for b in range(10):
    for a in range(500):
        base = P**a * Q**b
        terms += [(XI**2 * base, 3), (XI * base, -3)]
terms = [(z, n) for z, n in terms if abs(z) >= COEFFICIENT_FLOOR]
coefficient = np.array([z for z, _ in terms], dtype=complex)
multiplicity = np.array([n for _, n in terms], dtype=float)


def pair_kernel(difference, activity, need_value=False):
    difference = np.asarray(difference, dtype=complex)
    sine = np.sin(difference / 2)
    force = 1 / np.tan(difference / 2)
    second = -0.5 / sine**2
    value = np.log(4 * sine**2) if need_value else None
    x = np.exp(1j * difference)
    inverse = 1 / x
    first_force = 1j * F1 * (x - inverse)
    first_second = -F1 * (x + inverse)
    first_value = F1 * (x + inverse)
    force += (1 - activity) * first_force
    second += (1 - activity) * first_second
    if need_value:
        value += (1 - activity) * first_value
    clearance = float(np.min(np.abs(2 * sine)))
    if activity:
        for start in range(0, len(coefficient), 64):
            a = coefficient[start:start+64, None]
            weight = multiplicity[start:start+64, None]
            left, right = a * x, a * inverse
            dl, dr = 1 - left, 1 - right
            clearance = min(clearance, float(np.min(np.abs(dl))), float(np.min(np.abs(dr))))
            force += activity * np.sum(weight * 1j * (-left/dl + right/dr), axis=0)
            second += activity * np.sum(weight * (left/dl**2 + right/dr**2), axis=0)
            if need_value:
                value += activity * np.sum(weight * (np.log1p(-left) + np.log1p(-right)), axis=0)
    return force, second, value, clearance


def system(angles, activity, need_value=False):
    n = len(angles)
    row, column = np.triu_indices(n, 1)
    pair_force, pair_second, pair_value, clearance = pair_kernel(
        angles[row] - angles[column], activity, need_value
    )
    force = np.zeros(n, dtype=complex)
    np.add.at(force, row, pair_force)
    np.add.at(force, column, -pair_force)
    hessian = np.zeros((n, n), dtype=complex)
    np.add.at(hessian, (row, row), pair_second)
    np.add.at(hessian, (column, column), pair_second)
    hessian[row, column] = -pair_second
    hessian[column, row] = -pair_second
    value = np.sum(pair_value) if need_value else None
    return force, hessian, value, clearance


def solve(initial, activity):
    angles = initial.copy()
    n = len(angles)
    for iteration in range(35):
        force, hessian, _, clearance = system(angles, activity)
        residual = float(np.max(np.abs(force)) / n)
        if residual < 2e-9:
            return angles, iteration, residual, clearance
        border = np.ones((n+1, n+1), dtype=complex)
        border[:n, :n] = hessian
        border[-1, -1] = 0
        rhs = np.concatenate([-force, [-np.sum(angles)]])
        try:
            step = np.linalg.solve(border, rhs)[:n]
        except np.linalg.LinAlgError:
            return None
        accepted = False
        for shrink in range(14):
            proposal = angles + step / 2**shrink
            proposal -= np.mean(proposal)
            if np.ptp(proposal.imag) >= 1.25:
                continue
            trial_force, _, _, trial_clearance = system(proposal, activity)
            trial_residual = np.max(np.abs(trial_force)) / n
            if np.isfinite(trial_residual) and trial_clearance > 1e-9 and trial_residual < residual:
                angles = proposal
                accepted = True
                break
        if not accepted:
            return None
    return None


def describe(angles, activity, iteration, residual, clearance):
    n = len(angles)
    _, hessian, value, _ = system(angles, activity, True)
    clock = 2*np.pi*np.arange(n)/n
    _, _, clock_value, _ = system(clock, activity, True)
    eigenvalues = np.linalg.eigvals(hessian + np.ones((n,n))/n)
    nonzero = sorted(abs(eigenvalues))
    return {
        "activity": float(activity),
        "newton_iteration": iteration,
        "force_residual_divided_by_rank": residual,
        "minimum_pair_factor_clearance": clearance,
        "real_action_relative_to_clock_per_rank_squared": float((value.real-clock_value.real)/n**2),
        "complex_first_trace_divided_by_rank": [float(np.mean(np.exp(1j*angles)).real), float(np.mean(np.exp(1j*angles)).imag)],
        "imaginary_span": float(np.ptp(angles.imag)),
        "nontranslation_hessian_eigenvalue_modulus_minimum": float(min(x for x in nonzero if abs(x-1)>1e-6)),
        "angle": [[float(x.real), float(x.imag)] for x in angles],
    }


def run(n):
    g = (F1 + np.sqrt(F1**2-F1))/2
    node, _ = np.polynomial.hermite.hermgauss(n)
    angles = 2*np.arcsin(node / np.sqrt(2*n) / np.sqrt(2*g))
    first = solve(angles, 0)
    if first is None:
        return {"rank": n, "status": "first-mode Newton failed", "point": []}
    angles, iteration, residual, clearance = first
    points = [describe(angles, 0, iteration, residual, clearance)]
    activity, step = 0.0, 0.02
    while activity < 1:
        target = min(1.0, activity + step)
        trial = solve(angles, target)
        if trial is None:
            step /= 2
            if step < 2e-5:
                break
            continue
        angles, iteration, residual, clearance = trial
        activity = target
        point = describe(angles, activity, iteration, residual, clearance)
        points.append(point)
        print(n, f"t={activity:.8f}", f"ReS={point['real_action_relative_to_clock_per_rank_squared']:.8g}", f"residual={residual:.3g}", flush=True)
        if iteration <= 5:
            step = min(0.05, step * 1.25)
    return {"rank": n, "status": "physical endpoint reached" if activity == 1 else "continuation stalled", "point": points}


if __name__ == "__main__":
    output = {
        "status": "uncertified full-coordinate saddle diagnostic; no contour incidence",
        "theta": THETA,
        "coefficient_count": len(coefficient),
        "coefficient_floor": COEFFICIENT_FLOOR,
        "run": [],
    }
    destination = Path(__file__).with_suffix(".json")
    for rank in (12, 24, 48):
        output["run"].append(run(rank))
        destination.write_text(json.dumps(output, indent=2) + "\n")
    print(destination)
