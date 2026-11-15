# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact radial and correlated-core reduction of the completed O(gamma) kernel."""
import json

import sympy as s

r, k, gamma = s.symbols("r k gamma", positive=True)
w = r**-4
F = r**2-r**-2
a = -75*w-165*w**2+501*w**3
b = 75*w+129*w**2+27*w**3
c = 1014*w**2-1720*w**3
d = -4050*w**2+3816*w**3+s.Rational(135, 4)*w**4
A = s.expand((b-a)/2)
h = s.expand((a+b)/4)

def D(value):
    return s.expand(F*s.diff(value, r))

L = s.Rational(3, 2)*F/r
frame0 = s.expand(D(L)+L**2)
V0 = s.expand(F*(k**2/r**2-3)+frame0)
V1 = s.expand(
    F*(k**2/r**2*(c-b)+d+3*b-48*w**2*k**4/r**4)
    +D(D(h))+2*L*D(h)-D(A)*L-2*A*frame0
)
expected = (
    s.Rational(9, 4)*(r**4-1)/r**18
    *(50*r**12-1812*r**8+5436*r**4-6063)
    -(r**4-1)*k**2/r**16*(75*r**8-885*r**4+1747)
    -48*(r**4-1)*k**4/r**14
)
assert s.simplify(V1-expected) == 0
assert s.simplify((15+A)/F-(237*r**-10+90*r**-6+15*r**-2)) == 0
primitive = -s.Rational(79, 3)*r**-9-18*r**-5-15/r
assert s.simplify(s.diff(primitive, r)-(15+A)/F) == 0

# Obtain the radial core directly from the original Sturm-Liouville equation,
# separately from the Liouville-potential calculation.
P0 = r**3*F
t, y, kap, G, q = s.symbols("t y kap G q", positive=True)
omega = t**-3
sub = {r: t*y, k: kap/t}
radial_first = s.expand(s.diff(a, r)).subs(sub)*t**13
radial_zero = s.expand(
    omega**2*(b-a)/F**2
    -k**2*(c-a)/(r**2*F)
    -(d+3*a)/F+48*w**2*k**4/(r**4*F)
).subs(sub)*t**14
p1 = s.limit(radial_first, t, 0)
s1 = s.limit(radial_zero, t, 0)
assert p1 == -6012/y**13
assert s.simplify(s1-(-474/y**8-48*kap**4/y**10
                      -2221*kap**2/y**12+s.Rational(135, 4)/y**14)) == 0
core = s.limit(s.expand(V1.subs(sub)*t**18), t, 0)
assert s.simplify(core-(48*kap**4/y**14+1747*kap**2/y**16
                       +s.Rational(54567, 4)/y**18)) == 0

# Convert the direct radial equation to q=y^2 and remove its first derivative.
pq0 = 1/q
pq1 = s.simplify(p1.subs(y, s.sqrt(q))/(2*s.sqrt(q)))
sq1 = s.simplify(s1.subs(y, s.sqrt(q))/(4*q))
deltaQ = s.expand(sq1-s.diff(pq1, q)/2-pq0*pq1/2)
assert s.simplify(deltaQ-(-s.Rational(237, 2)/q**5
                         -12*kap**4/q**6
                         -s.Rational(2221, 4)*kap**2/q**7
                         -s.Rational(144153, 16)/q**8)) == 0

# Independent back-substitution: the completed Liouville core gives the same
# first-order radial equation for the original scalar.
v0 = -s.Rational(9, 4)/y**6-kap**2/y**4
v1 = core
xi_prime = -y**2+237*G/y**10
log_field_prime = s.Rational(3, 2)/y-1584*G/y**13
xi_log_prime = 2/y+2844*G/y**13
recovered_p = 2*log_field_prime-xi_log_prime
recovered_s = (
    s.diff(log_field_prime, y)+log_field_prime**2
    -xi_log_prime*log_field_prime+xi_prime**2*(1-v0-G*v1)
)
assert s.simplify(recovered_p.coeff(G)-p1) == 0
assert s.simplify(s.diff(recovered_s, G).subs(G, 0)-s1) == 0
assert s.simplify(recovered_s.subs(G, 0)-(y**4+kap**2)) == 0

print(json.dumps({
    "liouville_V0": str(V0),
    "liouville_V1": str(s.factor(V1)),
    "thermal_optical_primitive": str(primitive),
    "core_V1": str(core),
    "radial_core_first_derivative": str(p1),
    "radial_core_potential": str(s1),
    "q_core_deltaQ": str(deltaQ),
    "scope": "Formal first effective-action order; outer matching only",
}, indent=2))
