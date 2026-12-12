"""Exact algebra for the four-point evaluation and the gravity benchmark.

Run with uv run --no-project --with sympy==1.14.0 python work/check_kernel.py.
The contour argument and the spectral inequalities are separate from this check.
"""
from sympy import Rational as Q, cancel, diff, expand, factor, factorial, log, symbols

x, t, p, q, b, g, Lx, Lo = symbols("x t p q b g Lx Lo")
u = x * (1 - x)
d = 1 - u
I = d**3 / u**2
P = -u * d
A = u * (2 + u) * (1 - 2 * x) / 2
h = lambda z: z * (z + Q(7, 2))


def c(f):
    return f.subs(x, 1 - x)


def translation(f):
    return (1 - x) ** 6 * f.subs(x, -x / (1 - x))


def zero(f):
    assert cancel(f) == 0


for f in (P, P * h(-1 / u)):
    zero(c(f) - f)
    zero(f + translation(f) + c(translation(f)))
zero(c(A) + A)
zero(translation(A) + A)
zero(c(I) - I)
zero(I.subs(x, -x / (1 - x)) - I)
zero(A / diff(I, x) + u**4 / (2 * d**2))

p0, q0, D = (1 - x) ** 2 / x, x**2 / (1 - x), 1 / u
zero(p0 + q0 - (D - 3))
zero(p0 * q0 - 1 / D)
zero((1 + t) ** 3 - t * I - (t - p0) * (t - q0) * (t + D))


def line(v, p, q, fp, fq):
    return fp + (fq - fp) * (h(v) - h(p)) / (h(q) - h(p))


def J(v):
    return v / (v + b)


residual = J(t) - line(t, p, q, J(p), J(q))
zero(
    residual
    + b * (t - p) * (t - q) * (t + b + p + q + Q(7, 2))
    / ((p + b) * (q + b) * (t + b) * (p + q + Q(7, 2)))
)
H1 = -(2 * p0 - 1) * (1 + x) * Lx / (2 * (1 + p0) * (1 - x))
H2 = -(2 * q0 - 1) * (2 - x) * Lo / (2 * (1 + q0) * x)
lower = -4 * D**2 * (D - 1) ** 2 * (1 + line(0, p0, q0, H1, H2)) / 35

# Scalar box with z=x+sqrt(g), zbar=x-sqrt(g). Only orders 0 through 3
# affect the diagonal after differentiating three times in U,V.
U, V = x**2 - g, (1 - x) ** 2 - g
box = sum(
    g**k
    * (
        2 * diff(-log(1 - x) / x, x, 2 * k) / factorial(2 * k + 1)
        - 2 * log(x) / ((2 * k + 1) * (1 - x) ** (2 * k + 1))
        + sum(
            1 / (j * x ** (2 * j) * (2 * (k - j) + 1) * (1 - x) ** (2 * (k - j) + 1))
            for j in range(1, k + 1)
        )
    )
    for k in range(4)
)


def du(f):
    return diff(f, x) / 2 + (x - 1) * diff(f, g)


def dv(f):
    return -diff(f, x) / 2 - x * diff(f, g)


gravity = -du(dv(box + U * du(box) + V * dv(box))).subs(g, 0)
gravity = expand(gravity.subs({log(x): Lx, log(1 - x): Lo}))
explicit = (
    -4 * d**2 / (35 * u**4)
    + 2 * (2 * x**2 - 7 * x + 7) * Lx / (35 * (x - 1) ** 5)
    - 2 * (2 * x**2 + 3 * x + 2) * Lo / (35 * x**5)
)
zero(explicit - lower)
for coef in (1, Lx, Lo):
    def log_coefficient(f):
        return f.subs({Lx: 0, Lo: 0}) if coef == 1 else f.coeff(coef)
    zero(log_coefficient(explicit) - factor(log_coefficient(gravity)))
print("Crossing, residues, interpolation and diagonal gravity identities passed.")
