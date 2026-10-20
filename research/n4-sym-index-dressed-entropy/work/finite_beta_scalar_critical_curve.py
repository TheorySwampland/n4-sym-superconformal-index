# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1"]
# ///
"""Numerical scalar one-cut continuation; not an interval certificate.

Run with uv run research/n4-sym-index-dressed-entropy/work/finite_beta_scalar_critical_curve.py.
The output is written beside this script. Chebyshev resolution, independent
force probes, and cumulative-mass inversion are recorded separately.
"""

from pathlib import Path
import json
from functools import cache

import numpy as np
import scipy
from scipy.optimize import brentq, root
from numpy.polynomial.legendre import leggauss


ALPHA = 2 * np.pi / 5
BETA = np.pi / np.sqrt(15)
ZETA = np.exp(1j * ALPHA)
P = np.exp(-BETA - 1j * np.pi / 5)
H1 = 1 - (1 - P * ZETA**2) ** 2 / (1 - P) ** 2
SQRT_G1 = np.sqrt((1 - ZETA) * H1)


def complex_pair(value):
    return [float(value.real), float(value.imag)]


def regular_cot(z):
    z = np.asarray(z, dtype=complex)
    small = np.abs(z) < 1e-3
    result = np.empty_like(z)
    result[small] = -z[small] / 6 - z[small] ** 3 / 360 - z[small] ** 5 / 15120
    result[~small] = 1 / np.tan(z[~small] / 2) - 2 / z[~small]
    return result


def force_matrix(b, x, size, quadrature):
    qangle = np.arange(1, quadrature + 1) * np.pi / (quadrature + 1)
    y = np.cos(qangle)
    weights = np.sin(qangle) ** 2 / (quadrature + 1)
    n = 2 * np.arange(size)
    basis = np.sin((n[:, None] + 1) * qangle) / np.sin(qangle)
    z = b * (x[:, None] - y)
    remainder = regular_cot(z) - .5 / np.tan((z + ALPHA) / 2) - .5 / np.tan((z - ALPHA) / 2)
    singular = (2 / b) * np.cos(np.arccos(x[:, None]) * (n + 1))
    return singular + remainder @ (basis * weights).T


def solve_at_endpoint(b, size=48, quadrature=None):
    quadrature = 8 * size if quadrature is None else quadrature
    angles = (np.arange(size) + .5) * np.pi / (2 * size)
    x = np.cos(angles)
    matrix = force_matrix(b, x, size, quadrature)
    linear = np.column_stack((-matrix[:, 1:], 2 * np.sin(b * x)))
    solution = np.linalg.solve(linear, 2 * matrix[:, 0])
    coeff = np.concatenate(([2. + 0j], solution[:-1]))
    return solution[-1], coeff, float(np.linalg.cond(linear))


def find_endpoint(c, guess, size=48):
    def residual(v):
        value = solve_at_endpoint(complex(*v), size)[0] - c
        return [value.real, value.imag]

    answer = root(residual, [guess.real, guess.imag], tol=1e-10)
    b = complex(*answer.x)
    value, coeff, condition = solve_at_endpoint(b, size)
    if abs(value - c) > 1e-9:
        raise RuntimeError(f"Endpoint solve failed at {c}: {answer.message}")
    return b, coeff, condition, float(abs(value - c))


def mass_parameter(t, coeff):
    value = coeff[0] * (t / 2 - np.sin(2 * t) / 4)
    for j in range(1, len(coeff)):
        n = 2 * j
        value += coeff[j] * .5 * (np.sin(n * t) / n - np.sin((n + 2) * t) / (n + 2))
    return value / np.pi


def critical_curve(b, coeff, count=160):
    masses = np.linspace(.5, .0001, count)
    parameter = np.pi / 2 + 0j
    half_curve = [0j]
    parameters = [parameter]
    max_residual = 0.
    for mass in masses[1:]:
        def residual(v):
            value = mass_parameter(complex(*v), coeff) - mass
            return [value.real, value.imag]

        answer = root(residual, [parameter.real, parameter.imag], tol=1e-10)
        parameter = complex(*answer.x)
        error = abs(mass_parameter(parameter, coeff) - mass)
        if error > 1e-9:
            raise RuntimeError(f"Mass inversion failed: {answer.message}")
        max_residual = max(max_residual, error)
        half_curve.append(b * np.cos(parameter))
        parameters.append(parameter)
    half_curve.append(b)
    half_curve = np.asarray(half_curve)
    parameters = np.asarray(parameters)
    curve = np.concatenate((-half_curve[:0:-1], half_curve))
    degrees = 2 * np.arange(len(coeff)) + 1
    density_polynomial = np.sum(coeff[:, None] * np.sin(degrees[:, None] * parameters), axis=0) / np.sin(parameters)
    tangent = np.pi * b / (np.sin(parameters) * density_polynomial)
    slopes = tangent.imag / tangent.real
    return curve, {
        "mass_residual": float(max_residual),
        "sampled_pole_distance": float(np.min(np.abs(curve[:, None] - curve[None, :] - ALPHA))),
        "min_real_increment": float(np.min(np.diff(curve.real))),
        "max_imag_increment": float(np.max(np.diff(curve.imag))),
        "min_tangent_real": float(np.min(tangent.real)),
        "max_tangent_imag": float(np.max(tangent.imag)),
        "slope_range": [float(np.min(slopes)), float(np.max(slopes))],
        "min_density_polynomial_modulus": float(np.min(np.abs(density_polynomial))),
    }


def force_error(b, c, coeff):
    # These probe points differ from the collocation nodes and use twice the
    # construction quadrature. This is a numerical residual, not a proof bound.
    x = np.cos((np.arange(257) + .231) * np.pi / (2 * 257))
    target = 2 * c * np.sin(b * x)
    predicted = force_matrix(b, x, len(coeff), 16 * len(coeff)) @ coeff
    return float(np.max(np.abs(predicted - target)) / max(1., np.max(np.abs(target))))


def first_moment(b, coeff):
    q = 512
    angle = np.arange(1, q + 1) * np.pi / (q + 1)
    basis = np.sin((2 * np.arange(len(coeff))[:, None] + 1) * angle) / np.sin(angle)
    return np.sum(np.sin(angle)**2 / (q + 1) * (coeff @ basis) * np.cos(b * np.cos(angle)))


def density_polynomial(t, coeff):
    return np.sum(coeff * np.sin((2 * np.arange(len(coeff)) + 1) * t)) / np.sin(t)


def curve_at_mass(mass, b, coeff):
    theta = np.zeros(len(mass), complex)
    derivative = np.zeros(len(mass), complex)
    t = np.pi / 2 + 0j
    for j in np.flatnonzero(mass <= .5)[::-1]:
        for _ in range(30):
            value = mass_parameter(t, coeff) - mass[j]
            slope = np.sin(t)**2 * density_polynomial(t, coeff) / np.pi
            step = value / slope
            t -= step
            if abs(step) < 1e-13:
                break
        if abs(mass_parameter(t, coeff) - mass[j]) > 1e-11:
            raise RuntimeError("Mass quadrature inversion failed")
        theta[j] = b * np.cos(t)
        derivative[j] = -np.pi * b / (np.sin(t) * density_polynomial(t, coeff))
        theta[-1-j] = -theta[j]
        derivative[-1-j] = derivative[j]
    return theta, derivative


@cache
def mass_quadrature(size):
    nodes, weights = leggauss(size)
    return (nodes + 1) / 2, weights / 2


def real_action(c, b, coeff, quadrature):
    mass, weights = mass_quadrature(quadrature)
    theta, derivative = curve_at_mass(mass, b, coeff)
    difference = theta[:, None] - theta[None, :]
    mass_difference = mass[:, None] - mass[None, :]
    with np.errstate(invalid="ignore", divide="ignore"):
        kernel = np.log(np.abs(2 * np.sin(difference / 2) / mass_difference))
        kernel -= .5 * np.log(np.abs((1 - ZETA * np.exp(1j * difference)) * (1 - ZETA * np.exp(-1j * difference))))
    np.fill_diagonal(kernel, np.log(np.abs(derivative)) - np.log(abs(1 - ZETA)))
    # The subtracted logarithmic integral on the unit mass interval is -3/2.
    return float((2 * c * first_moment(b, coeff)).real - 1.5 + weights @ kernel @ weights)


def main():
    phase = np.angle(SQRT_G1)
    sample_y = [.25, .5, 1., 2., 4., 8., 12., 16.]
    physical_y = sorted(set(np.geomspace(.25, 16, 49).tolist() + sample_y), reverse=True)
    physical = []
    samples = []
    previous = np.sqrt(2 / (4 * SQRT_G1))
    for y in physical_y:
        c = SQRT_G1 * np.sqrt(y)
        b, coeff, condition, error = find_endpoint(c, previous)
        curve, diagnostic = critical_curve(b, coeff)
        moment = first_moment(b, coeff)
        action = real_action(c, b, coeff, 256)
        record = {
            "y": y,
            "c": complex_pair(c),
            "abs_c": float(abs(c)),
            "b": complex_pair(b),
            "condition_number": condition,
            "endpoint_residual": error,
            "force_relative_residual": force_error(b, c, coeff),
            "first_moment": complex_pair(moment),
            "real_action_q256": action,
            "laplace_real_action_q256": action - y,
            "laplace_real_derivative": float((c * moment).real / y - 1),
            **diagnostic,
        }
        if b.real > ALPHA / 2:
            record["fifth_shift_radial_jump"] = float(2 * np.interp(ALPHA / 2, curve.real, -curve.imag))
        physical.append(record)
        if y in sample_y:
            resolution = []
            for size in [24, 32, 48, 64]:
                endpoint, coefficient, cond, res = find_endpoint(c, b, size)
                resolution.append({
                    "size": size,
                    "b": complex_pair(endpoint),
                    "distance_from_size_48": float(abs(endpoint - b)),
                    "force_relative_residual": force_error(endpoint, c, coefficient),
                    "condition_number": cond,
                    "endpoint_residual": res,
                })
            action_resolution = [{"quadrature": q, "real_action": real_action(c, b, coeff, q)} for q in [128, 256, 512]]
            samples.append({**record, "resolution": resolution, "action_resolution": action_resolution, "curve": [complex_pair(z) for z in curve]})
        previous = b

    def endpoint_on_ray(amplitude):
        return find_endpoint(amplitude * np.exp(1j * phase), .63 - .10j)[0]

    crossing = brentq(lambda amplitude: endpoint_on_ray(amplitude).real - ALPHA / 2, 6, 7, xtol=1e-12)
    crossing_y = float((crossing / abs(SQRT_G1)) ** 2)
    crossing_c = crossing * np.exp(1j * phase)
    crossing_b, crossing_coeff, _, _ = find_endpoint(crossing_c, .63 - .10j)
    crossing_action = real_action(crossing_c, crossing_b, crossing_coeff, 512)
    def laplace_derivative(y):
        c = SQRT_G1 * np.sqrt(y)
        b, coeff, _, _ = find_endpoint(c, np.sqrt(2 / c))
        return float((c * first_moment(b, coeff)).real / y - 1)

    maximum_y = brentq(laplace_derivative, 2, 4, xtol=1e-12)
    maximum_c = SQRT_G1 * np.sqrt(maximum_y)
    maximum_b, maximum_coeff, _, _ = find_endpoint(maximum_c, np.sqrt(2 / maximum_c))
    maximum_action = real_action(maximum_c, maximum_b, maximum_coeff, 512)

    def signed_stationary_residual(v):
        c, coeff, _ = solve_at_endpoint(complex(*v))
        residual = c - SQRT_G1**2 * first_moment(complex(*v), coeff)
        return [residual.real, residual.imag]

    signed_solution = root(signed_stationary_residual, [.75, -.29], tol=1e-11)
    signed_b = complex(*signed_solution.x)
    signed_c, signed_coeff, _ = solve_at_endpoint(signed_b)
    signed_y = signed_c**2 / SQRT_G1**2
    signed_action = real_action(signed_c, signed_b, signed_coeff, 512)
    real_contact = []
    for epsilon in [1e-3, 1e-4, 1e-5, 0.]:
        for size in [32, 48, 64, 96, 128]:
            c, coeff, condition = solve_at_endpoint(ALPHA / 2 - epsilon, size, 16 * size)
            real_contact.append({
                "epsilon": epsilon,
                "size": size,
                "c": complex_pair(c),
                "edge_polynomial": complex_pair(np.dot(coeff, 2 * np.arange(size) + 1)),
                "condition_number": condition,
            })

    output = {
        "status": "Floating-point numerical evidence; not an interval certificate or a contour-accessibility theorem.",
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "sqrt_g1": complex_pair(SQRT_G1),
        "phase": float(phase),
        "span_threshold": {
            "abs_c": crossing,
            "y": crossing_y,
            "b": complex_pair(crossing_b),
            "real_action_q512": crossing_action,
            "laplace_real_action_q512": crossing_action - crossing_y,
            "laplace_real_derivative": float((crossing_c * first_moment(crossing_b, crossing_coeff)).real / crossing_y - 1),
        },
        "original_ray_modulus_stationary_point": {
            "y": maximum_y,
            "c": complex_pair(maximum_c),
            "b": complex_pair(maximum_b),
            "real_action_q512": maximum_action,
            "laplace_real_action_q512": maximum_action - maximum_y,
        },
        "formal_signed_stationary_point": {
            "c": complex_pair(signed_c),
            "b": complex_pair(signed_b),
            "y": complex_pair(signed_y),
            "real_action_q512": signed_action,
            "laplace_real_action_q512": signed_action - signed_y.real,
            "equation_residual": signed_stationary_residual(signed_solution.x),
            "contour_status": "No accessibility or dominance assertion.",
        },
        "physical_grid": physical,
        "sample": samples,
        "real_contact": real_contact,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({
        "output": str(destination),
        "physical_points": len(physical),
        "max_force_relative_residual": max(row["force_relative_residual"] for row in physical),
        "minimum_sampled_pole_distance": min(row["sampled_pole_distance"] for row in physical),
        "span_threshold": output["span_threshold"],
    }, indent=2))


if __name__ == "__main__":
    main()
