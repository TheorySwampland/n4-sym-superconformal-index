"""Bounded exact rank-three diagnostic for the marked cluster formula.

Run with uv run <this-file>.  The calculation uses only standard-library
Fractions.  This preserves the four-case diagnostic run before the batch-62
proof; the recorded result is in the adjacent JSON file.
"""

from fractions import Fraction as Q
from itertools import product


def fourier_data(x, y):
    """Return g_n = delta_(n,0) + sum(weight * parameter**abs(n))."""
    z = y / x

    def numerator(r):
        return x * x * (1 - r) * (1 - 1 / r) * (1 - z * r) * (1 - z / r)

    cx = numerator(1 / x) / ((1 - y / x) * (1 - y * x))
    cy = numerator(1 / y) / ((1 - x / y) * (1 - x * y))
    return ((x, cx / (1 - x * x)), (y, cy / (1 - y * y)))


def fourier_coefficient(n, data):
    return Q(n == 0) + sum(c * a ** abs(n) for a, c in data)


def taylor_coefficient(n, data):
    if n == 0:
        return Q(1)
    return sum(c * (a**n - a ** (-n)) for a, c in data)


def triangle_period(charge, data):
    """Exact inherited convolution, with both infinite tails summed."""
    shifts = (0, charge[0], -charge[1])
    total = Q(0)
    for choices in product(range(3), repeat=3):
        forced = {shifts[i] for i, choice in enumerate(choices) if choice == 0}
        if len(forced) > 1:
            continue
        if forced:
            flow = next(iter(forced))
            value = Q(1)
            for i, choice in enumerate(choices):
                if choice:
                    parameter, weight = data[choice - 1]
                    value *= weight * parameter ** abs(flow - shifts[i])
            total += value
            continue

        parameters = [data[choice - 1][0] for choice in choices]
        weight = Q(1)
        for choice in choices:
            weight *= data[choice - 1][1]
        lower, upper = min(shifts), max(shifts)

        def term(flow):
            value = Q(1)
            for parameter, shift in zip(parameters, shifts):
                value *= parameter ** abs(flow - shift)
            return value

        ratio = parameters[0] * parameters[1] * parameters[2]
        total += weight * (
            sum(term(flow) for flow in range(lower, upper + 1))
            + (term(lower - 1) + term(upper + 1)) / (1 - ratio)
        )
    return total


def ordered_partitions(rank):
    for count in range(2, rank + 1):
        for labels in product(range(count), repeat=rank):
            if set(labels) == set(range(count)):
                yield labels, count


def cluster_boundary(charge, data):
    bandwidth = sum(abs(value) for value in charge) // 2
    total = Q(0)
    for labels, count in ordered_partitions(3):
        crosses, internal = [], []
        for i in range(3):
            for j in range(i + 1, 3):
                if labels[i] == labels[j]:
                    internal.append((i, j))
                elif labels[i] < labels[j]:
                    crosses.append((i, j))
                else:
                    crosses.append((j, i))

        part = Q(0)
        for flow in product(range(bandwidth + 1), repeat=len(crosses)):
            divergence = [0] * 3
            value = Q(1)
            for (i, j), edge_flow in zip(crosses, flow):
                divergence[i] += edge_flow
                divergence[j] -= edge_flow
                value *= taylor_coefficient(edge_flow, data)
            remaining = [charge[i] - divergence[i] for i in range(3)]
            if internal:
                i, j = internal[0]
                if remaining[i] + remaining[j] or any(
                    remaining[v] for v in range(3) if v not in (i, j)
                ):
                    continue
                value *= fourier_coefficient(remaining[i], data)
            elif any(remaining):
                continue
            part += value
        total += (-1) ** count * part
    return total


def main():
    x, y = Q(1, 3), Q(1, 5)
    data = fourier_data(x, y)
    inverse_data = fourier_data(1 / x, 1 / y)
    charges = [(1, -1, 0), (1, 1, -2), (2, -2, 0), (2, 1, -3)]
    for charge in charges:
        boundary = triangle_period(charge, data) - triangle_period(
            charge, inverse_data
        )
        difference = boundary - cluster_boundary(charge, data)
        print(charge, "identity", difference == 0, "difference", difference)
        assert difference == 0


if __name__ == "__main__":
    main()
