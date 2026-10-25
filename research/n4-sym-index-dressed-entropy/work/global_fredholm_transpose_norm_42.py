"""Exact scalar certificate for the phase-preserving transposed rectangle bound."""

from fractions import Fraction as F
from pathlib import Path
import json

from global_fredholm_reverse_profile_40 import sub, mul, inv, norm2


def main():
    one = F(1), F(0)
    p = F(9, 10), -F(1, 4)
    upper_modulus = F(187, 200)
    assert norm2(p) < upper_modulus**2 < 1
    cutoff = 128
    pk = one
    kernel_finite = F(0)
    weight_finite = F(0)
    for k in range(1, cutoff + 1):
        pk = mul(pk, p)
        denominator = sub(one, pk)
        kernel_finite += abs(1 / norm2(denominator) - 1) / k
        weight_finite += max(F(0), -mul(pk, inv(denominator))[0]) / k

    first = cutoff + 1
    a = upper_modulus
    kernel_tail = (
        2 * a**first / (1 - a) + a ** (2 * first) / (1 - a**2)
    ) / (first * (1 - a**first) ** 2)
    weight_tail = a**first / (first * (1 - a) * (1 - a**first))
    kernel_upper = kernel_finite + kernel_tail
    weight_upper = weight_finite + weight_tail
    total_upper = kernel_upper + 2 * weight_upper
    constant = F(16403, 1000)
    assert total_upper < constant

    # The logarithmic inequalities used in the new leading-tail application.
    log_modulus_upper = -sum(
        (F(51, 400) ** k / (2 * k) for k in range(1, 7)), F(0)
    )
    assert log_modulus_upper < -F(3409, 50000)
    charge_log_lower = 2 * sum(
        (F(13, 29) ** (2 * k + 1) / (2 * k + 1) for k in range(8)), F(0)
    )
    assert charge_log_lower > F(193, 200)
    linear_after_width = constant / 10 - F(193, 200)
    assert linear_after_width > 0
    area_rate = -F(3409, 50000) + linear_after_width / 10
    assert area_rate == -F(13, 20000) < -F(1, 2000)
    assert F(100, 9) ** 2 < 128

    result = {
        "status": "passed; every assertion uses exact rational arithmetic",
        "nome": "9/10-i/4",
        "finite_mode_cutoff": cutoff,
        "kernel_finite": float(kernel_finite),
        "kernel_tail_upper": float(kernel_tail),
        "weight_finite": float(weight_finite),
        "weight_tail_upper": float(weight_tail),
        "combined_upper": float(total_upper),
        "certified_constant": str(constant),
        "rectangle_bound": "||Q'_(N^m)(p)||_Hall^2 <= |phi_m(p)/phi_infinity(p)|^2 exp((16403/1000)N^2), uniformly in m",
        "leading_tail_start": "m>=10N",
        "leading_area_rate_before_rounding": str(area_rate),
        "minimal_monomial_bound": "128 exp(-m^2/2000), uniformly on |x|<=2/7",
        "scope": "Rectangular projected norm and leading physical monomials; no new complete physical-sector or complete finite-jet bound.",
    }
    output = Path(__file__).with_name("global-fredholm-transpose-norm-42.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
