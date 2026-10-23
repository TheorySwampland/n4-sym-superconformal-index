"""Exact finite-box evidence for the open normalized native-packet conjecture.

Run with ``uv run <this-file> --output <result.json>``.  No dependencies.
Coefficient tuples use (q, u, h), followed by N-1 Laurent exponents.
The standard batch checks precisely the two boxes recorded in the note.
"""

import argparse
from collections import defaultdict
from hashlib import sha256
from itertools import permutations
import json
from math import comb, factorial
from pathlib import Path


def multiply(left, right, bounds):
    result = defaultdict(int)
    for ka, va in left.items():
        for kb, vb in right.items():
            key = tuple(a + b for a, b in zip(ka, kb))
            if all(key[i] <= bounds[i] for i in range(3)):
                result[key] += va * vb
    return {key: value for key, value in result.items() if value}


def basis(rank, index):
    return tuple(int(j == index) for j in range(rank - 1))


def factor(monomial, inverse, bounds):
    zero = (0,) * len(monomial)
    if not inverse:
        return {zero: 1, monomial: -1}
    maximum = min(bounds[i] // monomial[i] for i in range(3) if monomial[i])
    return {tuple(j * x for x in monomial): 1 for j in range(maximum + 1)}


def prepare(rank, bounds):
    """Include scalar (h;h)_infinity^-1 and unnormalized Weyl density."""
    density = {(0,) * (rank + 2): 1}
    for i in range(rank):
        for j in range(rank):
            root = tuple(x - y for x, y in zip(basis(rank, i), basis(rank, j)))
            for level in range(bounds[2] + 1):
                factors = [
                    ((1, 0, level) + root, True),
                    ((0, 1, level) + root, True),
                    ((1, 1, level) + root, False),
                ]
                if level:
                    factors.append(((0, 0, level) + root, False))
                for monomial, inverse in factors:
                    density = multiply(density, factor(monomial, inverse, bounds), bounds)
    for level in range(1, bounds[2] + 1):
        monomial = (0, 0, level) + (0,) * (rank - 1)
        density = multiply(density, factor(monomial, True, bounds), bounds)
    haar = defaultdict(int)
    for p in permutations(range(rank)):
        p_sign = (-1) ** sum(p[i] > p[j] for i in range(rank) for j in range(i + 1, rank))
        for q in permutations(range(rank)):
            q_sign = (-1) ** sum(q[i] > q[j] for i in range(rank) for j in range(i + 1, rank))
            haar[(0, 0, 0) + tuple(p[i] - q[i] for i in range(rank - 1))] += p_sign * q_sign
    return multiply(density, haar, bounds)


def packet(density, rank, mark, bounds):
    """Return S_N,r and S_N,r/(1-h)^(2r), with no source factorial."""
    source = {(0,) * (rank + 2): 1}
    for _ in range(mark):
        for orientation in (1, -1):
            insertion = {
                (0, 0, 0) + tuple(orientation * x for x in basis(rank, i)): 1
                for i in range(rank)
            }
            source = multiply(source, insertion, bounds)
    coefficients = {}
    for a in range(bounds[0] + 1):
        for b in range(bounds[1] + 1):
            for c in range(bounds[2] + 1):
                value = sum(
                    weight * density.get((a, b, c) + tuple(-x for x in key[3:]), 0)
                    for key, weight in source.items()
                )
                assert value % factorial(rank) == 0
                coefficients[a, b, c] = value // factorial(rank)
    normalized = {}
    for a, b, c in coefficients:
        normalized[a, b, c] = (
            sum(comb(2 * mark + j - 1, j) * coefficients[a, b, c - j] for j in range(c + 1))
            if mark else coefficients[a, b, c]
        )
    return coefficients, normalized


def summarize_case(rank, marks, bounds, q_slice=None):
    density = prepare(rank, bounds)
    result = {
        "rank": rank,
        "degree_bounds_q_u_h": list(bounds),
        "fixed_q_degree": q_slice,
        "density_nonzero_laurent_terms": len(density),
        "source_result": [],
    }
    for mark in marks:
        _, normalized = packet(density, rank, mark, bounds)
        selected = sorted(
            (key, value) for key, value in normalized.items()
            if q_slice is None or key[0] == q_slice
        )
        negative = [(key, value) for key, value in selected if value < 0]
        canonical = json.dumps(selected, separators=(",", ":")).encode()
        result["source_result"].append({
            "r": mark,
            "coefficient_count": len(selected),
            "negative_count": len(negative),
            "first_negative_coefficients": negative[:10],
            "minimum": min(value for _, value in selected),
            "maximum": max(value for _, value in selected),
            "coefficients_sha256": sha256(canonical).hexdigest(),
        })
    return result


def fixed_bath_counterexample():
    """Complete endpoint sum at N=2, nu=(4,2), r=1, through h^1 u^2."""
    bounds = (0, 2, 1)
    bath = {(0, 0, 0): 1}
    # WD = 1 / [(h;h)_2 prod_{a=2}^4(1-h^a u) prod_{a=4}^infty(1-h^a u^2)].
    bath_monomials = [(0, 0, a) for a in range(1, 3)]
    bath_monomials += [(0, 1, a) for a in range(2, 5)]
    bath_monomials += [(0, 2, a) for a in range(4, bounds[2] + 1)]
    for monomial in bath_monomials:
        bath = multiply(bath, factor(monomial, True, bounds), bounds)
    endpoint = defaultdict(int)
    # L_nu = F_3 + F_2, F_d=(1-h^d)(1-h^(d-1)u^2)/[(1-h^d u)(1-h^(d-1)u)].
    for distance in (3, 2):
        term = {(0, 0, 0): 1}
        for monomial, inverse in [
            ((0, 0, distance), False),
            ((0, 2, distance - 1), False),
            ((0, 1, distance), True),
            ((0, 1, distance - 1), True),
        ]:
            term = multiply(term, factor(monomial, inverse, bounds), bounds)
        for key, value in term.items():
            endpoint[key] += value
    normalized = multiply(bath, endpoint, bounds)
    for _ in range(2):
        normalized = multiply(normalized, factor((0, 0, 1), True, bounds), bounds)
    witness = normalized.get((0, 2, 1), 0)
    assert witness == -1
    return {
        "rank": 2,
        "bath_partition": [4, 2],
        "r": 1,
        "coefficient_u_h": [2, 1],
        "normalized_coefficient": witness,
        "nonzero_truncation_q_u_h": sorted(normalized.items()),
        "scope": "Negative fixed-bath summand, not a counterexample to the full-bath conjecture.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = {
        "status": "Exact finite-box evidence; generic positivity remains conjectural.",
        "variable_order": ["q", "u", "h"],
        "normalization": "S_N,r = (h;h)_infinity^-1 Haar[X_1^r exp(sum_m f_m X_m/m)]; f_m = 1-(1-q^m)(1-u^m)/(1-h^m). Tested series: S_N,r/(1-h)^(2r).",
        "arithmetic": "Exact integers; Haar division by N! checked for integrality.",
        "case": [
            summarize_case(2, (1, 2, 3, 4), (8, 8, 10)),
            summarize_case(3, (3, 4), (6, 6, 6), q_slice=6),
        ],
        "fixed_bath_counterexample": fixed_bath_counterexample(),
    }
    serialized = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(serialized)
    print(serialized, end="")


if __name__ == "__main__":
    main()
