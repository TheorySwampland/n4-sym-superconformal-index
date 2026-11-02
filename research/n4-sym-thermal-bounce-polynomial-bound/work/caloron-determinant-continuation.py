"""Reproduce the new determinant reduction and evaluate its saddle factor.

The complex numerical integral is illustrative, not an interval certificate.
Run with uv run --with mpmath --with sympy <this-file>.
"""

import argparse

import mpmath as mp
import sympy as sp


def check_kernel():
    u = sp.symbols("u", positive=True)
    np = (sp.coth(u) - 1 / u) ** 2 - 1
    na = sp.cosh(u) / sp.sinh(u) ** 2 + 1 / u**2 - 2 / (u * sp.sinh(u))
    expected = 1 / (sp.cosh(u) + 1) + 2 * sp.tanh(u / 2) / u
    assert sp.simplify(sp.expand_trig((na - np - expected).rewrite(sp.exp))) == 0
    b = sp.symbols("b", real=True)
    i1 = 1 / sp.sqrt(b**2 - 1)
    i4 = -sp.diff(i1, b, 3) / 6
    assert sp.simplify(i4 - b * (2 * b**2 + 3) / (2 * (b**2 - 1) ** sp.Rational(7, 2))) == 0


def radial_kernel(u, y):
    if u == 0:
        return mp.mpc(0)
    sinh = mp.sinh(u)
    cosh = mp.cosh(u)
    h = mp.coth(u) - 1 / u
    amplitude = 2 * sinh / u
    d = y * amplitude
    b = cosh + d
    root = mp.sqrt(b - 1) * mp.sqrt(b + 1)
    i1 = 1 / root
    i2 = b / root**3
    i3 = (2 * b**2 + 1) / (2 * root**5)
    i4 = b * (2 * b**2 + 3) / (2 * root**7)
    angular = (h**2 - 1) * d**4 * i4 + amplitude * (
        1 / sinh - i1 - d * i2 - d**2 * i3 - d**3 * i4
    )
    difference = 1 / (cosh + 1) + 2 * mp.tanh(u / 2) / u
    return u**2 * difference * angular / 2


def leading_tail(cutoff, y):
    x = 2 * y / (cutoff + 2 * y)
    return -mp.log(1 - x) - x - x**2 / 2 - x**3 / 3


def limiting_kernel(u):
    difference = 1 / (mp.cosh(u) + 1) + 2 * mp.tanh(u / 2) / u
    averaged_k = 1 / u**2 + 1 / mp.sinh(u)**2 + 2 * (1 - mp.coth(u)) / u
    return u**2 * difference * averaged_k / 2


def asymptotic():
    mp.mp.dps = 60
    constant = (
        mp.quad(limiting_kernel, [mp.mpf('1e-20'), 1])
        + mp.quad(lambda u: limiting_kernel(u) - 1 / u, [1, 3, 8, 20, 60, 120])
        + mp.log(2) - mp.mpf(11) / 6
    )
    print('Large-size constant:', mp.nstr(constant, 35))
    print('Determinant prefactor:', mp.nstr(mp.exp(4 * constant), 35))
    for y in (10, 100, 1000):
        value = mp.quad(lambda u: radial_kernel(u, y), [mp.mpf('1e-20'), 1, 3, 8, 20, 60])
        value += leading_tail(60, y)
        print(f'y={y}: Delta B - log(y) = {mp.nstr(value - mp.log(y), 25)}')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--asymptotic', action='store_true')
    args = parser.parse_args()
    if args.asymptotic:
        asymptotic()
        return
    check_kernel()
    print("Exact kernel and angular-integral identities passed.")
    mp.mp.dps = 60
    y = (-1 + 1j * mp.sinh(mp.pi / 2)) / 2
    for cutoff in (20, 40, 60):
        integral = mp.quad(lambda u: radial_kernel(u, y), [mp.mpf("1e-20"), 1, 3, 8, cutoff])
        value = integral + leading_tail(cutoff, y)
        print(f"U={cutoff}: Delta B = {mp.nstr(value, 30)}")
        print(f"       exp(4 Delta B) = {mp.nstr(mp.exp(4 * value), 30)}")


if __name__ == "__main__":
    main()
