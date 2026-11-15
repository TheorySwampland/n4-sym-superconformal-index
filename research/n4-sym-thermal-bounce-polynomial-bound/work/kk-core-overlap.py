# /// script
# dependencies = ["sympy"]
# ///
"""Extract the finite-frequency overlap of the completed KK radial equation.

Run with uv run.  This is coefficient algebra, not a global matching proof.
"""
import sympy as s

q, sigma, eps, Gamma = s.symbols("q sigma eps Gamma")
D = 1 - eps*q**2
# eps = Omega^(-4/3), Gamma = gamma*Omega^4, q = Omega^(2/3)*r^2.
a = -75*eps**2/q**2 - 165*eps/q**4 + 501/q**6
b_minus_a = 150*eps**2/q**2 + 294*eps/q**4 - 474/q**6
c_minus_a = 75*eps**2/q**2 + 1179*eps/q**4 - 2221/q**6
p0 = 1/q - 2*eps*q/D
p1 = s.diff(a, q)
s0 = q/(4*D**2) + sigma/(4*q*D) - 3*eps/(4*D)
s1 = (q*b_minus_a/(4*D**2)
      + sigma*c_minus_a/(4*q*D)
      + (-225*eps**3/q**2 - 4545*eps**2/q**4
         + 5319*eps/q**6 + s.Rational(135, 4)/q**8)/(4*D)
      - 12*sigma**2/(q**6*D))
Q0 = s.factor(s0 - s.diff(p0, q)/2 - p0**2/4)
Q1 = s.factor(s1 - s.diff(p1, q)/2 - p0*p1/2)
base = (q + sigma/q + q**-2)/4
C = q**3/2 + sigma*q/4 + s.Rational(5, 4)
B = (-s.Rational(237, 2)/q**5 - 12*sigma**2/q**6
     - s.Rational(2221, 4)*sigma/q**7 - s.Rational(144153, 16)/q**8)
B1 = (-s.Rational(327, 2)/q**3 - 12*sigma**2/q**4
      - s.Rational(521, 2)*sigma/q**5 - s.Rational(5565, 16)/q**6)
assert s.simplify(Q0.subs(eps, 0) - base) == 0
assert s.simplify(s.diff(Q0, eps).subs(eps, 0) - C) == 0
assert s.simplify(Q1.subs(eps, 0) - B) == 0
assert s.simplify(s.diff(Q1, eps).subs(eps, 0) - B1) == 0
print("Canonical core overlap coefficient checks passed.")
print("classical eps coefficient:", C)
print("Gamma*eps coefficient:", B1)

# Algebra for the integrated projective response, after one integration by parts.
c1 = sigma*(40285*sigma**3 - 80103424)/s.Integer(471859200)
c0 = sigma**2*(40285*sigma**3 - 78445984)/s.Integer(314572800)
c2 = -(8057*sigma**3 + 37792000)/s.Integer(9830400) - sigma*c0
weight = s.factor(-(2*c1 + 4*sigma*s.diff(c1, sigma))/sigma)
print("integrated momentum-derivative weight:", weight)
print("constant-parameter weight:", s.expand(c0))
print("index-parameter weight:", s.expand(c2))
print("Laplace prefactors:", s.factorial(3)/16, s.factorial(7)/16)
