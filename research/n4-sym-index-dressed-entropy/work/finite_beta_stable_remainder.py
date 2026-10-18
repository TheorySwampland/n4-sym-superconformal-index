# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Arb certificate for the full higher-mode remainder at the fifth root.

Run with ``uv run research/n4-sym-index-dressed-entropy/work/finite_beta_stable_remainder.py``.
Only modes 2, 3, and 4 need individual evaluation.  A geometric bound covers
every larger nonresonant mode, and an exact series covers every resonant mode.
"""

from flint import acb, arb, ctx


def main():
    ctx.prec = 192
    pi = arb.pi()
    beta = pi / arb(15).sqrt()
    delta0 = beta / 100
    eta = arb(2) / 5
    radius = (-beta).exp()
    scalar = acb(0, 2 * pi / 5).exp()
    angular = acb(-beta, -pi / 5).exp()
    electric = angular * scalar**2
    minimum_defect = 1 - (2 * pi / 5).cos()

    print(f"precision_bits = {ctx.prec}")
    print(f"beta = {beta}")
    print(f"delta0 = {delta0}")
    for mode, ceiling in ((2, "0.885"), (3, "0.478"), (4, "0.864")):
        regular = (1 - scalar**mode) * (
            1 - (1 - electric**mode) ** 2 / (1 - angular**mode) ** 2
        )
        slow_radius = (-(beta - delta0 / 2) * mode).exp()
        derivative = (
            mode
            * (6 * slow_radius + 4 * slow_radius**2)
            / (1 - radius**mode) ** 2
        )
        ratio = (
            (eta * (mode - 1) + delta0 * mode).exp()
            * (abs(regular) + delta0 * derivative)
            / (1 - (2 * pi * mode / 5).cos())
        )
        assert ratio < arb(ceiling)
        assert ratio < arb("0.89")
        print(f"nonresonant_ratio_{mode} = {ratio}")

    first_decay = beta - 3 * delta0 / 2 - eta
    second_decay = 2 * beta - 2 * delta0 - eta
    assert first_decay > 0
    assert second_decay > 0
    tail_ratio = (
        (-eta).exp()
        * (8 * (-6 * first_decay).exp() + 4 * (-6 * second_decay).exp())
        / ((1 - radius**6) ** 2 * minimum_defect)
    )
    assert tail_ratio < arb("0.723")
    assert tail_ratio < arb("0.89")

    slow = (-(beta - delta0 / 2)).exp()
    weighted_slow = slow * eta.exp()
    assert weighted_slow < 1
    resonant_constant = (
        (-eta).exp()
        * 5
        * weighted_slow**5
        * (1 + slow**5)
        / ((1 - radius**5) ** 2 * (1 - weighted_slow**5) ** 2)
    )
    assert resonant_constant < arb("0.611")

    first_regular = (1 - scalar) * (
        1 - (1 - electric) ** 2 / (1 - angular) ** 2
    )
    first_field = abs(first_regular.sqrt().real)
    formal_pressure = 3 * beta / 2
    assert first_field < arb("1.9")
    assert minimum_defect > arb("0.69")
    assert formal_pressure > arb("1.21")

    print(f"nonresonant_tail_ratio_from_6 = {tail_ratio}")
    print(f"resonant_budget_constant = {resonant_constant}")
    print(f"first_field_real_part = {first_field}")
    print(f"first_scalar_defect = {minimum_defect}")
    print(f"formal_pressure = {formal_pressure}")
    print("all_certificates_passed = True")


if __name__ == "__main__":
    main()
