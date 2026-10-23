"""Rational certificate for the complete pure-vector-normalized source.

Run with uv run python <this-file>.  Every assertion uses Fraction arithmetic;
decimal intervals in the output are outward-rounded summaries only.
"""

from fractions import Fraction as F
from math import factorial
import json


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = F(lo)
        self.hi = F(lo if hi is None else hi)

    def __add__(self, other):
        other = as_interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -as_interval(other)

    def __rsub__(self, other):
        return as_interval(other) - self

    def __mul__(self, other):
        other = as_interval(other)
        products = [a * b for a in (self.lo, self.hi)
                    for b in (other.lo, other.hi)]
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_interval(other)
        assert other.lo * other.hi > 0
        return self * Interval(1 / other.hi, 1 / other.lo)

    def __rtruediv__(self, other):
        return as_interval(other) / self

    def __pow__(self, exponent):
        assert exponent >= 0
        if exponent == 0:
            return Interval(1)
        if self.lo >= 0:
            return Interval(self.lo ** exponent, self.hi ** exponent)
        if self.hi <= 0:
            return (-self) ** exponent * (-1 if exponent % 2 else 1)
        if exponent % 2:
            return Interval(self.lo ** exponent, self.hi ** exponent)
        return Interval(0, max(abs(self.lo), abs(self.hi)) ** exponent)


def as_interval(value):
    return value if isinstance(value, Interval) else Interval(value)


def exp_minus(x, order=110):
    x = F(x)
    assert x >= 0
    total = sum((-x) ** k / factorial(k) for k in range(order + 1))
    # Taylor remainder: exp(-xi) <= 1 for 0 <= xi <= x.
    error = x ** (order + 1) / factorial(order + 1)
    return Interval(total - error, total + error)


def atan_reciprocal(n, terms=65):
    z = F(1, n)
    total = sum((-1) ** k * z ** (2 * k + 1) / (2 * k + 1)
                for k in range(terms))
    next_term = (-1) ** terms * z ** (2 * terms + 1) / (2 * terms + 1)
    return Interval(min(total, total + next_term), max(total, total + next_term))


def rounded(interval, digits=24):
    scale = 10 ** digits
    lo = interval.lo.numerator * scale // interval.lo.denominator
    hi = -((-interval.hi.numerator * scale) // interval.hi.denominator)
    return Interval(F(lo, scale), F(hi, scale))


def trig(interval, sine=False, terms=32):
    midpoint = (interval.lo + interval.hi) / 2
    radius = (interval.hi - interval.lo) / 2
    if sine:
        total = sum((-1) ** k * midpoint ** (2 * k + 1) / factorial(2 * k + 1)
                    for k in range(terms))
        error = abs(midpoint) ** (2 * terms + 1) / factorial(2 * terms + 1)
    else:
        total = sum((-1) ** k * midpoint ** (2 * k) / factorial(2 * k)
                    for k in range(terms))
        error = abs(midpoint) ** (2 * terms) / factorial(2 * terms)
    # Both sine and cosine are 1-Lipschitz on the real axis.
    return Interval(total - error - radius, total + error + radius)


def decimal_bounds(interval, digits=18):
    value = rounded(interval, digits)
    scale = 10 ** digits
    def fmt(x):
        integer = x.numerator * scale // x.denominator
        sign = "-" if integer < 0 else ""
        integer = abs(integer)
        return f"{sign}{integer // scale}.{integer % scale:0{digits}d}"
    return [fmt(value.lo), fmt(value.hi)]


pi = rounded(16 * atan_reciprocal(5) - 4 * atan_reciprocal(239), 65)
angle = F(23, 51) * pi
cosine, sine = trig(angle), trig(angle, sine=True)


def values(theta):
    theta = F(theta)
    r = exp_minus(theta)
    p_abs = exp_minus(3 * theta / 51)
    q_abs = exp_minus(150 * theta / 51)
    return r, p_abs, q_abs


def h1_square(theta):
    r, p_abs, q_abs = values(theta)
    real = 3 * r ** 2 - q_abs * cosine
    imag = 3 * r - r ** 3 + q_abs * sine
    return (real ** 2 + imag ** 2) / (1 - 2 * q_abs * cosine + q_abs ** 2)


threshold = F(49, 40)
r, p_abs, q_abs = values(threshold)
right = 1 - q_abs * (2 + p_abs)
assert right.lo > 0
margin = right ** 2 - 9 * r ** 2 * (1 + r ** 2)
assert margin.lo > 0  # Coarse B_1 < 1 without square roots.
b2 = (3 * r ** 2 + 3 * r ** 4 + q_abs ** 2 * (1 + p_abs ** 2)) / (1 - q_abs ** 2)
assert b2.hi < F(283, 1000)

output = {
    "threshold": "49/40",
    "threshold_first_mode_squared_margin": decimal_bounds(margin),
    "threshold_all_mode_from_two_upper": decimal_bounds(b2),
    "point": [],
}

assert (1 / exp_minus(F(18, 25))).hi < F(21, 10)

for theta, rho, h_upper, constant in [
    (F(13, 10), F(7, 6), F(851, 1000), 300),
    (F(2), F(12, 5), F(411, 1000), 160),
]:
    r, p_abs, q_abs = values(theta)
    square = h1_square(theta)
    assert square.hi < h_upper ** 2
    assert rho * h_upper < 1
    radii = [rho * r, rho * r ** 2, rho * q_abs, rho * q_abs * p_abs]
    assert all(z.hi < 1 for z in radii)
    a2 = sum(c * z ** 2 for c, z in zip([3, 3, 1, 1], radii)) / (1 - q_abs ** 2)
    mass = sum(c * z ** 2 / (1 - z)
               for c, z in zip([3, 3, 1, 1], radii)) / (1 - q_abs ** 2)
    assert a2.hi < F(1, 3)
    assert mass.hi < F(12, 25)
    constant_upper = F(21, 10) / (1 - rho * h_upper)
    assert constant_upper < constant
    output["point"].append({
        "theta": str(theta),
        "rho": str(rho),
        "h1_square": decimal_bounds(square),
        "h1_upper": str(h_upper),
        "weighted_mode_two_bound": decimal_bounds(a2),
        "weighted_tail_mass_bound": decimal_bounds(mass),
        "weighted_trace_norm_upper": constant,
    })

print(json.dumps(output, indent=2))
