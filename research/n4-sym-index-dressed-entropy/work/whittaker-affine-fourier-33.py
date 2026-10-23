"""Exact finite Whittaker Fourier and Schur Gram polynomials.

The affine A denominator reduces each torus Fourier coefficient to at most N!
monomials. Schur Gram entries use one Schur weight expansion and a single
affine coefficient per weight. All coefficients below are exact rationals.
Run with uv; the default certificate is deliberately small and needs no extras.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import permutations, product
import json
from math import factorial
from pathlib import Path


def parity(values: tuple[int, ...]) -> int:
    return (-1) ** sum(
        values[i] > values[j]
        for i in range(len(values))
        for j in range(i + 1, len(values))
    )


@cache
def permutation_data(rank: int):
    return tuple((a, parity(a)) for a in permutations(range(rank)))


@cache
def _fourier_canonical(m: tuple[int, ...]):
    rank = len(m)
    if rank < 1:
        raise ValueError("The rank must be positive.")
    if sum(m):
        return ()
    norm = sum(x * x for x in m)
    result = defaultdict(int)
    for a, sign_a in permutation_data(rank):
        b = tuple((a[i] - m[i]) % rank for i in range(rank))
        if len(set(b)) != rank:
            continue
        numerator = norm - 2 * sum(x * y for x, y in zip(m, a))
        exponent, remainder = divmod(numerator, 2 * rank)
        assert remainder == 0 and exponent >= 0
        result[exponent] += sign_a * parity(b)
    return tuple(
        (degree, Fraction(coefficient, factorial(rank)))
        for degree, coefficient in sorted(result.items())
        if coefficient
    )


def fourier_polynomial(m: tuple[int, ...]) -> dict[int, Fraction]:
    """Return {power: coefficient} for CT(z**m W_N(z;p))."""
    canonical = min(tuple(sorted(m)), tuple(sorted(-x for x in m)))
    return dict(_fourier_canonical(canonical))


def evaluate_polynomial(polynomial, nome):
    """Preserve the caller's numeric type, including mpmath's arbitrary precision."""
    return sum(
        (nome**power) * coefficient.numerator / coefficient.denominator
        for power, coefficient in polynomial.items()
    )


@cache
def _schur_weights(partition: tuple[int, ...], rank: int):
    if len(partition) != rank or any(
        partition[i] < partition[i + 1] for i in range(rank - 1)
    ) or any(x < 0 for x in partition):
        raise ValueError("Expected a nonnegative partition padded to rank.")
    if rank == 1:
        return ((partition, 1),)
    result = defaultdict(int)
    for interlacing in product(*(
        range(partition[i + 1], partition[i] + 1)
        for i in range(rank - 1)
    )):
        last_power = sum(partition) - sum(interlacing)
        for alpha, multiplicity in _schur_weights(interlacing, rank - 1):
            result[alpha + (last_power,)] += multiplicity
    return tuple(sorted(result.items()))


def schur_weights(partition: tuple[int, ...], rank: int):
    """Finite-variable Schur monomial weights from multiplicity-free branching."""
    if len(partition) > rank:
        return {}
    padded = partition + (0,) * (rank - len(partition))
    return dict(_schur_weights(padded, rank))


def schur_gram_polynomial(
    lam: tuple[int, ...], mu: tuple[int, ...], rank: int
) -> dict[int, Fraction]:
    """Exact T_N(s_lam(z) s_mu(z^-1)), retaining the full finite norm."""
    if sum(lam) != sum(mu) or len(lam) > rank or len(mu) > rank:
        return {}
    mu = mu + (0,) * (rank - len(mu))
    shifted_mu = tuple(mu[rank - 1 - i] + i for i in range(rank))
    base_norm = sum(i * i for i in range(rank))
    result = defaultdict(int)
    for alpha, multiplicity in schur_weights(lam, rank).items():
        c = tuple(x - y for x, y in zip(shifted_mu, alpha))
        b = tuple(x % rank for x in c)
        if len(set(b)) != rank:
            continue
        numerator = sum(x * x for x in c) - base_norm
        exponent, remainder = divmod(numerator, 2 * rank)
        assert remainder == 0 and exponent >= 0
        result[exponent] += multiplicity * parity(b)
    return {
        degree: Fraction(coefficient)
        for degree, coefficient in sorted(result.items())
        if coefficient
    }


def multiply_binomial(series, shift, degree, cutoff):
    output = defaultdict(int, series)
    for (old_degree, old_shift), value in series.items():
        if old_degree + degree <= cutoff:
            new_shift = tuple(x + y for x, y in zip(old_shift, shift))
            output[(old_degree + degree, new_shift)] -= value
    return {key: value for key, value in output.items() if value}


def direct_product(rank, cutoff):
    """Integer coefficients of N! W_N through p**cutoff from its product."""
    zero = (0,) * rank
    series = {(0, zero): 1}
    for degree in range(1, cutoff + 1):
        for _ in range(rank - 1):
            series = multiply_binomial(series, zero, degree, cutoff)
    for i in range(rank):
        for j in range(rank):
            if i == j:
                continue
            shift = tuple(int(k == i) - int(k == j) for k in range(rank))
            for degree in range(cutoff + 1):
                series = multiply_binomial(series, shift, degree, cutoff)
    return series


def partitions(total, rank, ceiling=None):
    if rank == 0:
        if total == 0:
            yield ()
        return
    for first in range(min(total, total if ceiling is None else ceiling), -1, -1):
        for rest in partitions(total - first, rank - 1, first):
            yield (first,) + rest


def direct_schur_gram(lam, mu, rank):
    result = defaultdict(Fraction)
    for alpha, ka in schur_weights(lam, rank).items():
        for beta, kb in schur_weights(mu, rank).items():
            difference = tuple(a - b for a, b in zip(alpha, beta))
            for power, value in fourier_polynomial(difference).items():
                result[power] += ka * kb * value
    return {power: value for power, value in result.items() if value}


def serial_polynomial(polynomial):
    return {str(power): str(value) for power, value in polynomial.items()}


def certificate():
    checks = []
    for rank, cutoff in ((2, 6), (3, 4), (4, 2)):
        direct = direct_product(rank, cutoff)
        max_coordinate = rank - 1 + cutoff
        compared = 0
        for prefix in product(range(-max_coordinate, max_coordinate + 1), repeat=rank - 1):
            m = prefix + (-sum(prefix),)
            if abs(m[-1]) > max_coordinate:
                continue
            expected = fourier_polynomial(m)
            for degree in range(cutoff + 1):
                assert direct.get((degree, m), 0) == factorial(rank) * expected.get(degree, 0)
                compared += 1
        assert all(max(abs(x) for x in m) <= max_coordinate for _, m in direct)
        checks.append({"kind": "direct_product", "rank": rank,
                       "nome_degree": cutoff, "coefficients_compared": compared})
    for n in range(-30, 31):
        expected = defaultdict(Fraction)
        for exponent in (n * (n - 1) // 2, n * (n + 1) // 2):
            expected[exponent] += Fraction(1 if n % 2 == 0 else -1, 2)
        assert fourier_polynomial((n, -n)) == dict(expected)
    checks.append({"kind": "rank_two_closed_formula", "modes": 61})
    for rank in (2, 3, 4):
        entries = 0
        for degree in range(5):
            basis = tuple(partitions(degree, rank))
            for lam in basis:
                for mu in basis:
                    actual = schur_gram_polynomial(lam, mu, rank)
                    assert actual == direct_schur_gram(lam, mu, rank)
                    assert actual == schur_gram_polynomial(mu, lam, rank)
                    assert actual.get(0, 0) == int(lam == mu)
                    entries += 1
        checks.append({"kind": "schur_alternant_cancellation", "rank": rank,
                       "maximum_degree": 4, "entries": entries})
    examples = {}
    for m in ((1, -1, 0), (1, 1, -2), (2, -2, 0),
              (1, -1, 0, 0), (1, 1, -1, -1), (2, -2, 0, 0),
              (1, 1, 1, -3), (2, 1, -1, -2)):
        examples[str(m)] = serial_polynomial(fourier_polynomial(m))
    schur_examples = {}
    for rank in (2, 3, 4):
        basis = tuple(partitions(3, rank))
        schur_examples[str(rank)] = {
            str((lam, mu)): serial_polynomial(schur_gram_polynomial(lam, mu, rank))
            for lam in basis for mu in basis
        }
    return {"status": "all_exact_checks_passed", "checks": checks,
            "fourier_example": examples, "degree_three_schur_example": schur_examples}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    output = json.dumps(certificate(), indent=2) + "\n"
    if args.output:
        args.output.write_text(output)
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
