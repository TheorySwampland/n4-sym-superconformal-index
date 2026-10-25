# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1"]
# ///
"""New real-Hessian diagnostic along the saved outer-residual continuation.

This is not an interval certificate. Every product mode is retained through
the complete product helper and its analytic cutoff bound.
"""

from __future__ import annotations

import importlib.util
import argparse
import json
import os
import sys
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
sys.dont_write_bytecode = True

import numpy as np
from scipy.fft import dctn
from scipy.optimize import root, brentq

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import finite_beta_scalar_critical_curve as scalar

spec = importlib.util.spec_from_file_location("pair37", HERE / "finite-beta-complete-pair-kernel-33.py")
pair = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = pair
spec.loader.exec_module(pair)
spec_branch = importlib.util.spec_from_file_location("branch37", HERE / "finite-beta-one-cut-continuation-33.py")
branch = importlib.util.module_from_spec(spec_branch)
spec_branch.loader.exec_module(branch)


def spectrum(record, count=256, block=128, delta=0.0, complex_stiffness=False):
    endpoint = complex(*record["endpoint"])
    density = np.array([complex(*z) for z in record["coefficient"]])
    phi = (np.arange(count) + 0.5) * np.pi / count
    x = np.cos(phi)
    mass = (phi - 0.5 * np.sin(2 * phi)) / np.pi
    chi, md = scalar.curve_at_mass(mass, endpoint, density)
    derivative = md * (-2 * np.sin(phi) / np.pi)
    difference = chi[:, None] - chi[None, :]
    with np.errstate(divide="ignore", invalid="ignore"):
        divided = difference / (x[:, None] - x[None, :])
    np.fill_diagonal(divided, derivative)
    kernel = pair.BenchmarkPair(delta=delta)
    product_regular = kernel.regular(difference)
    regular = 2*np.log(abs(divided)) + product_regular.real
    coefficient = dctn((regular+regular.T)/2, type=2)/count**2
    degree = np.arange(1, block+1)
    matrix = np.eye(block)-coefficient[1:block+1, 1:block+1]*np.sqrt(degree[:, None]*degree[None, :])/4
    eigenvalue, eigenvector = np.linalg.eigh(matrix)
    vector = eigenvector[:, 0]
    result = {
        "basis_size": len(density), "quadrature": count, "block_size": block,
        "minimum_eigenvalue": float(eigenvalue[0]),
        "first_eigenvalues": eigenvalue[:8].tolist(),
        "odd_minimum": float(np.linalg.eigvalsh(matrix[::2, ::2])[0]),
        "even_minimum": float(np.linalg.eigvalsh(matrix[1::2, 1::2])[0]),
        "minimum_vector": vector.tolist(),
        "sampled_vector_zero_distance": float(np.min(abs(difference-(np.pi/5-1j*scalar.BETA)))),
        "product_log_tail_bound": kernel.product_tail_bound(float(np.ptp(chi.imag))),
        "low_block_minimum": {str(j): float(np.linalg.eigvalsh(matrix[:j, :j])[0]) for j in [4, 8, 16, 32] if j <= block},
    }
    if complex_stiffness:
        phase = (2*np.log(divided)+product_regular).imag
        phase = np.unwrap(np.unwrap(phase, axis=0), axis=1)
        phase_error = float(np.max(abs(phase-phase.T)))
        pc = dctn((phase+phase.T)/2, type=2)/count**2
        di = pc[1:block+1, 1:block+1]*np.sqrt(degree[:, None]*degree[None, :])/4
        hc = matrix-1j*di
        schur = 1/(vector @ np.linalg.solve(hc, vector))
        result["complex_stiffness"] = {
            "minimum_singular_value": float(np.linalg.svd(hc, compute_uv=False)[-1]),
            "soft_direction_quadratic": branch.pair(vector @ hc @ vector),
            "soft_direction_schur_complement": branch.pair(schur),
            "soft_direction_rotation_radian": float(-np.angle(schur)/2),
            "next_real_eigenvalue": float(eigenvalue[1]),
            "phase_symmetry_error": phase_error,
            "largest_adjacent_phase_step": float(max(np.max(abs(np.diff(phase, axis=0))), np.max(abs(np.diff(phase, axis=1))))),
        }
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--locate", action="store_true")
    parser.add_argument("--collar", action="store_true")
    parser.add_argument("--complex", action="store_true")
    args = parser.parse_args()
    saved = json.loads((HERE / "finite-beta-one-cut-geometry-33.json").read_text())
    if args.complex:
        data = json.loads((HERE / "finite-beta-outer-stability-crossing-37.json").read_text())
        rows = []
        for record in data["refinement"][1:]:
            row = {"s": record["s"], "spectrum": spectrum(record, 256, 128, complex_stiffness=True)}
            rows.append(row)
            print(json.dumps({"s": row["s"], **row["spectrum"]["complex_stiffness"]}), flush=True)
        (HERE / "finite-beta-outer-complex-stiffness-37.json").write_text(json.dumps({
            "status": "Finite-block complex stiffness diagnostic; no infinite-dimensional inverse or contour deformation theorem.",
            "rows": rows}, indent=2)+"\n")
        return
    if args.collar:
        collar()
        return
    if args.locate:
        locate(saved)
        return
    result = {"status": "Floating-point stability diagnostic; no interval or continuation theorem.", "rows": []}
    for row in saved["outer_residual_homotopy"]:
        if row["residual_homotopy_parameter"] not in [.2, .4, .6, .8, .85]:
            continue
        item = {"s": row["residual_homotopy_parameter"], "endpoint": row["endpoint"], "g": row["g"],
                "outer_residual": row["outer_stationarity_residual"], "spectrum": spectrum(row)}
        result["rows"].append(item)
        print(json.dumps({k: v for k, v in item.items() if k != "spectrum"} | {
            "minimum_eigenvalue": item["spectrum"]["minimum_eigenvalue"],
            "odd_minimum": item["spectrum"]["odd_minimum"],
            "even_minimum": item["spectrum"]["even_minimum"]}), flush=True)
    (HERE / "finite-beta-outer-stability-37.json").write_text(json.dumps(result, indent=2)+"\n")


def locate(saved):
    kernel = branch.Kernel()
    initial = complex(*saved["initial_outer_residual"])
    reference = min(saved["outer_residual_homotopy"], key=lambda z: abs(z["residual_homotopy_parameter"]-.8))
    guess = complex(*reference["endpoint"])
    cache = {}

    def evaluate(s):
        nonlocal guess
        if s in cache:
            return cache[s]["spectrum"]["minimum_eigenvalue"]
        def equation(v):
            b = complex(*v)
            g, a, _ = kernel.state(b, 64)
            residual = g-kernel.head*scalar.first_moment(b, a)-(1-s)*initial
            return [residual.real, residual.imag]
        answer = root(equation, [guess.real, guess.imag], tol=1e-10)
        guess = complex(*answer.x)
        g, a, cond = kernel.state(guess, 64)
        row = {"s": float(s), "g": branch.pair(g), "endpoint": branch.pair(guess),
               "coefficient": [branch.pair(z) for z in a], "linear_condition": cond,
               "outer_residual": branch.pair(g-kernel.head*scalar.first_moment(guess, a)),
               "equation_error": float(np.linalg.norm(equation(answer.x)))}
        row["spectrum"] = spectrum(row, 128, 64)
        cache[s] = row
        print(json.dumps({"s": s, "g": row["g"], "endpoint": row["endpoint"],
                          "minimum_eigenvalue": row["spectrum"]["minimum_eigenvalue"],
                          "low_block_minimum": row["spectrum"]["low_block_minimum"]}), flush=True)
        return row["spectrum"]["minimum_eigenvalue"]

    crossing = brentq(evaluate, .74, .79, xtol=2e-7)
    for s in [.75, .78]:
        evaluate(s)
    crossing_row = cache[min(cache, key=lambda s: abs(s-crossing))]
    refinements = []
    for s in [.75, crossing, .78]:
        row = cache[min(cache, key=lambda t: abs(t-s))]
        b = complex(*row["endpoint"])
        g, a, cond = kernel.state(b, 96)
        refined = {"s": s, "endpoint": row["endpoint"], "g": branch.pair(g),
                   "coefficient": [branch.pair(z) for z in a]}
        h = 1e-5
        gp, ap, _ = kernel.state(b+h, 64)
        gm, am, _ = kernel.state(b-h, 64)
        dg = (gp-gm)/(2*h)
        dr = (gp-kernel.head*scalar.first_moment(b+h,ap)-gm+kernel.head*scalar.first_moment(b-h,am))/(2*h)
        refined.update({"independent_force_residual": kernel.residual(b, g, a),
                        "linear_condition": cond, "source_change_from_basis64": float(abs(g-complex(*row["g"]))),
                        "dg_db": branch.pair(dg), "dR_dg": branch.pair(dr/dg),
                        "outer_residual": branch.pair(g-kernel.head*scalar.first_moment(b,a)),
                        "spectrum": spectrum(refined, 256, 128)})
        refinements.append(refined)
        print(json.dumps({"refinement_s": s, "minimum_eigenvalue": refined["spectrum"]["minimum_eigenvalue"],
                          "force_residual": refined["independent_force_residual"], "dR_dg": refined["dR_dg"]}), flush=True)
    result = {"status": "Floating-point crossing location, with full-product force and spectral resolution; no interval certificate.",
              "approximate_crossing_s": crossing, "records": list(cache.values()), "refinement": refinements}
    (HERE / "finite-beta-outer-stability-crossing-37.json").write_text(json.dumps(result, indent=2)+"\n")


def collar():
    saved = json.loads((HERE / "finite-beta-outer-stability-crossing-37.json").read_text())
    ref = next(row for row in saved["refinement"] if row["s"] == .78)
    rows = []
    for rank in [20, 50]:
        delta = scalar.BETA/rank**2
        kernel = branch.Kernel(delta=delta)
        g0 = kernel.head-.25
        b0, a0, _, _, _ = kernel.endpoint(g0, .873-.616j, 64)
        r0 = g0-kernel.head*scalar.first_moment(b0,a0)
        def equation(v):
            b = complex(*v)
            g, a, _ = kernel.state(b,64)
            r = g-kernel.head*scalar.first_moment(b,a)-.22*r0
            return [r.real,r.imag]
        answer = root(equation, ref["endpoint"], tol=1e-10)
        b = complex(*answer.x)
        g,a,condition = kernel.state(b,64)
        row = {"rank": rank, "delta": delta, "s": .78, "g": branch.pair(g),
               "endpoint": branch.pair(b), "coefficient": [branch.pair(z) for z in a],
               "linear_condition": condition, "outer_residual": branch.pair(g-kernel.head*scalar.first_moment(b,a)),
               "independent_force_residual": kernel.residual(b,g,a)}
        row["spectrum"] = spectrum(row, 192, 96, delta=delta)
        rows.append(row)
        print(json.dumps({"rank": rank, "endpoint": row["endpoint"], "g": row["g"],
                          "minimum_eigenvalue": row["spectrum"]["minimum_eigenvalue"],
                          "force_residual": row["independent_force_residual"]}), flush=True)
    (HERE / "finite-beta-outer-stability-collar-37.json").write_text(json.dumps({
        "status": "Original-regulator full-product continuum diagnostic; not finite-rank integral evaluation or interval proof.",
        "rows": rows}, indent=2)+"\n")


if __name__ == "__main__":
    main()
