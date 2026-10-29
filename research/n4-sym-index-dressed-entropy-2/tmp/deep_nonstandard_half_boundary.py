"""Exact new edge and bulk model at vertical flavour one half."""

from pathlib import Path

import sympy as sp

v, w, E = sp.symbols("v w E", nonzero=True)
den = 1-v**2*w**4
f = (2*v*w-v**2*w**2+w**2-2*v*w**3)/den
t = (-v-2*w+v*w**4+2*v**2*w**3)/den
fc = f-w**2
tc = t+2*w
k1 = (1-E**2)/(1+E**2)
k2 = -2*(1+E)/(1-E)
k3 = -2*(1-E)/(1+E)
mean = -2*(1+4*E**2+E**4)/(1-E**4)
q = mean-(w**2+E**2/w**2)/(1-E**2)-fc
b1 = (w**2-E**2/w**2)/(1+E**2)+fc
b2 = -2*(w+E/w)/(1-E)+tc
b3 = -2*(w-E/w)/(1+E)+tc
matrix = sp.Matrix([[q-k1,-b3,-b2],[-b3,q-k2,-b1],[-b2,-b1,q-k3]])
common = w**2*(1-E**4)*den
poly_matrix = matrix.applyfunc(lambda x: sp.cancel(common*x).expand())
value = sp.factor(sp.cancel(poly_matrix.det(method="domain-ge")/common**3))
bulk = sp.factor(value.subs(v,0))
result = f"half_boundary_edge = {value}\nhalf_boundary_bulk = {bulk}\n"
Path(__file__).with_suffix(".txt").write_text(result)
print(result, end="")
