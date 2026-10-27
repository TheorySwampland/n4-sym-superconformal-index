"""Small exact checks of the new Frobenius boundary expansion, batch 62.

No finite upper edge is imposed on the shift. This checks the new identity,
not an asymptotic estimate, and requires only the Python standard library.
"""

from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial, prod


def partition(total, ceiling=None):
    if not total:
        yield ()
        return
    if ceiling is None:
        ceiling = total
    for first in range(min(total, ceiling), 0, -1):
        for tail in partition(total - first, first):
            yield (first,) + tail


def hop(vector, shift):
    result = defaultdict(int)
    for occupied, coefficient in vector.items():
        for position, level in enumerate(occupied):
            target = level + shift
            if target < 0 or target in occupied:
                continue
            crossings = sum(min(level, target) < other < max(level, target)
                            for other in occupied)
            moved = list(occupied)
            moved[position] = target
            result[tuple(sorted(moved))] += coefficient * (-1) ** crossings
    return dict(result)


@lru_cache(None)
def commutator_diagonal(occupied, modes):
    counts = tuple((mode, modes.count(mode)) for mode in sorted(set(modes)))
    answer = 0
    for left in product(*(range(count + 1) for _, count in counts)):
        coefficient = prod((-1) ** j * comb(count, j)
                           for (_, count), j in zip(counts, left))
        vector = {occupied: 1}
        for direction, amounts in (
            (1, tuple(count - j for (_, count), j in zip(counts, left))),
            (-1, tuple(count for _, count in counts)),
            (1, left),
        ):
            for (mode, _), count in zip(counts, amounts):
                for _ in range(count):
                    vector = hop(vector, direction * mode)
        answer += coefficient * vector.get(occupied, 0)
    return answer


def determinant(matrix):
    matrix = [list(row) for row in matrix]
    answer = Fraction(1)
    for index in range(len(matrix)):
        pivot = next((j for j in range(index, len(matrix))
                      if matrix[j][index]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != index:
            matrix[index], matrix[pivot] = matrix[pivot], matrix[index]
            answer = -answer
        value = matrix[index][index]
        answer *= value
        for row in range(index + 1, len(matrix)):
            factor = matrix[row][index] / value
            for column in range(index + 1, len(matrix)):
                matrix[row][column] -= factor * matrix[index][column]
    return answer


def tableau_count(outer, inner=()):
    inner = inner + (0,) * (len(outer) - len(inner))
    degree = sum(outer) - sum(inner)
    matrix = []
    for i, row in enumerate(outer):
        entries = []
        for j, column in enumerate(inner):
            size = row - column - i + j
            entries.append(Fraction(1, factorial(size)) if size >= 0 else Fraction(0))
        matrix.append(entries)
    return factorial(degree) * determinant(matrix)


def linked_term(occupied, shape):
    rank = sum(row >= i + 1 for i, row in enumerate(shape))
    arms = tuple(shape[i] - i - 1 for i in range(rank))
    legs = tuple(sum(row >= i + 1 for row in shape) - i - 1 for i in range(rank))
    if not set(legs).issubset(occupied):
        return None
    target = tuple(sorted((set(occupied) - set(legs)) | {-r - 1 for r in arms}))
    offset = max(arms) + 1
    count = len(occupied)
    outer = tuple(level + offset - (count - i - 1)
                  for i, level in enumerate(reversed(occupied)))
    inner = tuple(level + offset - (count - i - 1)
                  for i, level in enumerate(reversed(target)))
    sign = (-1) ** sum(level + occupied.index(level) for level in legs)
    return sign, outer, inner


def frobenius_single_mode(occupied, degree):
    numerator = Fraction(0)
    for shape in partition(degree):
        linked = linked_term(occupied, shape)
        if linked is not None:
            sign, outer, inner = linked
            numerator += sign * tableau_count(shape) * tableau_count(outer, inner)
    return numerator / factorial(degree)


def monomial_coefficient(occupied, degree):
    answer = Fraction(0)
    for modes in partition(degree):
        denominator = prod(mode ** modes.count(mode) * factorial(modes.count(mode))
                           for mode in set(modes))
        answer += Fraction(commutator_diagonal(occupied, modes), denominator)
    return answer


if __name__ == "__main__":
    checked = 0
    for count in range(5):
        for occupied in combinations(range(4), count):
            initial_run = next((j for j in range(5) if j not in occupied), 4)
            for degree in range(1, 5):
                direct = Fraction(commutator_diagonal(occupied, (1,) * degree), factorial(degree))
                assert frobenius_single_mode(occupied, degree) == direct
                expected = sum(len(shape) <= initial_run for shape in partition(degree))
                assert monomial_coefficient(occupied, degree) == expected
                checked += 2
    example = frobenius_single_mode((0, 2, 3, 4), 5)
    assert example == Fraction(-151, 120)
    print({"identity_checks": checked, "frobenius_example": str(example),
           "source_degree_max": 4, "upper_shift_cutoff": None})
