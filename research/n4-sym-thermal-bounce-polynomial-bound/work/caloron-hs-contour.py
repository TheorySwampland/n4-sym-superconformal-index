"""Certified dominance check for the explicit HS-denominator contour model.

Run: UV_CACHE_DIR=/tmp/n4-caloron-uv-cache uv run --with python-flint python <this-file>
The analytic estimate on 0 <= v <= 1/100 is in caloron-hs-contour.md.
"""

from fractions import Fraction

from flint import acb, arb, ctx


ctx.prec = 128
pi = arb.pi()
size = (pi / 2).sinh()
c = acb(0, size)
endpoint = acb(1, 1) * pi / 2


def rational(value):
    return arb(value.numerator) / value.denominator


def gap(left, right):
    """Enclose Re h(0) - Re h(v) throughout a rational interval."""
    midpoint = rational((left + right) / 2)
    radius = rational((right - left) / 2)
    v = arb(midpoint, radius)
    a = endpoint * v
    g = 1 + a * (c - a.cosh()) / a.sinh()
    return 2 * (size / abs(g)).log() + 2 * g.real


pending = [(Fraction(1, 100), Fraction(1), 0)]
accepted = 0
max_depth = 0
smallest_lower = arb(100)
while pending:
    left, right, depth = pending.pop()
    enclosure = gap(left, right)
    if enclosure > 0:
        accepted += 1
        max_depth = max(max_depth, depth)
        lower = enclosure.lower()
        if lower < smallest_lower:
            smallest_lower = lower
        continue
    if depth >= 30:
        raise RuntimeError(f"Uncertified interval: {left}, {right}: {enclosure}")
    middle = (left + right) / 2
    pending.extend(((left, middle, depth + 1), (middle, right, depth + 1)))

print(f"Certified Re h(v) < Re h(0) on [1/100, 1]: {accepted} intervals")
print(f"Maximum subdivision depth: {max_depth}")
print(f"Smallest certified interval gap lower bound: {smallest_lower}")
print(f"Endpoint exponential rate: {2 + 2 * size.log()}")
