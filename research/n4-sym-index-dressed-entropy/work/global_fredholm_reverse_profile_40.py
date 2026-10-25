"""Complete-sector certificate retaining the reverse mode profile at x*=99i/350."""

from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json

from global_fredholm_surplus_band_38 import scalar_bound


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def sub(a, b):
    return a[0] - b[0], a[1] - b[1]


def mul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def inv(a):
    squared = a[0] ** 2 + a[1] ** 2
    return a[0] / squared, -a[1] / squared


def norm2(a):
    return a[0] ** 2 + a[1] ** 2


def sqrt_upper(a):
    scale = 10**40
    integer = isqrt((a.numerator * scale**2) // a.denominator)
    upper = F(integer + 1, scale)
    assert upper**2 > a
    return upper


def geometric_sum(base, first):
    assert 0 <= base < 1
    return base**first / (1 - base)


def source_tail(first, radius, cross_radius, s_lower, s_upper):
    q = radius**3 / s_lower
    c = 2 / (1 - radius**first) ** 3
    return (
        2 * geometric_sum(s_upper, first)
        + 2 * c * (3 * geometric_sum(radius, first) + geometric_sum(q, first))
        + c * (
            3 * geometric_sum(cross_radius * radius, first)
            + geometric_sum(cross_radius * q, first)
        )
        + 4 * geometric_sum(cross_radius / s_lower, first)
    )


def main():
    one = F(1), F(0)
    p = F(9, 10), -F(1, 4)
    x = F(0), F(99, 350)
    q = mul(mul(mul(x, x), x), inv(p))
    radius = F(99, 350)
    neighborhood_radius = F(1, 1000000)
    r_disk = F(2, 7)
    assert radius + neighborhood_radius < r_disk
    spectral = F(4, 3)
    cross_radius = spectral * radius
    s_lower, s_upper = F(93, 100), F(187, 200)
    assert s_lower**2 < norm2(p) < s_upper**2
    assert cross_radius == F(66, 175) < s_lower
    pk = xk = qk = one
    cutoff = 64
    source_upper = []
    local_source_upper = []
    alpha_margins = []
    beta_margins = []
    for k in range(1, cutoff + 1):
        pk, xk, qk = mul(pk, p), mul(xk, x), mul(qk, q)
        one_minus_xk = sub(one, xk)
        denominator = mul(mul(one_minus_xk, one_minus_xk), one_minus_xk)
        residual = mul(sub(one, pk), sub(mul(sub(one, qk), inv(denominator)), one))
        reverse = add(residual, sub(sub((F(2), F(0)), pk), inv(pk)))
        reverse_upper = sqrt_upper(norm2(reverse))
        g_upper = 2 * (pk[0] - residual[0]) + cross_radius**k * reverse_upper
        source_upper.append(g_upper)
        ak_upper = sqrt_upper(norm2(sub(one, pk)))
        derivative_upper = ak_upper * (
            3 * k * r_disk ** (3 * k - 1) / (s_lower**k * (1 - r_disk**k) ** 3)
            + (1 + (r_disk**3 / s_lower) ** k)
            * 3 * k * r_disk ** (k - 1) / (1 - r_disk**k) ** 4
        )
        variation = neighborhood_radius * derivative_upper
        local_g_upper = (
            2 * (pk[0] - residual[0]) + 2 * variation
            + (spectral * (radius + neighborhood_radius)) ** k
            * (reverse_upper + variation)
        )
        local_source_upper.append(local_g_upper)
        if k <= 6:
            alpha_margin = (spectral * radius) ** (2 * k) - norm2(residual)
            beta_margin = spectral ** (2 * k) - norm2(reverse)
            assert alpha_margin > 0
            assert beta_margin > 0
            assert sqrt_upper(norm2(residual)) + variation < (
                spectral * (radius - neighborhood_radius)
            ) ** k
            assert reverse_upper + variation < spectral**k
            alpha_margins.append(float(alpha_margin))
            beta_margins.append(float(beta_margin))

    alpha_tail = 2 * (3 + (radius**2 / s_lower) ** 7) / (1 - radius**7) ** 3
    assert alpha_tail < spectral**7
    beta_tail = 4 * (1 / (s_lower * spectral)) ** 7 + 2 / (1 - radius**7) ** 3 * (
        3 * (radius / spectral) ** 7
        + (radius**3 / (s_lower * spectral)) ** 7
    )
    assert beta_tail < 1
    alpha_tail_disk = 2 * (3 + (r_disk**2 / s_lower) ** 7) / (1 - r_disk**7) ** 3
    beta_tail_disk = 4 * (1 / (s_lower * spectral)) ** 7 + 2 / (1 - r_disk**7) ** 3 * (
        3 * (r_disk / spectral) ** 7
        + (r_disk**3 / (s_lower * spectral)) ** 7
    )
    assert alpha_tail_disk < spectral**7
    assert beta_tail_disk < 1

    # Pressure coefficient ceilings; all inequalities have strict margins.
    a1, a2, a3 = F(319, 250), F(323, 1000), F(7, 250)
    b4, b5, b6 = F(9, 125), F(67, 500), F(177, 1000)
    ceilings = [a1, a2, a3, -b4, -b5, -b6]
    for k, ceiling in enumerate(ceilings, 1):
        assert (local_source_upper[k - 1] - 1) / k < ceiling
    assert all(local_source_upper[k - 1] < 1 for k in range(7, 11))

    # A complete tail bound, monotone in k for k >= 11, also works on |x|<=2/7.
    a_disk = spectral * r_disk
    first = 11
    q_disk = r_disk**3 / s_lower
    c_disk = 2 / (1 - r_disk**first) ** 3
    mode_tail_upper = (
        2 * s_upper**first
        + 2 * c_disk * (3 * r_disk**first + q_disk**first)
        + a_disk**first * (
            c_disk * (3 * r_disk**first + q_disk**first)
            + 4 / s_lower**first
        )
    )
    assert mode_tail_upper < 1

    c = a2 / 2 + a2**2 / (16 * b4) + a3 / 2 + a3**2 / (16 * b6)
    threshold = F(49, 50)
    t5 = 16 * threshold**5 - 20 * threshold**3 + 5 * threshold
    assert t5 > 0
    low_pressure = a1 * threshold**2 + c
    high_pressure = a1 + c - b5 * t5**2
    assert low_pressure < F(151, 100)
    assert high_pressure < F(151, 100)

    positive_finite = sum((max(F(0), g) for g in local_source_upper), F(0))
    # Use disk-uniform tail to preserve the local-neighborhood conclusion.
    positive_tail = source_tail(cutoff + 1, r_disk, a_disk, s_lower, s_upper)
    assert positive_finite + positive_tail < F(21, 2)
    assert F(3, 2) + F(21, 2) == 12

    log_s_upper = -sum((F(51, 400) ** k / (2 * k) for k in range(1, 7)), F(0))
    assert log_s_upper < -F(3409, 50000)
    point_log_lower = 2 * sum(
        (F(109, 241) ** (2 * k + 1) / (2 * k + 1) for k in range(9)), F(0)
    )
    disk_log_lower = 2 * sum(
        (F(13, 29) ** (2 * k + 1) / (2 * k + 1) for k in range(8)), F(0)
    )
    assert point_log_lower > F(39, 40)
    assert disk_log_lower > F(193, 200)
    quadratic = F(151, 100) - F(3409, 50000)
    point_rate = -F(39, 40) + F(2, 3) * quadratic
    local_rate = -F(193, 200) + F(2, 3) * quadratic
    assert point_rate < -F(1, 100)
    assert local_rate < -F(1, 400)
    assert 12 <= F(2400, 200)
    assert 12 < F(10000, 800)

    # New evaluation of the batch-38 complete-mode scalar bound at a larger circle.
    circle_finite, circle_tail = scalar_bound(F(1, 2), F(2, 3))
    assert circle_finite + circle_tail < F(25, 2)
    assert 24 * F(5, 9) - F(25, 2) * F(4, 9) == F(70, 9)

    result = {
        "status": "passed; all assertions use exact integer/rational arithmetic",
        "physical_point": "p=9/10-i/4, x=99i/350",
        "certified_neighborhood_radius": "1/1000000",
        "forward_spectral_bound": "4/3",
        "forward_squared_margins_modes_1_to_6": alpha_margins,
        "reverse_squared_margins_modes_1_to_6": beta_margins,
        "forward_tail_bound": float(alpha_tail),
        "reverse_tail_ratio_bound": float(beta_tail),
        "pressure_coefficient_ceilings": [str(v) for v in ceilings],
        "source_mode_tail_upper_from_11": float(mode_tail_upper),
        "low_pressure_upper": float(low_pressure),
        "high_pressure_upper": float(high_pressure),
        "pressure_upper": "151/100",
        "positive_source_sum_finite_upper": float(positive_finite),
        "positive_source_sum_tail_upper": float(positive_tail),
        "finite_rank_linear_cost": 12,
        "point_rate_upper": str(point_rate),
        "local_rate_upper": str(local_rate),
        "complete_sector_point_bound": "exp(12m-mN/100), m<=2N/3",
        "complete_sector_local_bound": "exp(12m-mN/400), m<=2N/3, |x-x*|<=1/1000000",
        "large_circle_complete_mode_bound": float(circle_finite + circle_tail),
        "individual_jet_remainder": "(4/3) 2^128 exp(-70N^2/9), m<=2N/3",
        "scope": "Complete sectors and complete Taylor jets locally near x*; not a uniform bound on the full rational disk or the entire sector tail.",
    }
    destination = Path(__file__).with_name("global-fredholm-reverse-profile-40.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
