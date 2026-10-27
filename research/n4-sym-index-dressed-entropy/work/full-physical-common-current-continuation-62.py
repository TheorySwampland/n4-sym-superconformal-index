# /// script
# dependencies = ["numpy", "scipy"]
# ///
"""Resume the same bounded tau path using the exact polynomial Cauchy transform.

Every shifted resolvent uses the winding of ONE actual reference contour.
Close vector factors are exact Cauchy evaluations; all farther factors are
summed geometrically into the analytic source. No action is evaluated.
"""

import importlib.util
import json
import os
import sys
import time
from pathlib import Path

for name in (
    "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS",
):
    os.environ[name] = "1"
sys.dont_write_bytecode = True

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import root

BASE = Path(__file__).parent
specification = importlib.util.spec_from_file_location(
    "confined62", BASE / "full-physical-confined-continuation-62.py"
)
previous_module = importlib.util.module_from_spec(specification)
specification.loader.exec_module(previous_module)
PositiveCurve = previous_module.PositiveCurve
CompleteCut = previous_module.CompleteCut
chebyshev_t = previous_module.chebyshev_t
chebyshev_u = previous_module.chebyshev_u
pair = previous_module.pair


def polygon_of_curve(curve, count=1024):
    v = np.linspace(1e-5, np.pi, count)
    u, _, _ = curve.map(v)
    points = np.concatenate(([-1 + 0j], -np.cos(u)))
    points[-1] = 1
    return np.concatenate((points, points[:1]))


def common_winding(points, polygon):
    """Oriented ray-crossing degree of C_actual minus the straight segment."""
    result = np.zeros(len(points), dtype=int)
    lo_real, hi_real = polygon.real.min(), polygon.real.max()
    lo_imag, hi_imag = polygon.imag.min(), polygon.imag.max()
    select = np.flatnonzero(
        (points.real >= lo_real) & (points.real <= hi_real)
        & (points.imag >= lo_imag) & (points.imag <= hi_imag)
    )
    if not len(select):
        return result
    value = points[select, None]
    begin, end = polygon[:-1][None, :], polygon[1:][None, :]
    upward = (begin.imag <= value.imag) & (end.imag > value.imag)
    downward = (end.imag <= value.imag) & (begin.imag > value.imag)
    active = upward | downward
    dy = end.imag - begin.imag
    ratio = np.divide(
        value.imag - begin.imag, dy,
        out=np.zeros(active.shape), where=active,
    )
    crossing = begin.real + ratio * (end.real - begin.real)
    right = crossing > value.real
    result[select] = np.sum(upward & right, axis=1) - np.sum(downward & right, axis=1)
    return result


def graph_contact_diagnostic(d, curve, count=2048):
    """Finite phase-shift test; numerical interpolation, not an interval proof."""
    v = np.linspace(1e-5, np.pi, count)
    u, derivative, error = curve.map(v)
    logarithm = 2j * np.arcsin(np.sqrt(d) * np.cos(u / 2))
    velocity = -1j * np.sqrt(d) * np.sin(u / 2) * derivative / np.sqrt(
        1 - d * np.cos(u / 2)**2
    )
    logarithm = np.concatenate(([2j * np.arcsin(np.sqrt(d))], logarithm))
    logarithm[-1] = 0
    full = np.concatenate((-logarithm, logarithm[-2::-1]))
    order = np.argsort(full.imag)
    theta, height = full.imag[order], full.real[order]
    unique = np.concatenate(([True], np.diff(theta) > 1e-12))
    theta, height = theta[unique], height[unique]
    if np.max(velocity.imag) >= 0 or theta[-1] - theta[0] >= np.pi:
        return {"monotone": False, "contact_detected": True}
    spline = CubicSpline(theta, height)
    radial_span = float(height.max() - height.min())
    last = int(np.floor(radial_span * 17))
    result = []
    for n in range(1, last + 1):
        shift = -n / 10
        lower = max(theta[0], theta[0] - shift)
        upper = min(theta[-1], theta[-1] - shift)
        if lower >= upper:
            result.append({"factor": n, "excluded_by_angular_span": True})
            continue
        grid = np.linspace(lower, upper, 4097)
        value = spline(grid + shift) - spline(grid) + n / 17
        result.append({
            "factor": n,
            "phase_shift_function_range": [float(value.min()), float(value.max())],
            "contact_detected": bool(value.min() <= 0 <= value.max()),
            "minimum_sampled_absolute_value": float(np.min(abs(value))),
        })
    return {
        "monotone": True,
        "angular_interval": [float(theta[0]), float(theta[-1])],
        "radial_span": radial_span,
        "last_possible_factor_by_sampled_radius": last,
        "retained_factor": result,
        "contact_detected": any(row.get("contact_detected", False) for row in result),
        "mass_inverse_residual": error,
        "scope": "Dense numerical graph and phase-shift test; no whole-curve outward enclosure.",
    }


class ExactCurrentCut(CompleteCut):
    def __init__(self, curve, degree=96, quadrature=256):
        super().__init__(curve, degree, quadrature)
        self.close_vector_count = 64
        self.vector = self.p ** np.arange(1, self.close_vector_count + 1)
        m = np.arange(1, self.source_cutoff + 1)
        self.g -= self.p**((self.close_vector_count + 1) * m) / (1 - self.p**m)
        self.reference_curve = curve
        self.polygon = polygon_of_curve(curve, 1024)
        count = (self.source_cutoff + degree + 2) // 2 + 8
        self.moment_t = np.cos((np.arange(count) + 0.5) * np.pi / count)
        self.moment_columns = np.vstack(
            [np.ones(count), 2 * chebyshev_t(self.moment_t, degree)[1:]]
        ).T / count
        self.winding_evaluations = 0
        self.nonzero_winding_evaluations = 0

    def moments(self, d):
        xvalue = 1 - d + d * self.moment_t
        return chebyshev_t(xvalue, self.source_cutoff)[1:] @ self.moment_columns

    def integrated_columns(self, d, outer_t, tau, polygon=None):
        if polygon is None:
            polygon = self.polygon
        x = 1 - d + d * outer_t
        sx = np.sqrt(x*x - 1)
        v = self.vector[:, None, None]
        sign = np.array([-1, 1])[None, :, None]
        pole = ((1 + v*v) * x + sign * (1 - v*v) * sx) / (2 * v)
        derivative = ((1 + v*v) + sign * (1 - v*v) * x / sx) / (2 * v)
        w = ((pole - (1 - d)) / d).ravel()
        square = np.sqrt(w*w - 1)
        flip = abs(w + square) < abs(w - square)
        square[flip] *= -1
        r = 1 / (w + square)
        powers = r[:, None] ** np.arange(self.degree + 1)[None, :]
        powers[:, 1:] *= 2
        cauchy = powers / (d * square[:, None])
        winding = common_winding(w, polygon)
        self.winding_evaluations += len(winding)
        self.nonzero_winding_evaluations += int(np.count_nonzero(winding))
        selected = np.flatnonzero(winding)
        if len(selected):
            density_square = np.sqrt(1 - w[selected]) * np.sqrt(1 + w[selected])
            basis = chebyshev_t(w[selected], self.degree).T
            basis[:, 1:] *= 2
            cauchy[selected] -= (
                2j * winding[selected, None] * basis
                / (d * density_square[:, None])
            )
        columns = 0.5 * np.sum(
            derivative[..., None]
            * cauchy.reshape(len(self.vector), 2, len(outer_t), self.degree + 1),
            axis=(0, 1),
        )
        moment = self.moments(d)
        source = self.g.copy()
        source[0] += tau
        columns += 2 * (
            chebyshev_u(x, self.source_cutoff).T * source
        ) @ moment
        return columns, {
            "shifted_pole_evaluations": len(winding),
            "nonzero_common_winding": int(np.count_nonzero(winding)),
            "maximum_abs_common_winding": int(np.max(abs(winding))),
        }

    def density(self, d, tau):
        self.evaluations += 1
        if not np.isfinite(d) or abs(d) > 0.25:
            raise ValueError("Endpoint left the bounded chart.")
        columns, information = self.integrated_columns(d, self.outer, tau)
        projected = d / 2 * self.projection @ columns
        matrix = np.eye(self.degree) - projected[:, 1:]
        c = np.linalg.solve(matrix, projected[:, 0])
        endpoint = 1 + 2 * np.sum(c * (-1.0)**np.arange(1, self.degree + 1))
        return c, endpoint, matrix, information

    def exact_force(self, d, curve, tau, polygon_count):
        v = (np.arange(40) + 0.5) * np.pi / 40
        u, _, _ = curve.map(v)
        outer_t = -np.cos(u)
        columns, information = self.integrated_columns(
            d, outer_t, tau, polygon_of_curve(curve, polygon_count)
        )
        coefficient = np.concatenate(([1 + 0j], curve.coefficients))
        if len(coefficient) != self.degree + 1:
            raise ValueError("Density degree mismatch.")
        haar = -2 / d * (
            curve.coefficients @ chebyshev_u(outer_t, self.degree)
        )
        folded = haar + columns @ coefficient
        x = 1 - d + d * outer_t
        force = np.sqrt(x*x - 1) * folded
        return force, information


def main():
    start = time.monotonic()
    source_path = BASE / "full-physical-confined-continuation-refined-62.json"
    old = json.loads(source_path.read_text())
    previous = old["accepted"][-1]
    current_tau = previous["tau"]
    current_d = complex(*previous["endpoint_d"])
    current_curve = PositiveCurve([complex(*v) for v in previous["coefficients"]])
    accepted, stopped = [], []
    target = [128, 120, 112, 104, 96, 80, 64, 48, 32, 16, 8, 4, 0]
    total_evaluations = 0
    for tau in target:
        if time.monotonic() - start > 90:
            stopped.append({"tau": tau, "reason": "The bounded 90-second refinement budget was reached."})
            break
        model = ExactCurrentCut(current_curve)
        guess = current_d * (current_tau + model.f1) / (tau + model.f1)
        try:
            solution = root(
                model.equation, pair(guess), args=(tau,),
                options={"xtol": 2e-10, "maxfev": 35},
            )
            d = complex(*solution.x)
            c, endpoint, matrix, information = model.density(d, tau)
            curve = PositiveCurve(c)
            exact, exact_info = model.exact_force(d, curve, tau, 2048)
            exact_again, exact_info_again = model.exact_force(d, curve, tau, 4096)
            direct_low, low_info = model.force_diagnostic(d, curve, tau, 384)
            direct_high, high_info = model.force_diagnostic(d, curve, tau, 768)
            geometry = model.curve_geometry(d, curve)
            contact = graph_contact_diagnostic(d, curve)
            reference_contact = graph_contact_diagnostic(d, current_curve)
            exact_max = float(np.max(abs(exact)))
            direct_difference = float(np.max(abs(exact - direct_high)))
            quad_difference = float(np.max(abs(direct_high - direct_low)))
            winding_change = float(np.max(abs(exact_again - exact)))
            row = {
                "tau": tau, "physical_target": tau == 0,
                "endpoint_d": pair(d),
                "density_degree": model.degree, "outer_quadrature": model.quadrature,
                "soft_endpoint_residual": float(abs(endpoint)),
                "factorization_coefficient_change": curve.factorization_change,
                "density_last_four_coefficient_max": float(np.max(abs(c[-4:]))),
                "matrix_condition_number": float(np.linalg.cond(matrix)),
                "exact_cauchy_force_max": exact_max,
                "exact_cauchy_force_rms": float(np.sqrt(np.mean(abs(exact)**2))),
                "positive_mass_quadrature_check": [low_info, high_info],
                "exact_vs_positive_quadrature_force_max": direct_difference,
                "positive_quadrature_change_max": quad_difference,
                "common_winding_polygon_change_max": winding_change,
                "common_winding_on_reference_curve": information,
                "common_winding_on_positive_curve": exact_info,
                "refined_common_winding_on_positive_curve": exact_info_again,
                "positive_curve_geometry": geometry,
                "positive_curve_contact_diagnostic": contact,
                "reference_curve_contact_diagnostic": reference_contact,
                "coefficients": [pair(v) for v in c],
                "factored_q_coefficients": [pair(v) for v in curve.q],
                "solver_message": str(solution.message),
            }
            reasons = []
            if abs(endpoint) > 1e-8 or curve.factorization_change > 1e-8:
                reasons.append("Endpoint or exact soft factorization is unresolved.")
            if np.max(abs(c[-4:])) > 2e-7 or exact_max > 2e-5:
                reasons.append("Density approximation or exact Cauchy force is unresolved.")
            if direct_difference > 2e-5 or quad_difference > 2e-5:
                reasons.append("Independent positive-measure force quadrature is unresolved.")
            if winding_change > 1e-9:
                reasons.append("The common-contour winding classification is unresolved.")
            if contact["contact_detected"] or reference_contact["contact_detected"]:
                reasons.append("A vector contact or angular fold is detected.")
            if geometry["sampled_min_h_modulus"] < 0.25 or geometry["sampled_chiral_ratio"] > 0.9:
                reasons.append("The density or chiral guard is weak.")
            if reasons:
                row["reason"] = reasons
                stopped.append(row)
                print(json.dumps({
                    "status": "stopped", "tau": tau, "reason": reasons,
                    "exact_force": exact_max, "positive_force": high_info["complete_holonomy_force_max"],
                    "contact": contact["contact_detected"],
                }), flush=True)
                break
            accepted.append(row)
            current_tau, current_d, current_curve = tau, d, curve
            print(json.dumps({
                "status": "accepted_discovery_step", "tau": tau, "d": pair(d),
                "exact_force": exact_max, "quadrature_agreement": direct_difference,
                "density_tail": row["density_last_four_coefficient_max"],
                "nonzero_sheet_evaluations": exact_info["nonzero_common_winding"],
            }), flush=True)
        except Exception as error:
            stopped.append({"tau": tau, "reason": f"{type(error).__name__}: {error}"})
            print(json.dumps({"status": "stopped", "tau": tau, "error": str(error)}), flush=True)
            break
        finally:
            total_evaluations += model.evaluations
    result = {
        "scope": (
            "Continuation of the same new tau path from its last accepted state. "
            "The complete vector strength is one. Shifted Cauchy sheets are determined "
            "by one common contour winding, not separately selected. Positive-mass "
            "quadrature independently checks the force. These are floating-point "
            "discovery data, without a whole-curve interval or root-existence certificate. "
            "No action or pressure is evaluated."
        ),
        "source_record": source_path.name,
        "starting_tau": previous["tau"],
        "close_vector_factors": 64,
        "all_far_vector_factors_summed_geometrically": True,
        "analytic_source_orders": 96,
        "accepted": accepted,
        "stopped": stopped,
        "elapsed_seconds": time.monotonic() - start,
        "density_evaluations": total_evaluations,
        "physical_tau_zero_reached": bool(accepted and accepted[-1]["tau"] == 0),
        "admissible_contributing_saddle_established": False,
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "saved": output.name, "accepted_steps": len(accepted),
        "elapsed_seconds": result["elapsed_seconds"],
        "physical_tau_zero_reached": result["physical_tau_zero_reached"],
    }), flush=True)


if __name__ == "__main__":
    main()
