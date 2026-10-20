# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Certify the full-source modulus witness in finite-beta-gate-complement.md."""

from flint import acb, arb, ctx


def main():
    ctx.prec = 192
    pi = arb.pi()
    beta = pi / arb(15).sqrt()
    alpha = 2 * pi / 5
    root = acb(0, alpha).exp()
    angular = acb(-beta, -pi / 5).exp()
    electric = angular * root**2
    radius = (-beta).exp()
    half_width = arb(1) / 2
    field = arb(3)
    cutoff = 40

    def coupling(mode):
        return (1 - root**mode) * (
            1 - (1 - electric**mode) ** 2 / (1 - angular**mode) ** 2
        )

    chi = coupling(1).sqrt().real
    action = 2 * chi * field.sqrt() * half_width.sin() / half_width - field
    for mode in range(1, cutoff + 1):
        moment = (mode * half_width).sin() / (mode * half_width)
        scalar = (mode * alpha).cos() - 1
        regular = coupling(mode).real if mode >= 2 else arb(0)
        action += (scalar + regular) * moment**2 / mode

    scalar_tail = 1 / (half_width**2 * cutoff**2)
    regular_tail = (
        12
        * radius ** (cutoff + 1)
        / (
            (cutoff + 1)
            * (1 - radius)
            * (1 - radius ** (cutoff + 1)) ** 2
        )
    )
    lower = action - scalar_tail - regular_tail
    pressure = 3 * beta / 2
    assert lower > arb("1.48")
    assert pressure < arb("1.217")
    assert lower - pressure > arb("0.263")
    print(f"finite_sum = {action}")
    print(f"scalar_tail_bound = {scalar_tail}")
    print(f"regular_tail_bound = {regular_tail}")
    print(f"certified_rate_lower = {lower}")
    print(f"target_pressure = {pressure}")


if __name__ == "__main__":
    main()
