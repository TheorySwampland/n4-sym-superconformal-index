"""Highest pole of the complete leading caloron cubic Wick insertion.

Run with:
uv run --no-project --with sympy python research/n4-sym-thermal-bounce-polynomial-bound/work/caloron-wick-pole.py

The eight-generator matrix calculation is new. The already proved core overlap
12288*u**4 and orientation moment -(N-2)/(12*a_nu) are explicit inputs below.
"""

import sympy as sp


def wedge(left, right):
    result = {}
    for first, first_coefficient in left.items():
        for second, second_coefficient in right.items():
            if first & second:
                continue
            inversions = sum(
                (second & ((1 << index) - 1)).bit_count()
                for index in range(8)
                if first & (1 << index)
            )
            mask = first | second
            result[mask] = sp.expand(result.get(mask, 0) + (-1)**inversions * first_coefficient * second_coefficient)
    return {mask: value for mask, value in result.items() if value != 0}


def combine(left, right, factor=1):
    result = dict(left)
    for mask, value in right.items():
        result[mask] = sp.expand(result.get(mask, 0) + factor * value)
    return {mask: value for mask, value in result.items() if value != 0}


def scale(polynomial, coefficient):
    return {mask: sp.expand(coefficient * value) for mask, value in polynomial.items() if coefficient * value != 0}


def variable(index):
    return {1 << index: sp.Integer(1)}


def verify_cubic_matrix():
    first = [variable(0), variable(1)]
    second = [variable(2), variable(3)]
    first_row = [scale(first[1], -1), first[0]]
    second_row = [scale(second[1], -1), second[0]]
    core = [[combine(wedge(second[i], first_row[j]), wedge(first[i], second_row[j]), -1)
             for j in range(2)] for i in range(2)]
    upper = [combine(wedge(second[i], variable(6)), wedge(first[i], variable(7)), -1) for i in range(2)]
    lower = [combine(wedge(variable(5), first_row[j]), wedge(variable(4), second_row[j]), -1) for j in range(2)]
    orientation = scale(
        combine(wedge(variable(6), variable(5)), wedge(variable(7), variable(4)), -1),
        1 / (2 * sp.sqrt(2)),
    )
    trace_square = {}
    mixed = {}
    for i in range(2):
        for j in range(2):
            trace_square = combine(trace_square, wedge(core[i][j], core[j][i]))
            mixed = combine(mixed, wedge(wedge(lower[i], core[i][j]), upper[j]))
    assert trace_square == {15: 12}
    assert not combine(mixed, wedge(orientation, trace_square), -sp.sqrt(2))

    k, ell, residue = sp.symbols("k ell T0")
    scalar = [[{} for _ in range(3)] for _ in range(3)]
    for i in range(2):
        for j in range(2):
            scalar[i][j] = scale(core[i][j], k)
        scalar[i][i] = combine(scalar[i][i], orientation, residue / 2)
        scalar[i][2] = scale(upper[i], ell)
        scalar[2][i] = scale(lower[i], ell)
    scalar[2][2] = scale(orientation, -residue)
    cubic = {}
    for i in range(3):
        for j in range(3):
            for h in range(3):
                cubic = combine(cubic, wedge(wedge(scalar[i][j], scalar[j][h]), scalar[h][i]))
    minimal = {mask: value for mask, value in cubic.items() if (mask & 240).bit_count() == 2}
    expected = scale(wedge(orientation, trace_square),
                     sp.Rational(3, 2) * residue * k**2 + 3 * sp.sqrt(2) * k * ell**2)
    assert not combine(minimal, expected, -1)
    substituted = {mask: sp.simplify(value.subs(ell**2, residue * k / (2 * sp.sqrt(2))))
                   for mask, value in minimal.items()}
    assert not combine(substituted, scale(wedge(orientation, trace_square), 3 * residue * k**2), -1)
    print("Exact matrix result: diagonal and mixed cubic residues add to 3*T0*F*tr(C^2).")


def verify_coefficient():
    c, alpha, beta, coupling, rank = sp.symbols("c alpha beta g N", nonzero=True)
    curvature = alpha**2
    h = 2 * curvature / (1 - c)
    radius_squared = (c - 1) / (2 * curvature)
    momentum_squared = curvature * (1 + c) / (1 - c)
    u_squared = (1 - c**2) * (5 - c)**2 / (4 * curvature * (3 + c)**2)
    profile = 72 * radius_squared**2 * momentum_squared * (2 * h - curvature)**4
    product = sp.factor(profile**2 * u_squared**2)
    expected_product = sp.Rational(81, 4) * curvature**4 * (
        (1 + c) * (3 + c) * (5 - c) / (1 - c)
    )**4
    assert sp.simplify(product - expected_product) == 0

    core_action = -8 * sp.pi**2 * (c - 1)**2 / (3 * coupling**2)
    orientation_action = sp.pi**2 * curvature * c / (coupling**2 * (c - 1))
    vacuum_normalization = 256 * sp.pi**6 * rank / (3 * (rank**2 - 4) * (rank**2 - 1))
    normalized = vacuum_normalization * (rank - 2) * product / (
        2880 * coupling**6 * core_action**2 * orientation_action
    )
    normalized = sp.factor(normalized.subs(alpha, sp.pi / beta))
    rational_part = (1 + c)**4 * (3 + c)**4 * (5 - c)**4 / (c * (c - 1)**7)
    expected = 27 * sp.pi**6 * rank * rational_part / (
        320 * beta**6 * (rank + 2) * (rank**2 - 1)
    )
    assert sp.simplify(normalized - expected) == 0
    rank_three = sp.factor(normalized.subs(rank, 3))
    assert sp.simplify(rank_three - 81 * sp.pi**6 * rational_part / (12800 * beta**6)) == 0
    print("Charged coefficient after division by the fermion partition factor:")
    print(normalized)
    print("Hermitian coefficient is twice this expression.")


if __name__ == "__main__":
    verify_cubic_matrix()
    verify_coefficient()
