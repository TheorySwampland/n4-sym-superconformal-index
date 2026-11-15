# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact algebra for the all-ratio central-source action comparison."""
import json

import sympy as s

x, W, K, Q = s.symbols("x W K Q", positive=True)
p = x * s.sqrt(1 + x**4)
U = (x**3 / (1 + x**4)**s.Rational(3, 2)
     + K**2 * x / s.sqrt(1 + x**4)
     + W**2 * x**5 / (1 + x**4)**s.Rational(3, 2))
Z2 = x**4 / (1 + x**4) + K**2*x**2 + W**2*x**6/(1+x**4)
assert s.simplify(p*U - Z2) == 0
Z2prime = 4*x**3/(1+x**4)**2 + 2*K**2*x + 2*W**2*x**5*(3+x**4)/(1+x**4)**2
assert s.simplify(s.diff(Z2, x) - Z2prime) == 0
principal_q2 = K**2/(1+x**4) + W**2*x**4/(1+x**4)**2
assert s.simplify(U/p - principal_q2 - x**2/(1+x**4)**2) == 0
assert s.integrate(x/(1+x**4), (x, 0, s.oo)) == s.pi/4

L = 1 + Q
assert s.expand(L**4 - (1 + Q**2*L**2) - Q*(2*Q**2 + 5*Q + 4)) == 0
# This positive residual proves the upper endpoint estimate Z(L) <= L^2.
rho, t = s.symbols("rho t", positive=True)
large_axis_residual = s.expand(t**2 - 2*t*rho - rho**2 - ((t-2*rho)**2 - 2*rho**2))
assert large_axis_residual == 2*t*rho - 3*rho**2
assert s.simplify(large_axis_residual.subs(t, 2*rho) - rho**2) == 0

print(json.dumps({
    "increasing_Z_squared": str(Z2),
    "positive_Z_squared_derivative": str(Z2prime),
    "action_residual_integral": "pi/4",
    "source_lower_prefactor": "exp(-2)/(2*sqrt(2))*(1+sqrt(W^2+K^2))^(-4)",
    "source_upper_prefactor": "exp(pi/4)",
    "scope": "Exact central regular source; physical open numerator not estimated",
}, indent=2))
