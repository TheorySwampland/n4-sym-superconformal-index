"""Reproduce the exact rational cutoff certificate and illustrative constants."""
from fractions import Fraction
import cmath
import math

for cutoff in (15, 16, 20):
    tail = Fraction(19200, 121 * 2**cutoff * (cutoff + 1))
    rate = Fraction(3360, 121) + Fraction(1, 10) - Fraction(1, 100) / tail
    print(f"M={cutoff}: tail bound={tail}; rate bound={rate} = {float(rate):.12f}")

beta = math.pi / math.sqrt(15)
gamma = math.pi / 5
p = cmath.exp(-beta - 1j * gamma)
q = cmath.exp(2j * gamma)
v = p * cmath.exp(4j * gamma)
simple, real_part = 0.0, 0.0
for m in range(1, 81):
    a = 1 - (1 - v**m)**2 / (1 - p**m)**2
    c = (1 - q**m) * a / m
    simple += abs(c)
    real_part += (abs(c) + c.real) / 2
print(f"Illustrative delta=0 simple pressure bound: {simple:.15f}")
print(f"Illustrative delta=0 real-part pressure bound: {real_part:.15f}")
