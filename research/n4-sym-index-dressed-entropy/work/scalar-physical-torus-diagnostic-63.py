"""Fresh bounded phase-search diagnostic; this is not a certified upper bound."""

import json
import math
import time

import numpy as np
from scipy.optimize import differential_evolution, minimize


def regular_modes(t, angles, modes):
    a, b, c, d = angles
    p = t**modes * np.exp(1j * modes * (a + b))
    q = t**modes * np.exp(1j * modes * (a - b))
    u = t**modes * np.exp(1j * modes * (c + d))
    v = t**modes * np.exp(1j * modes * (c - d))
    x = np.exp(2j * modes * (a - c))
    return (1 - x) * (1 - (1 - u) * (1 - v) / ((1 - p) * (1 - q)))


def main():
    start = time.monotonic()
    modes = np.arange(1, 65, dtype=float)
    samples = []
    for index, t in enumerate((0.25, 0.35, 0.45, 0.55, 0.65, 0.75)):
        def objective(angles):
            values = regular_modes(t, angles, modes).real
            return -float(np.sum(np.maximum(values, 0) / modes))

        optimum = differential_evolution(
            objective,
            [(-math.pi, math.pi)] * 4,
            seed=6300 + index,
            popsize=12,
            maxiter=180,
            tol=1e-9,
            polish=False,
            workers=1,
        )
        polished = minimize(objective, optimum.x, method="Nelder-Mead", options={"maxiter":800, "xatol":1e-10, "fatol":1e-11})
        value = -float(polished.fun)
        tail_bound = 2 * (4 + 2 * t**65) * t**65 / (65 * (1 - t) * (1 - t**65)**2)
        samples.append({
            "t": t,
            "phase_positive_part_value": value,
            "eta6_expression_at_found_phase": -6 * math.log(t) + value,
            "angles_a_b_c_d": polished.x.tolist(),
            "omitted_absolute_tail_bound": tail_bound,
            "warning": "A located value is a lower bound on the phase supremum, not an upper bound."
        })
    print(json.dumps({"mode_cutoff":64, "elapsed_seconds":time.monotonic()-start, "samples":samples}, indent=2))


if __name__ == "__main__":
    main()
