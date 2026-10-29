"""Exact new quadratic certificate for the quarter-strip normal block."""

from pathlib import Path

import sympy as sp

v, w, d, e, s = sp.symbols("v w d e s", nonzero=True)
den = 1 - v**2 * w**4
f = (2*v*w - v**2*w**2 + w**2 - 2*v*w**3) / den
t = (-v - 2*w + v*w**4 + 2*v**2*w**3) / den
edge_f = 2*d*e*(v*w + 1/(v*w)) + e**2*(w**2 + 1/w**2)
edge_t1 = d*(v + 1/v) + 2*e*(w + 1/w)
edge_t2 = d**2*(v + 1/v) + 2*e**2*(w + 1/w)
q = -2 - f - edge_f - 4*d**2 - 8*e**2
k1 = 1 - 4*d*e - 2*e**2
k2 = -2 - 2*d - 4*e - 2*d**2 - 4*e**2
k3 = -2 + 2*d + 4*e - 2*d**2 - 4*e**2
b1 = f - edge_f
b2 = t - edge_t1 - edge_t2
b3 = t + edge_t1 - edge_t2
matrix = sp.Matrix([[q-k1, -b3, -b2], [-b3, q-k2, -b1], [-b2, -b1, q-k3]])
scaled = matrix.subs({d:s*d, e:s*e}, simultaneous=True)
coeff = sp.Poly(sp.expand(scaled.det()), s)
lines = []
for power in range(3):
    value = sp.factor(coeff.coeff_monomial(s**power))
    lines.append(f"degree_{power} = {value}")
result = "\n".join(lines) + "\n"
Path(__file__).with_suffix(".txt").write_text(result)
print(result, end="")
