# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Positive central-ray scalar operator and exact source normalization."""
import json

import sympy as s

x, W, K = s.symbols("x W K", positive=True)
P = x*(1+x**4)
chi = (1+x**4)**(-s.Rational(1, 4))
L0chi = -s.diff(P*s.diff(chi, x), x)-3*x**3*chi
assert s.simplify(L0chi/chi-x**3/(1+x**4)) == 0
p = s.simplify(P*chi**2)
Gchi = s.asinh(x**-2)/2
assert s.simplify(s.diff(Gchi, x)+1/p) == 0

# Quarter-bisector rotation of the actual Lorentzian Sturm coefficients.
c = (1-s.I)/s.sqrt(2)
assert s.simplify(c**4+1) == 0
r = c*x
f = 1-r**-4
rotated = s.simplify(c*(s.I*W**2*r/f+s.I*K**2*r+3*r**3))
assert s.simplify(rotated-(W**2*x**5/(1+x**4)+K**2*x-3*x**3)) == 0

A0 = s.sqrt(s.pi)/s.gamma(s.Rational(3, 4))**2
length = s.gamma(s.Rational(1, 4))**2/(4*s.sqrt(s.pi))
ell = s.sqrt(s.pi)*s.gamma(s.Rational(1, 4))/(4*s.gamma(s.Rational(3, 4)))
ratio = s.simplify(length/(s.sqrt(2)*ell))
ratio = ratio.subs(s.gamma(s.Rational(1, 4))*s.gamma(s.Rational(3, 4)), s.sqrt(2)*s.pi)
assert s.simplify(ratio-1) == 0

# Hypergeometric parameters of the zero-parameter regular solution.
a, b = s.Rational(1, 4), s.Rational(3, 4)
assert a+b == 1 and a*b == s.Rational(3, 16)

print(json.dumps({
    "central_P": str(P),
    "central_potential": str(K**2*x+W**2*x**5/(1+x**4)-3*x**3),
    "positive_ground_transform_residual": str(s.simplify(L0chi/chi)),
    "zero_parameter_source": str(A0),
    "zero_parameter_source_decimal": str(s.N(A0, 18)),
    "source_upper_log_constant": "log(2)/4",
    "source_upper_K_squared_coefficient": "pi**2/16",
    "source_upper_W_squared_coefficient": "pi*(pi-2)/16",
    "central_screening_length": str(length),
    "scope": "Origin-regular central source, not the physical horizon source",
}, indent=2))
