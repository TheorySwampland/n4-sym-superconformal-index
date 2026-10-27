# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""New physical exceptional point and complete chiral perturbation constants.

No index integral or previous certificate is evaluated. The analytic bounds
and their physical phase interpretation are proved in the companion note.
"""

from fractions import Fraction
import json
from pathlib import Path
import time

from flint import acb, arb, ctx


def exact(value: Fraction | int) -> arb:
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def unit(angle: arb) -> acb:
    return acb(0, angle).exp()


def geometric_first_moment_tail(r: arb, last: int) -> arb:
    assert 0 < r < 1
    return r**(last + 1) * ((last + 1) - last * r) / (1 - r)**2


def main() -> None:
    started = time.monotonic()
    ctx.prec = 192
    x = (-arb(1)).exp()
    p_mod = (-arb(1) / 17).exp()
    q_mod = (-arb(50) / 17).exp()
    pi = arb.pi()
    p = p_mod * unit(-2 * pi / 25)
    v = unit(-pi / 15)
    z = x**3 * unit(-pi / 5)
    q = z / p
    trace = acb(1, 9) / 10
    numerator = 1 - z - x * v * trace + x**2 * v**2 * trace.conjugate()
    first_mode = 1 - numerator / ((1 - p) * (1 - q))
    assert first_mode.real > exact(Fraction(147, 100))
    assert first_mode.real > exact(Fraction(11, 8))
    discriminant = Fraction(41, 50)**2 - 8 * Fraction(-121, 500) + 18 * Fraction(41, 50) - 27
    assert discriminant == Fraction(-24079, 2500)
    barycentric = [
        exact(Fraction(16, 45)),
        exact(Fraction(29, 90)) + arb(3).sqrt() / 10,
        exact(Fraction(29, 90)) - arb(3).sqrt() / 10,
    ]
    assert all(0 < weight < exact(Fraction(1, 2)) for weight in barycentric)
    distance = (exact(Fraction(253, 25)) - exact(Fraction(27, 10)) * arb(3).sqrt()).sqrt()
    assert distance > exact(Fraction(23, 10))

    last = 128
    constants = []
    for spread in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        growth = exact(spread).exp()
        partial = arb(0)
        higher = arb(0)
        for m in range(1, last + 1):
            term = m * (x**m + x**(2 * m)) * growth**m / (
                (1 - p_mod**m) * (1 - q_mod**m)
            )
            partial += term
            if m >= 2:
                higher += term
        tail = (
            geometric_first_moment_tail(x * growth, last)
            + geometric_first_moment_tail(x**2 * growth, last)
        ) / ((1 - p_mod**(last + 1)) * (1 - q_mod**(last + 1)))
        assert tail > 0
        constants.append({
            "pair_log_modulus_spread_exact": str(spread),
            "retained_modes": last,
            "complete_constant_enclosure": str(partial.union(partial + tail)),
            "higher_mode_constant_enclosure": str(higher.union(higher + tail)),
            "omitted_tail_upper_enclosure": str(tail),
        })

    output = {
        "status": "Passed outward physical exceptional point and complete perturbation-tail certificate",
        "precision_bits": ctx.prec,
        "chemical_scale": "1",
        "p_phase_exact": "-2*pi/25",
        "total_chiral_phase_exact": "-pi/5",
        "chiral_trace_exact": "(1+9*i)/10",
        "chiral_cubic_exact": "w^3-((1+9*i)/10)*w^2+((1-9*i)/10)*w-1",
        "deltoid_discriminant_exact": str(discriminant),
        "trace_modulus_squared_exact": "41/50",
        "first_mode_enclosure": str(first_mode),
        "strict_real_first_mode_lower": "147/100 > 11/8",
        "barycentric_weight_enclosures": [str(z) for z in barycentric],
        "closest_equal_phase_cusp_distance_enclosure": str(distance),
        "complete_chiral_ratio_constants": constants,
        "elapsed_seconds": time.monotonic() - started,
        "scope": "Physical phase geometry and analytic chiral-ratio bounds only. No signed index pressure, cycle incidence, or coefficient-window conclusion is inferred.",
    }
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(output, indent=2) + "\n")
    print(output["status"])
    print("physical first mode:", output["first_mode_enclosure"])
    for item in constants:
        print("spread", item["pair_log_modulus_spread_exact"], "constant", item["complete_constant_enclosure"])


if __name__ == "__main__":
    main()
