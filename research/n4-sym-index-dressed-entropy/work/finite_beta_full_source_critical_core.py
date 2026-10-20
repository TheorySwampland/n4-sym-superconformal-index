# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy==2.5.4", "scipy==1.18.1"]
# ///
"""Exploratory continuum one-cut saddle with every physical higher mode.

The regular force is evaluated by its meromorphic product, not by deleting a
Fourier tail.  The auxiliary product cutoff has an explicit geometric bound.
This is floating-point continuation, not a contour participation certificate.
"""

from pathlib import Path
from functools import cache
import json

import numpy as np
from scipy.optimize import brentq, root

import finite_beta_scalar_critical_curve as scalar


BETA, ALPHA, ZETA, P = scalar.BETA, scalar.ALPHA, scalar.ZETA, scalar.P
G1 = scalar.SQRT_G1**2
BASE = np.array([P * ZETA**2, P, P**2, (P * ZETA**2)**2,
                 ZETA * P * ZETA**2, ZETA * P, ZETA * P**2])
MULTIPLICITY = np.array([2., -2., 2., -1., -2., 2., -1.])
PRODUCT_CUTOFF = 64
K_INDEX = np.arange(PRODUCT_CUTOFF + 1)
AK = (BASE[:, None] * P**K_INDEX[None, :]).ravel()
CK = (MULTIPLICITY[:, None] * (K_INDEX + 1)[None, :]).ravel()


def regular_source(d, derivative=False):
    """One-sided log K(exp(d)), or its derivative in d, with all modes summed."""
    shape = np.shape(d)
    flat = np.asarray(d, complex).ravel()
    result = np.empty_like(flat)
    for start in range(0, len(flat), 2048):
        sl = slice(start, start + 2048)
        u = AK[:, None] * np.exp(flat[sl])[None, :]
        value = u / (1 - u) if derivative else -np.log1p(-u)
        result[sl] = CK @ value
    return result.reshape(shape)


def product_tail(span):
    r = abs(P)
    k = PRODUCT_CUTOFF + 1
    rho = np.max(abs(BASE)) * np.exp(span)
    weighted = r**k * ((k + 1) - k * r) / (1 - r)**2
    return float(2 * np.sum(abs(MULTIPLICITY)) * rho * weighted / (1 - rho * r**k))


@cache
def collocation(size, quadrature):
    x = np.cos((np.arange(size) + .5) * np.pi / (2 * size))
    angle = np.arange(1, quadrature + 1) * np.pi / (quadrature + 1)
    y = np.cos(angle)
    weight = np.sin(angle)**2 / (quadrature + 1)
    n = 2 * np.arange(size)
    basis = np.sin((n[:, None] + 1) * angle) / np.sin(angle)
    return x, y, weight, basis


def force_matrix(b, x, size, quadrature, coupling=1.):
    _, y, weight, basis = collocation(size, quadrature)
    matrix = scalar.force_matrix(b, x, size, quadrature)
    if coupling == 0:
        return matrix
    d = b * (x[:, None] - y[None, :])
    extra = 1j * (regular_source(1j * d, True) - regular_source(-1j * d, True))
    extra += 2 * G1 * np.sin(d)
    # Vector zeros at exp(i*d)=p^k are logarithmic-force poles of residue two.
    # Integrate the first two pairs exactly in the Chebyshev basis; otherwise a
    # near-collinear cut can look converged at its collocation nodes while its
    # quadrature misses these poles.  This does not smooth the limiting cut.
    exact = np.zeros_like(matrix)
    degrees = 2 * np.arange(size) + 1
    vector_step = np.pi / 5 - 1j * BETA
    for k in [-2, -1, 1, 2]:
        pole = k * vector_step
        extra -= 2 / (d - pole)
        z = x - pole / b
        root_value = np.sqrt(z**2 - 1)
        q = z - root_value
        q = np.where(abs(q) <= 1, q, z + root_value)
        exact += 2 / b * q[:, None]**degrees[None, :]
    return matrix + coupling * (extra @ (basis * weight).T + exact)


def solve_at_endpoint(b, size=24, quadrature=None, coupling=1.):
    quadrature = 8 * size if quadrature is None else quadrature
    x, _, _, _ = collocation(size, quadrature)
    matrix = force_matrix(b, x, size, quadrature, coupling)
    linear = np.column_stack((-matrix[:, 1:], 2 * np.sin(b * x)))
    solution = np.linalg.solve(linear, 2 * matrix[:, 0])
    coefficient = np.concatenate(([2. + 0j], solution[:-1]))
    return solution[-1], coefficient, float(np.linalg.cond(linear))


def find_endpoint(c, guess, size=24, coupling=1.):
    def residual(vector):
        value = solve_at_endpoint(complex(*vector), size, coupling=coupling)[0] - c
        return [value.real, value.imag]

    answer = root(residual, [guess.real, guess.imag], tol=1e-10)
    b = complex(*answer.x)
    value, coefficient, condition = solve_at_endpoint(b, size, coupling=coupling)
    error = abs(value - c)
    if error > 2e-8:
        raise RuntimeError(f"Endpoint failed ({coupling=}): {answer.message}; {error=}")
    return b, coefficient, condition, float(error)


def force_error(b, c, coefficient):
    x = np.cos((np.arange(121) + .231) * np.pi / (2 * 121))
    predicted = force_matrix(b, x, len(coefficient), 16 * len(coefficient)) @ coefficient
    target = 2 * c * np.sin(b * x)
    return float(np.max(abs(predicted - target)) / max(1., np.max(abs(target))))


def action(c, b, coefficient, quadrature=192):
    scalar_value = scalar.real_action(c, b, coefficient, quadrature)
    mass, weight = scalar.mass_quadrature(quadrature)
    theta, _ = scalar.curve_at_mass(mass, b, coefficient)
    d = theta[:, None] - theta[None, :]
    regular = .5 * (regular_source(1j * d) + regular_source(-1j * d))
    regular -= G1 * np.cos(d)
    regular_value = float(weight @ regular.real @ weight)
    return scalar_value + regular_value, {
        "scalar_real_action": scalar_value,
        "higher_source_real_action": regular_value,
        "regular_product_force_tail_bound": product_tail(float(np.ptp(theta.imag))),
    }


def record(c, b, coefficient, condition, residual, label):
    moment = scalar.first_moment(b, coefficient)
    curve, diagnostic = scalar.critical_curve(b, coefficient, count=100)
    real_value, action_parts = action(c, b, coefficient)
    y = c**2 / G1
    return {
        "label": label,
        "c": scalar.complex_pair(c),
        "b": scalar.complex_pair(b),
        "y": scalar.complex_pair(y),
        "first_moment": scalar.complex_pair(moment),
        "signed_radial_residual": scalar.complex_pair(c - G1 * moment),
        "condition_number": condition,
        "endpoint_residual": residual,
        "independent_force_residual": force_error(b, c, coefficient),
        "conditional_real_action": real_value,
        "radial_real_action": real_value - y.real,
        "complex_radial_derivative": scalar.complex_pair(c * moment / y - 1),
        "radial_real_derivative_on_ray": float((c * moment).real / y.real - 1),
        "radial_span": float(np.ptp(curve.imag)),
        "coefficient": [scalar.complex_pair(z) for z in coefficient],
        **action_parts,
        **diagnostic,
    }


def main():
    size = 24
    initial_y = 6.6
    c = scalar.SQRT_G1 * np.sqrt(initial_y)
    b = scalar.find_endpoint(c, np.sqrt(2 / c), size=size)[0]
    homotopy = []
    for coupling in np.linspace(0, 1, 9):
        b, coefficient, condition, error = find_endpoint(c, b, size, coupling)
        item = {"coupling": float(coupling), "b": scalar.complex_pair(b),
                "condition": condition, "residual": error}
        homotopy.append(item)
        print(json.dumps(item), flush=True)

    physical = []
    for y in [6.6, 4., 2., 1., .6]:
        c = scalar.SQRT_G1 * np.sqrt(y)
        b, coefficient, condition, error = find_endpoint(c, b, size)
        item = record(c, b, coefficient, condition, error, f"physical y={y}")
        physical.append(item)
        print(json.dumps({key: item[key] for key in ["label", "b", "first_moment",
              "signed_radial_residual", "radial_real_action", "radial_span",
              "independent_force_residual"]}), flush=True)

    def modulus_derivative(y):
        field = scalar.SQRT_G1 * np.sqrt(y)
        endpoint, coefficient, _, _ = find_endpoint(field, .95 - .4j, 32)
        return float((field * scalar.first_moment(endpoint, coefficient)).real / y - 1)

    maximum_y = brentq(modulus_derivative, 2, 4, xtol=1e-10)
    maximum_c = scalar.SQRT_G1 * np.sqrt(maximum_y)
    maximum_b, maximum_coefficient, condition, error = find_endpoint(maximum_c, .95 - .4j, 32)
    maximum = record(maximum_c, maximum_b, maximum_coefficient, condition, error,
                     "physical-ray modulus maximum")
    maximum["action_resolution"] = [
        {"mass_quadrature": q, "radial_real_action": action(maximum_c, maximum_b,
         maximum_coefficient, q)[0] - maximum_y} for q in [128, 256]
    ]
    refined_b, refined_coefficient, refined_condition, _ = find_endpoint(maximum_c, maximum_b, 48)
    maximum["degree_48_endpoint"] = scalar.complex_pair(refined_b)
    maximum["degree_48_endpoint_difference"] = float(abs(refined_b - maximum_b))
    maximum["degree_48_force_residual"] = force_error(refined_b, maximum_c, refined_coefficient)
    print(json.dumps({key: maximum[key] for key in ["label", "y", "b", "signed_radial_residual",
          "radial_real_action", "degree_48_force_residual"]}), flush=True)

    # A formal Newton root near the collinear vector-zero cut is not accepted
    # merely because the collocation equations vanish.  Keep three resolutions
    # and their independent force probes, without assigning a stationary action.
    stationary_attempts = []
    guess = .6480445144831204 - .8142388119505285j
    vector_endpoint = np.pi / 5 - 1j * BETA
    for resolution in [24, 32, 48]:
        def stationary_residual(vector):
            endpoint = complex(*vector)
            field, coefficient, _ = solve_at_endpoint(endpoint, resolution)
            residual = field - G1 * scalar.first_moment(endpoint, coefficient)
            return [residual.real, residual.imag]

        answer = root(stationary_residual, [guess.real, guess.imag], tol=1e-10)
        guess = complex(*answer.x)
        field, coefficient, condition = solve_at_endpoint(guess, resolution)
        item = {
            "basis_size": resolution,
            "newton_success": bool(answer.success),
            "b": scalar.complex_pair(guess),
            "c": scalar.complex_pair(field),
            "y": scalar.complex_pair(field**2 / G1),
            "radial_equation_residual": stationary_residual(answer.x),
            "independent_force_residual": force_error(guess, field, coefficient),
            "condition_number": condition,
            "imaginary_endpoint_ratio_to_vector_step": float((guess / vector_endpoint).imag),
            "status": "Unresolved near a vector-zero cut; not an accepted smooth stationary measure.",
        }
        stationary_attempts.append(item)
        print(json.dumps(item), flush=True)
    result = {
        "status": "Exploratory continuum critical branch; no interval proof or physical thimble assertion.",
        "pressure_target": 3 * BETA / 2,
        "basis_size": size,
        "product_cutoff": PRODUCT_CUTOFF,
        "homotopy": homotopy,
        "physical": physical,
        "physical_ray_modulus_maximum": maximum,
        "complex_stationary_attempt": stationary_attempts,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Wrote {destination}")


if __name__ == "__main__":
    main()
