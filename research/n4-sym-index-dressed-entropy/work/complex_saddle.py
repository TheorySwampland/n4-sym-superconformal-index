"""Exploratory one-cut endpoint continuation with the exact letter sequence.

Run with uv run --with numpy --with scipy work/complex_saddle.py.
The algebraic solution is not a certified contour or index contribution.
"""

import argparse
import json

import numpy as np
from scipy.optimize import root


def letter(beta, p):
    n = np.arange(1, p + 1)
    x2 = np.exp(-2 * beta * n)
    x3 = (-1.0) ** n * np.exp(-3 * beta * n)
    return (3 * x2 - 3 * x2**2 + 2 * x2**3 - 2 * x3) / (1 - x3) ** 2


def matrices(t, a):
    p = len(a)
    x = 1 - 2 * t
    pol = np.zeros(2 * p + 2, dtype=complex)
    pol[0], pol[1] = 1, x
    for k in range(1, 2 * p + 1):
        pol[k + 1] = ((2 * k + 1) * x * pol[k] - k * pol[k - 1]) / (k + 1)
    b = np.zeros(2 * p, dtype=complex)
    b[0] = t
    for k in range(1, 2 * p):
        b[k] = (pol[k - 1] - pol[k + 1]) / (2 * (2 * k + 1))
    m = np.arange(1, p + 1)[:, None]
    k = np.arange(1, p + 1)[None, :]
    diff = np.where(m >= k, m - k, k - m - 1)
    d = b[m + k - 1] + b[diff]
    upper = np.where(k >= m, pol[np.maximum(k - m, 0)], 0)
    r = (d @ upper) * a[None, :]
    av = a * (pol[:p] - pol[1 : p + 1])
    return r, av, pol


def residual(t, a, full=False):
    r, av, pol = matrices(t, a)
    mat = np.eye(len(a)) - r
    mat[0] = av
    rhs = np.zeros(len(a), dtype=complex)
    rhs[0] = 1
    rho = np.linalg.solve(mat, rhs)
    error = ((np.eye(len(a)) - r) @ rho)[0]
    if full:
        return error, rho, pol, np.linalg.cond(mat)
    return error


def solve(beta, p, t0):
    a = letter(beta, p)

    def equation(z):
        err = residual(z[0] + 1j * z[1], a)
        return [err.real, err.imag]

    sol = root(equation, [t0.real, t0.imag], tol=1e-10)
    t = complex(*sol.x)
    err, rho, pol, cond = residual(t, a, True)
    q = np.array([2 * np.sum(a[n:] * rho[n:] * pol[: p - n]) for n in range(p)])
    return {
        "p": p,
        "t": [t.real, t.imag],
        "delta_over_beta": [((np.pi - 2 * np.arcsin(np.sqrt(t))) / beta).real,
                            ((np.pi - 2 * np.arcsin(np.sqrt(t))) / beta).imag],
        "residual": abs(err),
        "condition": cond,
        "success": bool(sol.success),
        "rho_first": [[z.real, z.imag] for z in rho[:5]],
        "last_matter": abs(a[-1]),
        "q_norm": float(np.sum(np.abs(q))),
    }, t, rho, q


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--beta", type=complex, default=0.2)
    parser.add_argument("--steps", default="1,2,3,4,6,8,12,16,24,32,48,64,96")
    parser.add_argument("--seed", type=complex)
    args = parser.parse_args()
    beta = args.beta
    a1 = letter(beta, 1)[0]
    t = args.seed if args.seed is not None else 1 + 1j * np.sqrt(complex(1 / a1 - 1))
    output = {"beta": [beta.real, beta.imag], "row": []}
    for p in map(int, args.steps.split(",")):
        row, t, _, _ = solve(beta, p, t)
        output["row"].append(row)
        print(json.dumps(row), flush=True)
    print(json.dumps(output))


if __name__ == "__main__":
    main()
