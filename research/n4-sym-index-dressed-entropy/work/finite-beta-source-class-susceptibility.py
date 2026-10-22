# /// script
# requires-python = ">=3.10"
# dependencies = ["mpmath>=1.3"]
# ///
"""Deterministic diagnostics for the exact regular-source susceptibility.

The analytic bounds are proved in the accompanying Markdown note. These
floating-point probes do not evaluate the finite-coupling source average.
"""

import json

import mpmath as mp


mp.mp.dps = 100
MODE_CUTOFF = 160
BETA = mp.pi / mp.sqrt(15)
ROOT = mp.exp(2j * mp.pi / 5)
P = mp.exp(-BETA - 1j * mp.pi / 5)
RHO = mp.exp(-7 * BETA / 8)
A_BOUND = 8 / (1 - abs(P)) ** 2


def regular_coefficient(mode, delta):
    v = P * ROOT**2 * mp.exp(delta / 2)
    return 1 - (1 - v**mode) ** 2 / (1 - P**mode) ** 2


def susceptibility(rank, delta):
    """Sum a_m E[n_0+...+n_{m-1}]/m with all denominators canceled."""
    if rank == 0:
        return mp.mpc(0)
    t = ROOT * mp.exp(-delta)
    last_product = [mp.mpc(1)]
    for count in range(1, min(rank, MODE_CUTOFF) + 1):
        last_product.append(last_product[-1] * (1 - t ** (rank - count + 1)))
    row = [mp.mpc(1)]
    total = mp.mpc(0)
    for mode in range(1, MODE_CUTOFF + 1):
        previous = row
        row = [mp.mpc(1)]
        for count in range(1, mode):
            row.append(previous[count - 1] + t**count * previous[count])
        row.append(mp.mpc(1))
        occupation = mp.fsum(
            count
            * t ** ((mode - count) * (rank - count))
            * row[count]
            * last_product[count]
            for count in range(1, min(mode, rank) + 1)
        )
        total += regular_coefficient(mode, delta) * occupation / mode
    return total


def analytic_tail_bound(rank):
    """A rigorous expression for the omitted series, apart from rounding."""
    q = BETA / (2 * rank)
    a = 2 * q ** (mp.mpf(1) / 5)
    ratio = RHO * (1 + a)
    assert ratio < 1
    return (
        A_BOUND
        * q ** (-mp.mpf(4) / 5)
        * a
        / (1 + a)
        * ratio ** (MODE_CUTOFF + 1)
        / (1 - ratio)
    )


def pair(value):
    return [mp.nstr(mp.re(value), 22), mp.nstr(mp.im(value), 22)]


limits = [susceptibility(residue, mp.mpf(0)) for residue in range(5)]
rows = []
for rank in [500, 501, 502, 503, 504, 2000, 2001, 2002, 2003, 2004]:
    value = susceptibility(rank, BETA / rank**2)
    error = value - limits[rank % 5]
    rows.append(
        {
            "rank": rank,
            "susceptibility": pair(value),
            "rank_times_class_error": pair(rank * error),
            "analytic_tail_bound": mp.nstr(analytic_tail_bound(rank), 8),
        }
    )

print(
    json.dumps(
        {
            "precision_digits": mp.mp.dps,
            "mode_cutoff": MODE_CUTOFF,
            "class_limit": [pair(value) for value in limits],
            "probe": rows,
            "qualification": "Floating-point diagnostics; no finite-coupling average evaluated.",
        },
        indent=2,
    )
)
