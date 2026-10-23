"""Exact rational margins for macroscopic full-sector modulus growth."""

from fractions import Fraction as F
import json
from math import factorial
from pathlib import Path


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def neg(a):
    return -a[0], -a[1]


def mul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def div(a, b):
    denominator = b[0] ** 2 + b[1] ** 2
    return (
        (a[0] * b[0] + a[1] * b[1]) / denominator,
        (a[1] * b[0] - a[0] * b[1]) / denominator,
    )


def main():
    one = (F(1), F(0))
    p = (F(9, 10), -F(1, 4))
    x = (F(0), F(99, 350))
    q = div(mul(mul(x, x), x), p)
    one_minus_x = add(one, neg(x))
    denominator = mul(mul(one_minus_x, one_minus_x), one_minus_x)
    delta = mul(
        add(one, neg(p)),
        add(div(add(one, neg(q)), denominator), neg(one)),
    )
    d = -delta[0]
    e = 2 - p[0] - div(one, p)[0]
    assert d > e > 0

    nome_squared = p[0] ** 2 + p[1] ** 2
    t = 1 - nome_squared
    # log|p| = (1/2)log(1-t) >= this exact rational lower bound.
    log_nome_lower = -(t + t**2 / (2 * (1 - t))) / 2
    moment_squared = F(4, 25)

    # C(rho) decreases for 0<rho<=1, since C'(rho)=d-e-d/rho^2<0.
    c_at_one = -F(1, 5) + 4 * d - e
    uniform_pressure_lower = log_nome_lower + moment_squared * c_at_one
    assert uniform_pressure_lower > F(1, 50)

    # Above |p|, the pressure derivative is positive; the two expressions
    # match at |p|. This covers every fixed circular ratio |x|<rho<1.
    a = F(9, 10) + d
    assert 1 < a < F(6, 5)
    derivative_lower = 1 - moment_squared * (1 + F(6, 5) * F(100, 93) ** 2)
    assert derivative_lower > 0

    rho = F(1, 2)
    c_at_half = -F(1, 5) + 2 * d + (d - e) * rho + d / rho
    half_pressure_lower = log_nome_lower + moment_squared * c_at_half
    assert half_pressure_lower > F(7, 160)

    # A positive Taylor prefix proves exp(7/10)>2, hence log2<7/10.
    assert sum(F(7, 10) ** k / factorial(k) for k in range(5)) > 2
    rank_pressure_lower = 400 * half_pressure_lower - 14
    assert rank_pressure_lower > F(7, 2)

    result = {
        "exact_rational_assertions_passed": True,
        "p": "9/10-i/4",
        "x": "99i/350",
        "w": "99i/100",
        "delta_1_real": float(delta[0]),
        "delta_1_imaginary": float(delta[1]),
        "d": float(d),
        "e": float(e),
        "log_nome_lower": float(log_nome_lower),
        "uniform_annulus_pressure_lower": float(uniform_pressure_lower),
        "uniform_annulus_comparison": "> 1/50 for every fixed |x| < rho < 1",
        "outer_pressure_derivative_lower": float(derivative_lower),
        "half_radius_pressure_lower": float(half_pressure_lower),
        "sector_ratio": "m=20N",
        "rank_pressure_lower": float(rank_pressure_lower),
        "rank_pressure_comparison": "> 7/2",
        "object": "Exact positive contour envelope, not the signed sector or index",
    }
    output = Path(__file__).with_name("global-dual-modulus-obstruction-36.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
