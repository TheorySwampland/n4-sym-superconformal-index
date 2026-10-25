"""Numerical finite-degree probe of complete occupation diagonals.

The monomial/power-sum conversion is exact rational arithmetic. Orthogonalization
and the wall approach use high-precision arithmetic. This is exploratory data,
not a positivity proof.
"""

from collections import Counter
from functools import lru_cache
from fractions import Fraction
import argparse
import json
from math import factorial
from pathlib import Path

import mpmath as mp


@lru_cache(None)
def partitions(degree, largest=None):
    if degree == 0:
        return ((),)
    if largest is None:
        largest = degree
    return tuple(
        (first,) + rest
        for first in range(min(largest, degree), 0, -1)
        for rest in partitions(degree - first, first)
    )


@lru_cache(None)
def assignment(parts, target):
    if not parts:
        return int(not any(target))
    n = parts[0]
    result = 0
    for i, remaining in enumerate(target):
        if remaining >= n:
            new = list(target)
            new[i] -= n
            result += assignment(parts[1:], tuple(new))
    return result


@lru_cache(None)
def monomial_power(degree):
    shape = partitions(degree)
    result = []
    dimension = len(shape)
    for i, part in enumerate(shape):
        vector = [Fraction(int(i == j)) for j in range(dimension)]
        for j in range(i):
            coefficient = assignment(part, shape[j])
            if coefficient:
                vector = [x - coefficient * y for x, y in zip(vector, result[j])]
        diagonal = assignment(part, part)
        result.append(tuple(value / diagonal for value in vector))
    return tuple(result)


def pochhammer(x, p, count):
    return mp.fprod(1 - x * p**r for r in range(count))


def wall_normalization(rank, p, depth):
    m = rank // 2
    return (
        (-1) ** (m - 1)
        * p ** (depth * (depth + 1) * rank * rank // 2)
        / (
            m
            * pochhammer(p, p, depth * rank)
            * pochhammer(-p**depth, -p**depth, rank - 1)
        )
    )


def diagonal(degree, rank, p, depth, h):
    t = -p ** (-depth) * mp.sqrt(1 - h)
    shape = partitions(degree)
    dim = len(shape)
    gram = []
    for part in shape:
        value = mp.mpf(1)
        for n, count in Counter(part).items():
            value *= factorial(count) * (
                n * (1 - p**n) / (1 - t**n)
            ) ** count
        gram.append(value)
    polynomials = [None] * dim
    norms = [None] * dim
    monomials = monomial_power(degree)
    for i in range(dim - 1, -1, -1):
        vector = [mp.mpf(x.numerator) / x.denominator for x in monomials[i]]
        for j in range(dim - 1, i, -1):
            overlap = mp.fsum(x * y * g for x, y, g in zip(vector, polynomials[j], gram))
            coefficient = overlap / norms[j]
            vector = [x - coefficient * y for x, y in zip(vector, polynomials[j])]
        polynomials[i] = vector
        norms[i] = mp.fsum(x * x * g for x, g in zip(vector, gram))
    eigenvalue = []
    for part in shape:
        if len(part) > rank:
            eigenvalue.append(mp.mpf(0))
            continue
        eigenvalue.append(
            mp.fprod(
                pochhammer(t ** (rank - i), p, row)
                / pochhammer(p * t ** (rank - i - 1), p, row)
                for i, row in enumerate(part)
            )
        )
    scale = h ** (rank // 2 - 1) * wall_normalization(rank, p, depth)
    return [
        scale
        * gram[j]
        * mp.fsum(
            polynomials[i][j] ** 2 * eigenvalue[i] / norms[i]
            for i in range(dim)
        )
        for j in range(dim)
    ]


def run(args):
    mp.mp.dps = args.precision
    p = mp.mpf(args.nome)
    output = {
        "rank": args.rank,
        "depth": args.depth,
        "nome": args.nome,
        "precision": args.precision,
        "h_exponent": args.h_exponent,
        "status": "Exploratory high-precision wall limits; not a proof.",
        "degree": [],
    }
    h = mp.mpf(10) ** (-args.h_exponent)
    for degree in range(args.maximum_degree + 1):
        first = diagonal(degree, args.rank, p, args.depth, h)
        second = diagonal(degree, args.rank, p, args.depth, h / 10)
        extrapolated = [(10 * y - x) / 9 for x, y in zip(first, second)]
        threshold = mp.mpf(10) ** (-args.h_exponent)
        error = max(
            [abs(x - y) / (1 + abs(y)) for x, y in zip(first, second)]
            or [mp.mpf(0)]
        )
        signed = [
            (-1) ** len(part) * value
            for part, value in zip(partitions(degree), extrapolated)
        ]
        item = {
            "d": degree,
            "dimension": len(signed),
            "positive": sum(x > threshold for x in signed),
            "negative": sum(x < -threshold for x in signed),
            "zero": sum(abs(x) <= threshold for x in signed),
            "alternating_trace": mp.nstr(mp.fsum(signed), 35),
            "ordinary_trace": mp.nstr(mp.fsum(extrapolated), 35),
            "relative_approach_change": mp.nstr(error, 8),
            "wall_approach_stable": bool(error < mp.mpf("1e-8")),
            "entry": [
                {
                    "partition": part,
                    "alternating_value": mp.nstr(value, 35),
                }
                for part, value in zip(partitions(degree), signed)
                if abs(value) > threshold
            ],
        }
        if not item["wall_approach_stable"]:
            item["positive"] = None
            item["negative"] = None
            item["zero"] = None
            item["warning"] = "Insufficient precision: this degree supplies no sign or wall-limit evidence."
        output["degree"].append(item)
        print(json.dumps({key: value for key, value in item.items() if key != "entry"}), flush=True)
    Path(args.output).write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rank", type=int, default=4)
    parser.add_argument("--depth", type=int, default=1)
    parser.add_argument("--nome", default="0.5")
    parser.add_argument("--maximum-degree", type=int, default=8)
    parser.add_argument("--precision", type=int, default=140)
    parser.add_argument("--h-exponent", type=int, default=25)
    parser.add_argument(
        "--output",
        default=str(Path(__file__).with_name("macdonald-occupation-sign-probe-rank-four-38.json")),
    )
    run(parser.parse_args())
