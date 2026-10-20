#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint>=0.8"]
# ///
"""Certify the local field enhancement in finite-beta-descendant-contact.md.

This verifies a compact parameter enclosure, not a finite-rank pressure.
"""

from flint import acb, arb, ctx


ctx.dps = 80
pi = arb.pi()
beta = pi / arb(15).sqrt()
zeta = acb(0, 2 * pi / 5).exp()
p = (-beta - acb(0, pi / 5)).exp()


def field_and_charge(delta):
    t = zeta * (-delta).exp()
    v = p * zeta**2 * (delta / 2).exp()
    g1 = (1 - t) * (2 * (v - p) + p**2 - v**2) / (1 - p)**2
    charge = 2 * acb((beta + delta) / 2, -pi / 10).cosh()
    return g1.sqrt(), charge


center_field, center_charge = field_and_charge(arb(0))
center_gain = 2 * (
    center_field.real * (center_charge.real - 2)
    - center_field.imag * center_charge.imag
)
field, charge = field_and_charge(arb("0.005", "0.005"))
gain = 2 * (field.real * (charge.real - 2) - field.imag * charge.imag)

assert field.real > arb("1.87")
assert field.imag > arb("0.32")
assert abs((field * charge).arg()) < arb("0.1")
assert gain > arb("0.39")
assert beta / 100 < arb("0.01")

print("PASS: delta=0 field:", center_field)
print("PASS: delta=0 fused charge:", center_charge)
print("PASS: delta=0 exponent gain:", center_gain)
print("PASS: uniform exponent gain on delta in [0,0.01]:")
print("lower bound:", gain.lower())
print("upper bound:", gain.upper())
print("PASS: |arg(c*lambda)| < 0.1 and gain > 0.39.")
print("For c_y=sqrt(y)*c, the gain is multiplied by sqrt(y).")
print("This checks the local contact test, not the full rank-N index.")
