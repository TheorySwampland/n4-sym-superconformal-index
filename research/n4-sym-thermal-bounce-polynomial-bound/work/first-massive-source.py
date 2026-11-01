# /// script
# dependencies = ["sympy>=1.13,<2"]
# ///
"""Reproduce the algebraic data in first-massive-source.md."""

import json

import sympy as s


a, b, c, d, e, t = s.symbols("a b c d e t")
h, w = s.symbols("h w")
mass = h * (h - 1)
total_left = a + b + c
total_right = c + d + e
swap = {a: b, b: a, d: e, e: d}

m11 = (
    1 / (a * e)
    + 1 / (c * total_left)
    + 1 / (e * total_right)
    + 1 / (total_left * a)
    + 1 / (total_right * c)
)
m12 = -1 / (c * total_left) - 1 / (c * total_right)
m = s.Matrix([[m11, m12], [m12, m11.xreplace(swap)]])
kernel_zero = m.inv().applyfunc(s.factor)

m3_11 = -(
    a**2 * e
    + 2 * a * c * e
    + a * e**2
    - e**2 * total_left
    - e * total_left**2
    - a**2 * total_right
    - a * total_right**2
)
m3_12 = -b * d * (a + c + e + total_left + total_right)
m3 = s.Matrix(
    [
        [m3_11, m3_12],
        [m3_12.xreplace(swap), m3_11.xreplace(swap)],
    ]
)
assert (kernel_zero * m3 - m3.T * kernel_zero).applyfunc(s.factor) == s.zeros(2)
slice_substitution = {a: t, b: t, c: t, d: t, e: t}
kernel_slice = kernel_zero.subs(slice_substitution).applyfunc(s.factor)
m3_slice = m3.subs(slice_substitution).applyfunc(s.factor)
correction_slice = (kernel_slice * m3_slice).applyfunc(s.factor)


def source_weight(power):
    """Normalizable response to w**power, divided by response to w**2."""
    return s.prod((q * (q - 1) - mass) / q**2 for q in range(2, power))


def source_functional(poly):
    return s.factor(
        sum(coefficient * source_weight(power[0]) for power, coefficient in s.Poly(poly, w).terms())
    )


def radial_operator(poly):
    return s.expand(w**2 * s.diff((1 - w) * s.diff(poly, w), w) - mass * poly)


for power in range(2, 9):
    assert source_functional(radial_operator(w**power)) == 0

j2, j3, j4 = s.symbols("j2 j3 j4")
invariant_source = source_functional(j2 * w**2 + j3 * w**3 + j4 * w**4)

# Sectional Weyl eigenvalues in a Euclidean orthonormal black-brane frame.
sectional = [s.Integer(3)] + [-s.Integer(1)] * 6 + [s.Integer(1)] * 3
weyl_square = 4 * sum(x**2 for x in sectional)
weyl_cycle_three = 8 * sum(x**3 for x in sectional)
weyl_cycle_four = 16 * sum(x**4 for x in sectional)

# log gamma(x) = -log(x) - 2 EulerGamma*x
#                - 2 sum_{odd k>=3} zeta(k)*x**k/k.
gamma_numerator = [s.Integer(1)] * 3 + [s.Rational(3, 2)] * 2
gamma_denominator = [s.Rational(1, 2), s.Rational(5, 2), s.Integer(3)]
log_kernel_coefficient = {
    power: s.factor(
        s.Rational(2, power)
        * (sum(x**power for x in gamma_denominator) - sum(x**power for x in gamma_numerator))
    )
    for power in (3, 5, 7)
}
log_kernel_minus_coefficient = {
    power: s.factor(
        s.Rational(2, power)
        * (
            3**power
            - 3
            + (2**power - 1)
            * (s.Rational(1, 2) ** power + s.Rational(5, 2) ** power - 2 * s.Rational(3, 2) ** power)
        )
    )
    for power in (3, 5, 7)
}

print(
    json.dumps(
        {
            "S0_symmetric_slice": str(kernel_slice),
            "M3_symmetric_slice": str(m3_slice),
            "S0_M3_symmetric_slice": str(correction_slice),
            "invariant_source_through_w4": str(invariant_source),
            "source_weight_w3": str(s.factor(source_weight(3))),
            "source_weight_w4": str(s.factor(source_weight(4))),
            "W2_coefficient": str(weyl_square),
            "W3_cycle_coefficient": str(weyl_cycle_three),
            "W4_cycle_coefficient": str(weyl_cycle_four),
            "normalized_Gplus_log_zeta_coefficients": {
                str(power): str(value) for power, value in log_kernel_coefficient.items()
            },
            "normalized_Gminus_log_zeta_coefficients": {
                str(power): str(value) for power, value in log_kernel_minus_coefficient.items()
            },
            "symbolic_identity": "S0*M3 symmetric; source functional annihilates L_h*w^q for 2<=q<=8",
        },
        indent=2,
    )
)
