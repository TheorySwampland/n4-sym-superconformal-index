"""Exact rational certificate for the nodal wall-mode theta pencil."""

import json

import sympy as s


A, B, X, u = s.symbols('A B X u')
mass = ((B - A) * (B - A**2) / ((A * B - 1) * (A**2 * B - 1)))**2
kernel_p = 2 * (A**2 - B)**2 / ((A**2 + 1) * (A * B - 1)**2)
alpha = mass * (1 + 2 / kernel_p)
beta = -(1 + 2 * mass / kernel_p)
kappa = (A - B) / (A * B - 1)
assert s.factor(alpha / beta + kappa**2) == 0

f = X**2 * (X - 1)
g = X**2 * (kappa**2 * X - 1)
H = {
    j: s.factor(g * f.subs(X, A**j * X) - B**j * f * g.subs(X, A**j * X))
    for j in (-2, -1, 1, 2)
}
R = X**2 * (A * (A - B) * X + A * B - 1)
c1 = A**4 * (1 - B) / (A * B - 1)**2
c2 = A**4 * (1 - B**2) / (A * B - 1)**2
assert s.factor(H[1] - c1 * R * R.subs(X, X / A)) == 0
assert s.factor(H[2] - c2 * R**2) == 0
assert s.factor(H[2] * H[-1]**2 + H[-2] * H[1]**2) == 0

f_bare = 1 - X
g_bare = 1 + u * X
h = {
    j: g_bare * f_bare.subs(X, A**j * X) - B**j * f_bare * g_bare.subs(X, A**j * X)
    for j in (-2, -1, 1, 2)
}
obstruction = s.factor(h[2] * h[-1]**2 + h[-2] * h[1]**2)
expected = (
    X * (A - 1)**2 * (B - 1)**2 * (X - 1) * (u * X + 1) * (u * X**2 + 1)
    * ((A * B - 1)**2 * u + (A - B)**2) / (A**2 * B**2)
)
assert s.factor(obstruction - expected) == 0

print(json.dumps({
    'status': 'exact symbolic identities verified',
    'scope': 'nodal rational model; finite-nome theta identity is not proved',
    'mass_surface': str(mass),
    'kernel_p_plus': str(kernel_p),
    'interpolant_alpha_over_beta': str(s.factor(alpha / beta)),
    'nodal_f': str(f),
    'nodal_g': str(g),
    'wronskian_root_section': str(R),
    'wronskian_first_constant': str(c1),
    'wronskian_second_constant': str(c2),
    'universal_pencil_obstruction': str(obstruction),
    'mass_pencil_obstruction': '0',
    'sympy_version': s.__version__,
}, indent=2))
