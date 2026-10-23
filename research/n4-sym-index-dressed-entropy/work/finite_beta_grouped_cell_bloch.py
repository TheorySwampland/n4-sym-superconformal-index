# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0", "mpmath==1.3.0"]
# ///
"""Exact Bloch algebra and interval inverse bound for the grouped cell."""

import json
from pathlib import Path

import mpmath as mp
import sympy as sp
from flint import acb, arb, ctx


theta, x = sp.symbols("theta x", real=True)
root = [1 + 3 * sp.I, 1 - 3 * sp.I, -5 + 15 * sp.I, -5 - 15 * sp.I]
D = sp.zeros(4)
C = sp.zeros(4)
for i in range(4):
    for j in range(4):
        if i != j:
            D[i, j] = sp.simplify(-root[i] * root[j] / (2 * (root[i] - root[j]) ** 2))
            C[i, j] = sp.simplify(root[j] / (2 * (root[i] - root[j])))
    D[i, i] = -sum(D[i, j] for j in range(4) if i != j)

s = theta * (1 - theta)
M = D + theta * C - s * sp.eye(4) / 4
R = (81 * s**3 + 324 * s**2 + 540 * s + 400) / 20736
assert sp.factor(M.det() - s * R) == 0
char = (
    x**4
    + (s + sp.Rational(1, 2)) * x**3
    + (3 * s**2 / 8 + s / 2 + sp.Rational(35, 432)) * x**2
    + (s**3 / 16 + 5 * s**2 / 32 + 35 * s / 432 + sp.Rational(25, 1296)) * x
    + s * R
)
assert sp.factor((x * sp.eye(4) - M).det() - char) == 0
adj = M.adjugate().applyfunc(sp.expand)


def ball_rational(value):
    numerator, denominator = sp.fraction(value)
    return arb(int(numerator)) / int(denominator)


def coefficient(expression):
    return [ball_rational(v) for v in sp.Poly(expression, theta).all_coeffs()]


def evaluate(poly, value):
    result = arb(0)
    for c in poly:
        result = result * value + c
    return result


ctx.prec = 160
pi = arb.pi()
log_five = arb(5).log()
real = [[coefficient(sp.re(adj[i, j]).expand()) for j in range(4)] for i in range(4)]
imag = [[coefficient(sp.im(adj[i, j]).expand()) for j in range(4)] for i in range(4)]
cap = [[72, 29, 60, 29], [29, 72, 29, 60], [60, 29, 72, 29], [29, 60, 29, 72]]
color = [-1, -1, 1, 1]
subdivision = 4096
for cell in range(subdivision):
    t = arb(2 * cell + 1) / (2 * subdivision) + arb(0, 1) / (2 * subdivision)
    ss = t * (1 - t)
    denominator = ((81 * ss + 324) * ss + 540) * ss + 400
    denominator /= 20736
    assert denominator > 0
    for i in range(4):
        for j in range(4):
            aa = evaluate(real[i][j], t)
            bb = evaluate(imag[i][j], t)
            gauge = (log_five * t * (color[i] - color[j]) / 2).exp()
            bound = abs(acb(aa, bb)) * gauge / (pi**2 * denominator)
            assert bound < arb(cap[i][j]) / 1000, (cell, i, j, bound)

endpoint_norm = 3 * (arb(305).sqrt() + arb(257).sqrt() + 10) / (20 * pi**2)
assert endpoint_norm < arb(662) / 1000
c, c0 = arb(19) / 100, arb(662) / 1000
bare_bound = c / (4 * (1 - 4 * pi * c / 7)) * (
    pi**2 / 3 + arb(363) / 280
).sqrt() + c0 / (32 - 2 * pi * c0)
assert bare_bound < arb(18) / 100
rho = arb(5).root(8) / 400
source_bound = 2 * (
    8 * pi * arb(102) / 100 * rho / (1 - rho)
    + 8 * pi**2 * (arb(102) / 100 * arb(33) / 16 + arb(33) / 10)
    * rho / (1 - rho) ** 2
)
assert source_bound < arb(28) / 10
full_bound = bare_bound / (1 - bare_bound * source_bound)
assert full_bound < arb(36) / 100

# A separate high-precision finite-period identity checks the phase convention.
# The analytic formula and interval certificate above do not depend on this check.
mp.mp.dps = 60
a = 2 * mp.atan(3) / mp.pi
h = mp.log(5) / mp.pi
position = [a + 1j * h, -a + 1j * h, 2 - a - 1j * h, -(2 - a) - 1j * h]
K, mode = 3, 1
rank = 4 * K
t = mp.mpf(mode) / K
analytic = mp.matrix(4)
numeric_D = mp.matrix([[mp.mpc(str(sp.re(D[i, j])), str(sp.im(D[i, j]))) for j in range(4)] for i in range(4)])
numeric_C = mp.matrix([[mp.mpc(str(sp.re(C[i, j])), str(sp.im(C[i, j]))) for j in range(4)] for i in range(4)])
for i in range(4):
    for j in range(4):
        entry = numeric_D[i, j] + t * numeric_C[i, j]
        if i == j:
            entry -= t * (1 - t) / 4
        analytic[i, j] = mp.pi**2 * mp.exp(2j * mp.pi * t * (position[i] - position[j]) / 4) * entry
direct = mp.matrix(4)
for i in range(4):
    for j in range(4):
        for cell in range(K):
            if i == j and cell == 0:
                continue
            weight = 2 * mp.pi**2 / rank**2 / mp.sin(
                mp.pi * (position[i] - position[j] - 4 * cell) / rank
            ) ** 2
            direct[i, j] += weight * mp.exp(2j * mp.pi * mode * cell / K)
            direct[i, i] -= weight
residual = max(abs(direct[i, j] - analytic[i, j]) for i in range(4) for j in range(4))
assert residual < mp.mpf("1e-50")

result = {
    "scope": "Repeated grouped cell; full physical Jacobian at a specified lifted pattern, not a stationary-point theorem.",
    "symbol_determinant": str(sp.factor(s * R)),
    "interval_subdivision": subdivision,
    "scaled_inverse_entry_cap": [[v / 1000 for v in row] for row in cap],
    "scaled_inverse_row_cap": "0.19",
    "zero_bloch_inverse_norm": str(endpoint_norm),
    "bare_gaussian_physical_inverse_bound_N_ge_32": str(bare_bound),
    "complete_modular_source_norm_bound": str(source_bound),
    "full_physical_inverse_bound_N_ge_32": str(full_bound),
    "finite_period_phase_check": {"cell_count": K, "mode": mode, "residual": mp.nstr(residual, 10)},
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
