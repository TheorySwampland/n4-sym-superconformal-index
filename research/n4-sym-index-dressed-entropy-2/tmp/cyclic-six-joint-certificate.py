"""Exact new algebraic certificate for the cyclic-six joint soft condition.

Run with: uv run --with sympy python <file>
The calculation is symbolic; it contains no numerical parameter scan.
"""

import sympy as sp

c, slope, value, X = sp.symbols("c slope value X")
b = c*(c+1)
b2 = 1-6*c-3*c*c
b4, b6 = b*(c-1), b*b
g2 = sp.factor(b2*b2/sp.Integer(12)-2*b4)
g3 = sp.factor(-b2**3/sp.Integer(216)+b2*b4/sp.Integer(6)-b6)
e = b2/sp.Integer(12)
M1, M2, M3 = c*(c-1)*(c+1), c*c*(c+1)*(3*c+1), -2*c**3
P1, P2 = b*b, b*b*c*c

F1 = (M1*value-slope*P1)*(value+c*slope)+M3*(P1-value*value)
F2 = (M2*(value+b*slope)-slope*P2)*(value+c*slope)-M3*(P2-(value+b*slope)**2)
print("curve discriminant =", sp.factor(g2**3-27*g3**2))
print("joint quadratic combination =", sp.factor(c*c*F1+F2))

A, B, E = 3*c*c+1, c*(c*c-1), 3*c*c+6*c-1
rho = sp.symbols("rho")
print("first joint equation on surviving line =", sp.factor(F1.subs({slope: rho*A, value: rho*B})))

tangent = 4*X**3-g2*X-g3-(slope*X+value-slope*e)**2
dual = sp.Poly(sp.discriminant(tangent, X).subs({slope: rho*A, value: rho*B}), rho)
remainder = 0
for (power,), coefficient in dual.terms():
    assert power % 2 == 0
    remainder += coefficient*(-1/E)**(power//2)
print("tangent discriminant on joint locus =", sp.factor(remainder))
