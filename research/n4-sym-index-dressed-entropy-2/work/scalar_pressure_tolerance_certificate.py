"""Exact rational certificates for scalar-boundary gravitational targets."""

from fractions import Fraction
from math import isqrt
import json


def atan_bounds(x, terms=28):
    value = sum(
        ((-1) ** k * x ** (2 * k + 1) / (2 * k + 1)
         for k in range(terms)),
        Fraction(0),
    )
    error = x ** (2 * terms + 1) / (2 * terms + 1)
    return (value, value + error) if terms % 2 == 0 else (value - error, value)


def log_bounds(x, terms=80):
    z = (x - 1) / (x + 1)
    assert 0 < z < 1
    value = 2 * sum(
        (z ** (2 * k + 1) / (2 * k + 1) for k in range(terms)),
        Fraction(0),
    )
    error = 2 * z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return value, value + error


def sqrt_bounds(value, scale=10**18):
    lower_numerator = isqrt(value.numerator * scale**2 // value.denominator)
    lower = Fraction(lower_numerator, scale)
    upper = Fraction(lower_numerator + 1, scale)
    assert lower * lower <= value < upper * upper
    return lower, upper


def main():
    f = Fraction
    atan5_lower, atan5_upper = atan_bounds(f(1, 5))
    atan239_lower, atan239_upper = atan_bounds(f(1, 239))
    pi_lower = 16 * atan5_lower - 4 * atan239_upper
    pi_upper = 16 * atan5_upper - 4 * atan239_lower
    targets = (
        (f(21, 100), f(151, 150), f(1), f(33, 500000)),
        (f(2, 9), f(23, 22), f(1), f(191, 62500)),
        (f(3, 13), f(43, 40), f(1), f(391, 50000)),
        (f(7, 30), f(27, 25), f(1), f(971, 100000)),
        (f(1, 4), f(17, 15), f(1), f(27, 1000)),
        (f(3, 10), f(21, 16), f(3, 2), f(137, 1000)),
    )
    rows = []
    for radius, parameter, first_charge, required_gap in targets:
        beta_lower, beta_upper = log_bounds(1 / radius)
        root_lower, root_upper = sqrt_bounds((parameter + 1) * (3 * parameter - 1))
        transverse_charge = parameter**3 - parameter
        onset = parameter**3 / 2
        gap_lower = pi_lower * (parameter - 1) * root_lower / 2 - beta_upper * transverse_charge
        gap_upper = pi_upper * (parameter - 1) * root_upper / 2 - beta_lower * transverse_charge
        assert parameter > 1
        assert first_charge > onset
        assert beta_upper < pi_lower / 2
        assert gap_lower > required_gap
        rows.append({
            "radius": str(radius),
            "parameter": str(parameter),
            "first_charge": str(first_charge),
            "second_and_third_charge": str(transverse_charge / 2),
            "scalar_onset": str(onset),
            "certified_strict_gap": str(required_gap),
            "gap_decimal_for_orientation": [float(gap_lower), float(gap_upper)],
            "exact_checks": "PASS",
        })

    # The displayed closed forms in the two principal target rows.
    assert ((f(23, 22) - 1) ** 2 * (f(23, 22) + 1) * (3 * f(23, 22) - 1) / 4
            == f(2115, 968**2))
    assert ((f(17, 15) - 1) ** 2 * (f(17, 15) + 1) * (3 * f(17, 15) - 1) / 4
            == f(128, 75**2))

    # Check the sufficient good-set allowances after exact squaring.
    assert f(46)**2 * f(2, 10**7) < (f(11, 500) - f(1, 1000)) ** 2
    assert f(11, 500) < f(27, 1000)
    assert f(46)**2 * f(8, 3 * 10**9) < (f(3, 1000) - f(1, 2000)) ** 2
    assert f(3, 1000) < f(191, 62500)
    assert log_bounds(f(9, 2))[0] > f(3, 2)
    assert log_bounds(f(4))[0] > 1
    print(json.dumps({
        "status": "PASS",
        "method": "Exact Fraction arithmetic, alternating Machin bounds, positive atanh log bounds, integer square roots",
        "target": rows,
        "good_set_allowance": "PASS",
        "scope": "Gravitational comparison and conditional Cauchy tolerance only; no signed-index pressure estimate",
    }, indent=2))


if __name__ == "__main__":
    main()
