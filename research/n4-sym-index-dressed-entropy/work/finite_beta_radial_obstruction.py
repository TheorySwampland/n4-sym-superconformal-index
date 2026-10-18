# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Certify the two-moment obstruction on every ordered radial contour.

Run with ``uv run research/n4-sym-index-dressed-entropy/work/finite_beta_radial_obstruction.py``.
The proof averages against a degree-two density, so no source tail is truncated.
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

    regular = {}
    scalar_defect = {}
    derivative = {}
    for mode in (1, 2):
        regular[mode] = (
            (1 - scalar**mode)
            * (1 - (1 - electric**mode) ** 2 / (1 - angular**mode) ** 2)
        ).real
        scalar_defect[mode] = 1 - (scalar**mode).real
        slow_radius = (-(beta - delta0 / 2) * mode).exp()
        derivative[mode] = (
            mode
            * (6 * slow_radius + 4 * slow_radius**2)
            / (1 - radius**mode) ** 2
        )

    assert delta0 * derivative[1] < arb("0.092")
    assert delta0 * derivative[2] < arb("0.035")
    assert regular[1] - delta0 * derivative[1] > 3
    assert regular[2] - delta0 * derivative[2] > -1
    assert regular[2] + delta0 * derivative[2] < 0
    assert beta.cosh() < arb("1.35")

    lower = (
        regular[1] / 2
        + regular[2] / 32
        - scalar_defect[1] / 4
        - scalar_defect[2] / 64
    )
    pressure = 3 * beta / 2
    assert arb("1.49170963837720299327") < lower
    assert lower < arb("1.49170963837720299329")
    assert lower - pressure > arb("0.27497603558511942418")

    print(f"precision_bits = {ctx.prec}")
    print(f"beta = {beta}")
    for mode in (1, 2):
        print(f"b_{mode} = {regular[mode]}")
        print(f"J_{mode} = {derivative[mode]}")
        print(f"delta0_J_{mode} = {delta0 * derivative[mode]}")
    print(f"cosh_beta = {beta.cosh()}")
    print(f"radial_modulus_lower = {lower}")
    print(f"formal_pressure = {pressure}")
    print(f"positive_gap = {lower - pressure}")
    print("all_certificates_passed = True")


if __name__ == "__main__":
    main()
