"""New exact low-order quotient-flavour clearance at the inherited F8 points.

Run with: uv run --with sympy python <this-file>
The calculation is over QQ and does not approximate or scan any root.
"""

import sympy as sp


x = sp.symbols("x")
a_curve = -sp.Rational(4, 3)
b_curve = sp.Rational(11, 27)
p_curve = 4 * (x**3 + a_curve * x + b_curve)
f8 = (
    32805 * x**8
    + 109350 * x**7
    - 29160 * x**6
    + 194400 * x**5
    - 419256 * x**4
    + 165456 * x**3
    + 76104 * x**2
    - 43104 * x
    - 2416
)
psi3 = 3 * x**4 + 6 * a_curve * x**2 + 12 * b_curve * x - a_curve**2
r_curve = (
    x**6
    + 5 * a_curve * x**4
    + 20 * b_curve * x**3
    - 5 * a_curve**2 * x**2
    - 4 * a_curve * b_curve * x
    - 8 * b_curve**2
    - a_curve**3
)
d3 = psi3**2
n3 = x * d3 - 2 * p_curve * r_curve
d4 = 4 * p_curve * r_curve**2
n4 = x * d4 - psi3 * (2 * p_curve**2 * r_curve - psi3**3)
targets = (sp.Rational(-2, 3), sp.Rational(4, 3), sp.Rational(1, 3))

for multiple, numerator, denominator in ((3, n3, d3), (4, n4, d4)):
    expressions = [denominator]
    expressions.extend(numerator - target * denominator for target in targets)
    gcds = [
        sp.Poly(sp.gcd(f8, sp.expand(expression)), x).monic().as_expr()
        for expression in expressions
    ]
    assert gcds == [1, 1, 1, 1]
    print(f"{multiple}: monic gcds [infinity, -2/3, 4/3, 1/3] = {gcds}")
