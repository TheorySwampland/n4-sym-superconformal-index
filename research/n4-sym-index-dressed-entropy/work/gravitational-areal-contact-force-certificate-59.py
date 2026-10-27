"""Check the new central contact pattern using the existing rational phase bounds."""

from fractions import Fraction as F
from collections import defaultdict
import json
from pathlib import Path


A = (F(-6601, 1000), F(-6599, 1000))
B = (F(4719, 10000), F(4721, 10000))
HALF = F(1, 2)
BOX = (F(1, 12), F(1, 40))


def affine(constant, a=0, b=0):
    lower = upper = F(constant)
    for coefficient, interval in ((F(a), A), (F(b), B)):
        values = [coefficient * endpoint for endpoint in interval]
        lower += min(values)
        upper += max(values)
    return lower, upper


def opposite(interval):
    return -interval[1], -interval[0]


def max_abs(interval):
    return max(map(abs, interval))


def min_abs(interval):
    return F(0) if interval[0] <= 0 <= interval[1] else min(map(abs, interval))


divisor = [("vector origin", 2, (F(0), F(0)), (F(0), F(0)))]


def pair(label, order, x, y):
    divisor.append((label + " +", order, x, y))
    divisor.append((label + " -", order, opposite(x), opposite(y)))


for winding, level in ((1, 20), (1, 21), (2, 41), (2, 42)):
    pair(f"vector {winding}:{level}", 1,
         affine(level - winding, 3 * winding),
         affine(-winding, b=3 * winding))
for level, winding in ((6, 0), (7, 0), (27, -1), (28, -1)):
    pair(f"chiral pole {level}:{winding}", -3,
         affine(-level - winding, -1 + 3 * winding),
         affine(-winding, b=-1 + 3 * winding))
for level in (13, 14):
    pair(f"chiral zero {level}", 3, affine(level, 2), affine(0, b=2))

assert len(divisor) == 21
included, excluded, clearances = [], [], []
for label, order, x, y in divisor:
    inclusion = [HALF - max_abs(interval) - width
                 for interval, width in zip((x, y), BOX)]
    exclusion = [min_abs(interval) - width - HALF
                 for interval, width in zip((x, y), BOX)]
    entry = {"label": label, "signed_order": order,
             "x_enclosure": list(map(str, x)),
             "y_enclosure": list(map(str, y))}
    if min(inclusion) > 0:
        included.append(entry)
        clearances.append(min(inclusion))
    else:
        assert max(exclusion) > 0, label
        excluded.append(entry)
        clearances.append(max(exclusion))

assert len(included) == 5 and len(excluded) == 16
assert sum(entry["signed_order"] for entry in included) == -2
assert min(clearances) == F(29, 10000)

# Every nonzero horizontal divisor row tiles a unit-width coordinate interval.
rows = defaultdict(list)
for label, order, x, y in divisor[1:]:
    rows[(order, y)].append(x)
assert len(rows) == 10
for (order, y), intervals in rows.items():
    assert len(intervals) == 2
    left, right = sorted(intervals)
    assert -1 < left[0] <= left[1] < 0 < right[0] <= right[1] < 1
    assert right[0] - left[0] == right[1] - left[1] == 1

# Each entry is an affine function c + d*b. Their strict order is uniform.
cut_form = [(F(0), F(0)), (F(1, 2), F(-1)),
            (F(3, 2), F(-3)), (F(-5, 2), F(6)),
            (F(-3, 2), F(4)), (F(-1, 2), F(2)),
            (F(1, 2), F(0))]
cut_interval = [affine(c, b=d) for c, d in cut_form]
assert all(left[1] < right[0]
           for left, right in zip(cut_interval, cut_interval[1:]))
band_value = [-4, -1, -2, -1, -4, -1]
b_mid = sum(B) / 2
k_mid = 3 * b_mid - 1
cuts = [c + d * b_mid for c, d in cut_form]
row_mid = [(k_mid, 1), (-k_mid, 1), (2*k_mid, 1), (-2*k_mid, 1),
           (b_mid, -3), (-b_mid, -3), (b_mid+k_mid, -3),
           (-b_mid-k_mid, -3), (2*b_mid, 3), (-2*b_mid, 3)]
for left, right, expected in zip(cuts, cuts[1:], band_value):
    test_y = (left + right) / 2
    assert sum(m for y, m in row_mid if abs(test_y-y) < HALF) == expected
mean_form = [sum(2 * value * (right[j] - left[j])
                 for left, right, value in zip(cut_form, cut_form[1:], band_value))
             for j in (0, 1)]
assert mean_form == [F(-2), F(0)]
result = {
    "status": "Exact rational central contact pattern passed",
    "input_a_bounds": list(map(str, A)),
    "input_b_bounds": list(map(str, B)),
    "central_rectangle_half_width": list(map(str, BOX)),
    "included_divisor": included,
    "excluded_divisor": excluded,
    "minimum_coordinate_clearance": str(min(clearances)),
    "full_force_dbar_multiplier_pi_over_area": -2,
    "half_haar_removed_multiplier_pi_over_area": 2,
    "reduced_force_dbar_multiplier_pi_over_area": -4,
    "reduced_force_positive_boundary_integral": "-pi*i/15",
    "horizontal_row_tiling_count": len(rows),
    "positive_y_cut_affine_in_b": [list(map(str, row)) for row in cut_form],
    "whole_square_contact_defect_band_value": band_value,
    "whole_square_uniform_defect_integral": "-2",
    "any_nonnegative_mass_one_density_defect_range_in_pi_units": [-4, -1],
    "scope": "Continuum force convolution only; no index pressure or finite-rank contact limit.",
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"status": result["status"], "locations": len(divisor),
                  "included": len(included), "clearance": str(min(clearances)),
                  "whole_square_defect_bands": band_value}))
