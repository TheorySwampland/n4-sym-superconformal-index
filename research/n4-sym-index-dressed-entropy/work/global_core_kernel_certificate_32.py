"""Finite exact checks of the clock-energy / N-core product identity.

These checks support the algebraic identity, not a full-index zero asymptotic.
"""

from itertools import product
from math import comb


def core_product(rank, degree):
    coefficients = [1] + [0] * degree
    for part in range(1, degree + 1):
        for d in range(part, degree + 1):
            coefficients[d] += coefficients[d - part]
    for multiple in range(rank, degree + 1, rank):
        old = coefficients[:]
        coefficients = [0] * (degree + 1)
        for j in range(rank + 1):
            shift = multiple * j
            if shift > degree:
                break
            factor = (-1)**j * comb(rank, j)
            for d in range(degree - shift + 1):
                coefficients[d + shift] += factor * old[d]
    return coefficients


def clock_lattice(rank, degree):
    # E >= rank*||k||^2/2 - ||rho||*||k||. For the ranks below,
    # this excludes every ||k||>=6 at E<=degree, by exact squaring.
    assert 18 * rank > degree
    assert 12 * (18 * rank - degree)**2 > 36 * rank * (rank**2 - 1)
    coefficients = [0] * (degree + 1)
    for prefix in product(range(-5, 6), repeat=rank - 1):
        last = -sum(prefix)
        if not -5 <= last <= 5:
            continue
        charges = prefix + (last,)
        twice_energy = rank * sum(k*k for k in charges)
        twice_energy += sum((rank - 1 - 2*i)*k for i, k in enumerate(charges))
        assert twice_energy >= 0 and twice_energy % 2 == 0
        energy = twice_energy // 2
        if energy <= degree:
            coefficients[energy] += 1
    return coefficients


if __name__ == "__main__":
    degree = 15
    for rank in range(2, 7):
        lattice = clock_lattice(rank, degree)
        expected = core_product(rank, degree)
        assert lattice == expected, (rank, lattice, expected)
        print({"rank": rank, "degree": degree, "integer_identity": "passed"})
