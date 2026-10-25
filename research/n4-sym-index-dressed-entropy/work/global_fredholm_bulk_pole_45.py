"""Exact rational certificate for an interior pole of the contracted bulk covariance."""

from fractions import Fraction as F
from pathlib import Path
import json

from global_fredholm_reverse_profile_40 import add, sub, mul, norm2, sqrt_upper


def scale(z, c):
    return z[0] * c, z[1] * c


def main():
    p = F(9, 10), -F(1, 4)
    center = -F(2474235, 10000000), F(573129, 10000000)
    radius = F(1, 1000000)
    z2, p2 = mul(center, center), mul(p, p)
    value = sub(sub(add(mul(z2, center), scale(mul(p, z2), 3)), scale(mul(p, center), 3)), p2)
    derivative = sub(add(scale(z2, 3), scale(mul(p, center), 6)), scale(p, 3))
    quadratic_coefficient = scale(add(center, p), 3)
    constant_upper = sqrt_upper(norm2(value))
    quadratic_upper = sqrt_upper(norm2(quadratic_coefficient))
    # A rational lower bound avoids any floating-point root computation.
    derivative_lower = F(15, 4)
    assert derivative_lower**2 < norm2(derivative)
    remainder = constant_upper + quadratic_upper * radius**2 + radius**3
    assert remainder < derivative_lower * radius

    modulus_upper = sqrt_upper(norm2(center)) + radius
    assert modulus_upper < F(127, 500)  # 0.254
    assert F(127, 500) < F(99, 350) < F(2, 7)

    # On |x|<=51/200, every k>=2 covariance denominator stays nonzero.
    disk_radius, s_lower = F(51, 200), F(93, 100)
    assert F(127, 500) < disk_radius
    higher_relative_error = 2 * (
        3 * (disk_radius / s_lower)**2
        + (disk_radius**3 / s_lower**2)**2
    ) / (1 - disk_radius**2)**3
    assert higher_relative_error < F(14, 25) < 1
    higher_error_sum = 2 / (1 - disk_radius**2)**3 * (
        3 * (disk_radius / s_lower)**2 / (1 - disk_radius / s_lower)
        + (disk_radius**3 / s_lower**2)**2 / (1 - disk_radius**3 / s_lower**2)
    )

    result = {
        "status": "passed; exact integer/rational inequalities only",
        "polynomial": "x^3+3p x^2-3p x-p^2, p=9/10-i/4",
        "rouche_center": [str(v) for v in center],
        "rouche_radius": str(radius),
        "constant_residual_upper": float(constant_upper),
        "linear_coefficient_modulus_lower": str(derivative_lower),
        "rouche_remainder_upper": float(remainder),
        "rouche_linear_boundary_lower": float(derivative_lower * radius),
        "zero_modulus_upper": float(modulus_upper),
        "higher_mode_disk_radius": str(disk_radius),
        "higher_mode_relative_error_upper": float(higher_relative_error),
        "higher_mode_total_error_sum_upper": float(higher_error_sum),
        "conclusion": "The scalar contracted-bulk Gaussian product has a simple pole at |x|<127/500<|x*|<2/7; modes k>=2 are analytic and nonzero there.",
        "scope": "This certifies a singular covariance factor and an obstruction to its separate Taylor transfer. It does not assert a pole of the exact physical sector or prove that every singularity survives the remaining rank-N integral.",
    }
    path = Path(__file__).with_name("global-fredholm-bulk-pole-45.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
