"""Exact elementary source-action barrier for the fixed target average.

This is one rational interval certificate, not a parameter scan.  The only
transcendental input is the classical bound 3.14159 < pi < 3.14160.
"""

from fractions import Fraction as F


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[1], a[1] - b[0]


def mul(a, b):
    values = [x * y for x in a for y in b]
    return min(values), max(values)


def div(a, b):
    assert b[0] > 0
    return mul(a, (1 / b[1], 1 / b[0]))


def scalar(x):
    return F(x), F(x)


def sin_lower(x):
    return x - x**3 / 6 + x**5 / 120 - x**7 / 5040


def sin_upper(x):
    return x - x**3 / 6 + x**5 / 120


pi_interval = F(314159, 100000), F(314160, 100000)
epsilon = pi_interval[0] / 36, pi_interval[1] / 36
sine = sin_lower(epsilon[0]), sin_upper(epsilon[1])
cosine = (
    1 - epsilon[1] ** 2 / 2,
    1 - epsilon[0] ** 2 / 2 + epsilon[0] ** 4 / 24,
)
sine_four = sin_lower(4 * epsilon[0]), sin_upper(4 * epsilon[1])

sqrt_two = F(1414213, 10**6), F(1414214, 10**6)
sqrt_six = F(2449489, 10**6), F(2449490, 10**6)
assert sqrt_two[0] ** 2 < 2 < sqrt_two[1] ** 2
assert sqrt_six[0] ** 2 < 6 < sqrt_six[1] ** 2

p_real = div(sub(sqrt_six, sqrt_two), scalar(16))
p_imaginary_magnitude = div(add(sqrt_six, sqrt_two), scalar(16))
one_minus_p_real = sub(scalar(1), p_real)
one_minus_u_real = add(scalar(1), div(sine, scalar(4)))
u_imaginary = div(cosine, scalar(4))
denominator = sub(scalar(F(17, 16)), mul(scalar(2), p_real))

ratio_real = div(
    sub(
        mul(one_minus_u_real, one_minus_p_real),
        mul(u_imaginary, p_imaginary_magnitude),
    ),
    denominator,
)
ratio_imaginary_magnitude = div(
    add(
        mul(one_minus_u_real, p_imaginary_magnitude),
        mul(u_imaginary, one_minus_p_real),
    ),
    denominator,
)

assert F(959, 1000) < ratio_real[0] <= ratio_real[1] < F(961, 1000)
assert F(513, 1000) < ratio_imaginary_magnitude[0]
assert ratio_imaginary_magnitude[1] < F(515, 1000)
assert sine_four[0] > F(342, 1000)
cosine_four_lower = 1 - (4 * epsilon[1]) ** 2 / 2
assert cosine_four_lower > F(9, 10)

# Re g_1 = (1-cos(4 epsilon))(1-c^2+d^2) + 2 c d sin(4 epsilon).
# The first summand is positive because 0 < c < 1 and d > 0.
g_one_lower = 2 * F(959, 1000) * F(513, 1000) * F(342, 1000)
assert g_one_lower > F(1, 3)
assert g_one_lower / 4 > F(1, 12)
assert (g_one_lower + cosine_four_lower - 1) / 4 > F(7, 120)

print("PASS: Re(g_1) > 1/3, source envelope > 1/12, and gauge variation rate > 7/120.")
