"""Exact new cyclic-six soft-jet certificate on a nonsingular Tate curve.

Run with: uv run --with sympy python <file>
No numerical evaluations or parameter scans are performed.
"""

import sympy as sp

z, X = sp.symbols("z X")
modulus = sp.Poly(
    32805*z**8 + 109350*z**7 - 29160*z**6 + 194400*z**5
    - 419256*z**4 + 165456*z**3 + 76104*z**2 - 43104*z - 2416,
    z, domain=sp.QQ,
).monic()


def reduce(value):
    if isinstance(value, sp.Poly):
        return value.rem(modulus)
    return sp.Poly(value, z, domain=sp.QQ).rem(modulus)


def add(*values):
    return reduce(sum(v.as_expr() if isinstance(v, sp.Poly) else v for v in values))


def multiply(a, b):
    return (reduce(a) * reduce(b)).rem(modulus)


def scale(value, factor):
    return reduce(value).mul_ground(sp.QQ.convert(factor))


def divide(a, b):
    return multiply(a, sp.invert(reduce(b), modulus))


g2, g3 = sp.Rational(16, 3), -sp.Rational(44, 27)


def P(x):
    return 4*x**3 - g2*x - g3


def M(x):
    return 6*x**2 - g2/2


line = P(z) + M(z)*(X-z)
numerator = sp.Poly(2*(M(X)*line - M(z)*P(X)), X)
denominator = sp.Poly(P(z)*P(X) - line**2, X)
points = [(-sp.Rational(2, 3), -2), (sp.Rational(4, 3), 2), (sp.Rational(1, 3), 0)]
K = {order: {} for order in range(5)}

for index, (e, y) in enumerate(points, 1):
    n = [reduce(sp.diff(numerator.as_expr(), X, k).subs(X, e)/sp.factorial(k)) for k in range(5)]
    d = [reduce(sp.diff(denominator.as_expr(), X, k).subs(X, e)/sp.factorial(k)) for k in range(5)]
    series = []
    for k in range(5):
        residual = n[k]
        for j in range(1, k+1):
            residual = add(residual, scale(multiply(d[j], series[k-j]), -1))
        series.append(divide(residual, d[0]))
    derivative = [scale(series[k], sp.factorial(k)) for k in range(5)]
    p, m = P(e), M(e)
    K[0][index] = derivative[0]
    K[1][index] = scale(derivative[1], y)
    K[2][index] = add(scale(derivative[2], p), scale(derivative[1], m))
    K[3][index] = scale(add(scale(derivative[3], p), scale(derivative[2], 3*m), scale(derivative[1], 12*e)), y)
    K[4][index] = add(scale(derivative[4], p*p), scale(derivative[3], 6*p*m),
                      scale(derivative[2], 48*e*p+3*m*m), scale(derivative[1], 12*p+12*e*m))

lambda2 = scale(add(K[0][1], K[0][2]), 3)
lambda3 = add(scale(K[0][1], 4), scale(K[0][3], 2))
v11 = add(K[1][1], scale(K[1][2], 3))
h2 = scale(divide(v11, lambda2), -sp.Rational(1, 2))
h3 = scale(divide(add(scale(multiply(h2, K[1][1]), -6),
                       scale(add(scale(K[2][1], -1), scale(K[2][3], 4)), sp.Rational(1, 3))), lambda3), -1)
h4 = scale(divide(add(scale(multiply(h3, K[1][1]), 2),
                       scale(multiply(multiply(h2, h2), add(K[1][1], scale(K[1][2], -1))), -sp.Rational(9, 2)),
                       scale(multiply(h2, add(scale(K[2][1], -3), scale(K[2][2], 9))), sp.Rational(1, 2)),
                       scale(add(scale(K[3][1], -1), scale(K[3][2], 9)), sp.Rational(1, 24))), lambda2), -1)

resonant5 = add(
    scale(multiply(h4, v11), -3),
    scale(multiply(multiply(h2, h3), K[1][1]), -6),
    multiply(h3, add(scale(K[2][1], -1), scale(K[2][3], 4))),
    scale(multiply(multiply(h2, h2), add(K[2][1], scale(K[2][2], -3))), sp.Rational(9, 2)),
    scale(multiply(h2, add(K[3][1], scale(K[3][2], -9))), sp.Rational(1, 2)),
    scale(add(K[4][1], scale(K[4][2], -27), scale(K[4][3], 32)), sp.Rational(1, 120)),
)

# On the pure character-one axis, hard amplitudes are
# (i sqrt(3) h2 a^2, h3 a^3, i sqrt(3) h4 a^4).
print("h2 =", h2.as_expr())
print("h3 =", h3.as_expr())
print("h4 =", h4.as_expr())
print("resonant quintic / Y_flavour =", resonant5.as_expr())
cubic = scale(add(K[2][1], scale(K[2][2], 9), scale(K[2][3], 8),
                  scale(divide(multiply(v11, v11), lambda2), -3)), sp.Rational(1, 2))
print("mixed cubic / Y_flavour =", cubic.as_expr())
print("mixed cubic has no zero at moving roots =", sp.gcd(cubic, modulus).degree() == 0)
print("soft polynomial squarefree =", sp.gcd(modulus, modulus.diff()).degree() == 0)
print("flavour curve regular at every root =", sp.gcd(modulus, sp.Poly(P(z), z)).degree() == 0)
