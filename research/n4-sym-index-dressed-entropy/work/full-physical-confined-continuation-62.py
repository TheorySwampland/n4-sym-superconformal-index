# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""One bounded continuation with the complete vector residue fixed at one.

The only auxiliary change is f_1 -> f_1 + tau. No action is evaluated.
Positive cumulative contours are used in the solve and in a separate
complete-force diagnostic. Floating-point contour and residual checks are
discovery data, not interval certificates or cycle-incidence claims.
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
from numpy.polynomial.chebyshev import chebdiv, chebmul, chebval
from numpy.polynomial.legendre import leggauss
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


def base_mass(value):
    value = np.asarray(value, dtype=complex)
    result = (value - np.sin(value)) / np.pi
    small = abs(value) < 0.1
    v = value[small]
    result[small] = (
        v**3 / 6 - v**5 / 120 + v**7 / 5040
        - v**9 / 362880 + v**11 / 39916800
    ) / np.pi
    return result


class PositiveCurve:
    """Inverse cumulative curve of an exactly factored finite polynomial."""

    def __init__(self, coefficients=None):
        if coefficients is None:
            raw = np.array([1, 1], dtype=complex)
        else:
            raw = np.concatenate(([1 + 0j], 2 * np.asarray(coefficients)))
        self.h, remainder = chebdiv(raw, np.array([1, 1]))
        exact = chebmul(np.array([1, 1]), self.h)
        self.h /= exact[0]
        self.q = exact / exact[0]
        self.factorization_change = float(np.max(abs(self.q - raw)))
        self.factorization_remainder = [pair(v) for v in remainder]
        self.coefficients = self.q[1:] / 2
        self.n = np.arange(1, len(self.q))
        self.slope = chebval(-1, self.h) ** (-1 / 3)
        nodes, weights = leggauss(16)
        self.small_node = (nodes + 1) / 2
        self.small_weight = weights / 2

    def density(self, u):
        return 2 * np.sin(u / 2)**2 * chebval(-np.cos(u), self.h)

    def mass(self, u):
        u = np.asarray(u, dtype=complex)
        result = (
            u + np.sum(
                (self.q[1:] * (-1.0)**self.n / self.n)[:, None]
                * np.sin(self.n[:, None] * u), axis=0,
            )
        ) / np.pi
        small = abs(u) < 0.1
        if np.any(small):
            arg = u[small, None] * self.small_node[None, :]
            integral = (
                self.small_node[None, :]**2
                * np.sinc(arg / (2 * np.pi))**2
                * chebval(-np.cos(arg), self.h)
            ) @ self.small_weight
            result[small] = u[small]**3 * integral / (2 * np.pi)
        return result

    def map(self, v):
        v = np.asarray(v, dtype=float)
        target = base_mass(v)
        u = v.astype(complex) + (self.slope - 1) * np.sin(v)
        for _ in range(30):
            residual = self.mass(u) - target
            step = np.pi * residual / self.density(u)
            if not np.all(np.isfinite(step)):
                raise ValueError("Inverse cumulative Newton left its finite chart.")
            u -= step
            if np.max(abs(step)) < 3e-13:
                break
        error = float(np.max(abs(self.mass(u) - target)))
        if error > 1e-10:
            raise ValueError(f"Inverse cumulative residual {error:g}.")
        derivative = 2 * np.sin(v / 2)**2 / self.density(u)
        return u, derivative, error


class CompleteCut:
    def __init__(self, curve, degree=24, quadrature=64):
        self.degree = degree
        self.quadrature = quadrature
        self.vector_cutoff = 512
        self.source_cutoff = 96
        self.p = np.exp(-1 / 17 - 0.1j)
        self.x = np.exp(-1 + 1.7j)
        self.q = self.x**3 / self.p
        self.P, self.X, self.Q = abs(self.p), abs(self.x), abs(self.q)
        self.f1 = 1 - (1 - self.x)**3 / ((1 - self.p) * (1 - self.q))
        m = np.arange(1, self.source_cutoff + 1)
        self.g = (
            3 * (self.x**m - self.x**(2 * m))
            / ((1 - self.p**m) * (1 - self.q**m))
            - self.q**m / (1 - self.q**m)
        )
        self.vector = self.p ** np.arange(1, self.vector_cutoff + 1)
        inner_v = (np.arange(quadrature) + 0.5) * np.pi / quadrature
        outer_v = np.arange(1, quadrature + 1) * np.pi / (quadrature + 1)
        inner_u, inner_derivative, _ = curve.map(inner_v)
        outer_u, outer_derivative, _ = curve.map(outer_v)
        self.inner = -np.cos(inner_u)
        self.outer = -np.cos(outer_u)
        self.inner_weight = inner_derivative / quadrature
        self.columns = np.vstack(
            [np.ones(quadrature), 2 * chebyshev_t(self.inner, degree)[1:]]
        ).T
        self.projection = (
            chebyshev_u(self.outer, degree)
            * (2 * np.sin(outer_u)**2 * outer_derivative / (quadrature + 1))
        )
        self.evaluations = 0

    def kernel(self, d, left_t, right_t, tau):
        dx = d * (left_t[None, :, None] - 1)
        dy = d * (right_t[None, None, :] - 1)
        v = self.vector[:, None, None]
        b = (1 - v)**2
        denominator = b * (b - 4 * v * (dx + dy + dx * dy)) + 4 * v*v * (dx - dy)**2
        numerator = v * (b + (1 + v*v) * dy - 2 * v * dx)
        vector = -2 * np.sum(numerator / denominator, axis=0)
        left = 1 - d + d * left_t
        right = 1 - d + d * right_t
        source = (
            2 * (chebyshev_u(left, self.source_cutoff).T * self.g)
            @ chebyshev_t(right, self.source_cutoff)[1:]
        )
        source += 2 * tau * right[None, :]
        return vector + source, float(np.min(abs(denominator) / abs(b)**2))

    def density(self, d, tau):
        self.evaluations += 1
        if not np.isfinite(d) or abs(d) > 0.25:
            raise ValueError("Endpoint left the bounded discovery chart.")
        kernel, clearance = self.kernel(d, self.outer, self.inner, tau)
        projected = (
            d / 2 * self.projection @ (kernel * self.inner_weight)
            @ self.columns
        )
        matrix = np.eye(self.degree) - projected[:, 1:]
        c = np.linalg.solve(matrix, projected[:, 0])
        endpoint = 1 + 2 * np.sum(c * (-1.0)**np.arange(1, self.degree + 1))
        return c, endpoint, matrix, clearance

    def equation(self, value, tau):
        try:
            endpoint = self.density(complex(*value), tau)[1]
            return [endpoint.real, endpoint.imag]
        except (ValueError, np.linalg.LinAlgError, FloatingPointError):
            return [1e5 + value[0], 1e5 + value[1]]

    def curve_geometry(self, d, curve):
        v = np.linspace(1e-4, np.pi, 257)
        u, derivative, error = curve.map(v)
        sqrt_d = np.sqrt(d)
        square = np.sqrt(1 - d * np.cos(u / 2)**2)
        log_z = 2j * np.arcsin(sqrt_d * np.cos(u / 2))
        velocity = -1j * sqrt_d * np.sin(u / 2) * derivative / square
        slope = abs(velocity.real / velocity.imag)
        radius = float(np.exp(np.max(abs(log_z.real))))
        return {
            "inverse_mass_residual": error,
            "endpoint_u_error": float(abs(u[-1] - np.pi)),
            "sampled_max_abs_imaginary_u": float(np.max(abs(u.imag))),
            "sampled_min_h_modulus": float(np.min(abs(chebval(-np.cos(u), curve.h)))),
            "sampled_max_logarithmic_graph_slope": float(np.max(slope)),
            "sampled_max_angular_velocity": float(np.max(velocity.imag)),
            "sampled_unfolded_radius": radius,
            "sampled_angular_span": float(2 * np.max(abs(log_z.imag))),
            "sampled_chiral_ratio": float(self.X * radius**2),
            "graph_slope_sufficient_threshold": 10 / 17,
            "scope": "Sampled geometry; no interval enclosure of the entire curve is asserted.",
        }

    def force_diagnostic(self, d, curve, tau, order):
        node, weight = leggauss(order)
        v = (node + 1) * np.pi / 2
        u, _, mass_error = curve.map(v)
        inner_t = -np.cos(u)
        mass_weight = weight * (1 - np.cos(v)) / 2
        outer_v = (np.arange(40) + 0.5) * np.pi / 40
        outer_u, _, _ = curve.map(outer_v)
        outer_t = -np.cos(outer_u)
        kernel, clearance = self.kernel(d, outer_t, inner_t, tau)
        haar = -2 / d * (curve.coefficients @ chebyshev_u(outer_t, len(curve.coefficients)))
        folded = haar + kernel @ mass_weight
        xvalue = 1 - d + d * outer_t
        holonomy = np.sqrt(xvalue*xvalue - 1) * folded
        return holonomy, {
            "quadrature_order": order,
            "mass_sum_error": float(abs(np.sum(mass_weight) - 1)),
            "mass_inverse_residual": mass_error,
            "sampled_vector_clearance": clearance,
            "complete_holonomy_force_rms": float(np.sqrt(np.mean(abs(holonomy)**2))),
            "complete_holonomy_force_max": float(np.max(abs(holonomy))),
        }

    def nodal_tail(self, radius):
        scale = radius**2
        n = self.source_cutoff + 1

        def tail_moment(r):
            return r**n / (1 - r) * (n + r / (1 - r))

        g1 = (
            3 * (tail_moment(self.X * scale) + tail_moment(self.X**2 * scale))
            / ((1 - self.P**n) * (1 - self.Q**n))
            + tail_moment(self.Q * scale) / (1 - self.Q**n)
        )
        first = self.P**(self.vector_cutoff + 1)
        folded = (
            2 * radius * first / ((1 - self.P) * (1 - scale * first)**2)
            + 2 * g1 / radius
        )
        return float(folded)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--resume", action="store_true")
    arguments = parser.parse_args()
    start = time.monotonic()
    target = [4096, 2048, 1024, 512, 256, 128, 64, 48, 32, 24, 16, 12, 8, 6, 4, 3, 2, 1, 0.5, 0.25, 0]
    current_curve = PositiveCurve()
    current_tau = None
    current_d = None
    accepted, rejected = [], []
    degree, quadrature = 24, 64
    source_path = Path(__file__).with_suffix(".json")
    if arguments.resume:
        saved = json.loads(source_path.read_text())
        accepted = saved["accepted"]
        rejected = saved["stopped"]
        previous = accepted[-1]
        current_tau = previous["tau"]
        current_d = complex(*previous["endpoint_d"])
        current_curve = PositiveCurve([complex(*v) for v in previous["coefficients"]])
        for row in accepted:
            row["density_degree"] = saved["density_degree"]
            row["solve_quadrature"] = saved["solve_quadrature"]
        degree, quadrature = 48, 128
        target = [192, 160, 144, 128, 112, 96, 80, 64, 48, 32, 16, 8, 4, 2, 1, 0]
        assert target[0] < current_tau
    total_evaluations = 0
    for tau in target:
        if time.monotonic() - start > 100:
            rejected.append({"tau": tau, "reason": "Bounded 100-second discovery budget reached."})
            break
        model = CompleteCut(current_curve, degree, quadrature)
        if current_d is None:
            f = tau + model.f1
            guess = 1 / (f + np.sqrt(f) * np.sqrt(f - 1))
        else:
            guess = current_d * (current_tau + model.f1) / (tau + model.f1)
        try:
            solution = root(
                model.equation, pair(guess), args=(tau,),
                options={"xtol": 2e-10, "maxfev": 35},
            )
            d = complex(*solution.x)
            c, endpoint, matrix, clearance = model.density(d, tau)
            next_curve = PositiveCurve(c)
            geometry = model.curve_geometry(d, next_curve)
            reference_geometry = model.curve_geometry(d, current_curve)
            force_low, diagnostic_low = model.force_diagnostic(d, next_curve, tau, 96)
            force_high, diagnostic_high = model.force_diagnostic(d, next_curve, tau, 192)
            force_change = float(np.max(abs(force_high - force_low)))
            row = {
                "tau": tau, "physical_target": tau == 0,
                "density_degree": degree, "solve_quadrature": quadrature,
                "endpoint_d": pair(d),
                "soft_endpoint_residual_before_factorization": float(abs(endpoint)),
                "factorization_coefficient_change": next_curve.factorization_change,
                "density_last_four_coefficient_max": float(np.max(abs(c[-4:]))),
                "matrix_condition_number": float(np.linalg.cond(matrix)),
                "reference_kernel_sampled_clearance": clearance,
                "reference_geometry": reference_geometry,
                "positive_filling_geometry": geometry,
                "full_force_check": [diagnostic_low, diagnostic_high],
                "force_quadrature_change_max": force_change,
                "folded_source_tail_formula_at_sampled_radius": model.nodal_tail(
                    max(geometry["sampled_unfolded_radius"], reference_geometry["sampled_unfolded_radius"])
                ),
                "coefficients": [pair(v) for v in c],
                "factored_q_coefficients": [pair(v) for v in next_curve.q],
                "solver_message": str(solution.message),
            }
            reasons = []
            if abs(endpoint) > 1e-8 or next_curve.factorization_change > 1e-8:
                reasons.append("Endpoint/factorization residual exceeds tolerance.")
            if np.max(abs(c[-4:])) > 2e-6:
                reasons.append("Density coefficient tail is unresolved.")
            if diagnostic_high["complete_holonomy_force_max"] > 2e-5 or force_change > 1e-5:
                reasons.append("Independent complete physical force is unresolved.")
            for geo in (geometry, reference_geometry):
                if geo["sampled_max_logarithmic_graph_slope"] >= 0.57:
                    reasons.append("Approaching the sufficient all-vector graph guard.")
                if geo["sampled_max_angular_velocity"] >= 0:
                    reasons.append("The curve fails sampled angular graph monotonicity.")
                if geo["sampled_angular_span"] >= np.pi:
                    reasons.append("The angular chart is too wide for the simple graph guard.")
                if geo["sampled_min_h_modulus"] < 0.25 or geo["sampled_chiral_ratio"] > 0.9:
                    reasons.append("Positive-filling or chiral chart guard is weak.")
            if reasons:
                row["reason"] = reasons
                rejected.append(row)
                print(json.dumps({
                    "status": "stopped", "tau": tau, "reason": reasons,
                    "force_max": diagnostic_high["complete_holonomy_force_max"],
                    "graph_slope": geometry["sampled_max_logarithmic_graph_slope"],
                }), flush=True)
                break
            accepted.append(row)
            current_curve, current_d, current_tau = next_curve, d, tau
            print(json.dumps({
                "status": "accepted_discovery_step", "tau": tau, "d": pair(d),
                "force_max": diagnostic_high["complete_holonomy_force_max"],
                "force_change": force_change,
                "density_tail": row["density_last_four_coefficient_max"],
                "graph_slope": geometry["sampled_max_logarithmic_graph_slope"],
            }), flush=True)
        except Exception as error:
            rejected.append({"tau": tau, "reason": f"{type(error).__name__}: {error}"})
            print(json.dumps({"status": "stopped", "tau": tau, "error": str(error)}), flush=True)
            break
        finally:
            total_evaluations += model.evaluations
    result = {
        "scope": (
            "One new bounded full-vector-strength continuation. The complete physical "
            "bath is retained; only f_1 is augmented by real tau. Each accepted row "
            "is floating-point discovery with a positive inverse-cumulative contour "
            "and independent complete-force checks. Whole-curve interval geometry, "
            "root existence, and original-cycle incidence are not certified here. "
            "No action or pressure is evaluated."
        ),
        "phase": {"p_argument": -0.1, "x_argument": 1.7},
        "vector_strength": 1,
        "density_degree": degree,
        "solve_quadrature": quadrature,
        "vector_cutoff": 512,
        "source_cutoff": 96,
        "accepted": accepted,
        "stopped": rejected,
        "physical_tau_zero_reached": bool(accepted and accepted[-1]["tau"] == 0),
        "elapsed_seconds": time.monotonic() - start,
        "density_evaluations": total_evaluations,
        "admissible_contributing_saddle_established": False,
        "resumed_from": source_path.name if arguments.resume else None,
    }
    path = (
        source_path.with_name("full-physical-confined-continuation-refined-62.json")
        if arguments.resume else source_path
    )
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "saved": path.name, "accepted_steps": len(accepted),
        "physical_tau_zero_reached": result["physical_tau_zero_reached"],
        "elapsed_seconds": result["elapsed_seconds"],
    }), flush=True)


if __name__ == "__main__":
    main()
