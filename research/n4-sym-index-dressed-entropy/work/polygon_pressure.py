"""Evaluate the proved polygon pressure formula and finite-rank bounds.

Run with: uv run python research/n4-sym-index-dressed-entropy/work/polygon_pressure.py
The formula is analytic; the displayed endpoints use ordinary floating point.
"""

import json
import math
from pathlib import Path


def theta_log(x, nome, cutoff=40):
    return sum(
        math.log1p(-x * nome**k) + math.log1p(-nome ** (k + 1) / x)
        for k in range(cutoff)
    )


def evaluate(p, q, u, a, d, cutoff=160):
    assert 0 < p < 1 and p < u and u != 1 and 0 < q * u < p ** (2 * a)
    P, Q, U = p**d, q**d, u**d
    coefficient = []
    for n in range(1, cutoff + 1):
        coefficient.append(
            sum(
                P ** (j * n)
                - (P**j / U) ** n
                - (Q * U / P**j) ** n
                + (Q / P**j) ** n
                for j in range(1, a + 1)
            )
            / (1 - Q**n)
        )
    radius = max(P, P / U, Q * U / P**a, Q / P**a)
    tail = 4 * a * radius ** (cutoff + 1) / (
        (1 - Q) * (cutoff + 1) * (1 - radius)
    )
    c2_tail = 4 * a * radius ** (cutoff + 1) * (
        cutoff + 1 - cutoff * radius
    ) / ((1 - Q) * (1 - radius) ** 2)
    series = 2 * a * math.log(U) + 2 * sum(
        b / n for n, b in enumerate(coefficient, 1)
    )
    product = 2 * a * math.log(U) + 2 * sum(
        theta_log(P**j / U, Q) - theta_log(P**j, Q)
        for j in range(1, a + 1)
    )
    assert all(b > 0 for b in coefficient) if u > 1 else all(
        b < 0 for b in coefficient
    )
    assert abs(series - product) < 2e-13
    finite_bound = []
    for m in (2, 4, 16, 64, 256):
        if u > 1:
            c2_upper = sum(n * b for n, b in enumerate(coefficient, 1)) + c2_tail
            upper = d * m * (m - 1) * (series + 2 * tail) / 2
            lower = (
                d * m * (m - 1) * (series - 2 * tail) / 2
                - 2 * d * c2_upper * (m - 1)
                - m * math.log(math.pi)
                - m * math.log(m) / 2
            )
        else:
            lower = d * a * math.log(U) * m * (m - 1)
            upper = lower + d * m * (
                sum(abs(b) / n for n, b in enumerate(coefficient, 1)) + tail
            )
        finite_bound.append(
            {
                "anchor_rank": m,
                "original_rank": d * m,
                "normalized_log_Z_lower": lower / (d * m) ** 2,
                "normalized_log_Z_upper": upper / (d * m) ** 2,
            }
        )
    return {
        "p": p,
        "q": q,
        "u": u,
        "a": a,
        "d": d,
        "branch": "attractive" if u > 1 else "repulsive",
        "contact_rate": product / (2 * d) if u > 1 else a * math.log(u),
        "log_kernel_at_one_product": product,
        "log_kernel_at_one_series": series,
        "series_absolute_tail_bound": 2 * tail,
        "finite_bound": finite_bound,
    }


def main():
    result = {
        "description": "Full highest cyclotomic coefficient, ranks N=d*m; no claim about the full index.",
        "numerical_scope": "Analytic bounds evaluated in ordinary floating point; rounding is not interval-certified.",
        "case": [
            evaluate(3 / 5, 1 / 40, u, 1, d)
            for d in (2, 3, 5)
            for u in (4 / 5, 6 / 5)
        ],
    }
    output = Path(__file__).with_name("polygon-pressure.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    for case in result["case"]:
        print(f"d={case['d']} u={case['u']} {case['branch']}: {case['contact_rate']:.15f}")


if __name__ == "__main__":
    main()
