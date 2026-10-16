"""Interval certificate for the explicit fifth-root Haar-energy witness.

Run with: uv run --with mpmath python <path-to-this-file>
"""

from mpmath import iv


iv.dps = 50
radius = iv.exp(-iv.pi / iv.sqrt(15))
scalar = iv.exp(-2j * iv.pi / 5)
derivative = radius * iv.exp(1j * iv.pi / 5)
electric = radius * iv.exp(-3j * iv.pi / 5)

energy = iv.mpf(0)
moments_squared = ((1, iv.mpf(9) / 16), (2, iv.mpf(9) / 100), (3, iv.mpf(1) / 400))
for mode, moment_squared in moments_squared:
    letter = 1 - (1 - scalar**mode) * (1 - electric**mode) ** 2 / (1 - derivative**mode) ** 2
    coefficient = letter.real - 1
    energy += coefficient * moment_squared / mode
    print(f"e_{mode} = {coefficient}")

action = iv.pi * iv.sqrt(15) / 10
gap = energy - action
assert energy.a > iv.mpf("1.42657067370515")
assert energy.b < iv.mpf("1.42657067370517")
assert gap.a > iv.mpf("0.20983707091306")
print(f"energy = {energy}")
print(f"formal_action = {action}")
print(f"gap = {gap}")
