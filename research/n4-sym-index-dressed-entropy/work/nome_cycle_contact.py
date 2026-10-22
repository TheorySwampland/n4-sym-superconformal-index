"""Exact finite-series calculation for the completed nome diagonal current."""

from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial
import json
from pathlib import Path


ORDER = 7


def one():
    return [Fraction(1)] + [Fraction(0)] * ORDER


def add(left, right):
    return [a + b for a, b in zip(left, right)]


def multiply(left, right):
    return [
        sum(left[j] * right[i - j] for j in range(i + 1))
        for i in range(ORDER + 1)
    ]


def scale_shift(series, scalar, shift):
    return [Fraction(0)] * shift + [scalar * value for value in series[: ORDER + 1 - shift]]


def inverse(series):
    output = [Fraction(1, 1) / series[0]]
    for degree in range(1, ORDER + 1):
        output.append(-sum(series[j] * output[degree - j] for j in range(1, degree + 1)) / series[0])
    return output


def x_power(power):
    if power >= 0:
        return [Fraction((-1) ** j * comb(power, j)) if j <= power else Fraction(0) for j in range(ORDER + 1)]
    return [Fraction(comb(-power + j - 1, j)) for j in range(ORDER + 1)]


def q_integer(length):
    return [Fraction((-1) ** j * comb(length, j + 1)) if j < length else Fraction(0) for j in range(ORDER + 1)]


def cycles(permutation):
    unseen = set(range(len(permutation)))
    output = []
    while unseen:
        first = min(unseen)
        cycle = [first]
        unseen.remove(first)
        current = permutation[first]
        while current != first:
            cycle.append(current)
            unseen.remove(current)
            current = permutation[current]
        output.append(cycle)
    return output


def composition(total, length):
    if length == 1:
        yield (total,)
    else:
        for first in range(total + 1):
            for rest in composition(total - first, length - 1):
                yield (first,) + rest


def flow_matrix(beta, k):
    if any(value < 0 for value in beta):
        return
    columns = [tuple(composition(value, k)) for value in beta]
    for selected in product(*columns):
        yield tuple(tuple(selected[j][i] for j in range(len(beta))) for i in range(k))


def cycle_formula(alpha, beta):
    k = len(alpha)
    result = [Fraction(0)] * (ORDER + 1)
    for permutation in permutations(range(k)):
        blocks = cycles(permutation)
        deficit = k - len(blocks)
        denominator = one()
        for block in blocks:
            denominator = multiply(denominator, inverse(q_integer(len(block))))
        for matrix in flow_matrix(beta, k):
            positive = sum(value > 0 for row in matrix for value in row)
            shift = deficit + positive
            if shift > ORDER:
                continue
            adjusted = [alpha[i] + sum(matrix[i]) for i in range(k)]
            exponent = 0
            for block in blocks:
                if sum(adjusted[i] for i in block) != 0:
                    break
                running = 0
                partial = []
                for i in block:
                    running -= adjusted[i]
                    partial.append(running)
                exponent += sum(partial) - len(block) * min(partial)
            else:
                exponent += sum(beta) - positive
                term = multiply(denominator, x_power(exponent - k * (k - 1) // 2))
                result = add(result, scale_shift(term, (-1) ** shift, shift))
    return result


def direct_two_row(alpha, beta):
    """Use the independent Poisson Fourier series of Q_x for k=2."""
    result = [Fraction(0)] * (ORDER + 1)
    denominator = inverse(q_integer(2))
    for matrix in flow_matrix(beta, 2):
        positive = sum(value > 0 for row in matrix for value in row)
        if positive > ORDER:
            continue
        edge_power = sum(beta) - positive
        mode = -alpha[0] - sum(matrix[0])
        if alpha[1] + sum(matrix[1]) - mode != 0:
            continue
        if mode == 0:
            q_series = [2 * value for value in denominator]
        else:
            q_series = scale_shift(multiply(denominator, x_power(abs(mode) - 1)), -1, 1)
        term = multiply(q_series, x_power(edge_power))
        result = add(result, scale_shift(term, (-1) ** positive, positive))
    return result


def text_series(series):
    return [str(value) for value in series]


def main():
    constant_record = []
    for k in range(1, 7):
        actual = cycle_formula((0,) * k, ())
        expected = [factorial(k) * value for value in one()]
        for length in range(1, k + 1):
            expected = multiply(expected, inverse(q_integer(length)))
        assert actual == expected, (k, actual, expected)
        constant_record.append({"row_count": k, "coefficient": text_series(actual)})

    checks = 0
    for beta in [(j,) for j in range(5)] + [(1, 1), (2, 1), (1, 2)]:
        for first in range(-4, 5):
            alpha = (first, -sum(beta) - first)
            assert cycle_formula(alpha, beta) == direct_two_row(alpha, beta), (alpha, beta)
            checks += 1

    examples = []
    for alpha, beta in [
        ((-1,), (1,)),
        ((-3,), (3,)),
        ((-1, 0), (1,)),
        ((-2, 0), (2,)),
        ((-1, -1), (1, 1)),
        ((-2, -1, 0), (2, 1)),
    ]:
        examples.append({"row_exponent": alpha, "core_exponent": beta, "coefficient": text_series(cycle_formula(alpha, beta))})

    output = {
        "series_order": ORDER,
        "constant_source": constant_record,
        "independent_two_row_Poisson_checks": checks,
        "all_exact_checks_passed": True,
        "Laurent_source_example": examples,
        "scope": "Exact completed diagonal normal-current algebra; no bound for additional theta contacts or signed marginal sources is tested.",
    }
    Path(__file__).with_name("nome-cycle-contact.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"constant_source_rank": "1 through 6", "independent_two_row_checks": checks, "series_order": ORDER}))


if __name__ == "__main__":
    main()
