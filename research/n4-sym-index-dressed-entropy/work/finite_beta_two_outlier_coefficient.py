# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint>=0.8"]
# ///
"""Certify that the physical two-outlier saddle coefficient does not vanish."""

from flint import acb, arb, ctx

ctx.prec = 160
terms = 40
beta = arb.pi() / arb(15).sqrt()
gamma = arb.pi() / 5
log_p = acb(-beta, -gamma)
p = log_p.exp()
zeta = acb(0, 2 * gamma).exp()


def theta_log_derivative(z: acb) -> acb:
    """Finite part of z d/dz log theta(z;p), through p**terms."""
    value = -z / (1 - z)
    for n in range(1, terms + 1):
        p_n = p**n
        value -= z * p_n / (1 - z * p_n)
        value += (p_n / z) / (1 - p_n / z)
    return value


partial = log_p * (
    -3 + 2 * theta_log_derivative(zeta) + 4 * theta_log_derivative(zeta**2)
)
radius = abs(p)
tail_bound = (
    12
    * abs(log_p)
    * radius ** (terms + 1)
    / ((1 - radius) * (1 - radius ** (terms + 1)))
)

assert tail_bound < arb("1e-12")
assert partial.imag - tail_bound > 6
print(f"kappa partial ({terms} terms): {partial}")
print(f"absolute omitted-tail bound: {tail_bound}")
print("Certified: Im(kappa_0) > 6, hence the two-outlier coefficient is nonzero.")
