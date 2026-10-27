# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Light physical four-phase discovery; no interval or asymptotic certificate.

Run with uv run <this-file>. The exact balancing q=x1*x2*x3/p is retained.
The formal action is a diagnostic for the pure first-mode model only.
"""

import json
from pathlib import Path

import numpy as np
from scipy.optimize import minimize, minimize_scalar


SCALE = 1.0
SEED = 5701
SAMPLE_COUNT = 20000
P = np.exp(-SCALE / 17)
X = np.exp(-SCALE)
Q = P**50
KAPPA = np.sqrt((1 - P * P) * (1 - Q * Q))


def physical(phase):
    phase = np.asarray(phase)
    p = P * np.exp(1j * phase[..., 0])
    x = X * np.exp(1j * phase[..., 1:])
    q = np.prod(x, axis=-1) / p
    return 1 - np.prod(1 - x, axis=-1) / ((1 - p) * (1 - q))


def formal_action(source):
    g = source + np.sqrt(source + 0j) * np.sqrt(source - 1 + 0j)
    return (g - 1 - np.log(g)) / 2


def make_row(phase, success):
    phase = (phase + np.pi) % (2 * np.pi) - np.pi
    source = physical(phase)
    action = formal_action(source)
    return {
        "phase": phase.tolist(),
        "f1": [float(source.real), float(source.imag)],
        "formal_action": [float(action.real), float(action.imag)],
        "optimizer_success": bool(success),
    }


def bath_diagnostic(row):
    phase = np.asarray(row["phase"])
    p = P * np.exp(1j * phase[0])
    x = X * np.exp(1j * phase[1:])
    q = np.prod(x) / p
    modes = np.arange(1, 101)
    sources = 1 - np.prod(1 - x[:, None] ** modes, axis=0) / (
        (1 - p**modes) * (1 - q**modes)
    )
    index = 1 + np.argmax(sources.real[1:])
    row["first_six_f"] = [
        [float(value.real), float(value.imag)] for value in sources[:6]
    ]
    row["sampled_positive_bath_max_2_to_100"] = {
        "mode": int(index + 1),
        "value": float(sources.real[index]),
    }


def sector_endpoint(chi):
    u = X * np.exp(1j * chi)
    z = u**3
    return (
        3 * np.angle(1 - u)
        - np.angle(1 - z)
        + np.arccos(KAPPA / abs(1 - z))
    )


def main():
    rng = np.random.default_rng(SEED)
    sample = rng.uniform(-np.pi, np.pi, (SAMPLE_COUNT, 4))
    sources = physical(sample)
    exceptional = sources.real > 1
    indices = np.flatnonzero(exceptional)
    scores = formal_action(sources[exceptional]).real
    starts = indices[np.argsort(scores)[-12:]]
    rows = []
    for index in starts:
        solution = minimize(
            lambda phase: -formal_action(physical(phase)).real
            + 100 * max(0, 1 - physical(phase).real) ** 2,
            sample[index],
            method="Nelder-Mead",
            options={"maxiter": 700, "xatol": 1e-10, "fatol": 1e-11},
        )
        row = make_row(solution.x, solution.success)
        phase = np.asarray(row["phase"])
        if all(
            np.linalg.norm(np.sort(phase[1:]) - np.sort(old["phase"][1:])) > 1e-5
            or abs(phase[0] - old["phase"][0]) > 1e-5
            for old in rows
        ):
            rows.append(row)
    rows.sort(key=lambda row: row["formal_action"][0], reverse=True)

    small_imaginary = []
    for real_floor in [1.1, 1.5, 2.0]:
        candidates = indices[sources[indices].real >= real_floor]
        if not len(candidates):
            continue
        index = candidates[np.argmin(abs(sources[candidates].imag))]
        solution = minimize(
            lambda phase: abs(physical(phase).imag),
            sample[index],
            method="SLSQP",
            constraints=[
                {
                    "type": "ineq",
                    "fun": lambda phase, floor=real_floor: physical(phase).real - floor,
                }
            ],
            options={"maxiter": 200, "ftol": 1e-10},
        )
        row = make_row(solution.x, solution.success)
        row["real_floor"] = real_floor
        small_imaginary.append(row)
    for row in rows + small_imaginary:
        bath_diagnostic(row)

    grid = np.linspace(-np.pi, np.pi, 2001)
    values = np.array([sector_endpoint(chi) for chi in grid])
    index = int(values.argmax())
    assert 0 < index < len(grid) - 1
    sector = minimize_scalar(
        lambda chi: -sector_endpoint(chi),
        bounds=(grid[index - 1], grid[index + 1]),
        method="bounded",
        options={"xatol": 1e-14},
    )
    result = {
        "scope": (
            "Light full-four-phase discovery at c=1, exact balancing q=x1x2x3/p. "
            "Formal pure-first-mode saddle action only; no interval, "
            "contour-incidence, full-index, or asymptotic certificate."
        ),
        "seed": SEED,
        "sample_count": SAMPLE_COUNT,
        "exceptional_sample_count": int(exceptional.sum()),
        "best_sample_formal_action": float(scores.max()),
        "optimized_formal_action_case": rows,
        "small_imaginary_case": small_imaginary,
        "sharp_sector_discovery": {
            "formula": (
                "max_chi [3 arg(1-X exp(i chi))-arg(1-X^3 exp(3i chi))"
                "+acos(kappa/abs(1-X^3 exp(3i chi)))]"
            ),
            "chi": float(sector.x),
            "angle": float(-sector.fun),
            "generic_sector_angle": float(
                3 * np.arcsin(X) + np.arcsin(P) + np.arcsin(Q)
            ),
            "scope": (
                "Scalar numerical optimizer only; "
                "exact variational formula proved separately."
            ),
        },
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
