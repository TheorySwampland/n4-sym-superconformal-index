# /// script
# dependencies = ["numpy"]
# ///
"""Cumulative positive-filling discovery from the last protected matrix step."""

import json
import os
from pathlib import Path

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"

import numpy as np
from numpy.polynomial.chebyshev import chebdiv, chebmul, chebval


def pair(value):
    return [float(value.real), float(value.imag)]


def main():
    base = Path(__file__).parent
    source = base / "full-physical-one-cut-discovery-59-gravity-j24-q64.json"
    data = json.loads(source.read_text())
    row = next(v for v in data["accepted"] if abs(v["bath_coupling"] - 0.1) < 1e-12)
    d = complex(*row["endpoint_d"])
    coefficients = np.array([complex(*v) for v in row["coefficients"]])
    original = np.concatenate(([1 + 0j], 2 * coefficients))
    h, remainder = chebdiv(original, np.array([1, 1]))
    normalized = chebmul(np.array([1, 1]), h)
    h /= normalized[0]
    normalized /= normalized[0]
    coefficients = normalized[1:] / 2
    n = np.arange(1, len(normalized))
    qprime = chebval(-1, h)
    slope = (6 * np.pi / qprime) ** (1 / 3)

    def cumulative(u):
        return (
            u + 2 * np.sum((-1.0)**n * coefficients * np.sin(n * u) / n)
        ) / np.pi

    def density(u):
        t = -np.cos(u)
        return (1 + t) * chebval(t, h)

    count = 256
    curve = [0j]
    residual_max = 0.0
    failures = []
    for j in range(1, count + 1):
        r = j / count
        mass = r**3
        if j == 1:
            u = slope * r
        else:
            previous_r = (j - 1) / count
            previous = curve[-1]
            u = previous + (r - previous_r) * 3 * np.pi * previous_r**2 / density(previous)
        for iteration in range(30):
            residual = cumulative(u) - mass
            derivative = density(u) / np.pi
            step = residual / derivative
            u -= step
            if abs(step) < 2e-13:
                break
        error = abs(cumulative(u) - mass)
        residual_max = max(residual_max, float(error))
        if error > 1e-10:
            failures.append({"node": j, "mass": mass, "residual": float(error)})
        curve.append(u)
    curve = np.asarray(curve)
    tcurve = -np.cos(curve)
    xcurve = 1 - d + d * tcurve
    focal = (abs(xcurve - 1) + abs(xcurve + 1)) / 2
    radius = focal + np.sqrt(np.maximum(0, focal * focal - 1))
    p = np.exp(-1 / 17 - 0.3209109977740862961j)
    selected = np.arange(0, count + 1, 4)
    homotopy = []
    for tau in [0, 0.25, 0.5, 0.75, 1]:
        u = curve[selected].real + 1j * tau * curve[selected].imag
        x = 1 - d - d * np.cos(u)
        dx, dy = (x - 1)[:, None], (x - 1)[None, :]
        minimum = np.inf
        minimum_factor = None
        for factor in range(1, 10):
            v = p**factor
            b = (1 - v)**2
            denominator = b * (b - 4 * v * (dx + dy + dx * dy)) + 4 * v * v * (dx - dy)**2
            candidate = np.min(abs(denominator) / abs(b)**2)
            if candidate < minimum:
                minimum, minimum_factor = candidate, factor
        homotopy.append({
            "imaginary_interpolation": tau,
            "sampled_vector_denominator_ratio_min": float(minimum),
            "factor_at_minimum": minimum_factor,
        })
    result = {
        "scope": (
            "Numerical inverse-cumulative filling of a truncated density at bath "
            "coupling 0.1, not the full physical source. Sampled contour guards do "
            "not certify a protected homotopy or original-cycle incidence."
        ),
        "source_file": source.name, "bath_coupling": 0.1, "endpoint_d": pair(d),
        "endpoint_factorization_remainder": [pair(v) for v in remainder],
        "factorization_coefficient_change_max": float(max(abs(normalized - original))),
        "q_prime_at_minus_one": pair(qprime), "initial_cube_root": pair(slope),
        "maximum_cumulative_residual": residual_max,
        "endpoint_u": pair(curve[-1]), "maximum_abs_imaginary_u": float(max(abs(curve.imag))),
        "minimum_sampled_h_modulus": float(min(abs(chebval(tcurve, h)))),
        "minimum_sampled_real_u_increment": float(min(np.diff(curve.real))),
        "sampled_unfolded_radius": float(max(radius)),
        "sampled_chiral_geometric_ratio": float(np.exp(-1) * max(radius)**2),
        "homotopy_sample": homotopy, "inverse_failure": failures,
        "regularized_mass_nodes": [
            {"r": j / count, "mass": (j / count)**3, "u": pair(u), "x": pair(xcurve[j])}
            for j, u in enumerate(curve)
        ],
    }
    path = base / "full-physical-one-cut-filling-discovery-59-gravity-lambda0p1.json"
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "regularized_mass_nodes"}, indent=2))


if __name__ == "__main__":
    main()
