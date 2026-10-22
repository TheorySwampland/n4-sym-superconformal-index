# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4"]
# ///
"""Bounded Newton diagnostic for the full physical triangular branch.

The original regulator and the complete modular series are retained, with a
geometric bound on its numerical truncation. This does not certify existence,
large-rank convergence, or physical contour participation.
"""

import json
from pathlib import Path

import numpy as np

from finite_beta_triangular_quantile import BETA, physical_coefficient


def coordinate(rank):
    half = rank // 2
    basis = np.zeros((rank, half))
    for j in range(half):
        basis[j, j] = -1 / np.sqrt(2)
        basis[rank-1-j, j] = 1 / np.sqrt(2)
    probability = (np.arange(rank) + 0.5) / rank
    quantile = np.where(
        probability <= 0.5,
        -1+np.sqrt(2*probability),
        1-np.sqrt(2*(1-probability)),
    )
    return basis, quantile.astype(complex)*np.exp(1j*rank**(-1/3))


def evaluator(rank, modes=32):
    coefficients, scalar, bound = physical_coefficient(BETA/rank**2, modes)

    def evaluate(root):
        difference = root[:, None]-root[None, :]
        upper = difference[np.triu_indices(rank, 1)]
        if max(abs(upper.imag)) >= 0.65:
            raise ValueError("Outside the chosen common source strip")
        if min(abs(np.sin(np.pi*upper))) <= 1e-8:
            raise ValueError("Too close to a vector zero")
        np.fill_diagonal(difference, 0.2j)
        sine = np.sin(np.pi*difference)
        force = 2*np.pi/np.tan(np.pi*difference)+2j*np.pi*difference
        derivative = -2*np.pi**2/sine**2+2j*np.pi
        regular = np.zeros_like(difference)
        for mode, c, v in coefficients:
            k = 2j*np.pi*mode
            wave = np.exp(k*difference)
            odd, even = wave-1/wave, wave+1/wave
            regular += difference*c*odd+v*even
            force += c*odd+k*difference*c*even+k*v*odd
            derivative += 2*k*c*even+k*k*(difference*c*odd+v*even)
        np.fill_diagonal(force, 0)
        np.fill_diagonal(derivative, 0)
        normalized_force = force.sum(axis=1)/rank
        hessian = (np.diag(derivative.sum(axis=1))-derivative)/rank
        real_kernel = (
            2*scalar.real+np.real(1j*np.pi*difference**2+regular)
            +2*np.log(abs(2*sine))
        )
        action = real_kernel[np.triu_indices(rank, 1)].sum()/rank**2
        rho, kc, kv = bound
        largest_argument = max(abs(upper))
        ratio = rho*np.exp(2*np.pi*max(abs(upper.imag)))
        geometric = ratio**(modes+1)/(1-ratio)
        weighted = geometric*((modes+1)+ratio/(1-ratio))
        force_tail = (
            2*kc/(modes+1)+4*np.pi*(largest_argument*kc+kv)
        )*geometric
        derivative_tail = (
            8*np.pi*kc*geometric
            +8*np.pi**2*(largest_argument*kc+kv)*weighted
        )
        return normalized_force, hessian, {
            "pair_real_action": float(action),
            "target_real_action": float(scalar.real),
            "minimum_vector_factor": float(min(abs(2*np.sin(np.pi*upper)))),
            "maximum_pair_imaginary_part": float(max(abs(upper.imag))),
            "modular_tail_ratio": float(ratio),
            "normalized_force_tail_bound": float(force_tail),
            "normalized_hessian_row_tail_bound": float(2*derivative_tail),
        }

    return evaluate


def full_trace_diagnostic(hessian, rank):
    basis = np.linalg.qr(
        np.vstack([np.eye(rank-1), -np.ones(rank-1)])
    )[0]
    reduced = basis.T@hessian@basis
    singular = np.linalg.svd(reduced, compute_uv=False)
    best = (-np.inf, None)
    for angle in np.linspace(0, np.pi, 361, endpoint=False):
        gap = np.linalg.eigvalsh(
            -np.real(np.exp(2j*angle)*reduced)
        )[0]
        if gap > best[0]:
            best = (float(gap), float(angle))
    return {
        "full_trace_hessian_minimum_singular_value": float(singular[-1]),
        "full_trace_hessian_maximum_singular_value": float(singular[0]),
        "sampled_common_plane_decay_gap": best[0],
        "sampled_common_plane_angle": best[1],
    }


def solve(rank):
    basis, root = coordinate(rank)
    evaluate = evaluator(rank)
    iteration = []
    status = "iteration limit"
    for step in range(60):
        force, hessian, diagnostic = evaluate(root)
        residual = float(max(abs(force)))
        iteration.append({"step": step, "residual": residual, **diagnostic})
        if residual < 2e-11:
            status = "resolved numerical stationary point"
            break
        reduced = basis.T@hessian@basis
        correction = basis@np.linalg.solve(reduced, -basis.T@force)
        scale = min(1.0, 0.2/max(abs(correction)))
        accepted = False
        for _ in range(24):
            trial = root+scale*correction
            try:
                trial_force, _, _ = evaluate(trial)
                trial_residual = max(abs(trial_force))
            except (ValueError, FloatingPointError):
                trial_residual = np.inf
            if trial_residual < residual*(1-1e-4*scale):
                root = trial
                accepted = True
                break
            scale /= 2
        if not accepted:
            status = "line search unresolved"
            break
    force, hessian, diagnostic = evaluate(root)
    reduced = basis.T@hessian@basis
    singular = np.linalg.svd(reduced, compute_uv=False)
    return {
        "rank": rank,
        "status": status,
        "initial_tilt": rank**(-1/3),
        "modular_modes": 32,
        "maximum_normalized_force": float(max(abs(force))),
        "reflected_hessian_minimum_singular_value": float(singular[-1]),
        "reflected_hessian_maximum_singular_value": float(singular[0]),
        "reflected_hessian_condition_number": float(singular[0]/singular[-1]),
        "trace_residual": float(abs(root.sum())),
        "root": [[float(z.real), float(z.imag)] for z in root],
        "iteration": iteration,
        **diagnostic,
        **full_trace_diagnostic(hessian, rank),
    }


def main():
    records = []
    for rank in (16, 32, 64):
        record = solve(rank)
        records.append(record)
        print(json.dumps({k: v for k, v in record.items()
                          if k not in {"root", "iteration"}}), flush=True)
    result = {
        "scope": "One triangular start per rank; floating-point stationary diagnostic only. No interval existence theorem, rank limit, or contour incidence.",
        "record": records,
    }
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, indent=2)+"\n"
    )


if __name__ == "__main__":
    main()
