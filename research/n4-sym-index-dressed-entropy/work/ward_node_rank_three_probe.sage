#!/usr/bin/env sage
"""Exact truncated node-source matrices in independent q and u.

Run with SageMath.  The output contains exact integer coefficient matrices
for P and Phi.  Truncation gives lower bounds, not a full Wiener estimate.
"""

import argparse
import json
from functools import lru_cache
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--rank", type=int, default=3)
parser.add_argument("--marks", type=int, default=4)
parser.add_argument("--degree", type=int, default=4)
parser.add_argument("--output", required=True)
args = parser.parse_args()

N = args.rank
Rmax = args.marks
Tmax = args.degree
SF = SymmetricFunctions(QQ)
schur = SF.schur()
power = SF.power()
polynomial = PolynomialRing(QQ, "t")
t = polynomial.gen()


def parts(n):
    return tuple(tuple(x) for x in Partitions(n))


def finite(value):
    return schur.sum_of_terms(
        (lam, coefficient)
        for lam, coefficient in value
        if len(lam) <= N
    )


@lru_cache(None)
def product(labels):
    value = schur.one()
    for lam in sorted(labels):
        value = finite(value * schur[lam])
    return value


@lru_cache(None)
def source(lam):
    """Coefficient list of s_lam[(1-t)Z], in the Schur basis of Z."""
    r = sum(lam)
    result = [schur.zero() for j in range(r + 1)]
    for nu, coefficient in power(schur[lam]):
        multiplier = polynomial(prod(1 - t**m for m in nu))
        expansion = finite(schur(power[nu]))
        for j in range(r + 1):
            if multiplier[j]:
                result[j] += coefficient * multiplier[j] * expansion
    return tuple(result)


@lru_cache(None)
def littlewood(a, b, c):
    return ZZ((schur[a] * schur[b]).coefficient(c))


def matrix_as_list(value):
    return [[int(x) for x in row] for row in value.rows()]


all_parts = {r: parts(r) for r in range(Rmax + 1)}
all_P = {}
all_Phi = {}
records = []

for r in range(Rmax + 1):
    labels = all_parts[r]
    finite_labels = tuple(lam for lam in labels if len(lam) <= N)
    index = {lam: j for j, lam in enumerate(finite_labels)}
    raw = {}
    for a in range(Tmax + 1):
        for b in range(Tmax + 1):
            gram = matrix(ZZ, len(finite_labels))
            for k in range(min(a, b) + 1):
                for lam in parts(a - k):
                    if len(lam) > N:
                        continue
                    for mu in parts(b - k):
                        if len(mu) > N:
                            continue
                        for nu in parts(k):
                            transpose = tuple(Partition(nu).conjugate())
                            if len(nu) > N or len(transpose) > N:
                                continue
                            top = [
                                product((lam, mu, nu, gamma))
                                for gamma in finite_labels
                            ]
                            bottom = [
                                product((lam, mu, transpose, delta))
                                for delta in finite_labels
                            ]
                            sign = (-1)**k
                            for i, lhs in enumerate(top):
                                for j, rhs in enumerate(bottom):
                                    gram[i, j] += sign * lhs.scalar(rhs)
            raw[a, b] = gram

    transforms = []
    for j in range(r + 1):
        transforms.append(matrix(
            ZZ,
            [[source(alpha)[j].coefficient(gamma)
              for gamma in finite_labels] for alpha in labels],
        ))
    P = {}
    for a in range(Tmax + 1):
        for b in range(Tmax + 1):
            value = matrix(ZZ, len(labels))
            for left_degree in range(min(r, b) + 1):
                for right_degree in range(min(r, a) + 1):
                    value += (
                        transforms[left_degree]
                        * raw[a - right_degree, b - left_degree]
                        * transforms[right_degree].transpose()
                    )
            P[a, b] = value
    all_P[r] = P

    Phi = {}
    for a in range(Tmax + 1):
        for b in range(Tmax + 1):
            value = matrix(ZZ, len(labels))
            for k in range(r + 1):
                smaller = all_parts[r - k]
                for nu in all_parts[k]:
                    transpose = tuple(Partition(nu).conjugate())
                    left = matrix(
                        ZZ,
                        [[littlewood(eta, nu, alpha) for eta in smaller]
                         for alpha in labels],
                    )
                    right = matrix(
                        ZZ,
                        [[littlewood(theta, transpose, beta)
                          for theta in smaller] for beta in labels],
                    )
                    value += (
                        (-1)**k * left * all_P[r - k][a, b]
                        * right.transpose()
                    )
            Phi[a, b] = value
    all_Phi[r] = Phi

    record = {
        "marks": r,
        "labels": [[int(x) for x in lam] for lam in labels],
        "P": {
            f"{a},{b}": matrix_as_list(value)
            for (a, b), value in P.items() if value
        },
        "Phi": {
            f"{a},{b}": matrix_as_list(value)
            for (a, b), value in Phi.items() if value
        },
        "truncated_majorant": {},
    }
    for name, coefficients in [("P", P), ("Phi", Phi)]:
        norms = {}
        for radius in [QQ(1)/4, QQ(1)/2, QQ(3)/4, QQ(9)/10, QQ(99)/100]:
            majorant = matrix(QQ, len(labels))
            for (a, b), value in coefficients.items():
                majorant += (
                    value.apply_map(abs) * radius**(a + b)
                )
            max_entry = max(abs(x) for x in majorant.list())
            frobenius_squared = sum(x*x for x in majorant.list())
            row_lower_squared = max(
                sum(x*x for x in row) for row in majorant.rows()
            )
            numerical = matrix(RDF, majorant)
            singular_values = numerical.singular_values()
            norms[str(radius)] = {
                "matrix": [[str(x) for x in row] for row in majorant.rows()],
                "max_entry_lower_bound": str(max_entry),
                "max_row_l2_lower_bound_squared": str(row_lower_squared),
                "frobenius_upper_bound_squared": str(frobenius_squared),
                "operator_norm_numerical": float(max(singular_values)),
            }
        record["truncated_majorant"][name] = norms
    records.append(record)
    print(f"finished N={N}, r={r}, rectangle=0..{Tmax}", flush=True)

output = {
    "rank": N,
    "parameter_degree_rectangle": [Tmax, Tmax],
    "scope": (
        "Exact integer coefficient matrices for 0<=deg_q,deg_u<=degree. "
        "Absolute coefficients are taken after the complete Euler sum. "
        "Majorant matrices are truncated lower bounds for full majorants. "
        "Spectral norms are numerical; exact squared row and Frobenius "
        "bounds are supplied separately."
    ),
    "record": records,
}
Path(args.output).write_text(json.dumps(output, indent=2) + "\n")
