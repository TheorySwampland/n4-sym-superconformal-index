# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""One bounded continuation with the positive contour fed back into the solve.

Resume the saved accepted tau=128 state, never rerun it. All vector residues
remain one. Exact common-contour Cauchy evaluations retain the complete bath
with the same geometrically summed far-vector tail as the batch-62 solver.
No force root, finite density, or contact is promoted to an incidence claim.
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
from scipy.optimize import root

BASE = Path(__file__).parent
specification = importlib.util.spec_from_file_location(
    "current62", BASE / "full-physical-common-current-continuation-62.py"
)
old = importlib.util.module_from_spec(specification)
specification.loader.exec_module(old)
pair = old.pair


def force_on_mass_grid(model, d, curve, tau, count=128, polygon_count=4096):
    v = (np.arange(count) + 0.375) * np.pi / count
    u, _, _ = curve.map(v)
    outer = -np.cos(u)
    columns, information = model.integrated_columns(
        d, outer, tau, old.polygon_of_curve(curve, polygon_count)
    )
    coefficient = np.concatenate(([1 + 0j], curve.coefficients))
    haar = -2 / d * (
        curve.coefficients @ old.chebyshev_u(outer, model.degree)
    )
    x = 1 - d + d * outer
    force = np.sqrt(x*x - 1) * (haar + columns @ coefficient)
    return force, information


def main():
    start = time.monotonic()
    source_path = BASE / "full-physical-common-current-continuation-62.json"
    source = json.loads(source_path.read_text())
    saved = source["accepted"][-1]
    current_d = complex(*saved["endpoint_d"])
    current_tau = saved["tau"]
    current_curve = old.PositiveCurve([complex(*v) for v in saved["coefficients"]])
    accepted, attempted = [], []
    targets = [126, 124, 122, 120, 116, 112, 104, 96, 80, 64, 48, 32, 16, 8, 4, 0]
    for tau in targets:
        if time.monotonic() - start > 120:
            attempted.append({"tau": tau, "reason": "120-second single-thread budget reached."})
            break
        reference = current_curve
        guess = current_d * (current_tau + 10) / (tau + 10)
        iteration_rows = []
        success = False
        for iteration in range(8):
            if time.monotonic() - start > 120:
                break
            model = old.ExactCurrentCut(reference, degree=96, quadrature=256)
            try:
                solution = root(
                    model.equation, pair(guess), args=(tau,),
                    options={"xtol": 2e-10, "maxfev": 35},
                )
                d = complex(*solution.x)
                c, endpoint, matrix, reference_info = model.density(d, tau)
                candidate = old.PositiveCurve(c)
                force, actual_info = force_on_mass_grid(model, d, candidate, tau)
                contact = old.graph_contact_diagnostic(d, candidate)
                geometry = model.curve_geometry(d, candidate)
                row = {
                    "iteration": iteration, "endpoint_d": pair(d),
                    "endpoint_residual": float(abs(endpoint)),
                    "factorization_change": candidate.factorization_change,
                    "density_tail": float(np.max(abs(c[-4:]))),
                    "density_coefficient_change": float(np.max(abs(
                        candidate.coefficients - reference.coefficients
                    ))),
                    "force_max": float(np.max(abs(force))),
                    "force_rms": float(np.sqrt(np.mean(abs(force)**2))),
                    "reference_current": reference_info,
                    "actual_current": actual_info,
                    "contact": contact,
                    "geometry": geometry,
                    "matrix_condition": float(np.linalg.cond(matrix)),
                    "solver_message": str(solution.message),
                }
                iteration_rows.append(row)
                print(json.dumps({
                    "tau": tau, "iteration": iteration,
                    "force": row["force_max"], "tail": row["density_tail"],
                    "contact": contact["contact_detected"],
                    "actual_nonzero_winding": actual_info["nonzero_common_winding"],
                }), flush=True)
                if abs(endpoint) > 1e-7 or candidate.factorization_change > 1e-7:
                    row["reason"] = "The density or soft endpoint is unresolved."
                    break
                if row["force_max"] < 2e-5 and row["density_tail"] < 2e-7 and not contact["contact_detected"]:
                    exact40, _ = model.exact_force(d, candidate, tau, 4096)
                    direct, direct_info = model.force_diagnostic(d, candidate, tau, 768)
                    difference = float(np.max(abs(exact40 - direct)))
                    row["positive_mass_quadrature"] = direct_info
                    row["exact_vs_positive_mass_force"] = difference
                    if difference < 2e-5:
                        accepted.append({
                            "tau": tau, "endpoint_d": pair(d),
                            "coefficients": [pair(value) for value in candidate.coefficients],
                            "iteration": iteration_rows,
                            "scope": "Numerical ordinary positive-contour candidate only.",
                        })
                        current_d, current_tau, current_curve = d, tau, candidate
                        success = True
                        break
                if geometry["sampled_min_h_modulus"] < .2 or geometry["sampled_chiral_ratio"] > .9:
                    row["reason"] = "Positive inverse or full-bath analytic guard is weak."
                    break
                # The actual positive measure becomes the next solve contour.
                # No independently selectable auxiliary sheet is introduced.
                reference = candidate
                guess = d
            except Exception as error:
                iteration_rows.append({"iteration": iteration, "error": f"{type(error).__name__}: {error}"})
                break
        if not success:
            attempted.append({
                "tau": tau, "iteration": iteration_rows,
                "reason": "No resolved self-consistent positive common-current solution at this step.",
            })
            break
    result = {
        "source_record": source_path.name,
        "source_tau": saved["tau"],
        "scope": "Bounded one-thread contour feedback, full bath and vector strength one; floating-point discovery only.",
        "accepted": accepted, "attempted": attempted,
        "elapsed_seconds": time.monotonic() - start,
        "physical_tau_zero_reached": bool(accepted and accepted[-1]["tau"] == 0),
        "incidence_established": False,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"saved": output.name, "elapsed_seconds": result["elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
