# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Arb certificate for the s=2 finite-temperature real holonomy energy.

Run with ``uv run research/n4-sym-index-dressed-entropy/work/finite_beta_arc.py``.
All displayed numerical enclosures use Arb ball arithmetic.  Infinite regular
Fourier tails use the explicit geometric bounds printed below.  The scalar
and Haar contribution is evaluated exactly through trilogarithms, not a
truncated Fourier series.

Angles in this script are in radians.  The test measure is uniform on
[-1/2, 1/2], so every pair difference stays below the first scalar pole 2*pi/5.
The certificate concerns the modulus of the real-gauge integrand; it makes no
claim about cancellation in the signed index integral.
"""

from flint import acb, arb, ctx


def enclosure(label, center, error):
    """Print outward bounds for a ball-valued center with an absolute tail."""
    print(f"{label}_lower = {(center - error).lower()}")
    print(f"{label}_upper = {(center + error).upper()}")


def main():
    ctx.prec = 192
    cutoff = 60
    pi = arb.pi()
    beta = pi / arb(15).sqrt()
    radius = (-beta).exp()
    scalar_angle = 2 * pi / 5
    half_width = arb(1) / 2

    scalar = acb(0, scalar_angle).exp()
    electric = acb(-beta, 3 * pi / 5).exp()
    angular = acb(-beta, -pi / 5).exp()

    regular = {}
    for mode in range(1, cutoff + 1):
        if mode % 5 == 0:
            # The scalar fifth-root factor vanishes algebraically.
            regular[mode] = arb(0)
            continue
        value = (1 - scalar**mode) * (
            1 - (1 - electric**mode) ** 2 / (1 - angular**mode) ** 2
        )
        regular[mode] = value.real

    def cosine_trilog(angle):
        return acb(0, angle).exp().polylog(3).real

    scalar_energy = (
        cosine_trilog(scalar_angle)
        - arb(3).zeta()
        - (
            cosine_trilog(scalar_angle + 2 * half_width)
            + cosine_trilog(scalar_angle - 2 * half_width)
        )
        / 2
        + cosine_trilog(2 * half_width)
    ) / (2 * half_width**2)

    regular_energy = sum(
        (
            value
            * (mode * half_width).sin() ** 2
            / (half_width**2 * mode**3)
            for mode, value in regular.items()
        ),
        arb(0),
    )

    # |g_m| <= (8*r^m + 4*r^(2m))/(1-r^m)^2.
    first_tail_power = radius ** (cutoff + 1)
    arc_tail = (8 * first_tail_power + 4 * first_tail_power**2) / (
        half_width**2
        * (cutoff + 1) ** 3
        * (1 - first_tail_power) ** 2
        * (1 - radius)
    )

    delta1 = arb(1) / 5
    delta2 = acb(arb(3) / 10, beta / (2 * pi))
    sigma = acb(-arb(1) / 10, beta / (2 * pi))
    formal_pressure = (-acb(0, pi) * delta1 * delta2**2 / sigma**2).real
    arc_energy = scalar_energy + regular_energy
    gap = arc_energy - formal_pressure

    # The weaker bound |g_m| <= 12*r^m/(1-r^m)^2 suffices here.
    tail0 = 12 * first_tail_power / (
        (cutoff + 1) * (1 - radius) * (1 - first_tail_power) ** 2
    )
    tail1 = (
        12
        * first_tail_power
        * ((cutoff + 1) - cutoff * radius)
        / ((1 - radius) ** 2 * (1 - first_tail_power) ** 2)
    )
    kernel_at_zero = sum(
        (value / mode for mode, value in regular.items()), arb(0)
    )
    curvature = -sum(
        (mode * value for mode, value in regular.items()), arb(0)
    )

    negative_cost = arb(0)
    absolute_cost = arb(0)
    for mode, value in regular.items():
        if mode == 1 or mode % 5 == 0:
            continue
        # Each strict sign is certified by disjoint Arb enclosures.
        if value < 0:
            negative_cost -= mode * value
        elif not value > 0:
            raise ArithmeticError(f"Unresolved sign of Re(g_{mode})")
        absolute_cost += mode * abs(value)

    coercivity = regular[1] - negative_cost
    monotonicity = regular[1] - absolute_cost
    fourth_power = radius**4
    fourth_mode_majorant = (8 * fourth_power + 4 * fourth_power**2) / (
        1 - fourth_power
    ) ** 2
    minimum_scalar_gap = 1 - scalar_angle.cos()

    print(f"precision_bits = {ctx.prec}")
    print(f"regular_cutoff = {cutoff}")
    print(f"beta = {beta}")
    print(f"radius = {radius}")
    print(f"arc_half_width_radians = {half_width}")
    print(f"scalar_pair_angle_margin = {scalar_angle - 2 * half_width}")
    print(f"scalar_haar_arc_energy = {scalar_energy}")
    print(f"regular_arc_energy_partial = {regular_energy}")
    print(f"regular_arc_tail_bound = {arc_tail}")
    print(f"formal_pressure = {formal_pressure}")
    enclosure("full_arc_energy", arc_energy, arc_tail)
    enclosure("arc_minus_formal", gap, arc_tail)
    print(f"regular_tail_T0 = {tail0}")
    print(f"regular_tail_T1 = {tail1}")
    enclosure("regular_kernel_at_zero", kernel_at_zero, tail0)
    enclosure("regular_curvature_radians", curvature, tail1)
    enclosure("regular_coercivity_constant", coercivity, tail1)
    enclosure("regular_monotonicity_constant", monotonicity, tail1)
    for mode in range(1, 4):
        full_coefficient = regular[mode] + (mode * scalar_angle).cos() - 1
        print(f"Re_f{mode}_minus_one = {full_coefficient}")
    print(f"regular_fourth_mode_majorant = {fourth_mode_majorant}")
    print(f"minimum_nonfifth_scalar_gap = {minimum_scalar_gap}")
    print(
        "stable_mode_margin_from_four = "
        f"{minimum_scalar_gap - fourth_mode_majorant}"
    )

    assert scalar_angle - 2 * half_width > 0
    assert gap - arc_tail > arb("0.14694709225551532058")
    assert coercivity - tail1 > arb("1.8441593686")
    assert monotonicity - tail1 > arb("0.8110089025")
    assert fourth_mode_majorant < minimum_scalar_gap
    print("certificate = passed")


if __name__ == "__main__":
    main()
