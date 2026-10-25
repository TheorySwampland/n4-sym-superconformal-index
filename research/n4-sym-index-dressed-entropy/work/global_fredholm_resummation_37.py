"""Exact scalar certificate for the batch-37 finite Fredholm resummation."""

from fractions import Fraction as F
import json
from math import isqrt
from pathlib import Path


def multiply(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def sqrt_lower(value, precision=40):
    scale = 10**precision
    numerator = isqrt(value.numerator * scale**2 // value.denominator)
    result = F(numerator, scale)
    assert result**2 <= value < (result + F(1, scale)) ** 2
    return result


def main():
    p = (F(9, 10), F(-1, 4))
    s_squared = p[0] ** 2 + p[1] ** 2
    s_upper, s_lower = F(15, 16), F(93, 100)
    radius, q_upper = F(1, 2), F(25, 186)
    cutoff = 128
    assert s_lower**2 < s_squared < s_upper**2
    assert radius**3 / s_lower == q_upper < F(1, 7)

    power = (F(1), F(0))
    circle_partial = F(0)
    product_squared = F(1)
    for k in range(1, cutoff + 1):
        power = multiply(power, p)
        modulus_squared = (1 - power[0]) ** 2 + power[1] ** 2
        modulus_lower = sqrt_lower(modulus_squared)
        assert modulus_lower > 0
        baseline_real = 1 - (1 - power[0]) / modulus_squared
        residual_upper = (
            3 * (radius**k + radius ** (2 * k))
            / (modulus_lower * (1 - q_upper**k))
            + q_upper**k / (1 - q_upper**k)
        )
        circle_partial += max(F(0), baseline_real + residual_upper) / k
        product_squared *= modulus_squared

    first_tail = cutoff + 1
    a = s_upper**first_tail
    b = q_upper**first_tail
    product_tail_log_loss = a / ((1 - s_upper) * (1 - a))
    circle_tail = (
        product_tail_log_loss
        + 3
        * (
            radius**first_tail / (1 - radius)
            + radius ** (2 * first_tail) / (1 - radius**2)
        )
        / ((1 - a) * (1 - b))
        + b / ((1 - q_upper) * (1 - b))
    ) / first_tail
    circle_total = circle_partial + circle_tail

    assert circle_total < F(45, 4)
    assert product_squared > F(5, 4)
    assert product_tail_log_loss < F(1, 100)
    assert F(11, 10) ** 2 < F(5, 4)
    assert F(100, 99) < F(11, 10)

    numerator_log_bound = 3 * (
        radius / (1 - radius)
        - radius**2 / (2 * (1 - radius**2))
        + radius**3 / (3 * (1 - radius**3))
    )
    q_product_log_bound = F(1, 7) / (1 - F(1, 7)) ** 2
    prefactor_log_bound = numerator_log_bound + q_product_log_bound
    assert prefactor_log_bound == F(715, 252) < 3

    logarithm_lower = 2 * (F(3, 11) + F(3, 11) ** 3 / 3)
    assert logarithm_lower > F(5, 9)
    exponent_margin = 24 * F(5, 9) - F(45, 4)
    assert exponent_margin == F(25, 12) > 2

    result = {
        "status": "all exact rational assertions passed",
        "circle_radius": "1/2",
        "physical_radius": "2/7",
        "mode_cutoff": cutoff,
        "square_root_decimal_precision": 40,
        "circle_partial_upper": float(circle_partial),
        "circle_tail_upper": float(circle_tail),
        "circle_total_upper": float(circle_total),
        "circle_constant": "45/4",
        "finite_product_modulus_squared": float(product_squared),
        "product_tail_log_loss_upper": float(product_tail_log_loss),
        "infinite_p_product_modulus_lower_exceeds": 1,
        "stable_prefactor_log_upper": str(prefactor_log_bound),
        "log_7_over_4_lower": float(logarithm_lower),
        "polynomial_degree": "24*N^2",
        "max_sector": "24*N",
        "absolute_error_bound": "(4*exp(3)/3)*exp(-25*N^2/12)",
        "scope": "Finite physical-degree resummation; no ordinary sector summability or asymptotic cancellation bound.",
    }
    destination = Path(__file__).with_name("global-fredholm-resummation-37.json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
