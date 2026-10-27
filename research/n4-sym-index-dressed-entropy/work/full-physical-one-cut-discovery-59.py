# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""One-worker full-source one-cut discovery, with analytic physical tails.

The finite matrix solve is numerical discovery, not an interval certificate.
Vector factors are evaluated rationally; no divergent full Fourier sum is used.
"""

import argparse
import json
import os
import time
from pathlib import Path

for thread_name in (
    "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS",
):
    os.environ[thread_name] = "1"

import numpy as np
from scipy.optimize import root


def pair(value):
    return [float(np.real(value)), float(np.imag(value))]


def chebyshev_t(values, order):
    result = np.empty((order + 1, len(values)), dtype=complex)
    result[0] = 1
    if order:
        result[1] = values
    for n in range(2, order + 1):
        result[n] = 2 * values * result[n - 1] - result[n - 2]
    return result


def chebyshev_u(values, order):
    result = np.empty((order, len(values)), dtype=complex)
    result[0] = 1
    if order > 1:
        result[1] = 2 * values
    for n in range(2, order):
        result[n] = 2 * values * result[n - 1] - result[n - 2]
    return result


class FullCut:
    def __init__(self, phase, degree, quadrature, p_cutoff, source_cutoff, bend=0.0):
        self.phase = phase
        self.degree = degree
        self.quadrature = quadrature
        self.p_cutoff = p_cutoff
        self.source_cutoff = source_cutoff
        self.bend = bend
        if phase == "gravity":
            p_phase = -0.3209109977740862961
            x_phase = 1.6732632256093569164
        else:
            p_phase = -0.1
            x_phase = 1.7
        self.p = np.exp(-1 / 17 + 1j * p_phase)
        self.x = np.exp(-1 + 1j * x_phase)
        self.q = self.x**3 / self.p
        self.P, self.Q, self.X = abs(self.p), abs(self.q), abs(self.x)
        self.f1 = 1 - (1 - self.x)**3 / ((1 - self.p) * (1 - self.q))
        m = np.arange(1, source_cutoff + 1)
        self.gm = (
            3 * (self.x**m - self.x**(2 * m))
            / ((1 - self.p**m) * (1 - self.q**m))
            - self.q**m / (1 - self.q**m)
        )
        self.vector = self.p ** np.arange(1, p_cutoff + 1)
        self.inner_angle = (np.arange(quadrature) + 0.5) * np.pi / quadrature
        inner_u = self.inner_angle + 1j * bend * np.sin(self.inner_angle)
        self.inner = np.cos(inner_u)
        self.inner_weight = (1 + 1j * bend * np.cos(self.inner_angle)) / quadrature
        outer_angle = np.arange(1, quadrature + 1) * np.pi / (quadrature + 1)
        outer_u = outer_angle + 1j * bend * np.sin(outer_angle)
        self.outer = np.cos(outer_u)
        self.projection = (
            chebyshev_u(self.outer, degree)
            * (2 * np.sin(outer_u)**2
               * (1 + 1j * bend * np.cos(outer_angle)) / (quadrature + 1))
        )
        self.inner_t = chebyshev_t(self.inner, degree)
        self.density_columns = np.vstack(
            [np.ones(quadrature), 2 * self.inner_t[1:]]
        ).T
        self.evaluations = 0

    def radius(self, d):
        focal = abs(d) * np.exp(abs(self.bend)) + abs(1 - d)
        return focal + np.sqrt(max(0, focal * focal - 1))

    def vector_kernel(self, d, left, right):
        # Expanded around x=y=1 to avoid cancellation of O(1) terms.
        dx = d * (left[None, :, None] - 1)
        dy = d * (right[None, None, :] - 1)
        v = self.vector[:, None, None]
        one_minus = (1 - v)**2
        denominator = (
            one_minus * (one_minus - 4 * v * (dx + dy + dx * dy))
            + 4 * v * v * (dx - dy)**2
        )
        numerator = v * (one_minus + (1 + v * v) * dy - 2 * v * dx)
        kernel = -2 * np.sum(numerator / denominator, axis=0)
        clearance = np.min(abs(denominator) / abs(one_minus)**2)
        return kernel, float(clearance)

    def solve_density(self, d, coupling):
        self.evaluations += 1
        b0 = self.radius(d)
        if not np.isfinite(b0) or self.X * b0 * b0 >= 0.985:
            raise ValueError("Endpoint exits the protected chiral series domain.")
        left = 1 - d + d * self.outer
        right = 1 - d + d * self.inner
        vector, clearance = self.vector_kernel(d, self.outer, self.inner)
        source = (
            2 * (chebyshev_u(left, self.source_cutoff).T * self.gm)
            @ chebyshev_t(right, self.source_cutoff)[1:]
        )
        kernel = coupling * (vector + source)
        kernel += (1 - coupling) * 2 * self.f1 * right[None, :]
        projected = (
            d / 2 * self.projection @ (kernel * self.inner_weight)
            @ self.density_columns
        )
        matrix = np.eye(self.degree) - projected[:, 1:]
        coefficients = np.linalg.solve(matrix, projected[:, 0])
        endpoint = 1 + 2 * np.sum(
            coefficients * (-1.0) ** np.arange(1, self.degree + 1)
        )
        return coefficients, endpoint, matrix, clearance, b0

    def residual(self, value, coupling):
        d = complex(*value)
        try:
            endpoint = self.solve_density(d, coupling)[1]
            return [endpoint.real, endpoint.imag]
        except (ValueError, np.linalg.LinAlgError, FloatingPointError):
            return [1e4 + value[0], 1e4 + value[1]]

    def vector_zero_hits(self, d):
        """Exact quadratic reduction, evaluated numerically on the straight cut."""
        if self.bend:
            return self.curved_vector_zero_hits(d)
        b0 = self.radius(d)
        last = int(np.floor(np.log(b0 * b0) / (-np.log(self.P))))
        hits = []
        for n in range(1, last + 1):
            v = self.p**n
            k = ((1 - v) / (1 + v))**2
            coefficients = np.array([
                k, 2 * k * (1 - d) / d,
                k * ((1 - d) / d)**2 - (1 - v)**2 / (4 * v * d * d),
            ])
            for midpoint in np.roots(coefficients.imag):
                if abs(midpoint.imag) > 1e-8 or abs(midpoint.real) > 1:
                    continue
                midpoint = float(midpoint.real)
                square = np.polyval(coefficients, midpoint)
                if abs(square.imag) > 1e-7 or square.real < 0:
                    continue
                half = float(np.sqrt(square.real))
                if half <= 1 - abs(midpoint) + 1e-8:
                    hits.append({
                        "factor": n, "t": midpoint + half, "s": midpoint - half,
                    })
        return hits

    def curved_vector_zero_hits(self, d):
        """Light two-variable zero discovery; absence is not a certificate."""
        b0 = self.radius(d)
        last = int(np.floor(np.log(b0 * b0) / (-np.log(self.P))))
        hits = []
        angles = self.inner_angle[::2]
        curve = np.cos(angles + 1j * self.bend * np.sin(angles))
        dx, dy = d * (curve[:, None] - 1), d * (curve[None, :] - 1)
        for n in range(1, last + 1):
            v = self.p**n
            b = (1 - v)**2
            grid = b * (b - 4 * v * (dx + dy + dx * dy)) + 4 * v * v * (dx - dy)**2
            seeds = np.argpartition(abs(grid).ravel(), 4)[:4]

            def equation(parameters):
                u = parameters + 1j * self.bend * np.sin(parameters)
                left, right = d * (np.cos(u) - 1)
                value = (
                    b * (b - 4 * v * (left + right + left * right))
                    + 4 * v * v * (left - right)**2
                ) / b**2
                return [value.real, value.imag]

            for seed in seeds:
                i, j = np.unravel_index(seed, grid.shape)
                solution = root(
                    equation, [angles[i], angles[j]],
                    options={"xtol": 1e-9, "maxfev": 50},
                )
                if (np.linalg.norm(equation(solution.x)) < 1e-8
                        and np.all(solution.x >= 0)
                        and np.all(solution.x <= np.pi)):
                    hits.append({
                        "factor": n, "angle_pair": solution.x.tolist(),
                    })
                    break
        return hits

    def source_tail(self, scale, moment):
        n = self.source_cutoff + 1

        def geometric(r):
            base = r**n / (1 - r)
            return base if moment == 0 else base * (n + r / (1 - r))

        return (
            3 * (geometric(self.X * scale) + geometric(self.X**2 * scale))
            / ((1 - self.P**n) * (1 - self.Q**n))
            + geometric(self.Q * scale) / (1 - self.Q**n)
        )

    def action(self, d, coefficients, coupling):
        qvalues = 1 + 2 * coefficients @ self.inner_t[1:]
        weights = qvalues * self.inner_weight
        xvalues = 1 - d + d * self.inner
        moments = chebyshev_t(xvalues, self.source_cutoff)[1:] @ weights
        haar = np.log(d) / 2 - np.sum(
            coefficients**2 / np.arange(1, self.degree + 1)
        )
        # Anchor the continuous rectangular logarithm at x=y=1.
        grid = np.concatenate(([1.0], self.inner))
        dx = d * (grid[None, :, None] - 1)
        dy = d * (grid[None, None, :] - 1)
        v = self.vector[:, None, None]
        one_minus = (1 - v)**2
        denominator = (
            one_minus * (one_minus - 4 * v * (dx + dy + dx * dy))
            + 4 * v * v * (dx - dy)**2
        )
        phase = np.unwrap(np.unwrap(np.angle(denominator), axis=1), axis=2)
        anchor = 4 * np.angle(1 - self.vector)
        phase += (anchor - phase[:, 0, 0])[:, None, None]
        logarithm = np.log(abs(denominator)) + 1j * phase
        vector = weights @ np.sum(logarithm[:, 1:, 1:], axis=0) @ weights / 4
        source = np.sum(
            self.gm * moments**2 / np.arange(1, self.source_cutoff + 1)
        )
        physical = haar + coupling * (vector + source)
        physical += (1 - coupling) * self.f1 * moments[0]**2
        return physical, {
            "haar": pair(haar), "vector": pair(vector), "nonvector": pair(source),
            "moment_one": pair(moments[0]),
            "quadrature_density_variation": float(np.sum(abs(weights))),
        }

    def summarize(self, d, coupling):
        coefficients, endpoint, matrix, clearance, b0 = self.solve_density(d, coupling)
        value, parts = self.action(d, coefficients, coupling)
        scale = b0 * b0
        pfirst = self.P ** (self.p_cutoff + 1)
        kernel_tail = (
            2 * b0 * pfirst / ((1 - self.P) * (1 - scale * pfirst)**2)
            + 2 / b0 * self.source_tail(scale, 1)
        )
        variation = parts["quadrature_density_variation"]
        action_tail = variation**2 * (
            scale * pfirst / ((1 - self.P) * (1 - scale * pfirst))
            + self.source_tail(scale, 0) / (self.source_cutoff + 1)
        )
        return {
            "bath_coupling": coupling, "endpoint_d": pair(d),
            "soft_edge_residual": float(abs(endpoint)),
            "matrix_condition_number": float(np.linalg.cond(matrix)),
            "sampled_vector_denominator_ratio_min": clearance,
            "whole_straight_cut_radius_formula": float(b0),
            "chiral_geometric_ratio": float(self.X * scale),
            "analytic_kernel_tail_formula_value": float(kernel_tail),
            "analytic_action_tail_formula_value": float(action_tail),
            "last_four_density_coefficients_max": float(max(abs(coefficients[-4:]))),
            "coefficients": [pair(v) for v in coefficients],
            "straight_cut_vector_zero": self.vector_zero_hits(d),
            "candidate_action": pair(value),
            "action_parts": parts,
        }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=["gravity", "strong"], default="gravity")
    parser.add_argument("--degree", type=int, default=24)
    parser.add_argument("--quadrature", type=int, default=64)
    parser.add_argument("--p-cutoff", type=int, default=480)
    parser.add_argument("--source-cutoff", type=int, default=80)
    parser.add_argument("--step", type=float, default=0.1)
    parser.add_argument("--bend", type=float, default=0.0)
    parser.add_argument("--start-coupling", type=float, default=0.0)
    parser.add_argument("--seed-file")
    args = parser.parse_args()
    started = time.monotonic()
    model = FullCut(
        args.phase, args.degree, args.quadrature, args.p_cutoff, args.source_cutoff,
        args.bend,
    )
    g = model.f1 + np.sqrt(model.f1) * np.sqrt(model.f1 - 1)
    d = 1 / g
    coupling = args.start_coupling
    if args.seed_file:
        seed = json.loads(Path(args.seed_file).read_text())
        selected = min(
            seed["accepted"], key=lambda row: abs(row["bath_coupling"] - coupling)
        )
        d = complex(*selected["endpoint_d"])
        initial = root(
            lambda value: model.residual(value, coupling), pair(d),
            options={"xtol": 2e-9, "maxfev": 45},
        )
        assert np.linalg.norm(model.residual(initial.x, coupling)) < 1e-7
        d = complex(*initial.x)
    step = args.step
    accepted = [model.summarize(d, coupling)]
    failures = []
    print(json.dumps({
        "stage": "initial", "phase": args.phase, "f1": pair(model.f1),
        "endpoint_d": pair(d), "candidate_action": accepted[-1]["candidate_action"],
    }), flush=True)
    while coupling < 1 and time.monotonic() - started < 170:
        target = min(1.0, coupling + step)
        solution = root(
            lambda value: model.residual(value, target), pair(d),
            method="hybr", options={"xtol": 2e-9, "maxfev": 45},
        )
        proposed = complex(*solution.x)
        residual = np.linalg.norm(model.residual(solution.x, target))
        hits = model.vector_zero_hits(proposed) if residual < 1e-7 else []
        if (residual < 1e-7 and not hits
                and abs(proposed - d) < max(0.15, 4 * abs(d))):
            coupling, d = target, proposed
            row = model.summarize(d, coupling)
            accepted.append(row)
            print(json.dumps({
                "stage": "accepted", "bath_coupling": coupling, "endpoint_d": pair(d),
                "action": row["candidate_action"],
                "condition": row["matrix_condition_number"],
                "vector_ratio_min": row["sampled_vector_denominator_ratio_min"],
                "density_tail": row["last_four_density_coefficients_max"],
                "elapsed_seconds": time.monotonic() - started,
            }), flush=True)
            step = min(args.step, 1.4 * step)
        else:
            failures.append({
                "coupling": target, "endpoint_attempt": pair(proposed),
                "residual": float(residual), "root_message": str(solution.message),
                "straight_cut_vector_zero": hits,
            })
            step /= 2
            if step < 0.002:
                break
    result = {
        "scope": (
            "Full correlated source one-cut numerical discovery with exact rational "
            "vector kernel and analytic physical cutoff-tail formulas. Matrix, "
            "quadrature, root, branch unwrapping and density tails are not certified. "
            "Straight-cut vector-zero intersections are rejected using the exact "
            "quadratic test evaluated numerically. No positive filling, "
            "original-cycle incidence or signed pressure claimed."
        ),
        "phase": args.phase, "f1": pair(model.f1),
        "degree": args.degree, "quadrature": args.quadrature,
        "contour_bend": args.bend,
        "p_cutoff": args.p_cutoff, "source_cutoff": args.source_cutoff,
        "computation_thread_limit": 1, "kernel_evaluations": model.evaluations,
        "reached_full_physical_source": coupling == 1.0,
        "accepted": accepted, "failed_attempt": failures,
        "elapsed_seconds": time.monotonic() - started,
    }
    output = Path(__file__).with_name(
        "full-physical-one-cut-discovery-59-" + args.phase
        + "-j" + str(args.degree) + "-q" + str(args.quadrature)
        + (("-bend" + str(args.bend).replace("-", "m").replace(".", "p")) if args.bend else "")
        + ".json"
    )
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "stage": "complete", "reached_full_physical_source": coupling == 1.0,
        "last_coupling": coupling, "output": output.name,
        "elapsed_seconds": time.monotonic() - started,
    }), flush=True)


if __name__ == "__main__":
    main()
