"""Exact rational certificate for the complete two-radius coefficient bound."""

from fractions import Fraction as F
from math import comb, factorial


def add(p, q):
    out = [F(0)] * max(len(p), len(q))
    for k, c in enumerate(p):
        out[k] += c
    for k, c in enumerate(q):
        out[k] += c
    return out


def scale(p, c):
    return [c * a for a in p]


def mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def bernstein_on(p, lo, hi):
    n = len(p) - 1
    power = [
        sum(p[k] * comb(k, j) * lo ** (k - j) * (hi - lo) ** j
            for k in range(j, n + 1))
        for j in range(n + 1)
    ]
    return [
        sum(power[j] * F(comb(i, j), comb(n, j)) for j in range(i + 1))
        for i in range(n + 1)
    ]


def tail(t):
    return 8 * (1 + t**6) * t**6 / (3 * (1 - t**2) * (1 - t**6) ** 2)


a = F(23, 17)
B = F(311, 1000)
B2 = F(97, 1000)
h = F(12, 125)
C = F(3, 25)
y = [F(0), F(1)]
q = [F(1), F(-4), F(4)]

assert F(14724, 152881) < B * B
assert F(14724, 152881) < B2
assert F(14562, 152881) < h
assert F(17, 23) ** 2 > B2
assert (4 * B - a * h) / 15 - 2 * B * B2 == F(355483, 25500000)
assert 2 * B2 * F(3, 5) < C
assert C - 2 * a * B * h - h * h / 4 == F(9804, 265625)

D = add(scale(y, 2 * (a * a - B2)), scale(q, 4))
L = add(scale(y, 2 * a * B), scale(q, h))
P = add(scale(D, C), scale(mul(L, L), F(-1)))
expected = [34014144, -115008828, 118268831, -25387392, -10653696]
assert P == [F(c, 72250000) for c in expected]

common_denominator = 270937500000
expected_bernstein = [
    [2704615074, 884101167, 302575811, 577867038, 1263880704],
    [1263880704, 1949894370, 3046630475, 4107994875, 4623971250],
]
for (lo, hi), expected_row in zip(
    [(F(3, 5), F(4, 5)), (F(4, 5), F(1))], expected_bernstein
):
    coeff = bernstein_on(P, lo, hi)
    assert coeff == [F(c, common_denominator) for c in expected_row]
    assert all(c > 0 for c in coeff)

for yy in (F(3, 5), F(1)):
    assert C * (2 * (a * a - B2) * yy + 4) - (2 * a * B * yy + h) ** 2 > 0

low_head = F(91, 432)
assert F(17, 40) ** 2 > F(13, 72)
assert 2 * F(3, 2) * F(17, 40) * F(17, 96) * F(7, 12) + F(17, 96) ** 2 / 4 < low_head
assert tail(F(1, 5)) < F(1, 5000)
assert tail(F(3, 20)) < F(1, 30000)

for beta, target in ((F(161, 100), F(5)), (F(949, 500), F(20, 3))):
    assert sum(beta**k / factorial(k) for k in range(15)) > target

H = F(1088, 3375)
rows = [
    (F(161, 100), low_head + F(1, 5000)),
    (F(949, 500), C + F(1, 30000)),
]
local = [raw + H * beta for beta, raw in rows]
gaussian = [raw + H * beta + 3 * beta * beta / 16384 for beta, raw in rows]
assert max(local) == F(4940273, 6750000) < F(183, 250)
assert max(gaussian) == F(81014381513, 110592000000) < F(733, 1000)

print("PASS: all exact head, tail, Bernstein, logarithm, and complete-charge certificates.")
print("Local cap:", max(local))
print("Gaussian cap for kappa >= 4096:", max(gaussian))
