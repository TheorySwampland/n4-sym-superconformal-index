# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Validate one fixed seed for the analytic right-tail cone theorem."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from flint import acb, arb, ctx

from complex_gap_schlesinger_ball import ValidatedFlow, load_ball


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


def complex_record(value):
    return {"real": real_record(value.real), "imag": real_record(value.imag)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--anchor", type=Path, default=Path(__file__).with_name("complex-gap-boundary-anchor-ball.json"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("complex-gap-right-tail-seed.json"))
    args = parser.parse_args()
    ctx.prec = 512
    source = json.loads(args.anchor.read_text())
    if source["status"] != "certified_anchor_enclosure":
        raise ArithmeticError("The actual initial anchor is not certified.")
    ell, r = load_ball(source["L"]), load_ball(source["r"])
    w = acb(-ell, -arb.pi())
    state = [acb(r.sqrt()), acb(r.sqrt()), acb(0), acb(0)]
    flow = ValidatedFlow(degree=80)
    path = [acb(-ell, -3), acb(8, -3), acb(8, -arb.pi())]
    for end in path:
        w, state = flow.segment(w, end, state)
    a, b, u = state[:3]
    p, q = a+u, a-u
    tests = {
        "b_distance_to_minus_one_sixth_lt_one_ten_thousandth": abs(b+arb(1)/6) < arb(1)/10000,
        "P_abs_lt_one_twentieth": abs(p) < arb(1)/20,
        "Q_abs_gt_three_fifths": abs(q) > arb(3)/5,
        "Q_abs_lt_two_thirds": abs(q) < arb(2)/3,
    }
    if not all(tests.values()):
        raise ArithmeticError(f"The analytic tail hypotheses were not certified: {tests}")
    result = {
        "status": "certified_right_tail_seed",
        "branch": "fixed marked chi_2 branch entered from the first lower negative-slit anchor",
        "point": "w=8-i*pi on the continued lower finite lip",
        "method": "one fixed directed transfer using the frozen Picard-Cauchy Arb Taylor engine",
        "precision_bits": 512,
        "taylor_degree": 80,
        "anchor": str(args.anchor),
        "path": [complex_record(point) for point in path],
        "a": complex_record(a),
        "b": complex_record(b),
        "u": complex_record(u),
        "P": complex_record(p),
        "Q": complex_record(q),
        "b_plus_one_sixth_abs": real_record(abs(b+arb(1)/6)),
        "P_abs": real_record(abs(p)),
        "Q_abs": real_record(abs(q)),
        "verified_hypothesis": tests,
        "validation": flow.summary(),
    }
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({
        "status": result["status"],
        "b_plus_one_sixth_abs": str(abs(b+arb(1)/6)),
        "P_abs": str(abs(p)),
        "Q_abs": str(abs(q)),
        "steps": flow.steps,
    }), flush=True)


if __name__ == "__main__":
    main()
