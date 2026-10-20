# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Certify the new constants in finite-beta-conditional-gap.md."""

from flint import acb, arb, ctx


def main():
    ctx.prec = 192
    pi = arb.pi()
    beta = pi / arb(15).sqrt()
    scalar = acb(0, 2 * pi / 5).exp()
    angular = acb(-beta, -pi / 5).exp()
    electric = angular * scalar**2
    first_activity = 1 - (1 - electric) ** 2 / (1 - angular) ** 2
    damping = 1 - first_activity.real
    bulk = beta / 10
    weighted_gap = 7 * beta / 5
    gap = weighted_gap + damping / 4
    suppressed_annulus = bulk - damping / 4

    assert arb("0.73909434906130") < first_activity.real
    assert first_activity.real < arb("0.73909434906131")
    assert arb("0.26090565093869") < damping
    assert damping < arb("0.26090565093870")
    assert arb("1.13561802927261") < weighted_gap
    assert weighted_gap < arb("1.13561802927262")
    assert arb("1.20084444200728") < gap
    assert gap < arb("1.20084444200729")
    assert arb("0.01588916078479") < suppressed_annulus
    assert suppressed_annulus < arb("0.01588916078480")
    assert arb("0.611") * beta / 100 < arb("0.005")

    for name, value in (
        ("first_activity", first_activity),
        ("laplace_damping", damping),
        ("unrestricted_bulk_rate", bulk),
        ("required_weighted_gap_rate", weighted_gap),
        ("required_gap_rate", gap),
        ("annulus_rate_if_gap_subexponential", suppressed_annulus),
    ):
        print(f"{name} = {value}")


if __name__ == "__main__":
    main()
