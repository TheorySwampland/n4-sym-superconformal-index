"""Exact scalar certificate for complete physical-surplus band estimates."""

from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json


def cmul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def sqrt_upper(a, digits=40):
    scale = 10**digits
    integer = isqrt((a.numerator * scale**2) // a.denominator)
    upper = F(integer + 1, scale)
    assert upper**2 > a
    return upper


def geometric_tail(base, first):
    assert 0 <= base < 1
    return base**first / (1 - base)


def scalar_bound(u, y=F(1, 2), cutoff=32):
    p = F(9, 10), -F(1, 4)
    s_lower = F(93, 100)
    pk = F(1), F(0)
    finite = F(0)
    for k in range(1, cutoff + 1):
        pk = cmul(pk, p)
        ak_squared = (1 - pk[0]) ** 2 + pk[1] ** 2
        ak_upper = sqrt_upper(ak_squared)
        residual = ak_upper * (
            (1 + (u**3 / s_lower) ** k) / (1 - u**k) ** 3 - 1
        )
        reverse = ak_squared / s_lower**k
        finite += (
            residual * (2 + (y / u) ** k + (u / y) ** k)
            + reverse * (u / y) ** k
        ) / k

    first = cutoff + 1
    q = u**3 / s_lower
    prefactor = 2 / (1 - u**first) ** 3
    tail = prefactor * (
        6 * geometric_tail(u, first)
        + 2 * geometric_tail(q, first)
        + 3 * geometric_tail(y, first)
        + geometric_tail(u**2 * y / s_lower, first)
        + 3 * geometric_tail(u**2 / y, first)
        + geometric_tail(u**4 / (s_lower * y), first)
    ) / first
    tail += 4 * geometric_tail(u / (s_lower * y), first) / first
    return finite, tail


def exp_lower(value, terms=24):
    total = F(1)
    term = F(1)
    for k in range(1, terms + 1):
        term *= value / k
        total += term
    return total


def main():
    s_squared = F(349, 400)
    assert F(93, 100) ** 2 < s_squared < F(15, 16) ** 2
    # log(s) = -1/2 sum_{k>=1} (51/400)^k/k.
    log_s_upper = -sum((F(51, 400) ** k / (2 * k) for k in range(1, 7)), F(0))
    assert log_s_upper < -F(3409, 50000)  # -0.06818
    # log(7/4) = 2 atanh(3/11).
    log_ratio_lower = 2 * sum(
        (F(3, 11) ** (2 * k + 1) / (2 * k + 1) for k in range(4)), F(0)
    )
    assert log_ratio_lower > F(1399, 2500)  # 0.5596

    broad_finite, broad_tail = scalar_bound(F(1, 40))
    thin_finite, thin_tail = scalar_bound(F(1, 500))
    complete_finite, complete_tail = scalar_bound(F(2, 7), F(2, 3))
    broad = broad_finite + broad_tail
    thin = thin_finite + thin_tail
    complete = complete_finite + complete_tail
    assert broad < F(843, 1000)
    assert thin < F(777, 1000)
    assert complete < F(73, 20)
    assert exp_lower(F(5, 2)) > F(80, 7)
    assert exp_lower(F(5)) > F(1000, 7)

    # Each upper exponent is measured per m N.
    broad_rate = -F(1399, 2500) + F(1, 2) * (
        F(843, 1000) - F(3409, 50000)
    ) + F(1, 20) * F(5, 2)
    thin_rate = -F(1399, 2500) + F(3, 4) * (
        F(777, 1000) - F(3409, 50000)
    ) + F(1, 200) * 5
    assert broad_rate < -F(1, 25)
    assert thin_rate < -F(1, 400)
    log_complete_ratio_lower = 2 * sum(
        (F(2, 5) ** (2 * k + 1) / (2 * k + 1) for k in range(5)), F(0)
    )
    assert log_complete_ratio_lower > F(847, 1000)
    complete_rate = -F(847, 1000) + F(9, 40) * (
        F(73, 20) - F(3409, 50000)
    )
    assert complete_rate < -F(1, 25)

    result = {
        "status": "passed; every assertion uses exact integer/rational arithmetic",
        "nome_modulus_squared": "349/400",
        "physical_radius": "2/7",
        "central_radius": "1/2",
        "mode_cutoff": 32,
        "log_s_upper": float(log_s_upper),
        "log_7_over_4_lower": float(log_ratio_lower),
        "broad_band": {
            "surplus_radius": "1/40",
            "aspect_upper": "1/2",
            "surplus_fraction": "1/20",
            "scalar_finite_bound": float(broad_finite),
            "scalar_tail_bound": float(broad_tail),
            "scalar_bound": float(broad),
            "simplified_rate_upper": str(broad_rate),
            "sector_bound": "2^128 exp(-m N/25)",
            "macroscopic_sum_bound": "2^128 exp(-N^2/250)/(1-exp(-N/25))",
        },
        "thin_band": {
            "surplus_radius": "1/500",
            "aspect_upper": "3/4",
            "surplus_fraction": "1/200",
            "scalar_finite_bound": float(thin_finite),
            "scalar_tail_bound": float(thin_tail),
            "scalar_bound": float(thin),
            "simplified_rate_upper": str(thin_rate),
            "sector_bound": "2^128 exp(-m N/400)",
            "macroscopic_sum_bound": "2^128 exp(-N^2/4000)/(1-exp(-N/400))",
        },
        "complete_sector": {
            "surplus_radius": "2/7",
            "central_radius": "2/3",
            "aspect_upper": "9/40",
            "surplus_cutoff": "none",
            "scalar_finite_bound": float(complete_finite),
            "scalar_tail_bound": float(complete_tail),
            "scalar_bound": float(complete),
            "log_7_over_3_lower": float(log_complete_ratio_lower),
            "simplified_rate_upper": str(complete_rate),
            "sector_absolute_coefficient_norm_bound": "2^128 exp(-m N/25)",
            "macroscopic_sum_above_N_over_10": "2^128 exp(-N^2/250)/(1-exp(-N/25))",
        },
        "scope": "Every physical coefficient for m <= 9N/40; growing surplus bands up to m <= 3N/4; no bound on the rest of H_N.",
    }
    destination = Path(__file__).with_name("global-fredholm-surplus-band-38.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
