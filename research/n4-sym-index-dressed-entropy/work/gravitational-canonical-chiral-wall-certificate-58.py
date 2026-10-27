# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint", "sympy"]
# ///
"""Exact critical-curve elimination and outward canonical chiral-wall certificate.

This is a new scalar calculation. It evaluates no index integral or old
certificate. The geometric implications are proved in the companion note.
"""

from fractions import Fraction
import json
from pathlib import Path
import time

from flint import arb, ctx
import sympy as sp


def exact(value: Fraction | int) -> arb:
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def interval(left: Fraction, right: Fraction) -> arb:
    return exact(left).union(exact(right))


def physical_curve(q: arb) -> tuple[arb, arb, arb, arb]:
    delta = arb(49) / 17
    h = (2 * q + 1) / (6 * q + 1)
    aa = delta**2 * h**2 - 1
    bb = 6 * q**2 + 6 * q + 1 - 2 * delta**2 * h * q**2
    dd = -arb(200) * q**4 / 289 - 2 * q**3
    discriminant = bb**2 - 4 * aa * dd
    assert discriminant > 0 and bb > 0
    area = -2 * dd / (bb + discriminant.sqrt())
    big_h = 3 * q + arb(1) / 2
    k = big_h * q**2 - (q + arb(1) / 2) * area
    denominator = area + big_h**2
    assert area > 0 and k > 0
    h_prime = -4 / (6 * q + 1)**2
    f_area = 2 * aa * area + bb
    f_q = (
        2 * delta**2 * (q**2 - h * area) * (2 * q - h_prime * area)
        + (12 * q + 6) * area - 36 * q**3 - 6 * q**2
    )
    assert f_area > 0
    area_prime = -f_q / f_area
    scale = arb.pi() * k / (area.sqrt() * denominator)
    log_derivative = (
        (9 * q**2 + q - area - (q + arb(1) / 2) * area_prime) / k
        - area_prime / (2 * area)
        - (area_prime + 6 * big_h) / denominator
    )
    return area, scale, log_derivative, scale * log_derivative


def main() -> None:
    started = time.monotonic()
    ctx.prec = 192
    q, area = sp.symbols("q area")
    delta = sp.Rational(49, 17)
    h = (2 * q + 1) / (6 * q + 1)
    big_h = 3 * q + sp.Rational(1, 2)
    k = big_h * q**2 - (q + sp.Rational(1, 2)) * area
    denominator = area + big_h**2
    f = delta**2 * (q**2 - h * area)**2 - (
        area**2 - (6 * q**2 + 6 * q + 1) * area + 9 * q**4 + 2 * q**3
    )
    polynomial = sp.cancel(289 * (6 * q + 1)**2 * f)
    n = (
        2 * area * denominator * sp.diff(polynomial, area) * sp.diff(k, q)
        - 2 * area * k * sp.diff(polynomial, area) * sp.diff(denominator, q)
        - sp.diff(polynomial, q)
        * (2 * area * denominator * sp.diff(k, area) - k * denominator - 2 * area * k)
    )
    n4 = sp.Poly(sp.expand(4 * n), area, q, domain=sp.ZZ).as_expr()
    r = (
        230400000000 * q**8 - 2202624000000 * q**7
        - 16419102720000 * q**6 - 14818398720000 * q**5
        - 4272557120000 * q**4 + 1708133344000 * q**3
        + 1058378112000 * q**2 + 168411744400 * q + 13590620641
    )
    expected_resultant = 16 * 17**4 * q**4 * (4 * q + 1)**8 * (6 * q + 1)**6 * r
    assert sp.expand(sp.resultant(polynomial, n4, area) - expected_resultant) == 0
    r_poly = sp.Poly(r, q, domain=sp.ZZ)
    first = (sp.Rational(41144, 100000), sp.Rational(41145, 100000))
    second = (sp.Rational(1470814046, 100000000), sp.Rational(1470814048, 100000000))
    assert r_poly.count_roots(0, sp.oo) == 2
    assert r_poly.count_roots(*first) == 1
    assert r_poly.count_roots(*second) == 1
    left_data = physical_curve(exact(Fraction(2, 5)))
    right_data = physical_curve(exact(Fraction(1, 2)))
    excluded_data = physical_curve(interval(Fraction(str(second[0])), Fraction(str(second[1]))))
    assert left_data[3] > 0 and right_data[3] < 0
    assert excluded_data[3] < -exact(Fraction(1425, 100000))

    area_wall = 66 * q**3 * (6 * q + 1) / (404 * q**2 + 202 * q + 17)
    wall_factor = -4 * q**3 * (q - 8) * (4 * q + 1)**3 * (200 * q + 17) / (
        404 * q**2 + 202 * q + 17
    )**2
    assert sp.cancel(f.subs(area, area_wall) - wall_factor) == 0
    q_wall = sp.Integer(8)
    a_wall = sp.cancel(area_wall.subs(q, q_wall))
    assert a_wall == sp.Rational(1024, 17)
    h_wall = big_h.subs(q, q_wall)
    k_wall = k.subs({q: q_wall, area: a_wall})
    d_wall = a_wall + h_wall**2
    j1 = sp.cancel((a_wall + sp.Rational(100, 17) * k_wall) / h_wall)
    j2 = sp.cancel((a_wall + sp.Rational(2, 17) * k_wall) / h_wall)
    assert j1 == 256 and j2 == sp.Rational(128, 17)
    scale_wall = sp.pi * k_wall / (sp.sqrt(a_wall) * d_wall)
    assert sp.simplify(scale_wall - 68 * sp.sqrt(17) * sp.pi / 1361) == 0
    mu = scale_wall + sp.I * sp.pi * (5 * q_wall**2 + q_wall + a_wall) / d_wall
    omega1 = scale_wall / 17 - sp.I * sp.pi * (j2 + h_wall) / (2 * d_wall)
    omega2 = 50 * scale_wall / 17 - sp.I * sp.pi * (j1 + h_wall) / (2 * d_wall)
    additive = [sp.simplify(sp.I * sp.conjugate(z) / (2 * sp.pi)) for z in (mu, omega1, omega2)]
    chiral, sigma, tau = additive
    assert sp.simplify(tau - 50 * sigma - sp.Rational(1, 2)) == 0
    assert sp.simplify(chiral - 17 * sigma - sp.Rational(1, 2)) == 0
    formal_action = sp.simplify(sp.expand_complex(-sp.pi * sp.I * chiral**3 / (sigma * tau)))
    expected_action = 16352 * sp.sqrt(17) * sp.pi / 23137 + 8576 * sp.pi * sp.I / 1361
    assert sp.simplify(formal_action - expected_action) == 0
    numeric_wall = physical_curve(arb(8))
    pressure_wall = 16352 * arb(17).sqrt() * arb.pi() / 23137

    output = {
        "status": "Passed exact canonical-curve elimination, Sturm count, and outward physical-branch exclusion",
        "precision_bits": ctx.prec,
        "turning_resultant_coefficients_descending": [int(z) for z in r_poly.all_coeffs()],
        "positive_resultant_root_count": 2,
        "first_root_interval_exact": [str(z) for z in first],
        "second_root_interval_exact": [str(z) for z in second],
        "first_interval_root_count": 1,
        "second_interval_root_count": 1,
        "scale_derivative_at_2_over_5": str(left_data[3]),
        "scale_derivative_at_1_over_2": str(right_data[3]),
        "scale_derivative_on_second_interval": str(excluded_data[3]),
        "wall_core_exact": ["8", "8", "8", str(j1), str(j2)],
        "wall_A_exact": str(a_wall),
        "wall_scale_exact": "68*pi*sqrt(17)/1361",
        "wall_scale_enclosure": str(numeric_wall[1]),
        "wall_scale_derivative_enclosure": str(numeric_wall[3]),
        "wall_additive_potential_exact": [str(z) for z in additive],
        "wall_formal_action_exact": str(expected_action),
        "wall_formal_pressure_enclosure": str(pressure_wall),
        "elapsed_seconds": time.monotonic() - started,
        "scope": "Original gravitational comparison and basic holomorphic-chamber boundary only. No index integral, cycle incidence, or signed coefficient asymptotic is evaluated.",
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(output, indent=2) + "\n")
    print(output["status"])
    print("wall scale:", output["wall_scale_enclosure"])
    print("wall pressure:", output["wall_formal_pressure_enclosure"])


if __name__ == "__main__":
    main()
