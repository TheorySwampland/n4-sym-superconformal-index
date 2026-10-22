# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint>=0.8"]
# ///
"""Certify the five full-source activation coefficients, including series tails."""

from flint import acb, arb, ctx


ctx.prec = 192
I = acb(0, 1)
PI = arb.pi()
SQRT15 = arb(15).sqrt()
BETA = PI / SQRT15
TAU = -arb(1) / 10 + I / (2 * SQRT15)
DELTA = arb("0.0000005", "0.0000005")
ALPHA = arb("0.4", "0.000001")
Q = (-2 * PI * I / TAU).exp()
EPSILON = (-PI * SQRT15 / 2).exp()
MODE_CUTOFF = 12
LERCH_CUTOFF = 100
MODE_RADIUS = arb("0.004")


def enclose_disk(value, radius):
    """A rectangle containing the specified complex disk."""
    error = arb(0, radius.upper())
    return value + acb(error, error)


delta_flavor = [
    arb(1) / 5 + I * DELTA / (2 * PI),
    arb(3) / 10 + I * (BETA - DELTA / 2) / (2 * PI),
    arb(3) / 10 + I * (BETA - DELTA / 2) / (2 * PI),
]
dual_a = [(-2 * PI * I * d / TAU).exp() for d in delta_flavor]
dual_b = [Q / a for a in dual_a]
z = (2 * PI * I * ALPHA).exp()
a1 = dual_a[0]

# h_rem(z) removes the scalar mode -Log(1-z) exactly.
positive_bases = [dual_a[1] / a1, dual_a[2] / a1]
negative_bases = [b / a1 for b in dual_b]
product_a = [a * a1 for a in dual_a]
product_b = [b * a1 for b in dual_b]
for base in dual_a + dual_b + positive_bases + negative_bases + product_a + product_b + [Q]:
    assert abs(base) < MODE_RADIUS
assert DELTA < BETA / 100

h = acb(0)
h_rem = acb(0)
for m in range(1, MODE_CUTOFF + 1):
    denominator = m * (1 - Q**m)
    source = (sum(a**m for a in dual_a) - sum(b**m for b in dual_b)) / denominator
    h += source * (z**m - z**(-m))
    positive = (
        sum(a**m for a in positive_bases)
        - sum(b**m for b in negative_bases)
        + Q**m
    ) / denominator
    negative = (
        -sum(a**m for a in product_a)
        + sum(b**m for b in product_b)
    ) / denominator
    h_rem += positive * z**m + negative * z**(-m)

# Both tails have at most twelve terms per mode. For real ALPHA, |z|=1.
mode_tail = (
    12 * MODE_RADIUS ** (MODE_CUTOFF + 1)
    / ((MODE_CUTOFF + 1) * (1 - MODE_RADIUS) * (1 - abs(Q)))
)
h = enclose_disk(h, mode_tail)
h_rem = enclose_disk(h_rem, mode_tail)
r_t = (-DELTA + 2 * PI * I / 5) / (2 * PI * I * TAU)
lambda_t = 2 * PI * I * (r_t + ALPHA) + PI * I - (1 - z).log() + h_rem
q_r = (-lambda_t).exp()

# Uniform full-source mean bound, not a truncation of the original index.
j_error = 26 * PI * EPSILON**2
j_mean = enclose_disk(2 * PI * I * (1 - a1), j_error)
h_star = lambda_t + PI * I * (2 * ALPHA - 1) - 4 * PI * I + h + j_mean

a = (25 - 5 * I * SQRT15) / 32
kappa_j = 1 - a
ratio_plus = q_r * (a * (h_star + 2 * PI * I)).exp()
ratio_minus = q_r * (a * h_star).exp()
assert abs(ratio_plus) < arb("0.46")
assert abs(ratio_minus) < arb("0.46")


def lerch_sum_and_tail(ratio, xi):
    value = acb(0)
    power = acb(1)
    for ell in range(LERCH_CUTOFF):
        value += power / (ell + xi)
        power *= ratio
    radius = abs(ratio)
    tail = radius**LERCH_CUTOFF / (
        (LERCH_CUTOFF + xi.lower()) * (1 - radius)
    )
    return enclose_disk(value, tail)


print("delta interval:", DELTA)
print("alpha interval:", ALPHA)
print("H_* enclosure:", h_star)
print("q_R enclosure:", q_r)
print("Lerch ratio absolute bounds:", abs(ratio_plus), abs(ratio_minus))
print("full-source J remainder:", j_error)
print("Fourier tail for each source:", mode_tail)
for center in ("0.5", "0.9", "0.3", "0.7", "0.1"):
    xi = arb(center, "0.001")
    plus = (a * (h_star + 2 * PI * I) * xi).exp()
    minus = (a * h_star * xi).exp()
    series = (
        plus * lerch_sum_and_tail(ratio_plus, xi)
        - minus * lerch_sum_and_tail(ratio_minus, xi)
    ) / (2 * PI * I * a)
    coefficient = 1 - kappa_j * (1 - q_r) * series
    magnitude = abs(coefficient)
    assert magnitude > arb("0.3"), (center, coefficient, magnitude)
    print("xi =", center, "+/- 0.001:", coefficient, "|C_xi| =", magnitude)
    print("  certified modulus lower bound:", magnitude.lower())
print("PASS: every full-source class has |C_xi| > 0.3 on the stated neighborhoods.")
