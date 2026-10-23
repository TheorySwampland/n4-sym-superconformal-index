"""Exact rank-two rational power-sum coefficient witness; run with uv run."""

from collections import defaultdict


def add(*terms):
    result = defaultdict(int)
    for polynomial in terms:
        for exponent, value in polynomial.items():
            result[exponent] += value
    return {exponent: value for exponent, value in result.items() if value}


def multiply(left, right):
    result = defaultdict(int)
    for a, value_a in left.items():
        for b, value_b in right.items():
            result[a + b] += value_a * value_b
    return {exponent: value for exponent, value in result.items() if value}


def denominator_coefficient(degree):
    """[v^degree] ((1-v)^2 (1-v*t) (1-v/t))^-1."""
    result = defaultdict(int)
    for positive in range(degree + 1):
        for negative in range(degree - positive + 1):
            diagonal = degree - positive - negative
            result[positive - negative] += diagonal + 1
    return dict(result)


def main():
    # [z^k] (1-z)^2 (1-z*t) (1-z/t), for z=q*u.
    numerator = [
        {0: 1},
        {0: -2, 1: -1, -1: -1},
        {0: 2, 1: 2, -1: 2},
        {0: -2, 1: -1, -1: -1},
    ]
    density_without_haar = add(*[
        multiply(coefficient, multiply(
            denominator_coefficient(3 - degree),
            denominator_coefficient(3 - degree),
        ))
        for degree, coefficient in enumerate(numerator)
    ])
    twice_density = multiply({0: 2, 1: -1, -1: -1}, density_without_haar)
    first_cycle = {0: 2, 1: 1, -1: 1}
    sixth_cycle = {0: 2, 6: 1, -6: 1}
    source = multiply(sixth_cycle, multiply(first_cycle, first_cycle))
    twice_coefficient = multiply(twice_density, source).get(0, 0)
    assert twice_coefficient % 2 == 0
    print("Twice the complete [q^3 u^3] Haar density:", sorted(twice_density.items()))
    print("Paired source for nu=(6,1,1):", sorted(source.items()))
    print("Exact coefficient:", twice_coefficient // 2)


if __name__ == "__main__":
    main()
