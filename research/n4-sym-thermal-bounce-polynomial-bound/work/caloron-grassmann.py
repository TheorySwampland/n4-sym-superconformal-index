"""Verify the completed 16-mode caloron Grassmann calculation.

Run with: uv run python research/n4-sym-thermal-bounce-polynomial-bound/work/caloron-grassmann.py

Conventions: epsilon_12 = epsilon_1234 = 1. Both spinors use the same
Spin(3) fundamental convention, B_AB = xi^A epsilon t^B - xi^B epsilon t^A.
Flavor epsilon sums are unrestricted, and B has no factor of 1/2.
The top-form order is xi^1_1, xi^1_2, ..., xi^4_2, t^1_1, ..., t^4_2.
Only the 16 SU(2)-core Grassmann modes are represented here.
"""

from itertools import permutations, product
from math import factorial


def wedge(left, right):
    result = {}
    for first, first_coefficient in left.items():
        for second, second_coefficient in right.items():
            if first & second:
                continue
            inversions = sum(
                (second & ((1 << index) - 1)).bit_count()
                for index in range(16)
                if first & (1 << index)
            )
            mask = first | second
            result[mask] = result.get(mask, 0) + (
                (-1) ** inversions * first_coefficient * second_coefficient
            )
    return {mask: value for mask, value in result.items() if value}


def accumulate(target, source, factor=1):
    for mask, value in source.items():
        target[mask] = target.get(mask, 0) + factor * value
        if not target[mask]:
            del target[mask]


def variable(flavor, spin, offset):
    return {1 << (offset + 2 * flavor + spin): 1}


epsilon = ((0, 1), (-1, 0))


def mixed_pair(first_flavor, second_flavor):
    result = {}
    for first_spin, second_spin in product(range(2), repeat=2):
        term = wedge(
            variable(first_flavor, first_spin, 0),
            variable(second_flavor, second_spin, 8),
        )
        accumulate(result, term, epsilon[first_spin][second_spin])
    return result


def antisymmetric_pair(first_flavor, second_flavor):
    result = mixed_pair(first_flavor, second_flavor)
    accumulate(result, mixed_pair(second_flavor, first_flavor), -1)
    return result


def flavor_sign(indices):
    return (-1) ** sum(
        indices[first] > indices[second]
        for first in range(4)
        for second in range(first + 1, 4)
    )


quartic = {}
triplet = {}
pure = {}
for flavors in permutations(range(4)):
    first, second, third, fourth = flavors
    sign = flavor_sign(flavors)
    accumulate(
        quartic,
        wedge(
            antisymmetric_pair(first, second),
            antisymmetric_pair(third, fourth),
        ),
        sign,
    )
    for a, b, c, d in product(range(2), repeat=4):
        # Sum_i (sigma_i epsilon)_ab (sigma_i epsilon)_cd.
        spin_tensor = -epsilon[a][c] * epsilon[b][d] - epsilon[a][d] * epsilon[b][c]
        if not spin_tensor:
            continue
        xi_pair = wedge(variable(first, a, 0), variable(second, b, 0))
        t_pair = wedge(variable(third, c, 8), variable(fourth, d, 8))
        accumulate(triplet, wedge(xi_pair, t_pair), sign * spin_tensor)
        pure_pair = wedge(variable(first, a, 8), variable(second, b, 8))
        accumulate(pure, wedge(pure_pair, t_pair), sign * spin_tensor)

relation = dict(quartic)
accumulate(relation, triplet, 2)
assert not relation, "The identity K = -2 I failed."
assert not pure, "The pure-spinor Schouten identity failed."

fourth_power = {0: 1}
for _ in range(4):
    fourth_power = wedge(fourth_power, quartic)

top_mask = (1 << 16) - 1
assert fourth_power == {top_mask: 35_389_440}

print("Pure-spinor quartic: 0")
print("Mixed invariant: K = -2 I")
print("Coefficient of the ordered top form in K^4:", fourth_power[top_mask])
print("Coefficient of c^4 in the matching Berezin integral of exp(-c K):", fourth_power[top_mask] // factorial(4))
