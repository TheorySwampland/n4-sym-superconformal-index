# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4"]
# ///
"""Complete physical Newton solve from one joined four-/five-site array.

This produces a candidate for a separate rigorous finite-rank certificate;
accepted floating iterations are not themselves an existence proof.
"""

import json
from pathlib import Path

import numpy as np

from finite_beta_triangular_stationary import evaluator


def initial_array():
    rank = 40
    a = 2 * np.arctan(3) / np.pi
    h = np.log(5) / np.pi
    q4 = np.array([a - 1j*h, 2-a + 1j*h, 2+a + 1j*h, 4-a - 1j*h])
    c4 = np.array([1, 0, 0, 1])
    a5 = np.sqrt(52) / 7
    roots = np.r_[
        np.roots([1, a5, 1]),
        np.roots([1, -3.5*a5, 7, -1029*a5/26]),
    ]
    q5 = 5 * np.log(roots.astype(complex)) / (2j*np.pi)
    q5.real[:] %= 5
    order = np.argsort(q5.real)
    q5 = q5[order]
    q5 -= 1j*q5.imag.mean()
    c5 = np.array([0, 0, 1, 1, 1])[order]
    microscopic = np.r_[
        np.concatenate([4*j + q4 for j in range(5)]),
        20 + np.concatenate([5*j + q5 + 0.13j for j in range(4)]),
    ]
    color = np.r_[np.tile(c4, 5), np.tile(c5, 4)]
    root = microscopic/rank-color
    root -= root.mean()
    return root, color, microscopic


def decimal_pair(z):
    return [format(float(z.real), ".17g"), format(float(z.imag), ".17g")]


def solve():
    initial, color, microscopic = initial_array()
    rank = len(initial)
    root = initial.copy()
    evaluate = evaluator(rank, modes=32)
    projection = np.ones((rank, rank))/rank
    records = []
    status = "iteration limit"
    for step in range(80):
        force, jacobian, diagnostic = evaluate(root)
        residual = float(np.abs(force).max())
        record = {"step": step, "maximum_force": residual, **diagnostic}
        records.append(record)
        if residual < 5e-12:
            status = "floating stationary center resolved"
            break
        correction = np.linalg.solve(jacobian+projection, -force)
        correction -= correction.mean()
        scale = min(1.0, 0.05/np.abs(correction).max())
        accepted = False
        for _ in range(28):
            trial = root+scale*correction
            trial -= trial.mean()
            try:
                trial_force, _, trial_diagnostic = evaluate(trial)
                trial_residual = np.abs(trial_force).max()
            except (ValueError, FloatingPointError):
                trial_residual = np.inf
            if trial_residual < residual*(1-1e-4*scale):
                root = trial
                record["accepted_scale"] = float(scale)
                record["accepted_maximum_displacement"] = float(scale*np.abs(correction).max())
                accepted = True
                break
            scale /= 2
        if not accepted:
            status = "line search unresolved"
            break
    force, jacobian, diagnostic = evaluate(root)
    difference = root[:, None]-root[None, :]
    upper = difference[np.triu_indices(rank, 1)]
    distance = np.abs(upper-np.rint(upper.real))
    result = {
        "scope": "One complete physical Newton solve from a four-/five-site joined array; numerical candidate for separate interval certification, not an all-rank claim.",
        "rank": rank,
        "status": status,
        "original_regulator": "pi / (sqrt(15) * rank**2)",
        "modular_modes_in_floating_solve": 32,
        "coordinates": [decimal_pair(z) for z in root],
        "initial_coordinates": [decimal_pair(z) for z in initial],
        "initial_microscopic_coordinates": [decimal_pair(z) for z in microscopic],
        "binary_color": [int(value) for value in color],
        "cell_sizes": [4]*5+[5]*4,
        "maximum_force": float(np.abs(force).max()),
        "maximum_total_physical_displacement": float(np.abs(root-initial).max()),
        "maximum_total_microscopic_displacement": float(rank*np.abs(root-initial).max()),
        "minimum_pair_distance_to_integer": float(distance.min()),
        "maximum_imaginary_height": float(np.abs(root.imag).max()),
        "maximum_absolute_real_coordinate": float(np.abs(root.real).max()),
        "trace_residual": float(abs(root.sum())),
        "iteration": records,
        **diagnostic,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({key: value for key, value in result.items()
                     if key not in {"coordinates", "initial_coordinates", "initial_microscopic_coordinates", "binary_color", "iteration"}}, indent=2))


if __name__ == "__main__":
    solve()
