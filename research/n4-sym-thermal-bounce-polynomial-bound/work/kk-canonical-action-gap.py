# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact identities for the classical action gap on the canonical momentum ray."""
import json

import sympy as s

x, u = s.symbols("x u", positive=True)
ell = s.sqrt(s.pi)*s.gamma(s.Rational(1, 4))/(4*s.gamma(s.Rational(3, 4)))
A = s.gamma(s.Rational(1, 4))**2/(6*s.sqrt(s.pi))
h = s.sqrt(x)/(1+x**2)**s.Rational(1, 4)
assert s.simplify(s.diff(h, x)-1/(2*s.sqrt(x)*(1+x**2)**s.Rational(5, 4))) == 0

# Convergent integration by parts computes the large-s constant.
offset = -ell*s.gamma(s.Rational(3, 4))*s.gamma(s.Rational(1, 2))/(2*s.gamma(s.Rational(5, 4)))
assert s.simplify(s.expand_func(offset)+s.pi/2) == 0
small_derivative = s.series(2*ell*h, x, 0, 6).removeO()
small_gap = s.integrate(small_derivative, x)
large_derivative = s.series(2*ell*h.subs(x, 1/u), u, 0, 7).removeO()
large_gap = (2*ell*x-s.pi/2+ell/(2*x)-5*ell/(48*x**3)
             +3*ell/(64*x**5))
assert s.simplify(s.diff(large_gap, x)-large_derivative.subs(u, 1/x)) == 0

# Exact core coefficient, using Euler reflection at one quarter.
core_ratio = s.simplify((4*ell/3)/(s.sqrt(2)*A))
core_ratio = core_ratio.subs(s.gamma(s.Rational(1, 4))*s.gamma(s.Rational(3, 4)), s.sqrt(2)*s.pi)
assert s.simplify(core_ratio-1) == 0

print(json.dumps({
    "screening_length": str(ell),
    "screening_length_decimal": str(s.N(ell, 18)),
    "gap_derivative": str(2*ell*h),
    "small_s_gap": str(small_gap),
    "large_s_gap_through_s_minus_5": str(large_gap),
    "large_s_constant": "-pi/2",
    "uniform_real_lower_coefficient": str(4*ell/(3*2**s.Rational(1, 4))),
    "scope": "Classical eikonal actions; exact Stokes weights not estimated",
}, indent=2))
