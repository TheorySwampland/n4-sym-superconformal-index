"""Exact rational character-section certificate for the new cyclic-six pencil.

Run with: uv run --with sympy python <this-file>
The critical-flavour jet certificate is a separate input and is not rerun here.
"""

import sympy as sp

X, r, u, a = sp.symbols("X r u a")
g2, g3 = sp.Rational(16, 3), -sp.Rational(44, 27)
P = 4 * X**3 - g2 * X - g3


def pair(x=0, y=0):
    return sp.cancel(x), sp.cancel(y)


def add(v, w):
    return pair(v[0] + w[0], v[1] + w[1])


def scale(v, c):
    return pair(c * v[0], c * v[1])


def multiply(v, w):
    return pair(v[0] * w[0] + P * v[1] * w[1], v[0] * w[1] + v[1] * w[0])


def inverse(v):
    d = sp.cancel(v[0] ** 2 - P * v[1] ** 2)
    return pair(v[0] / d, -v[1] / d)


def divide(v, w):
    return multiply(v, inverse(w))


def character_section(x, y):
    q = add(x, pair(sp.Rational(2, 3)))
    A = multiply(q, add(q, pair(-2)))
    return add(
        pair(r),
        add(divide(add(pair(2 * r), scale(y, -1)), A),
            scale(divide(y, add(q, pair(-1))), -sp.Rational(1, 2))),
    )


x, y = pair(X), pair(0, 1)
e, f = -sp.Rational(2, 3), -2
slope = divide(add(y, pair(-f)), add(x, pair(-e)))
x_shift = add(scale(add(x, pair(e)), -1), scale(multiply(slope, slope), sp.Rational(1, 4)))
y_shift = add(scale(y, -1), scale(multiply(slope, add(x_shift, scale(x, -1))), -1))
section = character_section(x, y)
shifted_section = character_section(x_shift, y_shift)
defect = add(shifted_section, scale(section, -(1 + r) / 2))
for coefficient in defect:
    numerator, denominator = sp.fraction(sp.cancel(coefficient))
    assert sp.Poly(numerator, r).rem(sp.Poly(r**2 + 3, r)).as_expr() == 0

# Laurent coefficients needed to identify the actual theta-pencil root tangent.
wp = u**-2 + g2 * u**2 / 20 + g3 * u**4 / 28
wpp = sp.diff(wp, u)
q = wp + sp.Rational(2, 3)
T = r + (2 * r - wpp) / (q * (q - 2)) - wpp / (2 * (q - 1))
laurent = sp.series(T, u, 0, 3).removeO()
assert sp.expand(laurent - (u**-1 + r + sp.Rational(7, 3) * u)) == 0
v = a + r * a**2 - sp.Rational(2, 3) * a**3 + 4 * r * a**4
inverse_defect = sp.series(laurent.subs(u, v) - a**-1, a, 0, 3).removeO()
assert sp.Poly(sp.expand(inverse_defect), r).rem(sp.Poly(r**2 + 3, r)).as_expr() == 0

print("Exact cyclic-six character translation and inverse-fibre coefficients passed.")
print("T(u) = 1/u + i*sqrt(3) + (7/3)u + O(u^3).")
