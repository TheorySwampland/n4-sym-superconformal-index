# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Certify the two-moment bounds in finite-beta-conditional-concentration.md."""

from flint import acb, arb, ctx


def main():
    ctx.prec = 192
    pi = arb.pi()
    beta = pi / arb(15).sqrt()
    alpha = 2 * pi / 5
    root = acb(0, alpha).exp()
    angular = acb(-beta, -pi / 5).exp()
    electric = angular * root**2

    def coupling(mode):
        activity = 1 - (1 - electric**mode) ** 2 / (1 - angular**mode) ** 2
        return (1 - root**mode) * activity

    chi = coupling(1).sqrt().real
    first = 1 - alpha.cos()
    second = (1 - (2 * alpha).cos() - coupling(2).real) / 2
    pressure = 3 * beta / 2
    assert first > 0
    assert second > 0
    assert pressure > arb("1.2167336")
    assert chi**2 < arb("3.567")

    def derivative(field, moment):
        return 2 * chi * field.sqrt() - 2 * first * moment - 8 * second * moment * (2 * moment**2 - 1)

    def action(field, moment):
        return 2 * chi * field.sqrt() * moment - field - first * moment**2 - second * (2 * moment**2 - 1) ** 2

    for label, field_text, left_text, right_text, upper_text in (
        ("low_tail", "0.6", "0.78661547", "0.78661548", "1.204443"),
        ("high_tail", "6.6", "0.96885047", "0.96885048", "1.205758"),
    ):
        field = arb(field_text)
        left = arb(left_text)
        right = arb(right_text)
        assert left > 1 / arb(2).sqrt()
        assert right < 1
        assert derivative(field, left) > 0
        assert derivative(field, right) < 0
        # The derivative is strictly decreasing on [1/sqrt(2), 1].
        interval = arb((left + right) / 2, (right - left) / 2)
        value = action(field, interval)
        assert value < arb(upper_text)
        assert value > 1
        assert derivative(field, 1 / arb(2).sqrt()) > 0
        print(f"{label}_maximizer = {interval}")
        print(f"{label}_rate = {value}")

    compatible_cut = arb("9.9")
    assert derivative(compatible_cut, arb(1)) > 0
    compatible_rate = action(compatible_cut, arb(1))
    assert compatible_rate < arb("0.063189")
    assert 1 - chi / arb("6.6").sqrt() > arb("0.26")
    print(f"chi = {chi}")
    print(f"first_penalty = {first}")
    print(f"second_penalty = {second}")
    print(f"compatible_tail_rate = {compatible_rate}")
    print(f"target_pressure = {pressure}")


if __name__ == "__main__":
    main()
