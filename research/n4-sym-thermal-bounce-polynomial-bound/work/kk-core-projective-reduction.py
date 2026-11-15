# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Reduce the KK core deformation modulo coordinate changes and expand at k=0."""
import json

import sympy as s

q, z = s.symbols("q z", nonzero=True)
Q = (q+z/q+q**-2)/4
B = (-s.Rational(237, 2)/q**5-12*z**2/q**6
     -s.Rational(2221, 4)*z/q**7-s.Rational(144153, 16)/q**8)

def projective(v):
    return s.expand(v*s.diff(Q, q)+2*s.diff(v, q)*Q+s.diff(v, q, 3)/2)

residual = B
v = s.Integer(0)
for n in (5, 4, 3, 2, 1):
    coefficient = s.expand(residual).coeff(q, -n-3)/(-s.Rational(1, 2)*(n+1)**3)
    v += coefficient/q**n
    residual = s.expand(residual-projective(coefficient/q**n))
A = {j: s.factor(residual.coeff(q, -j)) for j in (1, 2, 3)}
assert s.expand(B-projective(v)-sum(A[j]/q**j for j in A)) == 0
assert A[2].subs(z, 0) == -s.Rational(5905, 1536)
assert s.diff(A[1], z).subs(z, 0) == -s.Rational(39113, 230400)
regular_v = v-2*A[3]
regular = A[3]/2+A[1]/q+(A[2]-z*A[3]/2)/q**2
assert s.expand(B-projective(regular_v)-regular) == 0

# Exact algebra combining the two rays for arbitrary auxiliary Bessel index.
# U=exp(i*pi*s/2), V=exp(i*pi*eta).
U, V = s.symbols("U V", nonzero=True)
sa = (U-U**-1)/(2*s.I)
sp = (U*V-(U*V)**-1)/(2*s.I)
sm = (U/V-V/U)/(2*s.I)
se = (V-V**-1)/(2*s.I)
ce2 = (V**2+V**-2)/2
Kplus = (V*sa/sp+sa/(V*sm)-2*ce2)/se**2
Kminus = (sa/(V*sp)+V*sa/sm-2*ce2)/se**2
assert s.factor(Kminus/U**2-Kplus+8*s.I*sa/U) == 0

r1 = 3*s.gamma(s.Rational(1, 3))**3/(6**s.Rational(4, 3)*s.gamma(s.Rational(2, 3))**2)
bracket = s.Rational(39113, 57600)+s.Rational(5905, 3456)*s.polygamma(1, s.Rational(2, 3))
small_k2 = r1*bracket
print(json.dumps({
    "coordinate_v": str(s.collect(v, q)),
    "residual_coefficient": {str(j): str(A[j]) for j in A},
    "regular_constant": str(A[3]/2),
    "regular_inverse_square": str(s.factor(A[2]-z*A[3]/2)),
    "zero_momentum_response": "5905*pi**2/3456",
    "kappa_squared_response_without_phase": str(s.N(small_k2, 20)),
    "kappa_squared_phase": "exp(-I*pi/3)",
    "scope": "Formal derivative of the canonical core connection at Gamma=0",
}, indent=2))
