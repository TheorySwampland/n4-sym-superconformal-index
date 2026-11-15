# /// script
# dependencies = ["sympy"]
# ///
"""Algebra for the exact passive paired-horizon tail bound."""
import sympy as s
x, W, K, t, ell = s.symbols('x W K t ell', positive=True)
Q2 = W**2+K**2
p = (1+x**4)/x
q = K**2/x + W**2*x**3/(1+x**4) - x**-3
Z2 = Q2*x**2 + K**2/x**2 - 1 - x**-4
assert s.simplify(p*q-Z2) == 0
assert s.simplify(s.diff(Z2,x) - (2*Q2*x-2*K**2/x**3+4/x**5)) == 0
leading = (K**2+Q2*x**4)/(1+x**4)**2
assert s.simplify(leading-q/p-1/(x**2*(1+x**4))) == 0
rt = s.sqrt(t)/(1+t**2)**s.Rational(1,4)
central_density = s.sqrt(t**2+(1+t**2)*x**4)/(1+x**4)
endpoint = s.simplify(central_density.subs(x,rt)*s.diff(rt,t))
assert s.simplify(endpoint-rt/(s.sqrt(2)*(1+2*t**2))) == 0
Hout_prime = rt/s.sqrt(2)*(ell-1/(1+2*t**2))
gap_prime = s.simplify(2*Hout_prime-(ell-1)/(s.sqrt(2)*ell)*(2*ell*rt))
assert s.simplify(gap_prime-2*s.sqrt(2)*rt*t**2/(1+2*t**2)) == 0
print('Outer positive potential, monotone Z, mass loss, and moving-anchor gap checks passed.')
print('Boundary motion term:', endpoint)
print('Excess over uniform action-gap derivative:', gap_prime)
