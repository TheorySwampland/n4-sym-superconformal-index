# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1"]
# ///
"""Support-level real-coercivity diagnostic for the saved one-cut target.

Run with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run <this file>.
The full product is retained. Neither the contour nor a positive spectral gap
is interval certified; no whole-core extension is inferred from this file.
"""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True

import numpy as np
from scipy.fft import dctn

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import finite_beta_scalar_critical_curve as scalar

spec = importlib.util.spec_from_file_location(
    "pair33", HERE / "finite-beta-complete-pair-kernel-33.py"
)
pair = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = pair
spec.loader.exec_module(pair)


def diagnostic(record, count, block_sizes):
    endpoint = complex(*record["endpoint"])
    density = np.array([complex(*z) for z in record["coefficient"]])
    phi = (np.arange(count) + 0.5) * np.pi / count
    x = np.cos(phi)
    mass = (phi - 0.5 * np.sin(2 * phi)) / np.pi
    chi, mass_derivative = scalar.curve_at_mass(mass, endpoint, density)
    derivative = mass_derivative * (-2 * np.sin(phi) / np.pi)
    difference = chi[:, None] - chi[None, :]
    xdifference = x[:, None] - x[None, :]
    with np.errstate(divide="ignore", invalid="ignore"):
        divided = difference / xdifference
    np.fill_diagonal(divided, derivative)
    kernel = pair.BenchmarkPair()
    complex_regular = 2 * np.log(divided) + kernel.regular(difference)
    regular = (complex_regular.real + complex_regular.real.T) / 2
    phase = np.unwrap(np.unwrap(complex_regular.imag, axis=0), axis=1)
    phase_asymmetry = float(np.max(abs(phase - phase.T)))
    phase = (phase + phase.T) / 2
    coefficients = dctn(regular, type=2, norm=None) / count**2
    imaginary_coefficients = dctn(phase, type=2, norm=None) / count**2
    result = {
        "density_basis": len(density),
        "chebyshev_quadrature": count,
        "endpoint": record["endpoint"],
        "sampled_min_transport_derivative_modulus": float(min(abs(derivative))),
        "sampled_regular_kernel_absolute_max": float(np.max(abs(regular))),
        "product_tail_bound": kernel.product_tail_bound(float(np.ptp(chi.imag))),
        "unwrapped_phase_asymmetry": phase_asymmetry,
        "maximum_adjacent_unwrapped_phase_step": float(max(np.max(abs(np.diff(phase, axis=0))),
                                                          np.max(abs(np.diff(phase, axis=1))))),
        "blocks": [],
    }
    for size in block_sizes:
        degree = np.arange(1, size + 1)
        d = coefficients[1:size+1, 1:size+1] * np.sqrt(degree[:, None] * degree[None, :]) / 4
        matrix = np.eye(size) - d
        eigenvalues, eigenvectors = np.linalg.eigh(matrix)
        vector = eigenvectors[:, 0]
        imaginary_d = imaginary_coefficients[1:size+1, 1:size+1] * np.sqrt(degree[:, None] * degree[None, :]) / 4
        inverse_root = (eigenvectors / np.sqrt(eigenvalues)) @ eigenvectors.T
        phase_eigenvalues = np.linalg.eigvalsh(inverse_root @ imaginary_d @ inverse_root)
        log_phase_modulus = float(-0.25 * np.sum(np.log1p(phase_eigenvalues**2)))
        result["blocks"].append({
            "size": size,
            "minimum_eigenvalue": float(eigenvalues[0]),
            "maximum_eigenvalue": float(eigenvalues[-1]),
            "odd_minimum": float(np.linalg.eigvalsh(matrix[::2, ::2])[0]),
            "even_minimum": float(np.linalg.eigvalsh(matrix[1::2, 1::2])[0]),
            "minimum_vector": vector.tolist(),
            "off_parity_absolute_max": float(np.max(abs(d[::2, 1::2]))),
            "gaussian_phase_modulus_if_zero_bias": float(np.exp(log_phase_modulus)),
            "log_gaussian_phase_modulus_if_zero_bias": log_phase_modulus,
            "covariance_normalized_phase_eigenvalue_range": [float(phase_eigenvalues[0]),
                                                            float(phase_eigenvalues[-1])],
        })
    return result, coefficients


def ellipse_probe(record, radius, count=48):
    """Sample a complex tube; all results remain numerical diagnostics."""
    endpoint = complex(*record["endpoint"])
    density = np.array([complex(*z) for z in record["coefficient"]])
    angle = (np.arange(count) + 0.5) * np.pi / count
    mass = (angle - 0.5 * np.sin(2 * angle)) / np.pi
    chi_real, _ = scalar.curve_at_mass(mass, endpoint, density)
    t_real = np.arccos(chi_real / endpoint)
    phi0 = np.tile(angle, 2).astype(complex)
    direction = np.r_[np.ones(count), -np.ones(count)] * 1j * np.log(radius)
    t = np.tile(t_real, 2)
    degrees = (2 * np.arange(len(density)) + 1)[:, None]

    def density_value(parameter):
        return np.sum(density[:, None] * np.sin(degrees * parameter[None, :]), axis=0) / np.sin(parameter)

    error = 0.0
    for step in np.linspace(0.1, 1.0, 10):
        phi = phi0 + step * direction
        wanted = (phi - 0.5 * np.sin(2 * phi)) / np.pi
        for _ in range(30):
            change = (scalar.mass_parameter(t, density) - wanted) / (
                np.sin(t)**2 * density_value(t) / np.pi
            )
            t -= change
            if np.max(abs(change)) < 1e-13:
                break
        error = max(error, float(np.max(abs(scalar.mass_parameter(t, density) - wanted))))
        if error > 1e-9:
            return {"radius": radius, "mass_inversion_error": error, "resolved": False}
    z = np.cos(phi)
    chi = endpoint * np.cos(t)
    derivative = 2 * endpoint * np.sin(phi) / (np.sin(t) * density_value(t))
    reflected_order = np.r_[np.arange(count, 2 * count), np.arange(count)]
    chistar = np.conj(chi[reflected_order])
    derivstar = np.conj(derivative[reflected_order])
    difference = chi[:, None] - chi[None, :]
    diffstar = chistar[:, None] - chistar[None, :]
    zdifference = z[:, None] - z[None, :]
    with np.errstate(divide="ignore", invalid="ignore"):
        divided = difference / zdifference
        dividedstar = diffstar / zdifference
    np.fill_diagonal(divided, derivative)
    np.fill_diagonal(dividedstar, derivstar)
    kernel = pair.BenchmarkPair()
    # Reflection gives the analytic continuation of the real kernel wherever
    # the chosen logarithms continue without a branch jump. This is sampled,
    # not a verified assertion about the filled bidisk/biellipse.
    real_extension = np.log(divided) + np.log(dividedstar)
    real_extension += 0.5 * (kernel.regular(difference) + np.conj(kernel.regular(np.conj(diffstar))))
    gap = 0.35012483791652
    tail_budget = []
    r2 = radius**-2
    sinfinity = r2 / (1 - r2)**2
    for size in [64, 128, 256, 512]:
        # Evaluate S_infinity - S_J directly, avoiding catastrophic subtraction.
        stail = r2**(size + 1) * ((size + 1) - size * r2) / (1 - r2)**2
        factor = np.sqrt(stail * (2 * sinfinity - stail))
        tail_budget.append({
            "block_size": size,
            "tail_multiplier_per_unit_analytic_bound": float(factor),
            "largest_analytic_majorant_allowed_by_gap": float(gap / factor),
        })
    return {
        "radius": radius,
        "points_per_half_ellipse": count,
        "mass_inversion_error": error,
        "resolved": True,
        "sampled_regular_analytic_extension_absolute_max": float(np.max(abs(real_extension))),
        "sampled_min_divided_difference_modulus": float(np.min(abs(divided))),
        "sampled_divisor_factor_clearance": kernel.divisor_clearance(difference),
        "conditional_tail_budget": tail_budget,
        "qualification": "Boundary-grid values do not certify holomorphy, branches, or an upper bound on the filled biellipse. Tail budgets assume such a bound is proved.",
    }


def main():
    saved = json.loads((HERE / "finite-beta-one-cut-continuation-33.json").read_text())
    records = []
    last_coefficient = None
    for density_size, count in [(64, 96), (64, 160), (64, 256), (48, 256)]:
        source = next(row for row in saved["target_refinement"] if row["basis_size"] == density_size)
        sizes = [size for size in [8, 16, 32, 64, 96, 128] if size < count]
        row, coefficient = diagnostic(source, count, sizes)
        if last_coefficient is not None:
            overlap = min(last_coefficient.shape[0], coefficient.shape[0], 65)
            row["coefficient_change_first_64"] = float(np.max(abs(
                coefficient[1:overlap, 1:overlap] - last_coefficient[1:overlap, 1:overlap]
            )))
        last_coefficient = coefficient
        records.append(row)
        print(json.dumps({key: value for key, value in row.items() if key != "blocks"}
                         | {"minimum_and_phase_by_block": [[v["size"], v["minimum_eigenvalue"],
                                                              v["gaussian_phase_modulus_if_zero_bias"]]
                                                  for v in row["blocks"]]}), flush=True)
    result = {
        "status": "Floating-point support-level quadratic-energy diagnostic; not an interval or whole-core certificate.",
        "source": "finite-beta-one-cut-continuation-33.json target_refinement",
        "transport": "Semicircle reference mass on [-1,1] mapped to the saved complex positive-mass contour.",
        "kernel": "2 log |(chi(x)-chi(y))/(x-y)| + Re W_complete(chi(x)-chi(y)); diagonal uses chi'.",
        "quadratic_form": "Q_R = y^T (I-D) y, D_kl = sqrt(k*l) K_kl/4; k,l >= 1.",
        "records": records,
    }
    target = saved["target_refinement"][-1]
    result["analytic_ellipse_probe"] = [ellipse_probe(target, radius) for radius in [1.025, 1.05, 1.075, 1.1]]
    for probe in result["analytic_ellipse_probe"]:
        print(json.dumps(probe), flush=True)
    destination = HERE / "finite-beta-pulledback-coercivity-34.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"saved": destination.name}), flush=True)


if __name__ == "__main__":
    main()
