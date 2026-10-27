# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""One bounded discovery run for actual joint eigenvalue-moment trials.

Every density is a positive von Mises probability measure. Located energies
are lower values of the joint variational supremum, never upper certificates.
The original physical phase relation and every mode through 96 are retained.
"""

import json
import math
import time
from pathlib import Path

import numpy as np
from scipy.optimize import differential_evolution, minimize
from scipy.special import ive


def main():
    started = time.monotonic()
    cutoff = 96
    modes = np.arange(1, cutoff + 1)
    records = []
    for index, t in enumerate((0.35, 0.40, 0.45, 0.50, 0.55, 0.60)):
        powers = t**modes

        def energy(parameters):
            a, b, c, d, log_kappa = parameters
            kappa = math.expm1(log_kappa)
            p = powers * np.exp(1j * modes * (a + b))
            q = powers * np.exp(1j * modes * (a - b))
            u = powers * np.exp(1j * modes * (c + d))
            v = powers * np.exp(1j * modes * (c - d))
            x = np.exp(2j * modes * (a - c))
            coefficient = (-(1 - x) * (1 - u) * (1 - v) / ((1 - p) * (1 - q))).real
            moment = ive(modes, kappa) / ive(0, kappa)
            return float(np.sum(coefficient * moment**2 / modes))

        bounds = [(-math.pi, math.pi)] * 4 + [(0, math.log(33))]
        located = differential_evolution(
            lambda z: -energy(z), bounds, seed=6500 + index,
            popsize=8, maxiter=120, tol=1e-8, polish=False, workers=1,
        )
        refined = minimize(
            lambda z: -energy(z), located.x, method="Nelder-Mead",
            options={"maxiter": 700, "xatol": 1e-10, "fatol": 1e-11},
        )
        parameters = refined.x
        kappa = math.expm1(parameters[4])
        # I_m(kappa)/I_0(kappa) <= I_m(kappa) and the factorial/geometric
        # majorant give a full omitted moment sum. Retain the scalar -1+x^m
        # tail as well as the complete exponentially decaying physical source.
        order = cutoff + 1
        ratio = kappa / (2 * (order + 1))
        if not 0 <= ratio < 1:
            raise ArithmeticError("Located density outside the retained tail bound")
        log_tail = (order * math.log(kappa / 2) - math.lgamma(order + 1)
                    + kappa * kappa / (4 * (order + 1)) - math.log1p(-ratio))
        moment_tail = math.exp(log_tail)
        s = t**order
        source_bound = 2 * (4 * s + 2 * s * s) / (1 - s)**2
        energy_tail = (2 + source_bound) * moment_tail**2 / order
        record = {
            "t": t,
            "angles_a_b_c_d": parameters[:4].tolist(),
            "kappa": kappa,
            "first_moment": float(ive(1, kappa) / ive(0, kappa)),
            "located_joint_energy": energy(parameters),
            "benchmark_expression_at_trial": -6 * math.log(t) + energy(parameters),
            "omitted_complete_energy_tail_bound_float": energy_tail,
            "differential_evolution_evaluations": located.nfev,
            "local_refinement_evaluations": refined.nfev,
        }
        records.append(record)
        print(json.dumps(record), flush=True)
    result = {
        "status": "floating discovery only; no upper or outward certificate",
        "density": "exp(kappa cos(theta))/(2 pi I0(kappa))",
        "mode_cutoff": cutoff,
        "scope": "Located values in the actual joint moment variational problem. No conclusion about its radial infimum or the signed index follows.",
        "records": records,
        "elapsed_seconds": time.monotonic() - started,
    }
    Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"elapsed_seconds": result["elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
