"""Exact fixed-scalar-phase minimax witness; no samples or parameter search.

Run with uv run --with sympy python <path-to-this-file>.
"""

import json
from pathlib import Path

import sympy as sp


def fraction(value):
    value = sp.cancel(value)
    return {"numerator": int(sp.numer(value)), "denominator": int(sp.denom(value))}


t = sp.symbols("t", real=True)
a = sp.Rational(63, 65)
b = sp.Rational(16, 65)
zeta = a + sp.I * b
x = sp.expand(zeta**4)
D = a + b * t + sp.I * (b - a * t)
u = sp.I * t * sp.conjugate(D) / D
p = -zeta**2 * u
k = sp.Rational(1, 8)
lam = sp.Rational(4096, 4225)
U = (1 + t**2) / (1 - t**2)
V = 2 * t / (1 - t**2)
g = 2 * a**2 * b * U * (a * V - b)
f_minus = sp.cancel((x - 1) * (1 - u)**2 / (1 - p)**2)
positive_poly = 2048 + 12415 * t - 32 * t**2 - 4225 * t**3
tangent_remainder = (
    64 * (8 * t - 1)**2 * positive_poly
    / (17850625 * (1 - t**2)**2)
)

identity = {
    "scalar_modulus_one": sp.simplify(x * sp.conjugate(x) - 1) == 0,
    "flavor_modulus_t": sp.cancel(u * sp.conjugate(u) - t**2) == 0,
    "nome_modulus_t": sp.cancel(p * sp.conjugate(p) - t**2) == 0,
    "physical_balance": sp.cancel(p**2 - x * u**2) == 0,
    "complete_density_energy": sp.cancel((f_minus + sp.conjugate(f_minus)) / 8 - g) == 0,
    "global_tangent_remainder": sp.factor(g - lam * (t - k) - tangent_remainder) == 0,
    "strict_endpoint_p": sp.simplify(p.subs(t, 1) - 1) == 0,
    "strict_endpoint_p_derivative": sp.simplify(sp.diff(p, t).subs(t, 1) - 1 - sp.I) == 0,
    "strict_endpoint_numerator": (
        sp.simplify((x - 1) * (1 - u.subs(t, 1))**2 - 16 * sp.I * a**3 * b) == 0
    ),
}
assert all(identity.values())
assert 12415 - 32 - 4225 == 8158

target = {}
for name, H, gravity_upper, log_lower in [
    ("main", sp.Rational(1088, 3375), sp.Rational(352, 735), 1),
    ("smaller", sp.Rational(1035, 10648), sp.Rational(253, 1694), 2),
]:
    ratio = lam / H
    assert ratio > 3**log_lower
    lower = H * (1 + log_lower) - lam * k
    gap = lower - gravity_upper
    assert gap > sp.Rational(1, 50)
    target[name] = {
        "H": fraction(H),
        "lambda_over_H": fraction(ratio),
        "log_lower_using_e_less_than_3": log_lower,
        "barrier_rational_lower": fraction(lower),
        "gravity_rational_upper": fraction(gravity_upper),
        "gap_above_gravity_upper": fraction(gap),
        "gap_after_1_over_50": fraction(gap - sp.Rational(1, 50)),
    }

record = {
    "kind": "fixed_exact_symbolic_certificate",
    "scalar_real_part": fraction(sp.re(x)),
    "scalar_imaginary_part": fraction(sp.im(x)),
    "k": fraction(k),
    "lambda": fraction(lam),
    "lambda_times_k": fraction(lam * k),
    "identity": identity,
    "energy_factorization": str(sp.factor(g)),
    "tangent_remainder_factorization": str(sp.factor(tangent_remainder)),
    "positive_polynomial_lower": "2048 + 8158*t, for 0 <= t <= 1",
    "strict_endpoint_numerator_imaginary_part": fraction(16 * a**3 * b),
    "target": target,
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(record, indent=2) + "\n")
print(f"Exact certificate saved to {destination}")
print("All symbolic identities hold; both fixed-phase minimax gaps exceed 1/50.")
