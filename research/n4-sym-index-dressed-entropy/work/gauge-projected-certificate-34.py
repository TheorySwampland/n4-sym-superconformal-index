"""Interval certificate at fixed rational fugacity radii.

Run: uv run --with mpmath python <this-file>
"""

import json
from pathlib import Path

from mpmath import iv


iv.dps = 60
x = [iv.mpf(5) / 8, iv.mpf(7) / 20, iv.mpf(7) / 20]
p = iv.sqrt(x[0]) * x[1]


def letter(m):
    y = [v**m for v in x]
    u = p**m
    b = sum(y) / (1 - u)**2
    f = (y[0] * y[1] + y[0] * y[2] + y[1] * y[2]) / (1 - u)**2
    f += 2 * u / (1 - u)
    return b + (1 if m % 2 else -1) * f, b + f


a = letter(1)[0]
s = letter(2)[0]
g3 = letter(3)[1]
assert g3.b < s.a
assert s.b < 1
assert a.a > 1
t = (a - s) / (1 - s)
gap = 1 / (2 * t * (1 + iv.sqrt(1 - 1 / t)))
rho = 1 - gap
pressure = (1 - s) * (t * rho**2 - iv.mpf(1) / 4 + iv.log(2 * gap) / 2)
cost = 4 * iv.log(iv.mpf(8) / 5) + 6 * iv.log(iv.mpf(20) / 7)
upper = cost + pressure
assert upper.a > iv.mpf("10.9589")
assert upper.b < iv.mpf("10.959")
record = {"x": ["5/8", "7/20", "7/20"], "p=q": "(7/20)*sqrt(5/8)",
          "alpha": [4, 3, 3, 0], "a1": str(a), "s=a2": str(s), "absolute_letter_at_3": str(g3),
          "pressure_upper": str(pressure), "coefficient_rate_upper": str(upper),
          "certified_rounded_upper": "10.959", "decimal_precision": iv.dps}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(record, indent=2) + "\n")
print(json.dumps(record, indent=2))
