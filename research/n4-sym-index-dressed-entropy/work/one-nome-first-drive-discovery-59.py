# /// script
# dependencies = ["numpy", "scipy", "cvxpy"]
# ///
"""Small complete-kernel contour discovery; outputs are not certificates.

Run with single-thread BLAS/OMP through uv. The vector product is retained,
and the fast balanced source is computed directly to avoid cancellation.
"""

import argparse
import json
import math
import time
from pathlib import Path

import cvxpy as cp
import numpy as np
from scipy.linalg import null_space


def source(alpha, betas, count):
    p = np.exp(-1 / 17 + 1j * alpha)
    xs = np.exp(-1 + 1j * np.asarray(betas))
    q = np.prod(xs) / p
    modes = np.arange(1, count + 1)
    pp = p**modes
    qq = q**modes
    xx = xs[:, None] ** modes
    pairs = (xs[[0, 0, 1]] * xs[[1, 2, 2]])[:, None] ** modes
    gg = -qq / (1 - qq) + (xx.sum(axis=0) - pairs.sum(axis=0)) / (
        (1 - pp) * (1 - qq)
    )
    ff = -pp / (1 - pp) + gg
    return p, q, xs, gg, ff


def haar_cell_kernel(size, cutoff=32768):
    modes = np.arange(1, cutoff + 1, dtype=float)
    coeff = -2 * np.sinc(modes / size) ** 2 / modes
    lags = 2 * np.pi * np.arange(size) / size
    lag_values = coeff @ np.cos(np.outer(modes, lags))
    indices = (np.arange(size)[:, None] - np.arange(size)[None, :]) % size
    return lag_values[indices]


def complete_kernel(theta, height, p, gg, haar, vector_count):
    angles = theta + 1j * height * np.sin(theta)
    difference = angles[:, None] - angles[None, :]
    original_difference = theta[:, None] - theta[None, :]
    mask = ~np.eye(len(theta), dtype=bool)
    ratio = np.ones_like(difference, dtype=complex)
    ratio[mask] = np.sin(difference[mask] / 2) / np.sin(original_difference[mask] / 2)
    regular = 2 * np.log(np.abs(ratio))
    np.fill_diagonal(regular, np.log1p(height**2 * np.cos(theta) ** 2))
    z = np.exp(1j * difference)
    minimum_vector_distance = math.inf
    for first in range(1, vector_count + 1, 16):
        kk = np.arange(first, min(first + 16, vector_count + 1))
        powers = p**kk[:, None, None]
        forward = 1 - powers * z
        backward = 1 - powers / z
        minimum_vector_distance = min(
            minimum_vector_distance,
            float(np.abs(forward).min()),
            float(np.abs(backward).min()),
        )
        regular += (np.log(np.abs(forward)) + np.log(np.abs(backward))).sum(axis=0)
    for first in range(1, len(gg) + 1, 16):
        mm = np.arange(first, min(first + 16, len(gg) + 1))
        zz = np.exp(1j * mm[:, None, None] * difference)
        regular += np.real(
            ((gg[mm - 1] / mm)[:, None, None] * (zz + 1 / zz)).sum(axis=0)
        )
    matrix = haar + regular
    return (matrix + matrix.T) / 2, minimum_vector_distance


def constrained_maximum(matrix, constraint, null, r):
    target = np.array([1.0, r, 0.0])
    origin = constraint.T @ np.linalg.solve(constraint @ constraint.T, target)
    reduced = null.T @ matrix @ null
    reduced = (reduced + reduced.T) / 2
    eigenvalues = np.linalg.eigvalsh(reduced)
    result = {
        "reduced_eigenvalue_min": float(eigenvalues[0]),
        "reduced_eigenvalue_max": float(eigenvalues[-1]),
    }
    if eigenvalues[-1] >= -1e-8:
        result["status"] = "indefinite_or_unresolved; no global upper attempted"
        return result
    variable = cp.Variable(null.shape[1])
    weight = origin + null @ variable
    objective = (
        -0.5 * cp.quad_form(variable, cp.psd_wrap(-reduced))
        + (null.T @ matrix @ origin) @ variable
        + 0.5 * origin @ matrix @ origin
    )
    nonnegative = weight >= 0
    problem = cp.Problem(cp.Maximize(objective), [nonnegative])
    problem.solve(
        solver="CLARABEL", tol_gap_abs=1e-9, tol_gap_rel=1e-9, tol_feas=1e-10
    )
    result["status"] = problem.status
    if weight.value is not None:
        weights = np.asarray(weight.value).ravel()
        result.update(
            energy=float(0.5 * weights @ matrix @ weights),
            mass_error=float(abs(weights.sum() - 1)),
            moment_error=float(np.max(np.abs(constraint @ weights - target))),
            minimum_weight=float(weights.min()),
            support_bins=int(np.count_nonzero(weights > 1e-7)),
            weights=weights.tolist(),
        )
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--grid", type=int, default=64)
    parser.add_argument("--fast", type=int, default=256)
    parser.add_argument("--vector", type=int, default=512)
    parser.add_argument("--eta", type=float, nargs="+", default=[0, 0.15, 0.30, 0.45])
    parser.add_argument("--r", type=float, nargs="+", default=[0.5, 0.65, 0.8, 0.9, 0.97])
    parser.add_argument("--alpha", type=float, default=0.3209109977740862961)
    parser.add_argument("--beta", type=float, nargs=3, default=[-1.6732632256093569164] * 3)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    theta = -np.pi + (np.arange(args.grid) + 0.5) * 2 * np.pi / args.grid
    sinc = np.sinc(1 / args.grid)
    constraint = np.vstack([np.ones(args.grid), sinc * np.cos(theta), sinc * np.sin(theta)])
    null = null_space(constraint)
    haar = haar_cell_kernel(args.grid)
    p, q, xs, gg, ff = source(args.alpha, args.beta, max(args.fast, 1))
    records = []
    for eta in args.eta:
        for r in args.r:
            if 2 * abs(eta) * r >= 1:
                raise ValueError("Pair contour leaves the strict matter-pole tube")
            matrix, vector_distance = complete_kernel(
                theta, eta * r, p, gg[: args.fast], haar, args.vector
            )
            record = {"eta": eta, "r": r, "height": eta * r}
            record.update(constrained_maximum(matrix, constraint, null, r))
            record["minimum_sampled_vector_factor"] = vector_distance
            records.append(record)
            print(
                json.dumps({k: v for k, v in record.items() if k != "weights"}),
                flush=True,
            )
    payload = {
        "status": "discovery only; sampled regular kernel and floating QP are not interval upper certificates",
        "phase": {"alpha": args.alpha, "betas": args.beta},
        "source": {
            "p": [p.real, p.imag],
            "q": [q.real, q.imag],
            "f1": [ff[0].real, ff[0].imag],
        },
        "grid": args.grid,
        "fast_cutoff": args.fast,
        "vector_cutoff": args.vector,
        "haar_fourier_cutoff": 32768,
        "description": "Cell-averaged Haar kernel; midpoint regular full kernel; exact cell first-moment constraints",
        "records": records,
        "elapsed_seconds": time.monotonic() - started,
    }
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print("saved", args.output, "seconds", payload["elapsed_seconds"], flush=True)


if __name__ == "__main__":
    main()
