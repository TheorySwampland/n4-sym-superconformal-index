# /// script
# dependencies = ["sympy"]
# ///
"""Exact principal-symbol insertion on the finite-ratio turning branch."""
import sympy as sp

w, u = sp.symbols('w u', positive=True)
a = -75*w - 165*w**2 + 501*w**3
b = 75*w + 129*w**2 + 27*w**3
c = 1014*w**2 - 1720*w**3
h = 1 + u*(1-w)
num = 30*h + b-a + u*(1-w)*(c-a)
reduced = 30+180*w+474*w**2+u*(30+75*w+1179*w**2-2221*w**3)
assert sp.expand(num-(1-w)*reduced) == 0

# J_n / [C u^(-9/4)(1+u)^(-1/4)] after elementary beta recurrence.
poly = (30*(1+u)*u**2 + (180+75*u)*u*(1+u)/3
        + (474+1179*u)*sp.Rational(5,21)*(1+u)**2
        -2221*sp.Rational(15,77)*(1+u)**3)
expected = -(1+u)*(24625+31705*u+7465*u**2)/77
assert sp.expand(poly-expected) == 0
print('Horizon-pole cancellation and beta reduction passed.')
print('A2 polynomial:', sp.factor(poly/(1+u)))
print('large-s coefficient A2/C:', -sp.Rational(7465,77))
print('small-s coefficient A2/C:', -sp.Rational(24625,77))

# Check third-root-free radial quarter-turn phases of the two integrands.
r, s = sp.symbols('r s', positive=True)
I2 = r**-2*reduced.subs({w:r**-4,u:s**2})
I4 = r**-12
assert sp.simplify((-sp.I)*I2.subs(r,-sp.I*r)-sp.I*I2) == 0
assert sp.simplify((-sp.I)*I4.subs(r,-sp.I*r)+sp.I*I4) == 0
print('Quarter-turn phases: A2 -> i A2, A4 -> -i A4.')
