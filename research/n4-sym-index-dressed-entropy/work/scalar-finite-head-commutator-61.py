"""Bounded exact diagonal calculation for the batch-61 commutator example."""

from collections import defaultdict
from math import comb, factorial


def hop(vector, direction):
    """Apply dGamma(S) or dGamma(S*) to integer occupation tuples."""
    result = defaultdict(int)
    for occupied, coefficient in vector.items():
        for position, level in enumerate(occupied):
            target = level + direction
            if target < 0 or target in occupied:
                continue
            moved = list(occupied)
            moved[position] = target
            result[tuple(sorted(moved))] += coefficient
    return result


def diagonal_term(occupied, degree, left_power):
    vector = {occupied: 1}
    for direction, count in (
        (1, degree - left_power),
        (-1, degree),
        (1, left_power),
    ):
        for _ in range(count):
            vector = hop(vector, direction)
    return vector.get(occupied, 0)


if __name__ == "__main__":
    occupied = (0, 2, 3, 4)
    degree = 5
    unsigned = [
        diagonal_term(occupied, degree, j) for j in range(degree + 1)
    ]
    signed = [
        (-1) ** j * comb(degree, j) * value
        for j, value in enumerate(unsigned)
    ]
    assert unsigned == [694, 339, 104, 19, 0, 0]
    assert sum(signed) == -151
    print(
        {
            "occupied": occupied,
            "degree": degree,
            "unsigned": unsigned,
            "signed": signed,
            "numerator": sum(signed),
            "denominator": factorial(degree),
            "upper_level_cutoff": None,
        }
    )
