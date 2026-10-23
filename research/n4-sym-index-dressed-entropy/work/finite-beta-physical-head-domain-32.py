"""Interval arithmetic for the physical Gaussian-head domain criterion.

Run with:
    uv run --with mpmath python <this-file>
"""

from mpmath import iv


iv.dps = 40

beta = iv.pi / iv.sqrt(15)
zeta = iv.exp(2 * iv.j * iv.pi / 5)
p = iv.exp(-beta - iv.j * iv.pi / 5)


def coefficient(mode, delta):
    t = zeta * iv.exp(-delta)
    v = p * zeta**2 * iv.exp(delta / 2)
    return (1 - t**mode) * (1 - (1 - v**mode) ** 2 / (1 - p**mode) ** 2) / mode


def sinh(value):
    return (iv.exp(value) - iv.exp(-value)) / 2


def asin_positive(value):
    return iv.atan2(value, iv.sqrt(1 - value**2))


def show(label, value):
    print(f"{label}: {value}")


a = iv.pi / 10
tau = iv.mpf(1) / 20
epsilon = iv.mpf(1) / 20
g_min = iv.mpf(1)
moment_phase_bound = iv.atan2(iv.tan(2 * a) * sinh(2 * tau), 1)
source_phase_bound = 2 * asin_positive(epsilon / g_min)
allowed_phase = moment_phase_bound + source_phase_bound

assert beta.b < iv.mpf("0.84").a
assert allowed_phase.b < iv.mpf("0.173").a

for label, delta in [
    ("limiting coefficient", iv.mpf(0)),
    ("uniform collar 0 <= delta <= 0.21", iv.mpf([0, "0.21"])),
]:
    c1 = coefficient(1, delta)
    c2 = coefficient(2, delta)
    physical_phase = 2 * iv.atan2(c1.imag, c1.real)
    amplitude_cap = abs(c1) * iv.exp(tau)
    second_mode_sum_lower = 2 * abs(c2) * iv.sqrt(iv.cos(4 * a))

    assert physical_phase.a > iv.mpf("0.576").b
    assert physical_phase.b < iv.mpf("1.216").a
    assert amplitude_cap.b < iv.mpf("4.55").a
    assert second_mode_sum_lower.a > iv.mpf("0.367").b
    assert physical_phase.a > allowed_phase.b

    print(label)
    show("c1", c1)
    show("c2", c2)
    show("physical doubled phase", physical_phase)
    show("allowed phase", allowed_phase)
    show("first-mode amplitude cap", amplitude_cap)
    show("second-mode coefficient-sum lower bound", second_mode_sum_lower)
