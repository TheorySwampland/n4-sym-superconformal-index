# /// script
# dependencies = ["sympy"]
# ///
"""Exact cylinder stress generating identity used in static-stress-source.md."""

import sympy as s

q, u = s.symbols("q u")
denominator = 1 - 2 * q * u + q**2
cylinder = (
    q**4 * (2 * q - (1 + q**2) * u) ** 2 / denominator**6
    - q**4 / (4 * denominator**4)
)
generated = 1 / denominator
for shift in (-1, 0, 1, 2, 3):
    generated = s.factor(q * s.diff(generated, q) + shift * generated)
generated *= q**2 / (480 * (1 - q**2))
residual = s.factor(cylinder - generated)
assert residual == 0
print("Exact Gegenbauer generating identity:", residual)

l = s.symbols("l", integer=True, nonnegative=True)
eigenvalue = l * (l + 2)
weight = s.factor((l - 1) * l * (l + 1) * (l + 2) * (l + 3) / 480)
convolution = s.factor(2 * s.pi**2 * weight / (l + 1))
expected = s.pi**2 * eigenvalue * (eigenvalue - 3) / 240
assert s.factor(convolution - expected) == 0
print("Convolution coefficient / C_T:", convolution)
print("l=0 and l=1 vacuum weights vanish; l>=2 weights are positive.")
