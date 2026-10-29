"""Exact certificate for the new joint order-three moving-zero elimination.

Run with: uv run --with sympy python <this-file>
No numerical parameter values or scans enter the certificate.
"""

import sympy as sp


x, r, w = sp.symbols("x r w")
g3 = (1 + r) * (1 + r**2 - w / 2)
relation = w**2 - 24 * r * w + 48 * r * (1 + r + r**2)


def moving_polynomial(e):
    return sp.expand(
        8 * e * x**3
        + (12 * e**2 - 3 * w) * x**2
        + 2 * e * w * x
        + 12 * e**4
        - 7 * e**2 * w
        - 8 * e * g3
    )


pair_resultant = sp.resultant(moving_polynomial(1), moving_polynomial(r), x)
pair_remainder = sp.rem(pair_resultant, relation, w)
norm_resultant = sp.factor(sp.resultant(pair_remainder, relation, w))
expected = 2**26 * 3**3 * r**3 * (r - 1) ** 12 * (r + 3) ** 6 * (3 * r + 1) ** 6
assert sp.expand(norm_resultant - expected) == 0

for ratio, common_factor in [(-3, w - 12), (sp.Rational(-1, 3), w - sp.Rational(4, 3))]:
    actual_gcd = sp.Poly(
        sp.gcd(pair_resultant.subs(r, ratio), relation.subs(r, ratio)), w
    ).monic().as_expr()
    assert sp.expand(actual_gcd - common_factor) == 0
    discriminant = sp.expand((w**3 - 27 * g3**2).subs(r, ratio))
    assert sp.rem(discriminant, common_factor, w) == 0

e, f, g2, g3_symbol = sp.symbols("e f g2 g3")
division = lambda z: z**4 - g2 * z**2 / 2 - g3_symbol * z - g2**2 / 48
M = 6 * e**2 - g2 / 2
P = 4 * e**3 - g2 * e - g3_symbol
velu_numerator = sp.expand((x + 3 * e) * (x - e) ** 2 + M * (x - e) + P)
quotient, remainder = sp.div(division(x), x - e, x)
assert sp.expand(velu_numerator - quotient) == 0
assert sp.expand(remainder - division(e)) == 0

dual_g2 = 120 * e**2 - 9 * g2
dual_e = -3 * e
dual_M = sp.expand(6 * dual_e**2 - dual_g2 / 2)
assert sp.expand(dual_M - sp.Rational(3, 2) * (3 * g2 - 4 * e**2)) == 0

singular_g2 = sp.Rational(4, 3) * e**2
singular_g3 = sp.Rational(8, 27) * e**3
assert sp.expand(division(e).subs({g2: singular_g2, g3_symbol: singular_g3})) == 0
assert sp.expand(singular_g2**3 - 27 * singular_g3**2) == 0

print("Exact joint moving-zero resultant and singular-branch certificate passed.")
print("Norm resultant:", norm_resultant)
