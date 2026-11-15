# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Assemble and EOM-reduce the actual cubic KK eight-derivative kernel.

Input: exact angular supercurvature data saved by kk-linear-supercurvature.py.
The separately calculated compact metric second jet/volume and nonlinear
singlet conversion are retained as explicitly named rational contributions.
"""
import json
from pathlib import Path

import sympy as s

r, w, om2, k2, q, qr = s.symbols('r w om2 k2 q qr', positive=True)
H2, B, W, gA, gB, U, V = s.symbols('H2 B W gA gB U V')
data = json.loads(Path(__file__).with_name('kk-linear-supercurvature.json').read_text())
coeff = {key: s.Rational(value) for key, value in data['0'][2].items()}
curvature_extra = s.Rational(data['1'][2]['q2']) - coeff['q2']
assert curvature_extra == 9720
assert data['1'][2] == data['-1'][2]
raw = (
    coeff['U']*U + coeff['V']*V + coeff['W']*W
    + coeff['B2']*B**2 + coeff['qB']*q*B + coeff['q2']*q**2
    + coeff['g_parallel']*gA + coeff['g_spatial']*gB)
# Trace_A Hess q = -3q-B on the leading Delta=3 equation.
raw = s.expand(raw.subs(U, H2-V-(-3*q-B)**2/2-B**2/3-2*W))
assert not raw.has(V)

metric_second_and_volume = -14040
einstein_conversion_d0 = s.Integer(117)
breathing_conversion_d0 = -s.Rational(477, 4)
# Euclidean action is -P gamma W and its scalar quadratic prefactor is 120P.
conversion_W = -120 * (einstein_conversion_d0 + breathing_conversion_d0)
assert conversion_W == 270
mass_w4 = curvature_extra + metric_second_and_volume + conversion_W
assert mass_w4 == -4050
master = w**2*raw + mass_w4*w**4*q**2

F = r**2-r**-2
P = r**3*F
wr = r**-4
box_w2 = s.diff(P*s.diff(wr**2, r), r)/r**3
assert s.expand(box_w2) == 32*wr**2-64*wr**3
# Weighted Bochner is applied BEFORE radial EOM elimination. This avoids
# a singular horizon field redefinition produced by eliminating q'' first.
reduced = master.subs(w, wr)
reduced = reduced.subs(H2, (7+box_w2/(2*wr**2))*(gA+gB))
reduced = reduced.subs({
    B: -k2*q/r**2 + 3*F*qr/r,
    W: om2*k2*q**2/(F*r**2) + k2*F*(qr-q/r)**2/r**2,
    gA: om2*q**2/F + F*qr**2,
    gB: k2*q**2/r**2,
})
pol = s.Poly(s.expand(reduced), q, qr)
A = s.factor(pol.coeff_monomial(qr**2))
cross = s.factor(pol.coeff_monomial(q*qr))
C = s.factor(pol.coeff_monomial(q**2))
A0 = s.factor(A.subs({om2: 0, k2: 0}))
Af = s.factor(A-A0)
assert s.simplify(Af/F + 3840*k2*wr**2/r**2) == 0
potential0 = om2/F+k2/r**2-3
Ceff = s.factor(
    C - s.diff(r**3*cross, r)/(2*r**3)
    - Af*potential0/F
    + s.diff(P*s.diff(Af/F, r), r)/(2*r**3))
freq = s.Poly(Ceff, om2, k2)
assert freq.coeff_monomial(om2**2) == 0
assert freq.coeff_monomial(om2*k2) == 0
assert s.simplify(freq.coeff_monomial(k2**2)-5760*wr**2/r**4) == 0

computed = {
    'd_r': s.factor(-A0/(120*F)),
    'd_t': s.factor(-F*freq.coeff_monomial(om2)/120),
    'd_x': s.factor(-r**2*freq.coeff_monomial(k2)/120),
    'd_0': s.factor(-freq.coeff_monomial(1)/120),
}
expected = {
    'd_r': -90*w**2+336*w**3,
    'd_t': 54*w**2+192*w**3,
    'd_x': 1014*w**2-1600*w**3,
    'd_0': -4050*w**2+3456*w**3+s.Rational(135, 4)*w**4,
}
for key in computed:
    assert s.simplify(computed[key]-expected[key].subs(w, wr)) == 0
assert expected['d_r'].subs(w, 1) == expected['d_t'].subs(w, 1) == 246

background = {
    'radial': -75*w-75*w**2+165*w**3,
    'temporal': 75*w+75*w**2-165*w**3,
    'spatial': -120*w**3,
    'mass': 360*w**3,
}
full = {
    'radial': s.expand(background['radial']+expected['d_r']),
    'temporal': s.expand(background['temporal']+expected['d_t']),
    'spatial': s.expand(background['spatial']+expected['d_x']),
    'mass': s.expand(background['mass']+expected['d_0']),
}
assert full['radial'].subs(w, 1)-full['temporal'].subs(w, 1) == 30
print(json.dumps({
    'direct_function': {key: str(value) for key, value in expected.items()},
    'full_fixed_horizon_function': {key: str(value) for key, value in full.items()},
    'quartic_spatial_operator': '-48*gamma*w**2*k**4/r**4',
    'compact_second_jet_and_volume_W': metric_second_and_volume,
    'compact_to_Einstein_AF_conversion_W': str(conversion_W),
    'checks': ['omega^4 cancels', 'omega^2*k^2 cancels',
               'principal coefficient recovered', 'direct horizon coefficients agree'],
    'scope': 'First protected eight-derivative action order; no all-order continuation remainder',
}, indent=2))
