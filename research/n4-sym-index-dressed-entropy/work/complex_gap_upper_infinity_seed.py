# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certify three upper-collar seed inequalities from an existing vertex ball."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from flint import acb, arb, ctx

from complex_gap_schlesinger_ball import load_ball


def complex_ball(record):
    return acb(load_ball(record["real"]), load_ball(record["imag"]))


def real_record(value):
    midpoint, radius, exponent = value.mid_rad_10exp(90)
    return {
        "display": value.str(45),
        "decimal_enclosure": {
            "midpoint_integer": str(midpoint),
            "radius_integer": str(radius),
            "power_of_ten": int(exponent),
        },
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=Path(__file__).with_name("complex-gap-indented-count.json"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("complex-gap-upper-infinity-seed.json"))
    args = parser.parse_args()
    ctx.prec = 512
    source = json.loads(args.source.read_text())
    if source["status"] != "certified_indented_contact_count":
        raise ArithmeticError("The source continuation did not certify its contour.")
    vertex = source["vertex"][8]
    w = complex_ball(vertex["w"])
    a, b, u = [complex_ball(value) for value in vertex["state"][:3]]
    t = 1+w.exp()
    values = {
        "R": abs(t),
        "a_plus_b_abs": abs(a+b),
        "a_minus_b_abs": abs(a-b),
        "u_plus_three_i_over_twenty_abs": abs(u+acb(0,arb(3)/20)),
    }
    tests = {
        "R_lt_one_tenth": values["R"] < arb(1)/10,
        "a_plus_b_abs_lt_seven_twenty_fifths": values["a_plus_b_abs"] < arb(7)/25,
        "a_minus_b_abs_lt_seven_twenty_fifths": values["a_minus_b_abs"] < arb(7)/25,
        "u_plus_three_i_over_twenty_abs_lt_one_five_hundredth":
            values["u_plus_three_i_over_twenty_abs"] < arb(1)/500,
    }
    if not all(tests.values()):
        raise ArithmeticError(f"An upper-cone seed inequality failed: {tests}")
    result = {
        "status": "certified_upper_notch_seed",
        "source": str(args.source),
        "source_vertex_index": 8,
        "point": "w=1/16+i*(pi-1/16), t=1+exp(w)",
        "precision_bits": 512,
        "method": "outward ball arithmetic on existing certified state; no ODE propagation",
        "value": {name: real_record(value) for name,value in values.items()},
        "verified_hypothesis": tests,
        "state": {name: vertex["state"][j] for j,name in enumerate(["a","b","u"])},
    }
    args.output.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({
        "status":result["status"],
        **{name: value.str(25) for name,value in values.items()},
    }),flush=True)


if __name__ == "__main__":
    main()
