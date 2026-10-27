# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Outward full gravitational pressure bound and fixed interior charge witness.

The global reduction and unique positive spin root are proved in
gravitational-electric-symmetrization-57.md. This script covers the remaining
electric interval using that root and a complete envelope derivative bound.
"""

from fractions import Fraction
import json
from pathlib import Path
import time

from flint import arb, ctx


def exact(value: Fraction | int) -> arb:
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def ball(left: Fraction, right: Fraction) -> arb:
    return exact(left).union(exact(right))


def data(x: arb) -> tuple[arb, arb, arb, arb]:
    d0 = 4 * x**2 - 1
    d1 = -2 * x * (4 * x**2 - 3)
    b0 = 2 * arb.pi() * (1 - x**2).sqrt() * d0 - 6 * x
    b1 = 6 * arb.pi() * x * (3 - 4 * x**2) / (1 - x**2).sqrt() - 6
    return d0, d1, b0, b1


def polynomial(x: arb, r: arb) -> arb:
    _, d, b, _ = data(x)
    return 2 * r**4 / 17 - (b - d / 17) * r**3 + (b - 50 * d / 17) * r - arb(100) / 17


def root_range(x: arb, steps: int = 48) -> arb:
    """Enclose all positive-pressure spin roots over the supplied x interval."""
    assert polynomial(x, arb(128)) > 0
    left, right = Fraction(7), Fraction(128)
    for _ in range(steps):
        middle = (left + right) / 2
        if middle**2 <= 50 or polynomial(x, exact(middle)) < 0:
            left = middle
        else:
            right = middle
    lower = left
    left, right = Fraction(7), Fraction(128)
    for _ in range(steps):
        middle = (left + right) / 2
        if middle**2 > 50 and polynomial(x, exact(middle)) > 0:
            right = middle
        else:
            left = middle
    return ball(lower, right)


def functional(x: arb, r: arb) -> arb:
    denominator, d, b, _ = data(x)
    return (r + 1 / r + d) * (b - r / 17 - 50 / (17 * r)) / (2 * denominator**3)


def envelope_derivative(x: arb, r: arb) -> arb:
    denominator, d, b, b1 = data(x)
    a = r + 1 / r + d
    h = b - r / 17 - 50 / (17 * r)
    return (-6 * denominator * h + a * b1 - 24 * x * a * h / denominator) / (2 * denominator**3)


def point_maximum(x: Fraction, chi: arb) -> arb:
    value = exact(x)
    b = data(value)[2]
    if b < chi:
        return arb(0)
    assert b > chi, "Point comparison needs more precision"
    return functional(value, root_range(value, 128))


def core(q: Fraction, spin_two: Fraction) -> tuple[Fraction, Fraction, Fraction]:
    spin_one = (32 * q**3 + 6 * q**2 - (6 * q + 1) * spin_two) / (6 * q + 1 + 2 * spin_two)
    a = 3 * q**2 - (spin_one + spin_two) / 2
    p = q**3 + spin_one * spin_two / 2
    assert a > 0 and p == (3 * q + Fraction(1, 2)) * a
    assert min(q, spin_one, spin_two) > 0
    return spin_one, a, p


def main() -> None:
    started = time.monotonic()
    ctx.prec = 192
    chi = 2 * arb(50).sqrt() / 17
    domain = (Fraction(3, 4), Fraction(9, 10))
    # The analytic unimodality theorem and these endpoint signs exclude every
    # positive-pressure electric coordinate outside this compact interval.
    for endpoint in domain:
        assert data(exact(endpoint))[2] < chi
    assert data(exact(domain[0]))[3] > 0
    assert data(exact(domain[1]))[3] < 0

    target = Fraction(306827, 1000000)
    stack = [(*domain, 0)]
    accepted = []
    discarded = 0
    visited = 0
    while stack:
        left, right, depth = stack.pop()
        visited += 1
        assert depth <= 35, "Electric cover needs a sharper enclosure"
        x = ball(left, right)
        if data(x)[2] < chi:
            discarded += 1
            accepted.append([str(left), str(right), "nonpositive"])
            continue
        middle = (left + right) / 2
        value = point_maximum(middle, chi)
        derivative = envelope_derivative(x, root_range(x))
        radius = exact((right - left) / 2)
        upper = value + radius * abs(derivative)
        if upper < exact(target):
            accepted.append([str(left), str(right), str(upper)])
        else:
            stack.append((middle, right, depth + 1))
            stack.append((left, middle, depth + 1))

    ordered_cover = sorted(accepted, key=lambda item: Fraction(item[0]))
    assert Fraction(ordered_cover[0][0]) == domain[0]
    assert Fraction(ordered_cover[-1][1]) == domain[1]
    assert all(Fraction(a[1]) == Fraction(b[0]) for a, b in zip(ordered_cover, ordered_cover[1:]))

    # Independent exact rational core close to the maximizing branch gives
    # the lower end of the full pressure enclosure, without an x-uniqueness claim.
    q_ref, j2_ref = Fraction(383021, 250000), Fraction(456489, 1000000)
    j1_ref, a_ref, _ = core(q_ref, j2_ref)
    pressure_lower = 2 * arb.pi() * exact(a_ref).sqrt() - exact(3 * q_ref + (j1_ref + 50 * j2_ref) / 17)
    assert pressure_lower > exact(Fraction(30682646, 100000000))

    q, j2 = Fraction(3, 2), Fraction(9, 20)
    j1, a, p = core(q, j2)
    assert j1 == Fraction(1170, 109) and a == Fraction(5049, 4360)
    dressing = Fraction(1, 1000)
    charge = [q + j2 + 2 * dressing] * 3 + [j1 - j2]
    assert charge == [Fraction(244, 125)] * 3 + [Fraction(22419, 2180)]
    cost = sum(charge[:3]) + charge[3] / 17
    assert cost == Fraction(5986059, 926500)
    gap = 2 * arb.pi() * exact(a).sqrt() - exact(cost)
    assert gap > exact(Fraction(3, 10))

    result = {
        "status": "Passed complete scalar pressure cover and exact fixed interior witness",
        "precision_bits": ctx.prec,
        "chemical_scale": "1",
        "electric_domain_exact": list(map(str, domain)),
        "spin_root_branch": "unique r > sqrt(50)",
        "pressure_strict_lower": "30682646/100000000",
        "pressure_strict_upper": str(target),
        "rational_core_lower_value": str(pressure_lower),
        "lower_core_exact": [str(q_ref)] * 3 + [str(j1_ref), str(j2_ref)],
        "visited_electric_intervals": visited,
        "accepted_electric_intervals": len(accepted),
        "nonpositive_intervals": discarded,
        "cover_contiguous": True,
        "complete_electric_cover": ordered_cover,
        "core_exact": [str(q)] * 3 + [str(j1), str(j2)],
        "core_A_exact": str(a),
        "core_P_exact": str(p),
        "strict_positive_dressing_exact": [str(dressing)] * 5,
        "original_index_charge_exact": list(map(str, charge)),
        "dressed_cost_exact": str(cost),
        "fixed_interior_pressure_gap": str(gap),
        "fixed_interior_gap_strict_lower": "3/10",
        "wall_seconds": time.monotonic() - started,
        "scope": "Full gravitational comparison only; no signed index asymptotic or coefficient equality is certified.",
    }
    target_path = Path(__file__).with_suffix(".json")
    target_path.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Full gravitational pressure: 0.30682646 < P < {exact(target)}")
    print(f"Fixed interior witness gap: {gap}")
    print(f"Complete electric cover: {len(accepted)} intervals; {result['wall_seconds']:.3f} seconds")
    print(f"Saved {target_path.name}")


if __name__ == "__main__":
    main()
