"""Rational certificate for the weighted Whittaker degree bound.

Run with uv run python <this-file>.  The analytic operator proof is in the
companion note; this file checks its all-mode threshold at the two physical
parameters and executes the existing complete-source certificate unchanged.
"""

from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
import json
import runpy


source_path = Path(__file__).with_name("one-nome-source-contraction-31.py")
with redirect_stdout(StringIO()):
    source = runpy.run_path(str(source_path))

Interval = source["Interval"]
exp_minus = source["exp_minus"]
trig = source["trig"]
pi = source["pi"]
decimal_bounds = source["decimal_bounds"]

angle = F(5, 102) * pi
cosine = trig(angle)
sine = trig(angle, sine=True)
output = {"complete_source_certificate": "passed", "point": []}

for theta, first_enclosure, rest_enclosure, chosen_base, source_weight in [
    (F(13, 10), (F("1.95508938860"), F("1.95508938861")),
     (F("1.39570561888"), F("1.39570561889")), F(2), F(7, 6)),
    (F(2), (F("1.50314925895"), F("1.50314925896")),
     (F("1.27757521376"), F("1.27757521377")), F(8, 5), F(12, 5)),
]:
    radius = exp_minus(3 * theta / 51)
    real_c = 1 - radius * cosine
    imag_c = radius * sine
    assert real_c.lo > 0
    first_square = 1 + (imag_c / real_c) ** 2
    rest_fourth = 1 / (1 - radius ** 4)

    # The first mode equals |1-p|/(1-Re p); all modes m>=2 are at
    # most (1-|p|^4)^(-1/4), by the disk-geometry inequality in the note.
    lo, hi = first_enclosure
    assert lo ** 2 < first_square.lo
    assert first_square.hi < hi ** 2
    rest_lo, rest_hi = rest_enclosure
    assert rest_lo ** 4 < rest_fourth.lo
    assert rest_fourth.hi < rest_hi ** 4
    assert rest_hi < lo
    assert hi < chosen_base

    if theta == 2:
        assert chosen_base < source_weight
        assert chosen_base / source_weight == F(2, 3)
    else:
        assert source_weight < lo

    output["point"].append({
        "theta": str(theta),
        "R_star_interval": decimal_bounds(Interval(lo, hi)),
        "all_mode_from_two_upper_interval": decimal_bounds(
            Interval(rest_lo, rest_hi)),
        "admissible_operator_base": str(chosen_base),
        "certified_source_weight": str(source_weight),
        "operator_base_below_source_weight": chosen_base < source_weight,
    })

print(json.dumps(output, indent=2))
