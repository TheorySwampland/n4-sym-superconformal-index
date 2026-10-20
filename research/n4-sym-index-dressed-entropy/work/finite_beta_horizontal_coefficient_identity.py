"""Exact algebra in finite-beta-horizontal-determinant-bound.md.

Run with:
    uv run --with sympy python <path-to-this-file>
"""

import json

import sympy as sp


def main():
    A, b, t = sp.symbols("A b t")
    u = (1 - b) ** 2 * (1 - A / b) ** 2 / (1 - A**2)
    d = (1 - A) ** 3 / ((1 + A) * (1 + A**2))
    h = (A**2 / b**2 - b**2) / (1 + A**2) + 2 * (b - A / b) / (1 + A)
    E = -b**2 + b**-2 + 2 * b - 2 / b
    z = t * E / (1 - t)

    minus = 2 * (b - A**2) ** 2 * (b - 1) ** 2 / (
        b**2 * (1 - A**2) * (1 + A**2)
    )
    plus = 2 * (b - A) ** 2 * (A * b - 1) ** 2 / (
        b**2 * (1 - A**2) * (1 + A**2)
    )
    denominator = b**6 * (1 - A**2) ** 3 * (1 + A**2) ** 2
    kappa = (
        (b - 1) ** 4
        * (b - A) ** 4
        * (b - A**2) ** 2
        * (A * b - 1) ** 2
        / denominator
    )
    edge = (
        (b - A) ** 2
        * (b - 1) ** 4
        * (A * b - 1) ** 2
        * (
            (b - A) ** 2 * (b - A**2) ** 2
            - t * (A * b - 1) ** 2 * (A**2 * b - 1) ** 2
        )
        / (denominator * (1 - t))
    )
    U, D, H, V, Z = sp.symbols("U D H V Z")
    matrix = sp.Matrix(
        [
            [U + D - Z, -H - Z, -Z],
            [-H - Z, U + D - Z, -Z],
            [-V - Z, -V - Z, U - Z],
        ]
    )
    abstract_determinant = (U + D + H) * (
        U * (U + D - H) - Z * (3 * U + D - H + 2 * V)
    )
    reduced_determinant = (u + d + h) * (
        u * (u + d - h) - z * (3 * u + d - h + 2 * E)
    )
    checks = {
        "minus_factor": u + d - h - minus,
        "plus_factor": u + d + h - plus,
        "rational_coefficient": u * ((u + d) ** 2 - h**2) - 4 * kappa,
        "edge_matrix": matrix.det() - abstract_determinant,
        "edge_coefficient": reduced_determinant - 4 * edge,
        "zero_spectral_limit": edge.subs(t, 0) - kappa,
    }
    result = {name: sp.cancel(value) == 0 for name, value in checks.items()}
    print(json.dumps(result, indent=2))
    if not all(result.values()):
        raise SystemExit("An exact rational identity failed.")


if __name__ == "__main__":
    main()
