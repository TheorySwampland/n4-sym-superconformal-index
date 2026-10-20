"""Exact potential certificate for a contact component with two outliers.

Run with:
    uv run research/n4-sym-index-dressed-entropy/work/finite-beta-two-cap-component-certificate.py

Every operation used to certify an inequality is rational. The program checks
an independent-height relaxation, so it also covers arbitrary nonnegative
angular-offset costs. No numerical optimizer or external dependency is used.
"""

from fractions import Fraction
from itertools import combinations, product
from math import floor


Q = Fraction
ZERO = Q(0)
ONE = Q(1)
Affine = tuple[Fraction, Fraction]  # slope, intercept
Polynomial = tuple[Fraction, Fraction, Fraction]  # constant, linear, quadratic


def affine_add(left: Affine, right: Affine) -> Affine:
    return left[0] + right[0], left[1] + right[1]


def affine_scale(value: Affine, scalar: Fraction) -> Affine:
    return value[0] * scalar, value[1] * scalar


def affine_at(value: Affine, argument: Fraction) -> Fraction:
    return value[0] * argument + value[1]


def constant(value: Fraction) -> Affine:
    return ZERO, Q(value)


def polynomial_add(left: Polynomial, right: Polynomial) -> Polynomial:
    return tuple(a + b for a, b in zip(left, right))


def polynomial_scale(value: Polynomial, scalar: Fraction) -> Polynomial:
    return tuple(coefficient * scalar for coefficient in value)


def affine_product(left: Affine, right: Affine) -> Polynomial:
    return (
        left[1] * right[1],
        left[0] * right[1] + left[1] * right[0],
        left[0] * right[0],
    )


def polynomial_at(value: Polynomial, argument: Fraction) -> Fraction:
    return value[0] + argument * (value[1] + argument * value[2])


def add_crossing(
    partition: set[Fraction],
    left: Affine,
    right: Affine,
    lower: Fraction,
    upper: Fraction,
) -> None:
    if left[0] != right[0]:
        crossing = (right[1] - left[1]) / (left[0] - right[0])
        if lower < crossing < upper:
            partition.add(crossing)


def quadratic_minimum(
    value: Polynomial, lower: Fraction, upper: Fraction
) -> tuple[Fraction, Fraction]:
    candidates = [
        (polynomial_at(value, lower), lower),
        (polynomial_at(value, upper), upper),
    ]
    if value[2] > 0:
        stationary = -value[1] / (2 * value[2])
        if lower < stationary < upper:
            candidates.append((polynomial_at(value, stationary), stationary))
    return min(candidates)


def potential(
    angle: Affine, height: Affine, midpoint: Fraction
) -> Polynomial:
    """Return (V-B)/(2*pi*nu) on a cell with a fixed divisor-row index."""
    lam = affine_scale(
        affine_add(angle, affine_scale(height, -1)), Q(1, 2)
    )
    real_part = affine_scale(
        affine_add(affine_scale(height, 5), affine_scale(angle, 3)),
        Q(-1, 8),
    )
    result = affine_product(lam, affine_add(real_part, constant(1)))
    jumps = [
        affine_add(affine_scale(real_part, -1), constant(Q(-7, 4))),
        affine_add(affine_scale(real_part, -2), constant(-3)),
        affine_add(affine_scale(real_part, 2), constant(Q(9, 2))),
        affine_add(real_part, constant(2)),
    ]
    for row in range(1, 5):
        if affine_at(lam, midpoint) > row:
            result = polynomial_add(
                result,
                affine_product(jumps[row - 1], affine_add(lam, constant(-row))),
            )
    return result


def intervals(partition: set[Fraction]):
    ordered = sorted(partition)
    return zip(ordered, ordered[1:])


def certify(
    phase: list[int], domain: tuple[int, int], ratio: Fraction = Q(3, 4)
) -> tuple[int, int, int, int]:
    """Check every quadratic branch; raise on the first negative margin."""
    dimension = len(phase)
    distance = [[None] * dimension for _ in phase]
    for source in range(dimension):
        for target in range(dimension):
            step = (phase[source] - phase[target]) % 10
            if source == target:
                distance[source][target] = ZERO
            elif step in (1, 2, 3):
                distance[source][target] = Q(0 if step == 2 else 1, 2)
    for middle in range(dimension):
        for source in range(dimension):
            for target in range(dimension):
                first = distance[source][middle]
                second = distance[middle][target]
                if first is not None and second is not None:
                    candidate = first + second
                    current = distance[source][target]
                    if current is None or candidate < current:
                        distance[source][target] = candidate

    profile_partition = {Q(domain[0]), Q(domain[1])}
    for shift in phase:
        for winding in range(-2, 3):
            for corner in (-1, 1, 9):
                crossing = Q(corner - shift + 10 * winding)
                if domain[0] < crossing < domain[1]:
                    profile_partition.add(crossing)

    counts = [0, 0, 0, 0]
    for lower, upper in intervals(profile_partition):
        counts[0] += 1
        midpoint = (lower + upper) / 2
        angle = [
            (ONE, Q(shift - 10 * floor((midpoint + shift + 1) / 10)))
            for shift in phase
        ]
        profile = [
            value
            if affine_at(value, midpoint) <= 1
            else affine_scale(
                affine_add(constant(5), affine_scale(value, -1)), Q(1, 4)
            )
            for value in angle
        ]
        path_option = [
            [
                affine_add(profile[source], constant(distance[source][target]))
                for source in range(dimension)
                if distance[source][target] is not None
            ]
            for target in range(dimension)
        ]
        path_partition = {lower, upper}
        for option in path_option:
            for left, right in combinations(option, 2):
                add_crossing(path_partition, left, right, lower, upper)

        for path_lower, path_upper in intervals(path_partition):
            counts[1] += 1
            midpoint = (path_lower + path_upper) / 2
            minimum_height = [
                min(option, key=lambda value: affine_at(value, midpoint))
                for option in path_option
            ]
            height_candidate = []
            for theta, original, minimum in zip(angle, profile, minimum_height):
                values = [original, minimum]
                values += [
                    affine_add(theta, constant(-2 * row)) for row in range(1, 5)
                ]
                values += [affine_add(affine_scale(theta, Q(1, 5)), constant(-1))]
                height_candidate.append(list(dict.fromkeys(values)))

            potential_partition = {path_lower, path_upper}
            for theta, original, minimum, candidates in zip(
                angle, profile, minimum_height, height_candidate
            ):
                for height in candidates:
                    add_crossing(
                        potential_partition, height, original, path_lower, path_upper
                    )
                    add_crossing(
                        potential_partition, height, minimum, path_lower, path_upper
                    )
                    lam = affine_scale(
                        affine_add(theta, affine_scale(height, -1)), Q(1, 2)
                    )
                    for row in range(6):
                        add_crossing(
                            potential_partition,
                            lam,
                            constant(row),
                            path_lower,
                            path_upper,
                        )

            for cell_lower, cell_upper in intervals(potential_partition):
                counts[2] += 1
                midpoint = (cell_lower + cell_upper) / 2
                potential_option = []
                for theta, original, minimum, candidates in zip(
                    angle, profile, minimum_height, height_candidate
                ):
                    valid = [
                        height
                        for height in candidates
                        if affine_at(minimum, midpoint)
                        <= affine_at(height, midpoint)
                        <= affine_at(original, midpoint)
                    ]
                    potential_option.append(
                        list(
                            dict.fromkeys(
                                potential(theta, height, midpoint) for height in valid
                            )
                        )
                    )
                original_sum = (ZERO, ZERO, ZERO)
                for theta, height in zip(angle, profile):
                    original_sum = polynomial_add(
                        original_sum, potential(theta, height, midpoint)
                    )
                for branch in product(*potential_option):
                    counts[3] += 1
                    margin = polynomial_scale(original_sum, ratio)
                    for value in branch:
                        margin = polynomial_add(margin, polynomial_scale(value, -1))
                    minimum, where = quadratic_minimum(
                        margin, cell_lower, cell_upper
                    )
                    assert minimum >= 0, (
                        phase,
                        cell_lower,
                        cell_upper,
                        margin,
                        minimum,
                        where,
                    )
    return tuple(counts)


def main() -> None:
    total = [0, 0, 0, 0]
    for first in range(10):
        for second in range(first, 10):
            counts = certify([0, first, second], (-1, 1))
            total = [left + right for left, right in zip(total, counts)]
    assert total == [74, 129, 276, 482], total
    print("One core: 55 phase multisets; cell/inequality counts =", total)

    total = [0, 0, 0, 0]
    for step in (1, 2, 3):
        counts = certify([0, step], (-1, 9))
        total = [left + right for left, right in zip(total, counts)]
    assert total == [11, 15, 72, 121], total
    print("Zero core: 3 directed phase steps; cell/inequality counts =", total)
    print("All 603 exact quadratic inequalities passed.")


if __name__ == "__main__":
    main()
