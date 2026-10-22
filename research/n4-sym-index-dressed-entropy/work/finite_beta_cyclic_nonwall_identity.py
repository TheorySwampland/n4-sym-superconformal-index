"""Exact endpoint algebra for the physical nonwall cyclic spectrum.

Run with:
    uv run --with sympy python <path-to-this-file>
"""

import json

import sympy as sp


def numerator(v, d0, d1, d2):
    u = d0 + v[2] - 2 * v[1]
    e = 2 * d1 + v[3] - 2 * v[2] + v[1]
    w = 2 * d2 + v[4] - 2 * v[3] + 2 * v[1]
    return e**2 - 2 * u**2 - u * w


def main():
    b, t, x, h = sp.symbols("b t x h")
    pole = {j: -(b**j - b ** (-j)) for j in range(1, 5)}
    radial_one = {j: (b**j - t * b ** (-j)) / (1 - t) for j in range(1, 5)}
    radial_one_target = (1 - b) ** 4 * (1 - t / b**4) / (1 - t)

    denominator = 1 - h**2 * x**10
    radial_two = {
        1: h * (x**4 - x**6) / denominator,
        2: (h**2 * x**8 - x**2) / denominator,
        3: h * (x**2 - x**8) / denominator,
        4: (h**2 * x**6 - x**4) / denominator,
    }
    radial_two_target = (1 - x**2) ** 3 * (1 - h * x**2) ** 2 / denominator
    checks = {
        "quadratic_pole_cancellation": numerator(pole, 0, 0, 0),
        "radial_one_axis": -numerator(radial_one, 1, 0, -sp.Rational(1, 2))
        - radial_one_target,
        "radial_two_axis": numerator(radial_two, 1, -1, sp.Rational(1, 2))
        - radial_two_target,
    }
    result = {name: sp.cancel(value) == 0 for name, value in checks.items()}
    print(json.dumps(result, indent=2))
    if not all(result.values()):
        raise SystemExit("An endpoint identity failed.")


if __name__ == "__main__":
    main()
