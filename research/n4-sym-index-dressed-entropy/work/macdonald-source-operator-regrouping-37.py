"""Finite exact checks for the complete-source occupation regrouping.

Run with uv run <this-file>. No external dependency is required.
"""

from collections import Counter
from itertools import product
import json
from math import comb
from pathlib import Path


def add(left, right):
    result = Counter(left)
    result.update(right)
    return {key: value for key, value in result.items() if value}


def multiply(left, right, maximum_z):
    result = Counter()
    for (u, z, k), coefficient in left.items():
        for (uu, zz, kk), other in right.items():
            if z + zz <= maximum_z:
                result[u + uu, z + zz, k + kk] += coefficient * other
    return {key: value for key, value in result.items() if value}


ONE = {(0, 0, 0): 1}


def power(poly, exponent, maximum_z):
    result = ONE
    for _ in range(exponent):
        result = multiply(result, poly, maximum_z)
    return result


def partition(degree, largest=None):
    if degree == 0:
        yield ()
        return
    if largest is None:
        largest = degree
    for first in range(min(largest, degree), 0, -1):
        for rest in partition(degree - first, first):
            yield (first,) + rest


def b_mode(mode, maximum_z):
    numerator = {
        (mode, 0, 0): 1,
        (0, mode, 0): 1,
        (mode, mode, 0): -1,
        (mode, mode, mode): -1,
    }
    geometric = {
        (mode * occupation, mode * occupation, mode * occupation): 1
        for occupation in range(maximum_z // mode + 1)
    }
    return multiply(numerator, geometric, maximum_z)


def delta_mode(mode, maximum_z):
    numerator = multiply(
        {(-mode, mode, 0): 1},
        multiply(
            {(0, 0, 0): 1, (mode, 0, 0): -1},
            {(0, 0, 0): 1, (mode, 0, mode): -1},
            maximum_z,
        ),
        maximum_z,
    )
    geometric = {
        (mode * occupation, mode * occupation, mode * occupation): 1
        for occupation in range(maximum_z // mode + 1)
    }
    return multiply(numerator, geometric, maximum_z)


def run(maximum_degree=12, maximum_z=6):
    checked_partition = 0
    checked_monomial = 0
    checked_marking = 0
    for degree in range(maximum_degree + 1):
        for parts in partition(degree):
            occupation = Counter(parts)
            direct = ONE
            ratio = {(degree, 0, 0): 1}
            for mode, count in occupation.items():
                direct = multiply(
                    direct, power(b_mode(mode, maximum_z), count, maximum_z), maximum_z
                )
                ratio = multiply(
                    ratio,
                    power(add(ONE, delta_mode(mode, maximum_z)), count, maximum_z),
                    maximum_z,
                )
            assert direct == ratio, (parts, "source ratio")
            for (u, z, _), coefficient in direct.items():
                assert coefficient != 0
                assert degree - z <= u <= degree + z, (parts, u, z)
                assert u >= 0, (parts, u, z)
                checked_monomial += 1
            # Exact binomial marking, retaining unmarked occupation as u powers.
            modes = list(occupation)
            marked = {}
            for marking in product(*(range(occupation[n] + 1) for n in modes)):
                weight = sum(n * k for n, k in zip(modes, marking))
                if weight > maximum_z:
                    continue
                term = {(degree, 0, 0): 1}
                factor = 1
                for mode, count in zip(modes, marking):
                    factor *= comb(occupation[mode], count)
                    term = multiply(
                        term, power(delta_mode(mode, maximum_z), count, maximum_z), maximum_z
                    )
                for (_, z, _), coefficient in term.items():
                    assert z >= weight, (parts, marking, z)
                marked = add(marked, {key: factor * value for key, value in term.items()})
                checked_marking += 1
            assert marked == direct, (parts, "marked source")
            checked_partition += 1
    # Rank-two first marked trace, after removing its common scalar prefactor.
    # The third polynomial exponent records the first-nome Laurent exponent here.
    unmarked_multiplier = {(0, 0, 0): 1, (1, 0, 0): -1}
    unmarked_multiplier = multiply(
        unmarked_multiplier, {(0, 0, 0): 1, (1, 0, -2): 1}, 0
    )
    marked_trace = multiply(
        {(0, 0, 0): 1, (1, 0, 0): 1},
        multiply(
            {(0, 0, 0): 1, (2, 0, -2): -1},
            {(0, 0, 0): 1, (1, 0, -2): -1},
            0,
        ),
        0,
    )
    full = ONE
    for nome in [0, -2, -4]:
        full = multiply(full, {(0, 0, 0): 1, (2, 0, nome): -1}, 0)
    assert multiply(unmarked_multiplier, marked_trace, 0) == full
    assert marked_trace[4, 0, -4] == 1
    return {
        "maximum_homogeneous_degree": maximum_degree,
        "maximum_transverse_degree": maximum_z,
        "checked_partition": checked_partition,
        "checked_monomial": checked_monomial,
        "checked_marking": checked_marking,
        "source_ratio_identity": True,
        "marked_binomial_identity": True,
        "trace_degree_band": True,
        "rank_two_marked_trace_identity": True,
        "status": "Exact finite algebra checks; no current norm estimate inferred.",
    }


if __name__ == "__main__":
    result = run()
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
