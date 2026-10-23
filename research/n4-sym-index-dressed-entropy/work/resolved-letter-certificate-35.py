"""Certify the charge-preserving Koszul upper bound at one fixed point.

Run: uv run --with mpmath python <this-file>
"""

import json
from pathlib import Path

from mpmath import iv


iv.dps = 60
x = [iv.mpf(5) / 8, iv.mpf(7) / 20, iv.mpf(7) / 20]
p = x[1] * iv.sqrt(x[0])


def letter(m):
    y = [v**m for v in x]
    u = p**m
    b = sum(y) / (1 - u)**2
    f = (y[0] * y[1] + y[0] * y[2] + y[1] * y[2]) / (1 - u)**2
    f += 2 * u / (1 - u)
    return b + (1 if m % 2 else -1) * f, b + f


selected = (x[0] * x[1] + p * x[0] * x[2] + p**2 * x[1] * x[2]) / ((1 - p**4) * (1 - p**2))
old_a1 = letter(1)[0]
new_a1 = old_a1 - 2 * selected
s = letter(2)[0]
g3 = letter(3)[1]
assert g3.b < s.a
assert s.b < 1
assert new_a1.a > 1


def pressure(a):
    t = (a - s) / (1 - s)
    gap = 1 / (2 * t * (1 + iv.sqrt(1 - 1 / t)))
    rho = 1 - gap
    return (1 - s) * (t * rho**2 - iv.mpf(1) / 4 + iv.log(2 * gap) / 2)


cost = 4 * iv.log(iv.mpf(8) / 5) + 6 * iv.log(iv.mpf(20) / 7)
new_upper = cost + pressure(new_a1)
old_upper = cost + pressure(old_a1)
gain = old_upper - new_upper
gravity = iv.pi * iv.sqrt(15) / 2
assert new_upper.b < iv.mpf("10.380")
assert new_upper.a > iv.mpf("10.379")
assert gain.a > iv.mpf("0.5797")
assert gravity.b < new_upper.a
record = {"alpha": [4, 3, 3, 0], "x": ["5/8", "7/20", "7/20"],
          "p=q": "(7/20)*sqrt(5/8)", "selected_letter_D1": str(selected),
          "resolved_a1": str(new_a1), "stable_tail_s": str(s),
          "old_upper": str(old_upper), "resolved_upper": str(new_upper),
          "certified_gain": str(gain), "gravitational_entropy": str(gravity),
          "rounded_upper": "10.380", "decimal_precision": iv.dps}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps(record, indent=2))
