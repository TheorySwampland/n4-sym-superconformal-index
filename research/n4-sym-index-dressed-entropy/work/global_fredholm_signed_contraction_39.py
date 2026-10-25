"""Exact all-mode scalar certificate for the signed Schur contraction bound."""

from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json


def cmul(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def sqrt_upper(a):
    scale = 10**40
    n = isqrt((a.numerator * scale**2) // a.denominator)
    upper = F(n + 1, scale)
    assert upper**2 > a
    return upper


def main():
    p = F(9, 10), -F(1, 4)
    u = F(1, 500)
    s_lower = F(93, 100)
    spectral = F(4, 3)
    cutoff = 32
    pk = F(1), F(0)
    residual_sum = F(0)
    alpha_margins = []
    beta_margins = []
    for k in range(1, cutoff + 1):
        pk = cmul(pk, p)
        ak_squared = (1 - pk[0]) ** 2 + pk[1] ** 2
        ak_upper = sqrt_upper(ak_squared)
        source = (1 + (u**3 / s_lower) ** k) / (1 - u**k) ** 3 - 1
        residual = ak_upper * source
        residual_sum += residual / k
        if k <= 6:
            alpha_margin = spectral ** (2 * k) - ak_squared * (source / u**k) ** 2
            beta_margin = spectral**k - residual - ak_squared / s_lower**k
            assert alpha_margin > 0
            assert beta_margin > 0
            alpha_margins.append(float(alpha_margin))
            beta_margins.append(float(beta_margin))

    # For k >= 7, use |1-p^k| <= 2 and |p| >= s_lower.
    alpha_tail_upper = 2 * (3 + (u**2 / s_lower) ** 7) / (1 - u**7) ** 3
    assert alpha_tail_upper < spectral**7
    beta_tail_ratio_upper = 4 * (1 / (s_lower * spectral)) ** 7 + (
        2 / (1 - u**7) ** 3
    ) * (3 * (u / spectral) ** 7 + (u**3 / (s_lower * spectral)) ** 7)
    assert beta_tail_ratio_upper < 1

    first = cutoff + 1
    q = u**3 / s_lower
    residual_tail = 2 / (first * (1 - u**first) ** 3) * (
        3 * u**first / (1 - u) + q**first / (1 - q)
    )
    residual_twice_upper = 2 * (residual_sum + residual_tail)
    assert residual_twice_upper < F(33, 10000)
    w = spectral**2 * u
    assert w == F(4, 1125) < 1
    reverse_log_upper = w / (1 - w)
    assert F(33, 10000) + reverse_log_upper < F(7, 1000)

    log_s_upper = -sum((F(51, 400) ** k / (2 * k) for k in range(1, 7)), F(0))
    assert log_s_upper < -F(3409, 50000)
    log_ratio_lower = 2 * sum(
        (F(13, 29) ** (2 * k + 1) / (2 * k + 1) for k in range(8)), F(0)
    )
    assert log_ratio_lower > F(193, 200)
    exp_five_lower = F(1)
    term = F(1)
    for k in range(1, 25):
        term *= F(5, k)
        exp_five_lower += term
    assert exp_five_lower > F(1000, 7)

    pressure = F(241, 250)  # Separate author proof/certificate in projection note.
    linear_cost = F(787, 26)
    quadratic = pressure + F(7, 1000) - F(3409, 50000)
    assert quadratic == F(45141, 50000)
    unit_aspect_rate = -F(193, 200) + quadratic + F(1, 100) * 5
    beyond_unit_rate = -F(193, 200) + F(103, 100) * quadratic + F(1, 200) * 5
    assert unit_aspect_rate < -F(3, 250)
    assert beyond_unit_rate < -F(1, 100)
    assert linear_cost < F(8192, 200)
    assert F(1, 100) - F(1, 200) == F(1, 200)

    result = {
        "status": "passed; exact integer/rational arithmetic for all assertions",
        "nome": "9/10-i/4",
        "physical_radius": "2/7",
        "surplus_circle_radius": "1/500",
        "forward_spectral_bound": "4/3",
        "reverse_spectral_bound": "(4/3)/500",
        "forward_squared_margins_modes_1_to_6": alpha_margins,
        "reverse_margins_modes_1_to_6": beta_margins,
        "forward_tail_bound": float(alpha_tail_upper),
        "reverse_tail_ratio_bound": float(beta_tail_ratio_upper),
        "twice_residual_mode_sum_bound": float(residual_twice_upper),
        "reverse_log_bound": float(reverse_log_upper),
        "total_quadratic_perturbation_upper": "7/1000",
        "imported_pressure_upper": "241/250",
        "imported_linear_cost": "787/26",
        "unit_aspect": {
            "m_over_N_upper": "1",
            "surplus_fraction": "1/100",
            "rate_upper_before_linear_cost": str(unit_aspect_rate),
            "coefficient_band_bound": "(1000/993) exp((787/26)m-3mN/250)",
        },
        "beyond_unit_aspect": {
            "m_over_N_upper": "103/100",
            "surplus_fraction": "1/200",
            "rate_upper_before_linear_cost": str(beyond_unit_rate),
            "coefficient_band_bound": "(1000/993) exp((787/26)m-mN/100)",
        },
        "simplified_bound_for_N_at_least_8192": "(1000/993) exp(-mN/200)",
        "scope": "Complete signed contraction before modulus; all coefficients in the specified growing surplus bands, not the entire H_N.",
    }
    destination = Path(__file__).with_name("global-fredholm-signed-contraction-39.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
