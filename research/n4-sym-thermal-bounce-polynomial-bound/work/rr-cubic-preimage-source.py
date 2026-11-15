"""Exact new CCY cubic surface and ghost-block calculation."""

# /// script
# dependencies = ["sympy"]
# ///

from collections import defaultdict
import sympy as s

z, w, r = s.symbols("z w r", nonzero=True)
local = {0: r*w, 1: 1-r*w, s.oo: 1/(r*w)}
mobius = [z, 1-z, 1/z, 1/(1-z), (z-1)/z, z/(z-1)]


def at(f, x):
    value = s.limit(f, z, s.oo) if x == s.oo else s.limit(f, z, x)
    return s.oo if value in (s.oo, -s.oo, s.zoo) else value


surface = []
for f in mobius:
    original = {at(f, x): x for x in local}[s.oo]
    inverse = s.cancel(1/f.subs(z, local[original]))
    q = s.diff(inverse, w).subs(w, 0)
    shift = s.simplify(-s.diff(inverse, w, 2).subs(w, 0)/(2*q*q))
    surface.append((s.simplify(q/r), shift))
assert surface.count((1, 0)) == 3
assert surface.count((-1, 1)) == 3
print("six CCY outgoing maps: 3 x (r,0), 3 x (-r,1): PASS")

# Global exterior order: c1,c0,c-1,ctilde1,ctilde0,ctilde-1.
def contraction(monomial, index):
    if index not in monomial:
        return None, 0
    location = monomial.index(index)
    return monomial[:location] + monomial[location+1:], (-1)**location


def bminus(poly):
    out = defaultdict(lambda: s.S.Zero)
    for monomial, coefficient in poly.items():
        for index, prefactor in ((1, 1), (4, -1)):
            image, sign = contraction(monomial, index)
            if image is not None:
                out[image] += prefactor * sign * coefficient
    return {key: s.expand(value) for key, value in out.items() if s.expand(value)}


K, T, D, Kt, Tt, Dt = s.symbols("K1 K0 D0 K1t K0t D0t")


def product(first, second, sign):
    return {
        (0,1,3,4): first*second,
        (0,1,3,5): sign*first*Tt,
        (0,2,3,4): sign*T*second,
        (0,2,3,5): T*Tt,
    }


original = product(K, Kt, 1)
translated = product(K-D, Kt-Dt, -1)
averaged = {key: (original[key]+translated[key])/2 for key in original}
# Minus bminus fixes the primary coefficient +Cplus c1 ctilde1.
actual = {key: -value for key, value in bminus(averaged).items()}
A = s.expand((K*Kt+(K-D)*(Kt-Dt))/2)
expected = {
    (0,1,3): -A,
    (0,3,4): A,
    (0,3,5): D*Tt/2,
    (0,2,3): -T*Dt/2,
}
assert all(s.expand(actual.get(key,0)-value) == 0 for key,value in expected.items())
assert set(actual) == set(expected)
assert bminus(actual) == {}
print("actual cubic: E11=4pi A, E10=pi D0*K0t, E01=-pi K0*D0t, E00L=E00R=0: PASS")
print("complete displayed cubic source obeys b0-minus constraint: PASS")

ghost_correlator = -z*(z-1)
phi_contraction = 1/z + 1/(2*(z-1)) - s.Rational(3,2)/z
ordered_test = s.cancel(ghost_correlator*phi_contraction)
ground_test = s.limit(-ghost_correlator/z**2, z, s.oo)
assert ordered_test == -s.Rational(1,2)
assert ground_test == 1
test = (ordered_test**2 + (ordered_test+s.Rational(3,2))**2)/2
assert test == s.Rational(5,8)
print("symmetrized two-superghost-derivative test / ground kernel = 5/8: PASS")
print("scope: fixed-shell actual cubic preimage source; no quadratic mass inference")
