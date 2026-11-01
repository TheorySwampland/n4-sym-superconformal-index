# /// script
# requires-python = ">=3.11"
# dependencies = ["mpmath>=1.3"]
# ///
"""Check the explicit BPST-shaped contour model in caloron-contour.md.

Run with: UV_CACHE_DIR=/tmp/n4-caloron-uv-cache uv run <this-file>
This is an exact model calculation, not the SYM caloron insertion.
"""

import mpmath as mp


mp.mp.dps = 60
y_star = 1j * mp.pi**2 / 8
w = mp.pi**2 / 4
h_star = 2 * mp.log(1 + 2 * y_star) - 4 * y_star
q_gaussian = mp.pi**4 / (2 * (1 + 1j * w))
c_asymptotic = (
    1j * mp.sqrt(2) * mp.pi ** mp.mpf("7.5") / 384
    * (1 + 1j * w) ** mp.mpf("-2.5")
)


def scaled_monodromy(rank):
    """Return Delta J / [N^(5/2) exp(N h_star)], without large factors."""
    rank = mp.mpf(rank)
    endpoint = mp.sqrt(rank) / 2

    def integrand(t):
        q = mp.mpf("0.25") - t**2 / rank
        y = 1j * mp.pi**2 * q / 2
        denominator = 1 + 2 * y
        h = 2 * mp.log(denominator) - 4 * y
        h1 = -8 * y / denominator
        h2 = -8 / denominator**2
        h3 = 32 / denominator**3
        derivative_scaled = (
            y * (h1**3 + 3 * h1 * h2 / rank + h3 / rank**2)
            + 3 * (h1**2 / rank + h2 / rank**2)
        )
        return q**2 * mp.exp(rank * (h - h_star)) * derivative_scaled

    intervals = [mp.mpf(0)]
    intervals.extend(mp.mpf(x) for x in (0.25, 0.5, 1, 2, 4, 8, 16) if x < endpoint)
    intervals.append(endpoint)
    return -2 * mp.pi * 1j / 6 * 2 * mp.quad(integrand, intervals)


print("exponential rate =", mp.nstr(mp.re(h_star), 18))
print("phase rate       =", mp.nstr(mp.im(h_star), 18))
print("Gaussian Q       =", mp.nstr(q_gaussian, 18))
print("prefactor C      =", mp.nstr(c_asymptotic, 18))
print("principal bound  =", mp.nstr(2 / mp.pi**4, 18))
print("N: exact scaled monodromy / asymptotic prefactor")
for rank in (4, 8, 16, 32, 64, 128, 256, 512, 1024):
    ratio = scaled_monodromy(rank) / c_asymptotic
    print(f"{rank}: {mp.nstr(ratio, 18)}")
