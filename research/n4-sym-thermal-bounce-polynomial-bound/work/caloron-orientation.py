"""Exact orientation saturation and local BPST insertion overlap.

Run with:
uv run --no-project --with sympy python research/n4-sym-thermal-bounce-polynomial-bound/work/caloron-orientation.py

Core order: xi^1_1, xi^1_2, ..., xi^4_2, t^1_1, ..., t^4_2.
Orientation order: nu^1, ..., nu^4, bar_nu^1, ..., bar_nu^4.
epsilon_12 = epsilon_1234 = 1; flavor epsilon sums are unrestricted.
Each external spinor square is zeta_1 zeta_2, with no factor two.
"""

from itertools import permutations

import sympy as sp


def wedge(left, right):
    result = {}
    for first, first_coefficient in left.items():
        for second, second_coefficient in right.items():
            if first & second:
                continue
            inversions = sum(
                (second & ((1 << index) - 1)).bit_count()
                for index in range(first.bit_length())
                if first & (1 << index)
            )
            mask = first | second
            result[mask] = result.get(mask, 0) + (
                (-1) ** inversions * first_coefficient * second_coefficient
            )
    return {
        mask: sp.expand(value)
        for mask, value in result.items()
        if sp.expand(value) != 0
    }


def combine(left, right, factor=1):
    result = dict(left)
    for mask, value in right.items():
        result[mask] = sp.expand(result.get(mask, 0) + factor * value)
        if result[mask] == 0:
            del result[mask]
    return result


def generator(index):
    return {1 << index: sp.Integer(1)}


def flavor_sign(indices):
    return (-1) ** sum(
        indices[first] > indices[second]
        for first in range(4)
        for second in range(first + 1, 4)
    )


def orientation_numerator(first, second):
    return combine(
        wedge(generator(4 + first), generator(second)),
        wedge(generator(4 + second), generator(first)),
        -1,
    )


orientation_quartic = {}
for a, b, c, d in permutations(range(4)):
    orientation_quartic = combine(
        orientation_quartic,
        wedge(orientation_numerator(a, b), orientation_numerator(c, d)),
        sp.Rational(flavor_sign((a, b, c, d)), 8),
    )

assert wedge(orientation_quartic, orientation_quartic) == {255: 24}
orientation_insertions = {
    mask: value / 8
    for mask, value in wedge(
        orientation_numerator(0, 1), orientation_numerator(2, 3)
    ).items()
}
assert wedge(orientation_quartic, orientation_insertions) == {255: 1}


def mixed_spinor_pair(first, second):
    return combine(
        wedge(generator(2 * first), generator(8 + 2 * second + 1)),
        wedge(generator(2 * first + 1), generator(8 + 2 * second)),
        -1,
    )


def core_bilinear(first, second):
    return combine(mixed_spinor_pair(first, second), mixed_spinor_pair(second, first), -1)


core_quartic = {}
for a, b, c, d in permutations(range(4)):
    core_quartic = combine(
        core_quartic,
        wedge(core_bilinear(a, b), core_bilinear(c, d)),
        flavor_sign((a, b, c, d)),
    )

radius, tau = sp.symbols("r tau")
external_profile = {0: sp.Integer(1)}
for flavor in range(4):
    time = tau if flavor < 2 else 0
    first_component = combine(
        generator(2 * flavor), generator(8 + 2 * flavor), time + sp.I * radius
    )
    second_component = combine(
        generator(2 * flavor + 1),
        generator(8 + 2 * flavor + 1),
        time - sp.I * radius,
    )
    external_profile = wedge(external_profile, wedge(first_component, second_component))

overlap = wedge(external_profile, wedge(core_quartic, core_quartic))
expected = 256 * (96 * radius**4 + 32 * radius**2 * tau**2 + 3 * tau**4)
assert set(overlap) == {(1 << 16) - 1}
assert sp.expand(overlap[(1 << 16) - 1] - expected) == 0

print("Orientation: [top] E^2 = 24")
print("Orientation insertion: [top] E F^12 F^34 = 1")
print("Local core overlap:", sp.factor(expected))
