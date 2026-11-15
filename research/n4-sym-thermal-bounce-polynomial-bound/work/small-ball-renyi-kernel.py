# /// script
# dependencies = ["mpmath>=1.3", "sympy>=1.13"]
# ///
"""Check the dimension-four midpoint sandwiched Hessian coefficient."""

import mpmath as mp
import sympy as sp

q = sp.symbols("q", positive=True)
gamma = (q - 1) / q
bose_sum = (
    (q**8 - 1) / 480
    + (q**6 - 1) / 36
    + sp.Rational(49, 240) * (q**4 - 1)
    + sp.Rational(3, 2) * (q**2 - 1)
)
four = q * (q + 1) * (3 * q**6 + 43 * q**4 + 337 * q**2 + 2497) / 5760
escort = q**3 * (q**6 + 10 * q**4 + 49 * q**2 + 180) / 240
assert sp.cancel(bose_sum / (4 * gamma) - four) == 0
assert sp.expand(four + q * (q - 1) * sp.diff(four, q) - escort) == 0
assert four.subs(q, 1) == escort.subs(q, 1) == 1
assert four.subs(q, 2) == sp.Rational(315, 64)
assert escort.subs(q, 2) == 20
print("F4(q) =", sp.factor(four))
print("E4(q) =", sp.factor(escort))

mp.mp.dps = 50
for order in [mp.mpf(1), mp.mpf("1.2"), mp.mpf(2)]:
    def integrand(u):
        if not u:
            multiplier = order
        elif order == 1:
            multiplier = mp.pi * u / mp.sinh(mp.pi * u)
        else:
            g = (order - 1) / order
            multiplier = mp.sinh(mp.pi * g * u) / (g * mp.sinh(mp.pi * u / order))
        return abs(mp.gamma(4 + 1j * u))**2 * multiplier

    integral = mp.quad(integrand, [0, 1, 4, 12, mp.inf]) / (mp.pi * mp.gamma(8))
    polynomial = (
        order * (order + 1)
        * (3 * order**6 + 43 * order**4 + 337 * order**2 + 2497)
        / (5760 * 630)
    )
    discrepancy = abs(integral - polynomial)
    assert discrepancy < mp.mpf("1e-40")
    print("q =", order, "normalized Hessian =", mp.nstr(integral, 24),
          "difference =", mp.nstr(discrepancy, 4))
