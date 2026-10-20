#!/usr/bin/env python3
"""Arb certificate for the physical rank-three period and isolated torsion set.

Run with uv run --with python-flint python this-file.py.
All infinite product, Fourier truncation, and trapezoidal alias errors below are
included. The output is a certificate for fixed rank three, not a rank estimate.
"""
from __future__ import annotations

import json
from flint import acb, arb, ctx


ctx.prec = 256
PI = arb.pi()
BETA = PI / arb(15).sqrt()
DELTA = BETA / 9
TAU = acb(-arb(1) / 10, 1 / (2 * arb(15).sqrt()))
P = (2 * acb(0, 1) * PI * TAU).exp()
T = acb(-DELTA, 2 * PI / 5).exp()
V = P * acb(DELTA / 2, 4 * PI / 5).exp()
RADIUS = abs(P)
PRODUCT_TERMS = 180
FOURIER_MODES = 1800
GRID = 4096
BAND = arb(1) / 25


def disk_error(z, radius):
    """A rectangular enclosure containing the stated complex error disk."""
    error = arb(0, radius.upper())
    return z + acb(error, error)


def gamma_log(z):
    result = acb(0)
    pk = acb(1)
    for k in range(PRODUCT_TERMS):
        result += (k + 1) * ((1 - pk * P**2 / z).log()
                            - (1 - pk * z).log())
        pk *= P
    modulus = abs(z)
    n = PRODUCT_TERMS
    maximum = max((RADIUS**n * modulus).upper(),
                  (RADIUS**(n + 2) / modulus).upper())
    tail = ((modulus + RADIUS**2 / modulus) * RADIUS**n
            * ((n + 1) - n * RADIUS) / (1 - RADIUS)**2
            / (1 - maximum))
    return disk_error(result, tail)


def weight(x):
    return (gamma_log(T*x) + gamma_log(T/x)
            + 2*gamma_log(V*x) + 2*gamma_log(V/x)
            - gamma_log(x) - gamma_log(1/x)).exp()


def theta_log_derivative(z):
    result = acb(0)
    pk = acb(1)
    for _ in range(PRODUCT_TERMS):
        left, right = pk*z, pk*P/z
        result += -left/(1-left) + right/(1-right)
        pk *= P
    modulus = abs(z)
    n = PRODUCT_TERMS
    maximum = max((RADIUS**n * modulus).upper(),
                  (RADIUS**(n + 1) / modulus).upper())
    tail = (RADIUS**n * (modulus + RADIUS/modulus)
            / ((1-RADIUS)*(1-maximum)))
    return disk_error(result, tail)


def bethe_derivative(x):
    # R(x)=-x theta(tx)/theta(t/x) [theta(vx)/theta(v/x)]^2.
    return (1 + theta_log_derivative(T*x) + theta_log_derivative(T/x)
            + 2*theta_log_derivative(V*x) + 2*theta_log_derivative(V/x))


def abelian_factor():
    value = acb(0)
    for k in range(1, PRODUCT_TERMS):
        value += 2 * (1-P**k).log()
    n = PRODUCT_TERMS
    tail = 2 * RADIUS**n / ((1-RADIUS)*(1-RADIUS**n))
    value = disk_error(value, tail)
    return (value + gamma_log(T) + 2*gamma_log(V)).exp()


BASES = [(abs(T), 1), (abs(V), 2), (abs(P**2/T), 1),
         (abs(P**2/V), 2), (RADIUS, 2), (RADIUS**2, 2)]


def coefficient_tail(band):
    """Bound sum_{m>M} |a_m|(exp(m band)+exp(-m band))."""
    first = FOURIER_MODES + 1
    result = arb(0)
    for base, multiplicity in BASES:
        for sign in [-1, 1]:
            ratio = base * (sign*band).exp()
            assert ratio.upper() < 1
            result += multiplicity * ratio**first / (first*(1-ratio))
    return result / (1-RADIUS**first)**2


def simple_branch_certificate():
    """Certify all six simple branch points via the exact projection cubic."""
    modular_tau = -1/TAU
    alpha = acb(-arb(2)/5, DELTA/(4*PI))/TAU
    g2, g3 = modular_tau.elliptic_invariants()
    xa = alpha.elliptic_p(modular_tau)
    ya_squared = 4*xa**3-g2*xa-g3
    tangent_numerator = 6*xa**2-g2/2
    assert ya_squared.abs_lower() > 0
    assert tangent_numerator.abs_lower() > 0
    # The sign of sqrt(ya_squared) only interchanges reciprocal branch values.
    ya = ya_squared.sqrt()
    slope = tangent_numerator/ya
    normalized_intercept = ya_squared/tangent_numerator-xa
    c1 = 6*normalized_intercept+2*xa
    c0 = g2/2+6*normalized_intercept*xa+2*xa**2
    discriminant = c1*c1-8*c0
    assert discriminant.abs_lower() > 0
    radical = discriminant.sqrt()
    roots = [(-c1+radical)/4, (-c1-radical)/4]
    quadratic_at_alpha = 2*xa**2+c1*xa+c0
    assert quadratic_at_alpha.abs_lower() > 0
    values = []
    root_data = []
    for x in roots:
        y_squared = 4*x**3-g2*x-g3
        assert y_squared.abs_lower() > 0
        assert (x-xa).abs_lower() > 0
        y = y_squared.sqrt()
        line = slope*(x+normalized_intercept)
        assert (line+y).abs_lower() > 0
        assert (line-y).abs_lower() > 0
        value = (line-y)/(line+y)
        values.extend([value, 1/value])
        root_data.append({"x": str(x), "y_squared": str(y_squared),
                          "distance_from_tangent_x_lower": str((x-xa).abs_lower())})
    separations = [(values[i]-values[j]).abs_lower()
                   for i in range(4) for j in range(i)]
    assert all(v > 0 for v in separations)
    return {
        "quadratic_discriminant_modulus_lower": str(discriminant.abs_lower()),
        "quadratic_at_alpha_modulus_lower": str(quadratic_at_alpha.abs_lower()),
        "tangent_y_squared_modulus_lower": str(ya_squared.abs_lower()),
        "remaining_critical_x": root_data,
        "finite_nonzero_branch_value": list(map(str, values)),
        "branch_value_pairwise_separation_lower": str(min(separations)),
    }


def main():
    abelian = abelian_factor()
    sectors = []
    sector_sum = acb(0)
    for label, omega in [("1", acb(1)), ("tau", TAU),
                         ("tau+1", TAU+1), ("tau+2", TAU+2)]:
        x = (2 * acb(0, 1) * PI * omega / 3).exp()
        y = x*x
        d1, d2, d12 = (bethe_derivative(x), bethe_derivative(y),
                       bethe_derivative(x/y))
        determinant = (d1+d12)*(d2+d12)-d12*d12
        assert determinant.abs_lower() > 0
        value = abelian**2 * weight(x)*weight(y)*weight(x/y)/(3*determinant)
        sector_sum += value
        sectors.append({"label": label, "determinant": str(determinant),
                        "determinant_modulus_lower": str(determinant.abs_lower()),
                        "value": str(value)})
    collision_d = bethe_derivative(acb(1))
    assert collision_d.abs_lower() > 0

    coefficient = [acb(0) for _ in range(GRID)]
    log_bounds = [arb(0), arb(0)]
    for m in range(1, FOURIER_MODES + 1):
        a = (T**m+2*V**m-(P**2/T)**m-2*(P**2/V)**m
             -2*P**m+2*P**(2*m))/(m*(1-P**m)**2)
        coefficient[m % GRID] += a
        coefficient[-m % GRID] += a
        for j, band in enumerate([BAND, 2*BAND]):
            log_bounds[j] += 2*abs(a)*(m*band).cosh()
    unit_tail = coefficient_tail(arb(0))
    logarithm = acb.dft(coefficient)
    samples = []
    for j, value in enumerate(logarithm):
        vector = 4*(PI*j/GRID).sin()**2
        samples.append(vector*disk_error(value, unit_tail).exp())
    samples[0] = acb(0)
    fourier = acb.dft(samples)
    discrete = abelian**2/6 * sum((w/GRID)**3 for w in fourier)

    maxima = []
    for j, band in enumerate([BAND, 2*BAND]):
        vector_bound = (1+band.exp())*(1+(-band).exp())
        maxima.append(vector_bound*(log_bounds[j]+coefficient_tail(band)).exp())
    ratio = (-BAND*GRID).exp()
    alias = (abs(abelian)**2/6 * maxima[0]**2 * maxima[1]
             * (4*ratio/(1-ratio)**2))
    period = disk_error(discrete, alias)
    remainder = period-sector_sum
    assert remainder.real.lower() > arb("0.00772")
    assert remainder.real.upper() < arb("0.00773")
    assert remainder.imag.lower() > arb("0.00062")
    assert remainder.imag.upper() < arb("0.00064")
    print(json.dumps({
        "precision_bits": ctx.prec, "product_terms": PRODUCT_TERMS,
        "fourier_modes": FOURIER_MODES, "grid": GRID, "band": str(BAND),
        "abelian": str(abelian), "sector": sectors,
        "collision_log_derivative": str(collision_d),
        "collision_derivative_modulus_lower": str(collision_d.abs_lower()),
        "log_fourier_unit_tail": str(unit_tail), "pair_band_maximum": list(map(str, maxima)),
        "trapezoidal_alias_bound": str(alias), "period": str(period),
        "sector_sum": str(sector_sum), "continuous_group": str(remainder),
        "continuous_group_modulus_lower": str(remainder.abs_lower()),
        "simple_branch_certificate": simple_branch_certificate(),
    }, indent=2))


if __name__ == "__main__":
    main()
