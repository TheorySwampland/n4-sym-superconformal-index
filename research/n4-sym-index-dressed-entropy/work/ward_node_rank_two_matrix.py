"""Exact normalized node-source matrices at rank two.

Run with uv run --with sympy python <this file> --max-r 4.
The optional rectangular Taylor truncation gives coefficient-majorant lower
bounds, never a claim about the omitted coefficient tail.
"""

from __future__ import annotations

import argparse
import functools
import json
from pathlib import Path

import sympy as sp
import mpmath as mp

q, u, z, t = sp.symbols("q u z t")


@functools.lru_cache(None)
def partitions(n: int, cap: int | None = None) -> tuple[tuple[int, ...], ...]:
    if n == 0:
        return ((),)
    cap = min(n, n if cap is None else cap)
    return tuple(
        (head,) + tail
        for head in range(cap, 0, -1)
        for tail in partitions(n - head, head)
    )


def transpose(shape: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(row >= j for row in shape) for j in range(1, shape[0] + 1)) if shape else ()


@functools.lru_cache(None)
def lr(mu: tuple[int, ...], nu: tuple[int, ...], lam: tuple[int, ...]) -> int:
    if sum(mu) + sum(nu) != sum(lam):
        return 0
    if any(mu[i] > (lam[i] if i < len(lam) else 0) for i in range(len(mu))):
        return 0
    cells = tuple(
        (i, j)
        for i, row in enumerate(lam)
        for j in range(row - 1, (mu[i] if i < len(mu) else 0) - 1, -1)
    )
    fill: dict[tuple[int, int], int] = {}
    used = [0] * len(nu)

    def count(pos: int) -> int:
        if pos == len(cells):
            return 1
        i, j = cells[pos]
        ans = 0
        for a in range(len(nu)):
            value = a + 1
            if used[a] == nu[a]:
                continue
            if a and used[a] + 1 > used[a - 1]:
                continue
            if (i, j + 1) in fill and value > fill[i, j + 1]:
                continue
            if (i - 1, j) in fill and value <= fill[i - 1, j]:
                continue
            used[a] += 1
            fill[i, j] = value
            ans += count(pos + 1)
            del fill[i, j]
            used[a] -= 1
        return ans

    return count(0)


@functools.lru_cache(None)
def complete(k: int) -> sp.Expr:
    if k < 0:
        return sp.Integer(0)
    if k == 0:
        return sp.Integer(1)
    return sp.expand((1 - t) * (1 + z**k) + (1 - t) ** 2 * sum(z**j for j in range(1, k)))


@functools.lru_cache(None)
def source_schur(shape: tuple[int, ...]) -> tuple[sp.Expr, ...]:
    if not shape:
        return (sp.Integer(1),)
    length = len(shape)
    mat = sp.Matrix(length, length, lambda i, j: complete(shape[i] - i + j))
    polynomial = sp.Poly(sp.expand(mat.det(method="domain-ge")), z)
    return tuple(polynomial.nth(k) for k in range(sum(shape) + 1))


C0 = (1 - q * u) / ((1 - q) * (1 - u))
B2 = (
    1 / ((1 - q) * (1 - q**2))
    + 1 / ((1 - u) * (1 - u**2))
    - 1
    + q * u / ((1 - q) * (1 - u))
)
Aq = q * (1 - u) * (1 - q**2 * u) / ((1 - q**2) * (q - u) * (1 - q * u))
Au = u * (1 - q) * (1 - q * u**2) / ((1 - u**2) * (u - q) * (1 - q * u))


def node_entry(alpha: tuple[int, ...], beta: tuple[int, ...]) -> sp.Expr:
    left = [c.subs(t, u) for c in source_schur(alpha)]
    right = [c.subs(t, q) for c in source_schur(beta)]
    r = sum(alpha)
    fourier = [
        sp.expand(sum(left[j + n] * right[j] for j in range(r + 1 - n)))
        for n in range(r + 1)
    ]

    def moment(v: sp.Symbol) -> sp.Expr:
        return sp.expand(
            (1 - v) * fourier[0]
            - (1 - v) ** 2 * sum(fourier[n] * v ** (n - 1) for n in range(1, r + 1))
        )

    return sp.factor(sp.cancel(C0**2 * (Aq * moment(q) + Au * moment(u))))


def enlarged_matrix(r: int, original: dict[int, sp.Matrix]) -> sp.Matrix:
    labels = partitions(r)
    result = sp.zeros(len(labels))
    for k in range(r + 1):
        prior = partitions(r - k)
        for gamma in partitions(k):
            left = sp.Matrix(
                len(labels), len(prior),
                lambda i, j: lr(prior[j], gamma, labels[i]),
            )
            right = sp.Matrix(
                len(labels), len(prior),
                lambda i, j: lr(prior[j], transpose(gamma), labels[i]),
            )
            result += (-1) ** k * left * original[r - k] * right.T
    return result.applyfunc(lambda x: sp.factor(sp.cancel(x)))


def rectangular_series(expr: sp.Expr, cutoff: int) -> dict[tuple[int, int], sp.Rational]:
    numerator, denominator = sp.fraction(sp.cancel(expr))
    num = sp.Poly(numerator, q, u)
    den = sp.Poly(denominator, q, u)
    d0 = den.coeff_monomial(1)
    if not d0:
        raise ValueError("A rational entry did not have a regular denominator at the origin")
    denominator_terms = [(powers, value) for powers, value in den.terms() if powers != (0, 0)]
    out: dict[tuple[int, int], sp.Rational] = {}
    for a in range(cutoff + 1):
        for b in range(cutoff + 1):
            value = num.coeff_monomial(q**a * u**b)
            value -= sum(
                coefficient * out.get((a - i, b - j), 0)
                for (i, j), coefficient in denominator_terms
                if i <= a and j <= b
            )
            value = sp.cancel(value / d0)
            if value:
                out[a, b] = value
    return out


def exact_majorant(expr: sp.Expr, vacuum_sign: int) -> sp.Expr:
    """Absolute every Taylor coefficient, including the infinite axis tails."""
    remainder = sp.Poly(sp.cancel((expr - vacuum_sign * B2) * (1 - q) * (1 - u)), q, u)
    terms = remainder.terms()
    aq = max(1, max((a for (a, _), c in terms if c), default=0))
    au = max(1, max((b for (_, b), c in terms if c), default=0))

    def prefix(a: int, b: int) -> sp.Expr:
        return sum(c for (i, j), c in terms if i <= a and j <= b)

    def axis(v: sp.Symbol, cap: int, swap: bool) -> sp.Expr:
        def c_at(a: int) -> sp.Expr:
            return prefix(0, a) if swap else prefix(a, 0)

        constant = c_at(cap)
        stop = max(cap, 2 * (abs(int(constant)) + 2)) if vacuum_sign else cap
        total = sum(
            abs(vacuum_sign * (a // 2 + 1) + c_at(a)) * v**a
            for a in range(1, stop)
        )
        if not vacuum_sign:
            return total + abs(constant) * v**stop / (1 - v)
        tail = (
            1 / ((1 - v) * (1 - v**2))
            - sum((a // 2 + 1) * v**a for a in range(stop))
            + vacuum_sign * constant * v**stop / (1 - v)
        )
        return total + tail

    result = abs(vacuum_sign + prefix(0, 0))
    result += axis(q, aq, False) + axis(u, au, True)
    for a in range(1, aq + 1):
        wq = q**a / (1 - q) if a == aq else q**a
        for b in range(1, au + 1):
            wu = u**b / (1 - u) if b == au else u**b
            result += abs(vacuum_sign + prefix(a, b)) * wq * wu
    return sp.factor(sp.cancel(result))


def serialize_matrix(matrix: sp.Matrix, cutoff: int, r: int, enlarged: bool) -> dict:
    entries = []
    labels = partitions(r)
    majorants = sp.zeros(matrix.rows)
    for i in range(matrix.rows):
        row = []
        for j in range(matrix.cols):
            coefficients = rectangular_series(matrix[i, j], cutoff)
            vacuum_sign = (
                (-1) ** r if enlarged and labels[j] == transpose(labels[i])
                else 1 if r == 0
                else 0
            )
            majorants[i, j] = exact_majorant(matrix[i, j], vacuum_sign)
            row.append({
                "rational": str(matrix[i, j]),
                "majorant": str(majorants[i, j]),
                "coefficients": [[a, b, str(c)] for (a, b), c in coefficients.items()],
            })
        entries.append(row)
    norms = []
    for q_radius, u_radius in [(0.25, 0.25), (0.5, 0.5), (0.75, 0.75), (0.9, 0.9), (0.3, 0.8)]:
        numeric = mp.matrix([
            [float(majorants[i, j].subs({q: q_radius, u: u_radius})) for j in range(matrix.cols)]
            for i in range(matrix.rows)
        ])
        value = mp.svd_r(numeric, compute_uv=False)[0]
        norms.append({"Q": q_radius, "U": u_radius, "operator_norm": float(value)})
    return {"entries": entries, "full_majorant_operator_norm": norms}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-r", type=int, default=4)
    parser.add_argument("--cutoff", type=int, default=8)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
    args = parser.parse_args()
    original: dict[int, sp.Matrix] = {}
    output = {
        "rank": 2,
        "coefficient_cutoff": args.cutoff,
        "coefficient_scope": (
            "Exact rational entries and full coefficient-majorant rational functions; "
            "coefficient lists alone are rectangular truncations. "
            "The q,u in a majorant expression stand for the nonnegative radii Q,U."
        ),
        "degree": {},
    }
    for r in range(args.max_r + 1):
        labels = partitions(r)
        original[r] = sp.Matrix(len(labels), len(labels), lambda i, j: node_entry(labels[i], labels[j]))
        enlarged = enlarged_matrix(r, original)
        output["degree"][str(r)] = {
            "labels": [list(lam) for lam in labels],
            "P": serialize_matrix(original[r], args.cutoff, r, False),
            "Phi": serialize_matrix(enlarged, args.cutoff, r, True),
        }
        args.output.write_text(json.dumps(output, indent=2) + "\n")
        print(f"r={r}: {len(labels)} by {len(labels)} matrices written", flush=True)


if __name__ == "__main__":
    main()
