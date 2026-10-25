"""Exact scalar certificate for the complex projected rectangular norm."""

from fractions import Fraction as F
import json
from math import factorial
from pathlib import Path


def multiply(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def main():
    p = (F(9, 10), F(-1, 4))
    s_upper = F(187, 200)
    assert p[0] ** 2 + p[1] ** 2 < s_upper**2
    power = (F(1), F(0))
    mode = {}
    for k in range(1, 11):
        power = multiply(power, p)
        mode[k] = (2 * power[0] - 1) / k
    assert all(mode[k] > 0 for k in [1, 2, 3])
    assert all(mode[k] < 0 for k in range(4, 11))
    assert 2 * s_upper**11 < 1

    a1, a2, a3 = (mode[k] for k in [1, 2, 3])
    b4, b5, b6 = (-mode[k] for k in [4, 5, 6])
    assert (a1, a2, a3) == (F(4, 5), F(99, 400), F(241, 6000))
    assert (b4, b5, b6) == (
        F(22999, 320000), F(556091, 4000000), F(11443967, 64000000)
    )
    paired_bound = a2 / 2 + a2**2 / (16 * b4) + a3 / 2 + a3**2 / (16 * b6)
    split = F(489, 500)
    chebyshev5 = 16 * split**5 - 20 * split**3 + 5 * split
    assert F(7, 8) < split < 1
    assert F(11, 5) ** 2 < 5 < F(5, 2) ** 2
    assert 8 * F(4, 5) ** 2 - 3 > 0
    assert chebyshev5 > 0
    pressure_low = a1 * split**2 + paired_bound
    pressure_high = a1 + paired_bound - b5 * chebyshev5**2
    pressure = F(241, 250)
    assert pressure_low < pressure
    assert pressure_high < pressure

    linear_cost = F(3, 2) + 2 * s_upper / (1 - s_upper)
    product_cost = 2 * s_upper / (1 - s_upper)
    assert linear_cost == F(787, 26)
    assert product_cost == F(374, 13)
    norm_quadratic_cost = F(193, 200)
    gap = norm_quadratic_cost - pressure
    assert gap == F(1, 1000)
    all_rank_constant = product_cost + linear_cost**2 / (4 * gap)
    assert all_rank_constant < 230000

    # The m=1 Haar integral is 400/29. Its same finite-rank bound follows from e^3.
    exp3_lower = sum((F(3**j, factorial(j)) for j in range(5)), F(0))
    assert exp3_lower > F(400, 29)
    assert pressure + linear_cost > 3

    # log(21/8) = 2*atanh(13/29), with positive omitted terms.
    log_lower = 2 * sum(
        (F(13, 29) ** (2 * j + 1) / (2 * j + 1) for j in range(3)), F(0)
    )
    assert log_lower > F(24, 25)
    leading_margin = F(24, 25) - (pressure - F(51, 800))
    assert leading_margin == F(239, 4000)
    assert leading_margin * 1024 / 2 > linear_cost
    outer_margin = F(24, 25) - (pressure - F(51, 800)) * F(17, 16)
    assert outer_margin == F(223, 64000)
    assert outer_margin * 32768 / 2 > linear_cost

    result = {
        "status": "all exact rational assertions passed",
        "mode_coefficient": {str(k): str(v) for k, v in mode.items()},
        "all_mode_tail_sign": "2*(187/200)^11 < 1",
        "paired_mode_upper": float(paired_bound),
        "first_moment_split": str(split),
        "chebyshev5_at_split": float(chebyshev5),
        "low_first_moment_pressure_upper": float(pressure_low),
        "high_first_moment_pressure_upper": float(pressure_high),
        "pressure_upper": str(pressure),
        "finite_rank_linear_cost": str(linear_cost),
        "norm_product_cost": str(product_cost),
        "absorbed_all_rank_constant": float(all_rank_constant),
        "rectangular_norm_bound": "exp(230000 + (193/200)*m^2), uniformly in N",
        "leading_sector_bound": "exp((787/26)*m - (239/4000)*m*N), m <= N",
        "leading_sum_bound_for_N_ge_1024": (
            "exp(-239*N/8000)/(1-exp(-239*N/8000))"
        ),
        "extended_aspect": "m <= 17*N/16, with margin 223/64000 before linear cost",
        "scope": "Projected rectangular norm and minimal monomial; no full-sector estimate.",
    }
    destination = Path(__file__).with_name("global-fredholm-projected-norm-39.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
