#!/usr/bin/env python3
"""Bounded full-kernel curved-circle Fredholm diagnostic, not a pressure proof.

Execution: uv run --with numpy --with scipy <this-file> [--output <json>]
All arrays use one CPU thread. No finite-rank table is evaluated.
"""
import os
for thread_variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[thread_variable] = "1"

import argparse
import json
import resource
import time
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares


def pair(z):
    return [float(np.real(z)), float(np.imag(z))]


def regular_cot(z):
    z = np.asarray(z, dtype=complex)
    small = np.abs(z) < 1e-3
    out = np.empty_like(z)
    out[small] = -z[small] / 6 - z[small] ** 3 / 360 - z[small] ** 5 / 15120 - z[small] ** 7 / 604800
    out[~small] = 1 / np.tan(z[~small] / 2) - 2 / z[~small]
    return out


def stieltjes(z, degree):
    """U-moment of semicircle/(z-y), divided by two; outside-cut branch."""
    z = np.asarray(z, dtype=complex)
    root = np.sqrt(z * z - 1)
    w = z - root
    w = np.where(abs(w) <= 1, w, z + root)
    return w[:, None] ** np.asarray(degree)[None, :]


def chart(x, a, h):
    """Return the angular coordinate T, dT/dx and W'/W on C_h."""
    b = h / (np.sqrt(1 + h * h) + 1)
    s = 1j * b
    c = (1 - s) / (1 + s)
    x = np.asarray(x, dtype=complex)
    W = 1 + s * s + 2 * s * np.cos(a * x)
    T = 2 * np.arctan(c * np.tan(a * x / 2))
    derivative = a * (1 - s * s) / W
    logarithmic_derivative = -2 * s * a * np.sin(a * x) / W
    return T, derivative, logarithmic_derivative


class CompleteKernel:
    def __init__(self, product_cutoff=500, source_tolerance=2e-14):
        self.p = np.exp(-3.9 / 51 - 5j * np.pi / 102)
        self.t = 0.8 * np.exp(-1j * np.pi / 32)
        self.P = abs(self.p)
        self.q = self.p ** np.arange(1, product_cutoff + 1)
        self.source_tolerance = source_tolerance
        self.hcrit = (1 - self.P) / np.sqrt(abs(1 - self.p) ** 2 - (1 - self.P) ** 2)
        m = np.arange(1, 501)
        B = np.sum(m * self.t ** m / abs(1 - self.p ** m))
        D = np.sum(self.q / (1 - self.q) ** 2)
        self.g = B - D + 1 / 12

    def source(self, T):
        T = np.asarray(T, dtype=complex)
        height = float(np.max(abs(T.imag)))
        r = abs(self.t) * np.exp(height)
        if r >= 0.98:
            raise ValueError(f"Source ratio {r} is outside the bounded series chart")
        M = max(320, int(np.ceil(np.log(self.source_tolerance * (1 - r) / 2) / np.log(r))))
        m = np.arange(1, M + 1)
        activity = self.t ** m / abs(1 - self.p ** m)
        result = np.sin(T.ravel()[:, None] * m) @ activity
        tail = r ** (M + 1) / ((1 - r) * (1 - self.P ** (M + 1)))
        return result.reshape(T.shape), {"cutoff": M, "height": height, "ratio": r, "tail_bound": float(tail)}

    def vector_force(self, delta):
        delta = np.asarray(delta, dtype=complex)
        e = np.exp(1j * delta)
        inverse = 1 / e
        sine = np.sin(delta)
        out = np.zeros_like(delta)
        minimum_factor = np.inf
        for start in range(0, len(self.q), 16):
            q = self.q[start:start + 16].reshape((-1,) + (1,) * delta.ndim)
            first = 1 - q * e
            second = 1 - q * inverse
            minimum_factor = min(minimum_factor, float(np.min(abs(first))), float(np.min(abs(second))))
            out += np.sum(2 * q * sine / (first * second), axis=0)
        H = float(np.max(abs(delta.imag)))
        tail = 2 * np.cosh(H) * self.P ** (len(self.q) + 1) / ((1 - self.P) * (1 - self.P ** (len(self.q) + 1) * np.exp(H)) ** 2)
        return out, {"cutoff": len(self.q), "height": H, "tail_bound": float(tail), "sampled_minimum_factor": minimum_factor}

    def fields(self, x, y, a, h, clear_poles=4):
        Tx, derivative, logW = chart(x, a, h)
        Ty = chart(y, a, h)[0]
        source, source_info = self.source(Tx)
        vector, vector_info = self.vector_force(Tx[:, None] - Ty[None, :])
        kernel = a * regular_cot(a * (x[:, None] - y[None, :])) + derivative[:, None] * vector
        rhs = 2 * derivative * source + logW
        b = h / (np.sqrt(1 + h * h) + 1)
        s = 1j * b
        zx = np.exp(1j * Tx)
        poles = []
        for ell in range(1, clear_poles + 1):
            for sign in (-1, 1):
                translated = zx * self.p ** (sign * ell)
                coordinate = (translated - s) / (1 - s * translated)
                preimage = np.log(coordinate) / (1j * a)
                pole_derivative = chart(preimage, a, h)[1]
                residue = derivative / pole_derivative
                kernel -= residue[:, None] / (preimage[:, None] - y[None, :])
                poles.append((preimage, residue))
        return kernel, rhs, {"source": source_info, "vector": vector_info,
                            "pulled_source_tail_bound": float(2 * np.max(abs(derivative)) * source_info["tail_bound"]),
                            "pulled_pair_tail_bound": float(np.max(abs(derivative)) * vector_info["tail_bound"])}, poles


class CircleFredholm:
    def __init__(self, kernel, size=24, projection_count=96, integration_count=128, clear_poles=4):
        self.kernel = kernel
        self.size = size
        self.projection_count = projection_count
        self.integration_count = integration_count
        self.clear_poles = clear_poles
        self.j = 2 * np.arange(size)
        self.n = self.j + 1
        angles = (np.arange(projection_count) + 0.5) * np.pi / projection_count
        integration_angles = np.arange(1, integration_count + 1) * np.pi / (integration_count + 1)
        self.x = np.cos(angles)
        self.y = np.cos(integration_angles)
        self.project = 2 / projection_count * np.cos(self.n[:, None] * angles)
        self.weighted_basis = (2 / (integration_count + 1) * np.sin(integration_angles) ** 2)[None, :] * np.sin(self.n[:, None] * integration_angles) / np.sin(integration_angles)

    def state(self, a, h):
        kernel, source, tails, poles = self.kernel.fields(self.x, self.y, a, h, self.clear_poles)
        integrated = kernel @ self.weighted_basis.T
        for preimage, residue in poles:
            integrated += 2 * residue[:, None] * stieltjes(preimage, self.n)
        K = self.project @ integrated
        f = self.project @ source
        A = np.eye(self.size, dtype=complex) + K / 4
        density = np.r_[1 + 0j, np.linalg.solve(A[1:, 1:], f[1:] / 4 - A[1:, 0])]
        endpoint = A[0] @ density - f[0] / 4
        return endpoint, density, {"linear_condition": float(np.linalg.cond(A[1:, 1:])),
                                    "pair_operator_infinity_norm": float(np.linalg.norm(K / 4, np.inf)),
                                    "density_coefficient_l1": float(np.sum(abs(density))), "tail": tails}, A

    def solve(self, initial, max_evaluations=36):
        evaluations = 0
        def fun(v):
            nonlocal evaluations
            evaluations += 1
            try:
                endpoint = self.state(*v)[0]
                return [endpoint.real, endpoint.imag]
            except ValueError:
                return [10 + v[0], 10 + abs(v[1])]
        bound = 0.98 * self.kernel.hcrit
        answer = least_squares(fun, initial, bounds=([0.06, -bound], [0.48, bound]),
                               xtol=1e-11, ftol=1e-11, gtol=1e-11, max_nfev=max_evaluations,
                               x_scale=[0.2, 0.3], diff_step=2e-5)
        endpoint, density, detail, _ = self.state(*answer.x)
        record = {"initial": list(map(float, initial)), "a": float(answer.x[0]), "h": float(answer.x[1]),
                  "angular_endpoint": pair(chart(np.asarray([1.]), *answer.x)[0][0]),
                  "endpoint": pair(endpoint), "endpoint_residual": float(abs(endpoint)),
                  "solver_success": bool(answer.success), "solver_message": str(answer.message),
                  "actual_function_evaluations": evaluations, "nfev": int(answer.nfev),
                  "active_bounds": answer.active_mask.tolist(), "coefficient": list(map(pair, density)), **detail}
        return record, density

    def independent_diagnostic(self, a, h, density, integration_count=256, probe_count=193):
        angles = (np.arange(probe_count) + 0.237) * np.pi / probe_count
        x = np.cos(angles)
        integration_angles = np.arange(1, integration_count + 1) * np.pi / (integration_count + 1)
        y = np.cos(integration_angles)
        basis = np.sin(self.n[:, None] * integration_angles) / np.sin(integration_angles)
        weights = 2 / (integration_count + 1) * np.sin(integration_angles) ** 2 * (density @ basis)
        kernel, source, tails, poles = self.kernel.fields(x, y, a, h, self.clear_poles)
        cauchy = 4 * (density @ np.cos(self.n[:, None] * angles))
        convolution = kernel @ weights
        for preimage, residue in poles:
            convolution += 2 * residue * (stieltjes(preimage, self.n) @ density)
        residual = cauchy + convolution - source
        endpoint = self.state(a, h)[0]
        higher_mode_residual = residual - 4 * endpoint * x
        density_factor = density @ (np.sin(self.n[:, None] * angles) / np.sin(angles))
        full_density = 2 / np.pi * np.sin(angles) * density_factor
        return {"integration_count": integration_count, "probe_count": probe_count,
                "force_absolute": float(np.max(abs(residual))),
                "force_relative": float(np.max(abs(residual)) / max(1, np.max(abs(source)))),
                "force_after_removing_mass_mode": float(np.max(abs(higher_mode_residual))),
                "density_factor_real_minimum": float(np.min(density_factor.real)),
                "density_factor_imaginary_maximum": float(np.max(abs(density_factor.imag))),
                "density_imaginary_l1": float(np.sum(abs(weights.imag))),
                "density_real_negative_mass": float(np.sum(np.maximum(-weights.real, 0))),
                "density_real_minimum": float(np.min(full_density.real)),
                "density_last_four_coefficient_l1": float(np.sum(abs(density[-4:]))),
                "tail": tails}


def save(path, result, started):
    result["elapsed_seconds"] = time.monotonic() - started
    result["max_rss_bytes_macos"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    path.write_text(json.dumps(result, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    parser.add_argument("--size", type=int, default=24)
    parser.add_argument("--projection-count", type=int, default=96)
    parser.add_argument("--integration-count", type=int, default=128)
    parser.add_argument("--max-evaluations", type=int, default=36)
    parser.add_argument("--clear-poles", type=int, default=4)
    args = parser.parse_args()
    started = time.monotonic()
    kernel = CompleteKernel()
    model = CircleFredholm(kernel, args.size, args.projection_count, args.integration_count, args.clear_poles)
    a0 = np.sqrt(2 / kernel.g)
    h0 = -a0.imag / a0.real
    seeds = [[abs(a0), h0], [0.23, 0.35], [0.30, 0.45]]
    result = {"status": "Floating-point full-kernel Fredholm diagnostic; no interval, positive-transport, exterior-gap, or pressure certificate.",
              "p": pair(kernel.p), "t": pair(kernel.t), "hcrit": float(kernel.hcrit),
              "admissible_h_bound": float(0.98 * kernel.hcrit), "quadratic_seed": pair(a0),
              "size": args.size, "projection_count": args.projection_count,
              "cleared_pole_pair_count": args.clear_poles,
              "integration_count": args.integration_count, "seeds": []}
    for seed in seeds:
        record, density = model.solve(seed, args.max_evaluations)
        record["independent_diagnostic"] = model.independent_diagnostic(record["a"], record["h"], density)
        result["seeds"].append(record)
        save(args.output, result, started)
        print(json.dumps({k: v for k, v in record.items() if k not in ("coefficient", "tail")}), flush=True)
        if record["endpoint_residual"] < 1e-8:
            result["candidate_seed_index"] = len(result["seeds"]) - 1
            break
    save(args.output, result, started)
    print(json.dumps({k: result[k] for k in ("elapsed_seconds", "max_rss_bytes_macos")}), flush=True)


if __name__ == "__main__":
    main()
