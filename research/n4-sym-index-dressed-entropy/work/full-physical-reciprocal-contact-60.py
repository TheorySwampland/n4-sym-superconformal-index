# /// script
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certify the previously unchecked reciprocal contact neighborhood.

Input is the saved outward Batch 59 geometric enclosure, not a rerun of its
endpoint or contact solve. This checks the other outer point and the new
positive-contact tangent condition. It establishes no saddle or pressure.
"""

import json
import math
from pathlib import Path

from flint import acb, arb, ctx

ctx.prec = 256


def enclosure(pair):
    """Enclose both decimal endpoints, conservatively centering at the lower."""
    low, high = [arb(str(value)) for value in pair]
    assert high > low
    return low + arb("0 +/- 1") * (high - low)


def complex_enclosure(value):
    return acb(enclosure(value["real"]), enclosure(value["imaginary"]))


def bounds(value):
    return [
        math.nextafter(float(value.lower()), -math.inf),
        math.nextafter(float(value.upper()), math.inf),
    ]


def complex_bounds(value):
    return {"real": bounds(value.real), "imaginary": bounds(value.imag)}


def main():
    source_path = Path(__file__).with_name("full-physical-one-cut-vector-zero-59.json")
    source = json.loads(source_path.read_text())
    seed = next(case for case in source["case"] if case["name"] == "strong_phase_exact_first_mode_cut")
    local = source["strong_phase_local_jump"]
    p = complex_enclosure(seed["p_interval"])
    d = complex_enclosure(seed["endpoint_d_interval"])
    old_outer = enclosure(local["outer_t_interval"])
    new_outer = enclosure(local["inner_s_interval"])
    x = 1 - d + d * new_outer
    root_x = (x**2 - 1).sqrt()
    exclusion = []
    reciprocal = []

    for factor in range(1, 7):
        v = p**factor
        for sign in [-1, 1]:
            pole = ((1 + v**2) * x + sign * (1 - v**2) * root_x) / (2 * v)
            parameter = (pole - (1 - d)) / d
            item = {
                "factor": factor,
                "branch_sign": sign,
                "inner_parameter_interval": complex_bounds(parameter),
            }
            if factor == 1 and (parameter - old_outer).contains(0):
                reciprocal.append(item)
                continue
            separated = (
                parameter.imag > 0 or parameter.imag < 0
                or parameter.real > 1 or parameter.real < -1
            )
            assert separated, item
            exclusion.append(item)

    assert len(reciprocal) == 1
    assert len(exclusion) == 11
    tail_ratio = enclosure(local["all_factors_from_seven_zero_free_ratio"])
    assert tail_ratio < 1
    derivative = complex_enclosure(local["pole_derivative_interval"])
    assert derivative.real > 1
    assert derivative.imag > 0
    angle = derivative.arg()
    assert angle > 0 and angle < arb("0.01")
    reverse_derivative = 1 / derivative
    assert reverse_derivative.real > 0
    assert reverse_derivative.imag < 0

    result = {
        "status": "Passed new reciprocal-neighborhood and tangent certificates.",
        "precision_bits": ctx.prec,
        "input_certificate": source_path.name,
        "scope": (
            "The existing exact strong-seed contact is isolated at BOTH outer "
            "points. Its logarithmic tangent ratio has strictly positive real "
            "part and angle below 0.01 radians, excluding the perpendicular "
            "positive power-contact geometry. No saddle or pressure is asserted."
        ),
        "new_outer_parameter_interval": bounds(new_outer),
        "reciprocal_contact": reciprocal[0],
        "other_retained_pole_exclusion": exclusion,
        "all_factors_from_seven_zero_free_ratio": bounds(tail_ratio),
        "logarithmic_tangent_ratio_interval": complex_bounds(derivative),
        "logarithmic_tangent_angle_radian_interval": bounds(angle),
        "reciprocal_pole_derivative_interval": complex_bounds(reverse_derivative),
        "perpendicularity_condition_real_part": bounds(derivative.real),
    }
    output_path = Path(__file__).with_suffix(".json")
    output_path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "status": result["status"],
        "output": output_path.name,
        "excluded_other_poles": len(exclusion),
        "tangent_angle": result["logarithmic_tangent_angle_radian_interval"],
        "tangent_real_part": result["perpendicularity_condition_real_part"],
    }, indent=2))


if __name__ == "__main__":
    main()
