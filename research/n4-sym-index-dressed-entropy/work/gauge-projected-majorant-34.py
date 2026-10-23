"""Explore a rigorous gauge-projected coefficient bound at new charge points.

The inequalities are analytic; the numerical minimization is not certified.
Run: uv run --with numpy --with scipy python <this-file>
"""

import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import minimize, minimize_scalar


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("bf_bound", HERE / "entropy-bound-scan.py")
BF = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BF)


def one_mode(a):
    if a <= 1:
        return 0.0
    # 1-r uses a stable expression even at large a.
    d = 1 / (2 * a * (1 + math.sqrt(1 - 1 / a)))
    r = 1 - d
    return a * r * r - 0.25 + 0.5 * math.log(2 * d)


def mode(beta, m):
    m = np.asarray(m, dtype=float)
    x = np.exp(-m[:, None] * np.asarray(beta[:3]))
    p = np.exp(-m * beta[3])
    q = np.exp(-m * (sum(beta[:3]) - beta[3]))
    op, oq = 1 - p, 1 - q
    b = x.sum(axis=1) / (op * oq)
    f = (x[:, 0] * x[:, 1] + x[:, 0] * x[:, 2] + x[:, 1] * x[:, 2]) / (op * oq)
    f += p / op + q / oq
    return b + np.where(m % 2 == 1, 1, -1) * f, b + f


def pressure_bounds(beta):
    h, _ = BF.h_bf(beta, cutoff=38)
    a1 = float(mode(beta, [1])[0][0])
    if a1 <= 1:
        return {"pressure": 0.0, "fock": h, "a1": a1, "method": "confined"}
    last = 16
    while mode(beta, [last + 1])[1][0] >= 1 and last < 4096:
        last *= 2
    m = np.arange(1, last + 1)
    a, _ = mode(beta, m)
    tail = float(mode(beta, [last + 1])[1][0])
    candidates = {"first_mode": h - a1 + one_mode(a1)}
    if tail < 1:
        candidates["positive_energy"] = float(np.maximum(a - 1, 0).dot(1 / m))
    s = max(float(max(a[1:])), tail)
    if s < 1:
        candidates["stable_tail"] = (1 - s) * one_mode((a1 - s) / (1 - s))
    method = min(candidates, key=candidates.get)
    return {"pressure": candidates[method], "fock": h, "a1": a1, "s": s,
            "method": method, "mode_cutoff": last, "candidate": candidates}


def diagonal_entropy(a):
    from scipy.optimize import brentq
    z = brentq(lambda z: z * z * (z - 1) / 2 - a, 1, 2 + (2 * a) ** (1 / 3))
    return math.pi / 2 * (z - 1) ** 1.5 * math.sqrt(3 * z + 1)


def diagonal(a):
    def objective(b):
        beta = [b, b, b, 1.5 * b]
        return pressure_bounds(beta)["pressure"] + 3 * b * a
    result = minimize_scalar(objective, bounds=(0.005, 12), method="bounded",
                             options={"xatol": 1e-11})
    b = float(result.x)
    beta = [b, b, b, 1.5 * b]
    out = pressure_bounds(beta)
    entropy = diagonal_entropy(a)
    return dict(label=f"diagonal_{a}", alpha=[a, a, a, 0], beta=beta,
                upper=float(result.fun), entropy=entropy, ratio=float(result.fun) / entropy,
                details=out, solver_success=bool(result.success))


def plateau(s):
    q = (s * s - 1) / 4
    B = 2 * q * s
    a = s ** 3 / 2
    entropy = 2 * math.pi * math.sqrt(q * (3 * q + 1 - s))
    def objective(log_beta):
        b1, b2 = np.exp(log_beta)
        beta = [b1, b2, b2, (b1 + 2 * b2) / 2]
        return pressure_bounds(beta)["pressure"] + a * b1 + 2 * B * b2
    candidates = []
    for start in ([0.3, 0.6], [1, 1], [0.05, 0.3]):
        result = minimize(objective, np.log(start), method="Nelder-Mead",
                          options={"maxiter": 350, "xatol": 1e-8, "fatol": 1e-9})
        candidates.append(result)
    result = min(candidates, key=lambda z: z.fun)
    b1, b2 = np.exp(result.x)
    beta = [float(b1), float(b2), float(b2), float((b1 + 2 * b2) / 2)]
    return dict(label=f"plateau_{s}", alpha=[a, B, B, 0], beta=beta,
                upper=float(result.fun), entropy=entropy, ratio=float(result.fun) / entropy,
                details=pressure_bounds(beta), solver_success=bool(result.success))


def main():
    points = [diagonal(a) for a in [0.001, 0.01, 0.1, 0.4858090359, 1, 3, 10, 100]]
    points += [plateau(s) for s in [1.1, 2, 3, 10]]
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(points, indent=2) + "\n")
    print(json.dumps({"points": len(points), "minimum_ratio": min(points, key=lambda p: p["ratio"]),
                      "output": str(output)}, indent=2))


if __name__ == "__main__":
    main()
