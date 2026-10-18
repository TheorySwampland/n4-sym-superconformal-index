# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Arb certificate for the fifth-root full-contour modulus upper bound.

Run with ``uv run research/n4-sym-index-dressed-entropy/work/finite_beta_upper.py``.
All infinite-mode estimates are explicit geometric bounds.  No Fourier cutoff,
numerical optimization, or large-rank extrapolation enters the certificate.
"""

from flint import acb, arb, ctx


def main():
    ctx.prec = 192
    pi = arb.pi()
    beta = pi / arb(15).sqrt()
    delta0 = beta / 100
    radius = (-beta).exp()
    scalar = acb(0, 2 * pi / 5).exp()
    angular = acb(-beta, -pi / 5).exp()
    electric = angular * scalar**2

    coefficient = {}
    derivative_bound = {}
    for mode in (1, 2, 3):
        letter = 1 - (
            (1 - scalar**mode)
            * (1 - electric**mode) ** 2
            / (1 - angular**mode) ** 2
        )
        coefficient[mode] = (letter.real - 1) / mode
        s = (-(beta - delta0 / 2) * mode).exp()
        derivative_bound[mode] = (
            1
            - (2 * pi * mode / 5).cos()
            + (6 * s + 4 * s**2) / (1 - radius**mode) ** 2
        )

    first = coefficient[1]
    second = coefficient[2]
    upper = first / 2 - first**2 / (16 * second)
    assert arb("1.74769453472316") < upper
    assert upper < arb("1.74769453472318")
    assert upper < arb("2.23")
    assert first - delta0 * derivative_bound[1] > 0

    first_max = first + delta0 * derivative_bound[1]
    second_max = second + delta0 * derivative_bound[2]
    third_max = coefficient[3] + delta0 * derivative_bound[3]
    assert second_max < arb("-1.19834519")
    assert third_max < arb("-0.47896625")
    assert first_max < -4 * second_max
    for mode, ceiling in ((1, "11.939768"), (2, "3.909286"), (3, "2.487172")):
        assert derivative_bound[mode] < arb(ceiling)

    tail_majorant = (
        8 * (-4 * (beta - 3 * delta0 / 2)).exp()
        + 4 * (-4 * (2 * beta - 2 * delta0)).exp()
    ) / (1 - radius**4) ** 2
    tail_gap = 1 - (2 * pi / 5).cos() - tail_majorant
    assert tail_majorant < arb("0.361546")
    assert tail_gap > arb("0.32943787")

    fifth = (-5 * (beta - delta0 / 2)).exp()
    resonant_constant = (
        5
        * fifth
        * (1 + fifth)
        / ((1 - radius**5) ** 2 * (1 - fifth) ** 2)
    )
    assert resonant_constant < arb("0.096529")

    upper_derivative = (
        (arb(1) / 2 - first_max / (8 * second_max)) * derivative_bound[1]
        + first_max**2 / (16 * second_max**2) * derivative_bound[2]
    )
    assert upper_derivative < arb("10.861570")
    assert upper_derivative < 11

    print(f"precision_bits = {ctx.prec}")
    print(f"beta = {beta}")
    print(f"delta0 = {delta0}")
    for mode in (1, 2, 3):
        print(f"a_{mode} = {coefficient[mode]}")
        print(f"L_{mode} = {derivative_bound[mode]}")
    print(f"two_mode_upper = {upper}")
    print(f"gap_below_2_23 = {arb('2.23') - upper}")
    print(f"nonresonant_tail_majorant = {tail_majorant}")
    print(f"nonresonant_tail_gap = {tail_gap}")
    print(f"resonant_budget_constant = {resonant_constant}")
    print(f"upper_derivative_bound = {upper_derivative}")
    print("all_certificates_passed = True")


if __name__ == "__main__":
    main()
