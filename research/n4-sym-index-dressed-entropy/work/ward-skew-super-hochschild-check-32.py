"""Check the super Hochschild bar complex in small multidegrees.

Run with ``uv run <path>``.  This is a finite-field diagnostic, not the proof
of the multidegree contraction stated in the accompanying research note.
"""

from functools import lru_cache
from itertools import product


PRIME = 1009
A, B, KAPPA = 2, 3, 5
ZERO = (0, 0, 0)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def subtract(x, y):
    return tuple(a - b for a, b in zip(x, y))


def parity(x):
    return (x[1] + x[2]) % 2


def multiply(x, y):
    z = add(x, y)
    if z[1] > 1 or z[2] > 1:
        return 0, z
    coefficient = (
        pow(A, x[1] * y[0], PRIME)
        * pow(B, x[2] * y[0], PRIME)
        * pow(-KAPPA, x[2] * y[1], PRIME)
    ) % PRIME
    return coefficient, z


def monomials_below(weight, nonzero=False):
    for x in product(range(weight[0] + 1), range(min(weight[1], 1) + 1), range(min(weight[2], 1) + 1)):
        if not nonzero or x != ZERO:
            yield x


@lru_cache(None)
def positive_words(weight, length):
    if length == 0:
        return ((),) if weight == ZERO else ()
    return tuple(
        (first,) + rest
        for first in monomials_below(weight, nonzero=True)
        for rest in positive_words(subtract(weight, first), length - 1)
    )


def basis(weight, degree):
    return tuple(
        (first,) + rest
        for first in monomials_below(weight)
        for rest in positive_words(subtract(weight, first), degree)
    )


def rank_mod(matrix, ncols):
    matrix = [row[:] for row in matrix]
    rank = 0
    for column in range(ncols):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][column] % PRIME), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column], -1, PRIME)
        matrix[rank] = [(value * inverse) % PRIME for value in matrix[rank]]
        for i in range(rank + 1, len(matrix)):
            factor = matrix[i][column] % PRIME
            if factor:
                matrix[i] = [(x - factor * y) % PRIME for x, y in zip(matrix[i], matrix[rank])]
        rank += 1
        if rank == len(matrix):
            break
    return rank


def boundary(source, target, degree):
    lookup = {word: i for i, word in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, word in enumerate(source):
        for i in range(degree):
            coefficient, merged = multiply(word[i], word[i + 1])
            if coefficient:
                image = word[:i] + (merged,) + word[i + 2:]
                matrix[lookup[image]][column] += (-1) ** i * coefficient
        coefficient, merged = multiply(word[-1], word[0])
        if coefficient:
            sign = (-1) ** (degree + parity(word[-1]) * sum(map(parity, word[:-1])))
            image = (merged,) + word[1:-1]
            matrix[lookup[image]][column] += sign * coefficient
    return [[value % PRIME for value in row] for row in matrix]


def check_weight(weight):
    total = sum(weight)
    bases = [basis(weight, n) for n in range(total + 1)]
    maps = [None] + [boundary(bases[n], bases[n - 1], n) for n in range(1, total + 1)]
    ranks = [0] + [rank_mod(maps[n], len(bases[n])) for n in range(1, total + 1)] + [0]
    for n in range(2, total + 1):
        for row in maps[n - 1]:
            for column in range(len(bases[n])):
                assert sum(row[k] * maps[n][k][column] for k in range(len(row))) % PRIME == 0
    homology = [len(bases[n]) - ranks[n] - ranks[n + 1] for n in range(total + 1)]
    expected = [0] * (total + 1)
    support = [i for i, value in enumerate(weight) if value]
    if len(support) == 1:
        i = support[0]
        if i == 0:
            expected[0] = expected[1] = 1
        else:
            expected[weight[i] - 1] = expected[weight[i]] = 1
    assert homology == expected, (weight, homology, expected)
    return homology


def main():
    count = 0
    for total in range(1, 5):
        for first in range(total + 1):
            for second in range(total - first + 1):
                weight = (first, second, total - first - second)
                check_weight(weight)
                count += 1
    print(f"Verified b^2=0 and predicted HH in {count} nonzero multidegrees of total weight <= 4 over F_{PRIME}.")


if __name__ == "__main__":
    main()
