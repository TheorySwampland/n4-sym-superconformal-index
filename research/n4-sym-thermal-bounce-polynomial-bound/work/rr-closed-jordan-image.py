"""Exact graded check of the new closed Ramond zero-mode/Jordan formulas."""

# /// script
# dependencies = ["sympy"]
# ///

from collections import defaultdict

import sympy as s

ell, a, b, d = s.symbols("ell a b d")


def clean(v):
    return {key: s.expand(value) for key, value in v.items() if s.expand(value) != 0}


def add(*vectors):
    out = defaultdict(lambda: s.S.Zero)
    for v in vectors:
        for key, value in v.items():
            out[key] += value
    return clean(out)


def scale(f, v):
    return clean({key: f * value for key, value in v.items()})


# A chiral basis is (matter branch u/v, c0 occupation, gamma0 power).
# u has odd parity; v=c1|-1/2>B has even parity. Gamma is even.
def parity(key):
    branch, c, _ = key
    return (int(branch == "u") + c) % 2


def q_chiral(key):
    branch, c, n = key
    opposite = "v" if branch == "u" else "u"
    g = ell / 2 if branch == "u" else s.Rational(1, 2)
    if c == 0:
        return {(branch, 1, n): ell, (opposite, 0, n + 1): g}
    return {(branch, 0, n + 2): -s.Rational(1, 4), (opposite, 1, n + 1): -g}


def q_closed(vector):
    out = defaultdict(lambda: s.S.Zero)
    for (left, right), coefficient in vector.items():
        for left_image, value in q_chiral(left).items():
            out[(left_image, right)] += coefficient * value
        for right_image, value in q_chiral(right).items():
            out[(left, right_image)] += coefficient * (-1) ** parity(left) * value
    return clean(out)


u = ("u", 0, 0)
cu = ("u", 1, 0)
chi = ("v", 0, 1)
U = {(u, u): s.S.One}
C = {(cu, u): s.S.One, (u, cu): -s.S.One}
GammaL = {(chi, u): s.S.One}
GammaR = {(u, chi): -s.S.One}
J = add(C, scale(s.Rational(1, 2), GammaL), scale(s.Rational(1, 2), GammaR))

assert q_closed(U) == scale(ell, J)
assert q_closed(J) == {}
assert q_closed(q_closed(U)) == {}
print("closed Q U = ell [C + Gamma_L/2 + Gamma_R/2], including right tensor minus: PASS")
print("closed Q J = 0 and Q^2 U = 0 with -b0 gamma0^2/4 retained: PASS")

arbitrary_source = add(scale(a, C), scale(b, GammaL), scale(d, GammaR))
on_shell = {key: value.subs(ell, 0) for key, value in q_closed(arbitrary_source).items()}
on_shell = clean(on_shell)
expected = {
    (("u", 0, 2), u): -a / 4 + b / 2,
    (u, ("u", 0, 2)): -a / 4 + d / 2,
}
assert on_shell == clean(expected)
assert s.solve(list(on_shell.values()), [b, d]) == {b: a / 2, d: a / 2}
print("on-shell constrained-block closure fixes both gamma coefficients to a/2: PASS")

# Generic parameter Taylor series: ell = mu ell1 + mu^2 ell2;
# J = J0 + mu (directional J0 + amplitude J1) + O(mu^2).
mu, ell1, ell2, J0, DJ0, J1, J2 = s.symbols("mu ell1 ell2 J0 DJ0 J1 J2")
series = s.expand((mu * ell1 + mu**2 * ell2) * (J0 + mu * (DJ0 + J1) + mu**2 * J2))
assert series.coeff(mu, 1) == ell1 * J0
assert s.expand(series.coeff(mu, 2) - ell2 * J0 - ell1 * (DJ0 + J1)) == 0
print("second-order image = ell2 J0 + ell1 (D_a J0 + J1): PASS")
print("scope: exact zero-mode/Taylor dictionary; actual projected SFT source remains to be evaluated")
