"""Interval constants for the complete weighted Hardy tail bound.

Run with uv run --with mpmath python <this-file>.
No physical damped operator lower bound is asserted.
"""

import json

from mpmath import iv


def certificate():
    iv.dps = 100
    radius = iv.exp(-(iv.mpf(13) / 10) / 17)
    angle = 5 * iv.pi / 102
    p = radius * iv.mpc(iv.cos(angle), -iv.sin(angle))
    rho = iv.mpf(103) / 100
    assert (radius * rho**2).b < 1
    maximum = 2000
    A_w = iv.mpf(0)
    A_bw = iv.mpf(0)
    B_c = iv.mpf(0)

    for mode in range(1, maximum + 1):
        power = p**mode
        raw = 1 / abs(1 - power) - 1
        if raw.a > 0:
            c = raw
        elif raw.b < 0:
            c = iv.mpf(0)
        else:
            c = iv.mpf([0, raw.b])
        f0_real = (-power / (1 - power)).real
        # t=c+Re f0 is nonnegative analytically, as shown in the note.
        t = c + f0_real
        A_w += t / mode
        A_bw += (t + c) / mode
        B_c += c * (rho**(2 * mode) - 1) / mode

    next_power = radius**(maximum + 1)
    tail = next_power / ((maximum + 1) * (1 - radius) * (1 - next_power))
    continued_radius = radius * rho**2
    B_tail = (continued_radius**(maximum + 1)
              / ((maximum + 1) * (1 - continued_radius) * (1 - next_power)))
    A_w += iv.mpf([0, 2 * tail.b])
    A_bw += iv.mpf([0, 3 * tail.b])
    B_c += iv.mpf([0, B_tail.b])
    cutoff = (2 * A_w + 2 * A_bw + B_c / 2) / iv.log(rho)
    assert cutoff.a > iv.mpf('1075.4355')
    assert cutoff.b < iv.mpf('1075.4356')
    assert A_w.b < iv.mpf('4.412')

    return {
        "theta": "13/10",
        "rho": "103/100",
        "mode_cutoff": maximum,
        "rho_squared_times_p_modulus": str(radius * rho**2),
        "A_w": str(A_w),
        "A_bw": str(A_bw),
        "B_c": str(B_c),
        "extra_cutoff_per_rank": str(cutoff),
        "physical_damped_operator_lower_bound": "not established",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
