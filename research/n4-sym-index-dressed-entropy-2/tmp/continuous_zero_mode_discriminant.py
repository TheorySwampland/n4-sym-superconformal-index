"""Exact polynomial certificate for the continuous zero-mode projection."""
import sympy as s
x, z, e, g, h = s.symbols("x z E g2 g3")
p = x**3 - z**2*x**2/4 + (e*z**2/2-g/4)*x - (e**2*z**2+h)/4
d = s.factor(s.discriminant(p, x))
print("D =", d)
print("disc_z_D =", s.factor(s.discriminant(d, z)))
psi = 3*x**4 - s.Rational(3, 2)*g*x**2 - 3*h*x - g**2/16
flex = (4*x**3 + g*x + 2*h) - e*(12*x**2-g)
print("flex_resultant =", s.factor(s.resultant(psi, flex, x)))
