# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""One validated corrected count on the principal strip with two square indents."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from flint import acb, arb, ctx

from complex_gap_schlesinger_ball import ValidatedFlow, load_ball, show_complex, show_real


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


def isolated_integer(value):
    # Floating point proposes an integer only; outward ball comparisons certify it.
    candidate = round(float(value.real.mid()))
    if not (value.real > arb(candidate)-arb(1)/2
            and value.real < arb(candidate)+arb(1)/2
            and value.imag.contains(0)):
        raise ArithmeticError(f"No integer isolated by the final ball: {value}")
    return candidate


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--anchor", type=Path, default=Path(__file__).with_name("complex-gap-boundary-anchor-ball.json"))
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("complex-gap-indented-count.json"))
    args = parser.parse_args()
    ctx.prec = 512
    source = json.loads(args.anchor.read_text())
    if source["status"] != "certified_anchor_enclosure":
        raise ArithmeticError("The actual anchor is not certified.")
    ell, r = load_ball(source["L"]), load_ball(source["r"])
    w = acb(-ell, -arb.pi())
    state = [acb(r.sqrt()), acb(r.sqrt()), acb(0), acb(0)]
    d, pi = arb(1)/16, arb.pi()
    start = acb(-8, -pi)
    vertices = [
        acb(-d, -pi), acb(-d, -pi+d), acb(d, -pi+d), acb(d, -pi),
        acb(8, -pi), acb(8, pi),
        acb(d, pi), acb(d, pi-d), acb(-d, pi-d), acb(-d, pi),
        acb(-8, pi), start,
    ]
    flow = ValidatedFlow(degree=80)
    result = {
        "status": "validation_in_progress",
        "branch": "fixed marked chi_2 branch from the first lower negative-slit anchor",
        "arithmetic": "python-flint 0.9.0, analytic Picard disk and Cauchy Taylor tail",
        "precision_bits": 512,
        "taylor_degree": 80,
        "anchor": str(args.anchor),
        "geometry": {
            "outer_half_width": 8,
            "outer_half_height": "pi",
            "square_indent_side": "1/16",
            "notch_bound_abs_1_plus_exp_w_squared_lt": "31/3600",
            "notch_auxiliary_disk_radius": "1/8",
        },
        "vertex": [],
        "global_scope_input": "Contact coverage uses the separate left/right tail, upper infinity cone, and lower-half-plane short-match theorems; this file certifies only the indented domain.",
    }
    try:
        # The lower lip is a regular analytic germ on this negative-real interval.
        w, state = flow.segment(w, start, state)
        initial = [value for value in state]
        result["vertex"].append({
            "w": complex_record(w), "state": [complex_record(value) for value in state],
            "accumulated_argument": real_record(flow.phase),
        })
        for end in vertices:
            w, state = flow.segment(w, end, state, count_phase=True)
            result["vertex"].append({
                "w": complex_record(w), "state": [complex_record(value) for value in state],
                "accumulated_argument": real_record(flow.phase),
            })
        u_winding = acb(flow.phase/(2*pi))
        tau_count = (state[3]-initial[3])/acb(0,2*pi)
        contact_count = u_winding+tau_count
        integer = isolated_integer(contact_count)
        tau_integer = isolated_integer(tau_count)
        if integer < 0 or tau_integer < 0:
            raise ArithmeticError("A negative holomorphic divisor count is incompatible with the analytic input.")
        result.update({
            "status": "certified_indented_contact_count",
            "contact_count": integer,
            "canonical_bundle_jump_count": tau_integer,
            "contact_count_enclosure": complex_record(contact_count),
            "u_winding_enclosure": complex_record(u_winding),
            "tau_count_enclosure": complex_record(tau_count),
            "closure_difference": [complex_record(state[j]-initial[j]) for j in range(3)],
        })
    except (ArithmeticError, ValueError, ZeroDivisionError) as error:
        result.update({
            "status": "validation_not_closed",
            "obstruction": str(error),
            "last_w": complex_record(w),
            "last_state": [complex_record(value) for value in state],
        })
    result["validation"] = flow.summary()
    args.output.write_text(json.dumps(result, indent=2)+"\n")
    brief = {key: result[key] for key in (
        "status", "contact_count", "canonical_bundle_jump_count", "obstruction") if key in result}
    if result["status"] == "certified_indented_contact_count":
        brief["contact_count_enclosure"] = show_complex(contact_count)
        brief["tau_count_enclosure"] = show_complex(tau_count)
    brief.update({
        "steps": flow.steps,
        "max_state_radius": show_real(flow.max_radius),
        "min_u_clearance": None if flow.min_clearance is None else show_real(flow.min_clearance),
    })
    print(json.dumps(brief), flush=True)


if __name__ == "__main__":
    main()
