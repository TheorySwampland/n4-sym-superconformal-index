"""SU(3) cubic color identity and exact periodic HS kernel diagnostic.

Run with:
uv run --no-project --with sympy python research/n4-sym-thermal-bounce-polynomial-bound/work/caloron-contracted.py

The symbolic identity is exact. The numerical example truncates image corrections
after adding the free image tail analytically; it is not a moduli integral.
"""

from itertools import product
from math import cos, cosh, pi, sin, sinh, sqrt, tanh

import sympy as sp


def verify_color_identity():
    imaginary = sp.I
    gell_mann = [
        sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]]),
        sp.Matrix([[0, -imaginary, 0], [imaginary, 0, 0], [0, 0, 0]]),
        sp.diag(1, -1, 0),
        sp.Matrix([[0, 0, 1], [0, 0, 0], [1, 0, 0]]),
        sp.Matrix([[0, 0, -imaginary], [0, 0, 0], [imaginary, 0, 0]]),
        sp.Matrix([[0, 0, 0], [0, 0, 1], [0, 1, 0]]),
        sp.Matrix([[0, 0, 0], [0, 0, -imaginary], [0, imaginary, 0]]),
        sp.diag(1, 1, -2) / sp.sqrt(3),
    ]
    generators = [matrix / 2 for matrix in gell_mann]
    symmetric_tensor = {}
    for a, b, c in product(range(8), repeat=3):
        coefficient = sp.simplify(
            2 * sp.trace(
                (generators[a] * generators[b] + generators[b] * generators[a])
                * generators[c]
            )
        )
        if coefficient != 0:
            symmetric_tensor[a, b, c] = coefficient

    triplet = sp.Matrix(3, 3, sp.symbols("a11 a12 a13 a21 a22 a23 a31 a32 a33"))
    b0, b1, b2, b3, singlet = sp.symbols("b0 b1 b2 b3 C")
    doublet = sp.Matrix([
        [b0, b3, b2, b1],
        [-b3, b0, -b1, b2],
        [-b2, b1, b0, -b3],
        [-b1, -b2, b3, b0],
    ])
    kernel = sp.diag(triplet, doublet, sp.Matrix([[singlet]]))
    direct = sp.expand(sum(
        first * second * kernel[a, d] * kernel[b, e] * kernel[c, f]
        for (a, b, c), first in symmetric_tensor.items()
        for (d, e, f), second in symmetric_tensor.items()
    ))
    pauli = [
        sp.Matrix([[0, 1], [1, 0]]),
        sp.Matrix([[0, -imaginary], [imaginary, 0]]),
        sp.diag(1, -1),
    ]
    vector_part = b1 * pauli[0] + b2 * pauli[1] + b3 * pauli[2]
    fundamental = b0 * sp.eye(2) + imaginary * vector_part
    reverse = b0 * sp.eye(2) - imaginary * vector_part
    rotation = sp.Matrix(3, 3, lambda i, j: sp.expand(
        sp.trace(pauli[i] * fundamental * pauli[j] * reverse) / 2
    ))
    norm_squared = b0**2 + b1**2 + b2**2 + b3**2
    reduced = (
        singlet**3 / 3 + singlet * sp.trace(triplet * triplet.T)
        + singlet * norm_squared
        + 3 * sum(triplet[i, j] * rotation[i, j] for i, j in product(range(3), repeat=2))
    )
    assert sp.expand(direct - reduced) == 0
    print("Exact cubic color identity verified from", len(symmetric_tensor), "nonzero d entries.")


def hs_kernel(beta, rho, radius, time_x, time_y, image_cutoff=1000):
    """Return u,v,w,b0,b3,C and the leading away-core defect coefficient."""
    tau = time_x - time_y
    argument = 2 * pi * radius / beta

    def s(time):
        return pi * sinh(argument) / (
            beta * radius * (cosh(argument) - cos(2 * pi * time / beta))
        )

    def p(time):
        return pi * sin(2 * pi * time / beta) / (
            beta * (cosh(argument) - cos(2 * pi * time / beta))
        )

    sx, sy = s(time_x), s(time_y)
    source_sum = sx + sy
    source_difference = p(time_x) - p(time_y)
    singlet = 1 / (4 * beta**2 * sin(pi * tau / beta)**2)
    free_sum = 4 * pi**2 * singlet
    sums = [free_sum, 0.0, free_sum, 0.0, free_sum]
    for image in range(-image_cutoff, image_cutoff + 1):
        delta = tau - image * beta
        denominator = delta**2 + 4 * radius**2
        real = 1 + rho**2 * (2 * radius**2 * source_sum - delta * source_difference) / denominator
        vector = rho**2 * radius * (delta * source_sum + 2 * source_difference) / denominator
        corrections = [
            real - 1, vector, real**2 - vector**2 - 1,
            2 * real * vector, real**2 + vector**2 - 1,
        ]
        sums = [value + correction / delta**2 for value, correction in zip(sums, corrections)]
    pi_product = (1 + rho**2 * sx) * (1 + rho**2 * sy)
    regular = rho**4 * sx * sy * (
        pi / (2 * beta * radius) / tanh(argument)
        + pi**2 / beta**2 / sinh(argument)**2
        - 1 / (2 * radius**2)
    )
    b0, b3 = [value / (4 * pi**2 * sqrt(pi_product)) for value in sums[:2]]
    u, v, w = [
        value / (4 * pi**2 * pi_product)
        for value in (sums[2], sums[3], sums[4] + regular)
    ]
    coefficient = -100 * pi**2 * singlet**2 * (sx / (4 * pi**2)) * (sy / (4 * pi**2))
    return u, v, w, b0, b3, singlet, coefficient


def cubic_axis(u, v, w, b0, b3, singlet):
    return (
        singlet**3 / 3
        + singlet * (2 * (u**2 + v**2) + w**2 + b0**2 + b3**2)
        + 6 * u * (b0**2 - b3**2) + 12 * v * b0 * b3
        + 3 * w * (b0**2 + b3**2)
    )


def verify_spatial_axis_divisor():
    cosine, prepotential, singlet = sp.symbols("c Pi C")
    # At fixed a, chi^2 = sin(a)^2 (Pi-1), so q = sin(2a) (1-Pi).
    numerator = 1 + cosine * (1 - prepotential)
    fundamental = singlet * numerator / prepotential
    triplet = singlet * (
        numerator**2 + (1 - cosine**2) * (1 - prepotential)**2 / 3
    ) / prepotential**2
    contracted = cubic_axis(triplet, 0, triplet, fundamental, 0, singlet)
    leading = sp.factor(sp.limit(prepotential**4 * contracted, prepotential, 0))
    expected = sp.Rational(2, 3) * singlet**3 * (1 + cosine)**2 * (2 + cosine) * (13 + 11 * cosine)
    assert sp.expand(leading - expected) == 0
    subtracted = contracted - sp.Rational(40, 3) * singlet**3
    assert sp.simplify(sp.limit(prepotential**4 * subtracted, prepotential, 0) - expected) == 0
    print("Exact spatial-axis Pi^-4 coefficient:", leading)


if __name__ == "__main__":
    verify_color_identity()
    verify_spatial_axis_divisor()
    for size in (0.3, 0.01, 0.001):
        *blocks, coefficient = hs_kernel(1.0, size, 0.4, 0.6, 0.1)
        singlet = blocks[-1]
        defect = cubic_axis(*blocks) - 40 * singlet**3 / 3
        print(f"rho={size}: color defect={defect:.12g}; small-size ratio={defect / (size**2 * coefficient):.10g}")
