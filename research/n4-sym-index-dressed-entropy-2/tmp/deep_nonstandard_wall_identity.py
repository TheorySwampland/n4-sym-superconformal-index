"""New exact edge algebra at the quarter wall."""

from pathlib import Path

import sympy as sp

v, w, D = sp.symbols("v w D", nonzero=True)
den = 1-v**2*w**4
f = (2*v*w-v**2*w**2+w**2-2*v*w**3)/den
t = (-v-2*w+v*w**4+2*v**2*w**3)/den
q = -2*(1+D**2)/(1-D**2)-f
k1 = sp.Integer(1)
k2 = -2/(1-D)
k3 = -2/(1+D)
b1 = f
b2 = -(v+D/v)/(1-D)+t+v
b3 = -(v-D/v)/(1+D)+t+v
matrix = sp.Matrix([[q-k1,-b3,-b2],[-b3,q-k2,-b1],[-b2,-b1,q-k3]])
common = v*(1-D**2)*den
poly_matrix = matrix.applyfunc(lambda x: sp.cancel(common*x).expand())
poly_det = poly_matrix.det(method="domain-ge")
value = sp.factor(sp.cancel(poly_det/common**3))
result = f"quarter_wall_edge = {value}\n"
Path(__file__).with_suffix(".txt").write_text(result)
print(result, end="")
