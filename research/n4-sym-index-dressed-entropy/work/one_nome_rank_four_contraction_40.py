"""Exact finite-mode certificate for the rank-four signed contraction."""

import itertools
import json
from pathlib import Path

import sympy as sp


def contraction(b):
    support = sorted(b)
    return sp.expand(sum(
        b[a] * b[d] * b[e]
        * b.get(a - d, 0) * b.get(a - e, 0) * b.get(d - e, 0)
        for a, d, e in itertools.product(support, repeat=3)
    ))


def matrix_trace(b):
    support = sorted(b)
    matrix = sp.Matrix([[b.get(a - d, 0) * b[d] for d in support] for a in support])
    return sp.expand(sp.trace(matrix**3))


def partition_decomposition(b):
    b0 = b.get(0, 0)
    nonzero = [k for k in b if k]
    diagonal = b0**6
    moment3 = 4 * b0**3 * sum(b[k]**3 for k in nonzero)
    moment4 = 3 * b0**2 * sum(b[k]**4 for k in nonzero)
    additive = 6 * b0 * sum(
        b[r]**2 * b[s]**2 * b.get(r - s, 0)
        for r in nonzero for s in nonzero if r != s
    )
    distinct = sum(
        b[a] * b[d] * b[e]
        * b.get(a - d, 0) * b.get(a - e, 0) * b.get(d - e, 0)
        for a, d, e in itertools.product(nonzero, repeat=3)
        if len({a, d, e}) == 3
    )
    return {name: sp.expand(value) for name, value in {
        "diagonal": diagonal,
        "moment3": moment3,
        "moment4": moment4,
        "additive": additive,
        "distinct": distinct,
    }.items()}


def main():
    c, t = sp.symbols("c t")
    cases = {
        "arithmetic_progression": {0: c, -1: t, 1: t, -2: t, 2: t},
        "sum_free_nonzero_support": {0: c, -1: t, 1: t, -3: t, 3: t},
        "complex_signed": {
            0: 1 + sp.I,
            -1: 2 + sp.I, 1: 2 + sp.I,
            -2: -sp.Rational(3, 5), 2: -sp.Rational(3, 5),
            -3: sp.I / 7, 3: sp.I / 7,
        },
    }
    result = {}
    values = {}
    for name, b in cases.items():
        value = contraction(b)
        pieces = partition_decomposition(b)
        values[name] = value
        result[name] = {
            "root_mode_count": len(b),
            "rank3": str(sp.expand(sum(v**3 for v in b.values()))),
            "rank4": str(value),
            "matrix_trace_equal": sp.expand(value - matrix_trace(b)) == 0,
            "partition_equal": sp.expand(value - sum(pieces.values())) == 0,
            "partition": {key: str(item) for key, item in pieces.items()},
        }
    result["isospectral_difference"] = str(sp.factor(
        values["arithmetic_progression"] - values["sum_free_nonzero_support"]
    ))
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
