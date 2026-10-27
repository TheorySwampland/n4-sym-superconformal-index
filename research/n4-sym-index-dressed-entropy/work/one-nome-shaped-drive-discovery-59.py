# /// script
# dependencies = ["numpy", "scipy", "cvxpy"]
# ///
"""Bounded shaped-cycle discovery with the complete vector Green kernel.

Floating optimization and a sampled measure grid are discovery only. Every
physical source mode beyond the chiral head has an explicit analytic tail;
omitted heat-Green modes have favorable sign for an upper construction.
"""

import argparse
import json
import math
import runpy
import time
from pathlib import Path

import cvxpy as cp
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize


REFERENCE = runpy.run_path(str(Path(__file__).with_name("one-nome-first-drive-discovery-59.py")))
SOURCE = REFERENCE["source"]


def green_lattice(nome, heat, cutoff):
    ell, alpha = -np.log(abs(nome)), np.angle(nome)
    first, second, weight = [], [], []
    for m in range(int(math.sqrt(cutoff)) + 1):
        radius = math.sqrt(max(0.0, cutoff - m * m))
        lower = math.ceil((m * alpha - ell * radius) / (2 * np.pi))
        upper = math.floor((m * alpha + ell * radius) / (2 * np.pi))
        for n in range(lower, upper + 1):
            if m == 0 and n <= 0:
                continue
            ky = (2 * np.pi * n - m * alpha) / ell
            lam = m * m + ky * ky
            if 0 < lam <= cutoff:
                first.append(m)
                second.append(ky)
                weight.append(np.exp(-heat * lam) / (ell * lam))
    return np.asarray(first), np.asarray(second), np.asarray(weight)


class Discovery:
    def __init__(self, args):
        self.args = args
        self.theta = -np.pi + (np.arange(args.grid) + 0.5) * 2 * np.pi / args.grid
        self.shape_basis = np.sin(np.outer(self.theta, np.arange(1, args.degree + 1)))
        self.shape_derivative = np.cos(np.outer(self.theta, np.arange(1, args.degree + 1))) * np.arange(1, args.degree + 1)
        self.check_basis = np.sin(np.outer(np.linspace(-np.pi, np.pi, 1024, endpoint=False), np.arange(1, args.degree + 1)))
        first_moment_factor = np.sinc(1 / args.grid) if args.kernel in ["product", "hybrid"] else 1.0
        self.constraint = np.vstack([np.ones(args.grid), first_moment_factor * np.cos(self.theta), first_moment_factor * np.sin(self.theta)])
        self.null = null_space(self.constraint)
        target = np.array([1.0, args.r, 0.0])
        self.origin = self.constraint.T @ np.linalg.solve(self.constraint @ self.constraint.T, target)
        self.p, self.q, self.xs, gg, self.ff = SOURCE(args.alpha, args.beta, args.fast)
        self.gg = gg
        self.haar = REFERENCE["haar_cell_kernel"](args.grid) if args.kernel in ["product", "hybrid"] else None
        self.modes = np.arange(1, args.fast + 1)
        qq = self.q**self.modes
        self.hm = gg + qq / (1 - qq)
        self.ellp, self.ellq = -np.log(abs(self.p)), -np.log(abs(self.q))
        self.kappa = (1 / self.ellp + 1 / self.ellq) / 2
        self.constant = (self.ellp + self.ellq) / 24
        green_nomes = [self.p] if args.kernel == "hybrid" else [self.p, self.q]
        self.green = [green_lattice(s, args.heat, args.lattice) for s in green_nomes]
        if args.kernel == "hybrid":
            nodes, quadrature = np.polynomial.legendre.leggauss(args.quadrature)
            self.quad_weight = quadrature / 2
            self.node_theta = (self.theta[:, None] + nodes * np.pi / args.grid).ravel()
            self.node_basis = np.sin(np.outer(self.node_theta, np.arange(1, args.degree + 1)))
            self.node_derivative = np.cos(np.outer(self.node_theta, np.arange(1, args.degree + 1))) * np.arange(1, args.degree + 1)
        self.records = []
        self.cache = None

    def hybrid_kernel(self, coefficients):
        size, order = self.args.grid, self.args.quadrature
        theta = self.node_theta
        y = self.node_basis @ coefficients
        dy = self.node_derivative @ coefficients
        difference = theta[:, None] - theta[None, :] + 1j * (y[:, None] - y[None, :])
        real_difference = theta[:, None] - theta[None, :]
        mask = ~np.eye(len(theta), dtype=bool)
        ratio = np.ones_like(difference, dtype=complex)
        ratio[mask] = np.sin(difference[mask] / 2) / np.sin(real_difference[mask] / 2)
        regular = 2 * np.log(np.abs(ratio))
        np.fill_diagonal(regular, np.log1p(dy**2))
        regular_cell = np.einsum("a,iajb,b->ij", self.quad_weight, regular.reshape(size, order, size, order), self.quad_weight)
        cotangent = np.zeros_like(difference, dtype=complex)
        cotangent[mask] = 1 / np.tan(difference[mask] / 2)
        y_mean = y.reshape(size, order) @ self.quad_weight
        y_square = y.reshape(size, order)**2 @ self.quad_weight
        matrix = 0.5 * (self.haar + regular_cell) + self.ellp / 12
        matrix += (y_square[:, None] + y_square[None, :] - 2 * np.outer(y_mean, y_mean)) / (2 * self.ellp)
        mm, ky, ww = self.green[0]
        features = np.exp(1j * (mm[:, None] * theta + ky[:, None] * y))
        feature_cell = features.reshape(len(mm), size, order) @ self.quad_weight
        matrix -= 2 * np.real((feature_cell.conj().T * ww) @ feature_cell)
        a = np.exp(1j * self.modes[:, None] * theta - self.modes[:, None] * y)
        b = np.exp(-1j * self.modes[:, None] * theta + self.modes[:, None] * y)
        acell = a.reshape(len(self.modes), size, order) @ self.quad_weight
        bcell = b.reshape(len(self.modes), size, order) @ self.quad_weight
        coefficient = (self.gg / self.modes)[:, None]
        matrix += np.real(acell.T @ (coefficient * bcell) + bcell.T @ (coefficient * acell))
        return (matrix + matrix.T) / 2, y, dy, cotangent, features, a, b

    def product_kernel(self, coefficients):
        y = self.shape_basis @ coefficients
        dy = self.shape_derivative @ coefficients
        angles = self.theta + 1j * y
        difference = angles[:, None] - angles[None, :]
        original = self.theta[:, None] - self.theta[None, :]
        mask = ~np.eye(len(y), dtype=bool)
        ratio = np.ones_like(difference, dtype=complex)
        ratio[mask] = np.sin(difference[mask] / 2) / np.sin(original[mask] / 2)
        regular = 2 * np.log(np.abs(ratio))
        np.fill_diagonal(regular, np.log1p(dy**2))
        force = np.zeros_like(difference, dtype=complex)
        force[mask] = 1 / np.tan(difference[mask] / 2)
        z = np.exp(1j * difference)
        minimum_vector_factor = math.inf
        for first in range(1, self.args.vector + 1, 16):
            kk = np.arange(first, min(first + 16, self.args.vector + 1))
            powers = self.p**kk[:, None, None]
            forward, backward = powers * z, powers / z
            df, db = 1 - forward, 1 - backward
            minimum_vector_factor = min(minimum_vector_factor, float(np.abs(df).min()), float(np.abs(db).min()))
            regular += (np.log(np.abs(df)) + np.log(np.abs(db))).sum(axis=0)
            force += (1j * (backward / db - forward / df)).sum(axis=0)
        for first in range(1, self.args.fast + 1, 16):
            mm = np.arange(first, min(first + 16, self.args.fast + 1))
            zm = np.exp(1j * mm[:, None, None] * difference)
            regular += np.real(((self.gg[mm - 1] / mm)[:, None, None] * (zm + 1 / zm)).sum(axis=0))
            force += (1j * self.gg[mm - 1, None, None] * (zm - 1 / zm)).sum(axis=0)
        matrix = self.haar + regular
        return (matrix + matrix.T) / 2, y, dy, force, minimum_vector_factor

    def kernel(self, coefficients):
        y = self.shape_basis @ coefficients
        diff_y = y[:, None] - y[None, :]
        matrix = np.full((len(y), len(y)), 2 * self.constant)
        matrix += self.kappa * diff_y**2
        green_values = []
        for mm, kk, ww in self.green:
            features = np.exp(1j * (mm[:, None] * self.theta + kk[:, None] * y))
            matrix -= 2 * np.real((features.conj().T * ww) @ features)
            green_values.append(features)
        a = np.exp(1j * self.modes[:, None] * self.theta - self.modes[:, None] * y)
        b = np.exp(-1j * self.modes[:, None] * self.theta + self.modes[:, None] * y)
        coefficient = (self.hm / self.modes)[:, None]
        matrix += np.real(a.T @ (coefficient * b) + b.T @ (coefficient * a))
        return (matrix + matrix.T) / 2, y, green_values, a, b

    def evaluate(self, coefficients):
        if self.cache is not None and np.array_equal(self.cache[0], coefficients):
            return self.cache[1:]
        if self.args.kernel == "hybrid":
            matrix, y, dy, cotangent, hybrid_features, a, b = self.hybrid_kernel(coefficients)
            minimum_vector_factor = None
        elif self.args.kernel == "product":
            matrix, y, dy, force, minimum_vector_factor = self.product_kernel(coefficients)
        else:
            matrix, y, green_values, a, b = self.kernel(coefficients)
            minimum_vector_factor = None
        reduced = self.null.T @ matrix @ self.null
        reduced = (reduced + reduced.T) / 2
        maximum_eigenvalue = float(np.linalg.eigvalsh(reduced)[-1])
        correction = max(0.0, maximum_eigenvalue + 1e-9)
        corrected = matrix - correction * np.eye(self.args.grid)
        qred = self.null.T @ corrected @ self.null
        variable = cp.Variable(self.null.shape[1])
        weights = self.origin + self.null @ variable
        objective = (
            -0.5 * cp.quad_form(variable, cp.psd_wrap(-(qred + qred.T) / 2))
            + (self.null.T @ corrected @ self.origin) @ variable
            + 0.5 * self.origin @ corrected @ self.origin
        )
        problem = cp.Problem(cp.Maximize(objective), [weights >= 0])
        problem.solve(solver="CLARABEL", tol_gap_abs=1e-9, tol_gap_rel=1e-9, tol_feas=1e-10)
        if weights.value is None:
            raise RuntimeError(problem.status)
        w = np.asarray(weights.value).ravel()
        heat_cost = self.kappa * self.args.heat if self.args.kernel == "green" else self.args.heat / (2 * self.ellp) if self.args.kernel == "hybrid" else 0.0
        value = float(problem.value + correction / 2 + heat_cost)
        if self.args.kernel == "hybrid":
            wn = (w[:, None] * self.quad_weight).ravel()
            gradient = -0.5 * (wn * (cotangent.imag @ wn)) @ self.node_basis
            gradient += 0.5 * ((wn**2) * dy / (1 + dy**2)) @ self.node_derivative
            mean_y = wn @ y
            gradient += ((wn * y) @ self.node_basis - mean_y * (wn @ self.node_basis)) / self.ellp
            _, ky, ww = self.green[0]
            mean = hybrid_features @ wn
            tangent = hybrid_features @ (wn[:, None] * self.node_basis)
            gradient -= 2 * np.real((ww * mean.conj() * 1j * ky) @ tangent)
            amean, bmean = a @ wn, b @ wn
            atangent = a @ (wn[:, None] * self.node_basis)
            btangent = b @ (wn[:, None] * self.node_basis)
            gradient += np.real((self.gg * (-bmean)) @ atangent + (self.gg * amean) @ btangent)
        elif self.args.kernel == "product":
            gradient = -(w * (force.imag @ w)) @ self.shape_basis
            gradient += ((w**2) * dy / (1 + dy**2)) @ self.shape_derivative
        else:
            gradient = np.zeros(self.args.degree)
            mean_y = w @ y
            for j, basis in enumerate(self.shape_basis.T):
                gradient[j] = 2 * self.kappa * (w @ (y * basis) - mean_y * (w @ basis))
            for features, (_, ky, ww) in zip(green_values, self.green):
                mean = features @ w
                tangent = features @ (w[:, None] * self.shape_basis)
                gradient -= 2 * np.real((ww * mean.conj() * 1j * ky) @ tangent)
            amean, bmean = a @ w, b @ w
            atangent = a @ (w[:, None] * self.shape_basis)
            btangent = b @ (w[:, None] * self.shape_basis)
            gradient += np.real((self.hm * (-bmean)) @ atangent + (self.hm * amean) @ btangent)
        # The envelope derivative is exact for the sampled concave problem.
        # A positive correction is recorded and flagged: its derivative is not used.
        record = {
            "coefficients": np.asarray(coefficients).tolist(),
            "energy_upper_discrete": value,
            "unadjusted_energy_at_weights": float(0.5 * w @ matrix @ w + heat_cost),
            "reduced_maximum_eigenvalue": maximum_eigenvalue,
            "concavity_correction": correction,
            "maximum_sampled_height": float(np.max(np.abs(self.check_basis @ coefficients))),
            "gradient": gradient.tolist(),
            "support_bins": int(np.count_nonzero(w > 1e-7)),
            "qp_status": problem.status,
            "minimum_sampled_vector_factor": minimum_vector_factor,
        }
        self.records.append(record)
        print(json.dumps(record), flush=True)
        self.cache = (np.array(coefficients), value, gradient, w)
        return value, gradient, w


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--grid", type=int, default=48)
    parser.add_argument("--kernel", choices=["green", "product", "hybrid"], default="green")
    parser.add_argument("--degree", type=int, default=5)
    parser.add_argument("--r", type=float, default=0.94)
    parser.add_argument("--heat", type=float, default=0.002)
    parser.add_argument("--lattice", type=float, default=5000)
    parser.add_argument("--fast", type=int, default=256)
    parser.add_argument("--vector", type=int, default=512)
    parser.add_argument("--quadrature", type=int, default=8)
    parser.add_argument("--height", type=float, default=0.45)
    parser.add_argument("--steps", type=int, default=40)
    parser.add_argument("--alpha", type=float, default=0.3209109977740862961)
    parser.add_argument("--beta", type=float, nargs=3, default=[-1.6732632256093569164] * 3)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    start = time.monotonic()
    discovery = Discovery(args)
    initial = np.zeros(args.degree)
    initial[0] = 0.15 * args.r
    constraints = [
        {"type": "ineq", "fun": lambda v: args.height - discovery.check_basis @ v,
         "jac": lambda v: -discovery.check_basis},
        {"type": "ineq", "fun": lambda v: args.height + discovery.check_basis @ v,
         "jac": lambda v: discovery.check_basis},
    ]
    result = minimize(
        lambda v: discovery.evaluate(v)[0], initial,
        jac=lambda v: discovery.evaluate(v)[1], method="SLSQP", constraints=constraints,
        options={"maxiter": args.steps, "ftol": 2e-7, "disp": False},
    )
    final_value, final_gradient, weights = discovery.evaluate(result.x)
    diagnostics = {}
    if args.kernel == "product":
        matrix, y, dy, force, vector_distance = discovery.product_kernel(result.x)
        support = weights > 1e-7
        potential = matrix @ weights
        multiplier = np.linalg.lstsq(discovery.constraint[:, support].T, potential[support], rcond=None)[0]
        full_force = force @ weights
        diagnostics = {
            "sampled_force_real": full_force.real.tolist(),
            "sampled_force_imaginary": full_force.imag.tolist(),
            "sampled_force_imaginary_rms": float(np.sqrt(weights @ full_force.imag**2)),
            "sampled_force_imaginary_max_on_support": float(np.max(np.abs(full_force.imag[support]))),
            "potential_constraint_multipliers": multiplier.tolist(),
            "potential_fit_max_on_support": float(np.max(np.abs(potential[support] - discovery.constraint[:, support].T @ multiplier))),
            "sampled_shape_derivative_max": float(np.max(np.abs(dy))),
            "sufficient_zero_free_derivative_threshold": float(discovery.ellp / abs(np.angle(discovery.p))),
            "minimum_sampled_vector_factor": vector_distance,
            "height_at_nodes": y.tolist(),
        }
    payload = {
        "status": "discovery only; finite angular grid and floating optimization are not continuum or interval certificates",
        "phase": {"alpha": args.alpha, "betas": args.beta},
        "r": args.r, "grid": args.grid, "degree": args.degree, "kernel": args.kernel,
        "heat": args.heat, "lattice_lambda_cutoff": args.lattice,
        "green_pair_counts": [len(item[0]) for item in discovery.green],
        "fast_chiral_cutoff": args.fast,
        "cell_quadrature_order": args.quadrature if args.kernel == "hybrid" else None,
        "optimizer_success": bool(result.success), "optimizer_message": result.message,
        "final_coefficients": result.x.tolist(), "final_energy_discrete": final_value,
        "final_gradient": final_gradient.tolist(), "final_weights": weights.tolist(),
        "theta": discovery.theta.tolist(),
        "diagnostics": diagnostics,
        "records": discovery.records, "elapsed_seconds": time.monotonic() - start,
    }
    args.output.write_text(json.dumps(payload, indent=2) + "\n")
    print("saved", args.output, "seconds", payload["elapsed_seconds"], flush=True)


if __name__ == "__main__":
    main()
