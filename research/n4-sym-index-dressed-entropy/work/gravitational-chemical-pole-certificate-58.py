# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""A full-chemical stationary point and its actual chiral-pole pattern.

This certifies a local stationary point of the formal cubic action, a regular
core on the original sheet, and poles of the exact physical pair kernel.
It does not certify a contributing index saddle or a full-index pressure.
"""

from fractions import Fraction
from itertools import permutations
import json
from pathlib import Path
import time

from flint import acb, arb, ctx


def exact(value):
    value = Fraction(value)
    return arb(value.numerator) / value.denominator


def enclosure(center, radius):
    return exact(center - radius).union(exact(center + radius))


def determinant(matrix):
    size = len(matrix)
    total = arb(0)
    for perm in permutations(range(size)):
        inversions = sum(
            perm[i] > perm[j]
            for i in range(size)
            for j in range(i + 1, size)
        )
        term = arb((-1) ** inversions)
        for i, j in enumerate(perm):
            term *= matrix[i][j]
        total += term
    return total


def data(theta, alpha):
    mu = acb(1, -theta)
    omega1 = acb(arb(1) / 17, -alpha)
    omega2 = 3 * mu - omega1 + acb(0, 2 * arb.pi())
    action = mu**3 / (2 * omega1 * omega2)
    log_derivative = [1 / mu - 1 / omega2] * 3
    log_derivative += [-1 / omega1 + 1 / omega2]
    hessian = []
    for i in range(4):
        row = []
        for j in range(4):
            if i < 3 and j < 3:
                second = 1 / omega2**2
                if i == j:
                    second -= 1 / mu**2
            elif i == j == 3:
                second = 1 / omega1**2 + 1 / omega2**2
            else:
                second = -1 / omega2**2
            row.append(
                -(action * (log_derivative[i] * log_derivative[j] + second)).real
            )
        hessian.append(row)
    gradient = [
        3 * (action * log_derivative[0]).imag,
        (action * log_derivative[3]).imag,
    ]
    reduced_hessian = [
        [3 * (hessian[0][0] + 2 * hessian[0][1]), 3 * hessian[0][3]],
        [3 * hessian[0][3], hessian[3][3]],
    ]
    return mu, omega1, omega2, action, gradient, hessian, reduced_hessian


def main():
    started = time.monotonic()
    ctx.prec = 192
    center = [
        Fraction(16732632256093569, 10**16),
        -Fraction(3209109977740863, 10**16),
    ]
    radius = Fraction(1, 10**12)
    point = data(*(exact(value) for value in center))
    box = data(*(enclosure(value, radius) for value in center))

    # Floating point proposes a rational inverse; every proof inequality below
    # uses exact rational input and outward Arb operations.
    h = [[float(entry.mid()) for entry in row] for row in point[-1]]
    det = h[0][0] * h[1][1] - h[0][1] * h[1][0]
    proposal = [[h[1][1] / det, -h[0][1] / det],
                [-h[1][0] / det, h[0][0] / det]]
    inverse_exact = [[Fraction(str(x)) for x in row] for row in proposal]
    inverse = [[exact(x) for x in row] for row in inverse_exact]
    assert determinant(inverse) > 0
    contraction = [
        [
            arb(int(i == j)) - sum(inverse[i][k] * box[-1][k][j] for k in range(2))
            for j in range(2)
        ]
        for i in range(2)
    ]
    row_norm = [sum(abs(x) for x in row) for row in contraction]
    residual = [
        abs(sum(inverse[i][k] * point[4][k] for k in range(2)))
        for i in range(2)
    ]
    for i in range(2):
        assert row_norm[i] < exact(Fraction(1, 1000))
        assert residual[i] + row_norm[i] * exact(radius) < exact(radius)

    # All four independent phase directions, not only the equal-flavor slice.
    leading_minor = [
        determinant([row[:k] for row in box[5][:k]]) for k in range(1, 5)
    ]
    for k, minor in enumerate(leading_minor, 1):
        assert (-1) ** k * minor > 0

    mu, omega1, omega2, action = box[:4]
    electric = -(action / mu).real
    spin1 = (action / omega1).real
    spin2 = (action / omega2).real
    entropy_scale = (action / mu).imag
    assert electric > 0 and spin1 > 0 and spin2 > 0 and entropy_scale > 0
    assert exact(Fraction(30682646, 10**8)) < action.real
    assert action.real < exact(Fraction(306827, 10**6))
    assert electric < 8

    delta = acb(0, 1) * mu / (2 * arb.pi())
    sigma = acb(0, 1) * omega1 / (2 * arb.pi())
    tau = acb(0, 1) * omega2 / (2 * arb.pi())
    area = sigma.real * tau.imag - tau.real * sigma.imag
    assert area < 0 and (sigma / tau).imag > 0
    coord_a = (delta.real * tau.imag - tau.real * delta.imag) / area
    coord_b = (sigma.real * delta.imag - delta.real * sigma.imag) / area
    bounds_a = [Fraction(-6601, 1000), Fraction(-6599, 1000)]
    bounds_b = [Fraction(4719, 10000), Fraction(4721, 10000)]
    assert exact(bounds_a[0]) < coord_a < exact(bounds_a[1])
    assert exact(bounds_b[0]) < coord_b < exact(bounds_b[1])
    lattice_a, lattice_b = 3 * coord_a - 1, 3 * coord_b - 1

    # The prose proof excludes all k except -1,0 and all m except 0 first.
    # These inequalities are uniform over the complete stationary box.
    assert lattice_a < 0 and lattice_b > 0
    assert -coord_a + lattice_a < -1       # k >= 1, n >= 0
    assert -coord_b - 2 * lattice_b < -1  # k <= -2, m >= 0
    assert -coord_b - 1 < -1              # k = 0,-1 and m >= 1
    poles = []
    for k, allowed_n in [(0, [6, 7]), (-1, [27, 28])]:
        lower = -coord_a + k * lattice_a
        y = -coord_b + k * lattice_b
        assert -1 < y < 0
        assert lower - (allowed_n[0] - 1) > 1
        assert lower - (allowed_n[-1] + 1) < -1
        for n in allowed_n:
            x = lower - n
            assert -1 < x < 1
            # Vector zeros have coordinates (l+k*h,k*kappa) or
            # (k*h,l+k*kappa), with l,k integral.
            ratio_sigma_family = y / lattice_b
            ratio_tau_family = x / lattice_a
            for ratio in [ratio_sigma_family, ratio_tau_family]:
                lo = int(float(ratio.mid()) // 1)
                assert lo < ratio < lo + 1
            poles.append({"n": n, "m": 0, "k": k,
                          "coordinate": [str(x), str(y)]})

    # The only chiral zeros in this difference parallelogram are k=1,m=0,
    # n=13,14 in u=(n+1)sigma+(m+1)tau-delta+k and their negatives.
    assert 1 - coord_a > 1                 # k <= 0
    assert 1 - coord_b + 2 * lattice_b > 1 # k >= 2
    assert 2 - coord_b + lattice_b > 1     # k=1,m>=1
    zero_y = 1 - coord_b + lattice_b
    assert exact(Fraction(94, 100)) < zero_y < exact(Fraction(95, 100))
    zero_x0 = 1 - coord_a + lattice_a
    assert zero_x0 + 12 < -1 and zero_x0 + 15 > 1
    for n in [13, 14]:
        assert -1 < zero_x0 + n < 1
    for pole in poles:
        y = -coord_b + pole["k"] * lattice_b
        assert abs(y) < exact(Fraction(90, 100))

    sources = []
    for degree in range(1, 6):
        x, p, q = [(-degree * z).exp() for z in [mu, omega1, omega2]]
        sources.append(str(1 - (1 - x)**3 / ((1 - p) * (1 - q))))

    result = {
        "status": "Certified local chemical maximum, regular core, and exact pair-kernel pole pattern",
        "precision_bits": ctx.prec,
        "chemical_radius": ["1", "1", "1", "1/17"],
        "phase_center_exact": list(map(str, center)),
        "phase_box_radius_exact": str(radius),
        "contraction_inverse_exact": [list(map(str, row)) for row in inverse_exact],
        "contraction_row_norm": list(map(str, row_norm)),
        "newton_center_residual": list(map(str, residual)),
        "full_phase_leading_principal_minor": list(map(str, leading_minor)),
        "action": str(action),
        "regular_core": list(map(str, [electric] * 3 + [spin1, spin2])),
        "entropy_scale": str(entropy_scale),
        "additive_potential": list(map(str, [delta, sigma, tau])),
        "parallelogram_coordinate": list(map(str, [coord_a, coord_b])),
        "coordinate_a_strict_bounds": list(map(str, bounds_a)),
        "coordinate_b_strict_bounds": list(map(str, bounds_b)),
        "chiral_pole_representative": poles,
        "include_opposite_poles": True,
        "pole_count": 8,
        "order_at_each_pole": 3,
        "chiral_zero_labels": [[13, 0, 1], [14, 0, 1]],
        "include_opposite_zeros": True,
        "first_five_full_source_modes": sources,
        "wall_seconds": time.monotonic() - started,
        "scope": "Formal chemical action and actual kernel divisor only; no index-cycle incidence or full-index pressure.",
    }
    path = Path(__file__).with_suffix(".json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print("PASS: unique chemical critical point in the stated box; all four phase directions negative.")
    print("PASS: regular original core and eight uncancelled triple chiral poles in the difference parallelogram.")
    print(f"Saved {path.name}; {result['wall_seconds']:.3f} seconds.")


if __name__ == "__main__":
    main()
