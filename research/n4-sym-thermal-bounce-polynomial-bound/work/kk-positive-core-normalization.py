# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Absolute central source: Liouville residual and Bessel normalization."""
import json

import sympy as s

x, W = s.symbols("x W", positive=True)
D = 1+x**4
q = x**2/D
A = x**s.Rational(3, 2)
V = s.simplify(-3*D/x**2 + s.diff(s.diff(A,x)/q,x)/(q*A))
expected = 3*x**2/s.Integer(4)-3/(2*x**2)-9/(4*x**6)
assert s.simplify(V-expected) == 0
optical = x**3/3-x**7/7+x**11/11-x**15/15
tail = 1/x-1/(5*x**5)+1/(9*x**9)-1/(13*x**13)
assert s.limit(x**2*(V+1/(4*optical**2)),x,0) == s.Rational(3,7)
assert s.limit(x**2*(V-3/(4*tail**2)),x,s.oo) == -s.Rational(9,5)
assert s.simplify(A**2/q-x*D) == 0
origin_amplitude = s.sqrt(3/(2*s.pi*W))
boundary_amplitude = 2/(W*s.sqrt(2*s.pi*W))
source_amplitude = s.simplify(W*origin_amplitude*boundary_amplitude)
assert s.simplify(source_amplitude-s.sqrt(3)/(s.pi*W)) == 0
core_wronskian = -3*s.sqrt(2/(3*s.pi))
assert s.simplify(core_wronskian+s.sqrt(6/s.pi)) == 0
print(json.dumps({
    "Liouville_potential": str(V),
    "origin_residual_leading": "3/(7*x^2)",
    "boundary_residual_leading": "-9/(5*x^2)",
    "positive_source_prefactor": str(source_amplitude),
    "positive_source_action": "pi*W/(2*sqrt(2))",
    "core_zero_energy_Wronskian": str(core_wronskian),
    "scope": "Actual positive source; negative-pencil response matching is separate",
},indent=2))
