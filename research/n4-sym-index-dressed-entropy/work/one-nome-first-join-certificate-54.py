"""Actual psi47 blend and psi45 extension of the new connected inner cover.

Uses the already-certified new54 full-tail point and interval machinery.
No constant-phase extrapolation, old cell rerun, or covariance optimization.
Run: uv run --with python-flint --with numpy python <this-file>.
"""

import argparse
from decimal import Decimal
import importlib.util
import json
from pathlib import Path
import time

WORK = Path(__file__).parent
spec = importlib.util.spec_from_file_location(
    "inner54", WORK/"one-nome-connected-inner-certificate-54.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)
arb, acb = core.arb, core.acb
PHI = (arb(2)/3).atan()
PSI_ZERO = -(1-core.F_SOURCE[0]).arg()/2
SINE_ZERO = PSI_ZERO.sin()
HEIGHT_CAP = arb(49)/100
KAPPA = 4*SINE_ZERO*SINE_ZERO/(HEIGHT_CAP*HEIGHT_CAP)


def original_phase(r):
    return (SINE_ZERO*(1-r*r)/((1-r*r)**2+KAPPA*r*r).sqrt()).asin()


def actual_phase(radius_text):
    r = arb(radius_text)
    decimal = Decimal(radius_text)
    if decimal <= Decimal("0.36"):
        return PHI
    old = original_phase(r)
    if decimal >= Decimal("0.37"):
        return old
    t = (r-arb("0.36"))/arb("0.01")
    left = (-1/t).exp()
    right = (-1/(1-t)).exp()
    step = left/(left+right)
    return (1-step)*PHI+step*old


def path_panel(left_text, right_text):
    left, right = Decimal(left_text), Decimal(right_text)
    midpoint, h = (left+right)/2, (right-left)/2
    r = arb(str(midpoint), str(h))
    rmax = arb(right_text)
    d = (1-r*r)**2+KAPPA*r*r
    u = SINE_ZERO*(1-r*r)/d.sqrt()
    u_prime = -SINE_ZERO*KAPPA*r*(1+r*r)/(d*d.sqrt())
    original_derivative = abs(u_prime)/(1-u*u).sqrt()
    if right <= Decimal("0.37"):
        assert left >= Decimal("0.36")
        # For the exact exp(-1/t) step, 0 <= step' <= 2 on [0,1].
        gap = abs(PHI-original_phase(r))
        phase_derivative = 200*gap+original_derivative
        height = 2*rmax*PHI.sin()/(1-rmax*rmax)
    else:
        assert left >= Decimal("0.37")
        phase_derivative = original_derivative
        height = HEIGHT_CAP/(
            1+(HEIGHT_CAP/(2*SINE_ZERO))**2*(1/rmax-rmax)**2).sqrt()
    speed = (1+rmax*rmax*phase_derivative*phase_derivative).sqrt()
    assert height < core.NESTING
    return midpoint, h, speed, height


def certify(left_text, right_text):
    midpoint, h, speed, height = path_panel(left_text, right_text)
    phase = actual_phase(str(midpoint))
    c = arb(str(midpoint))*acb(phase.cos(), phase.sin())
    point = core.point_data(str(midpoint), center_value=c)
    control = core.choose_control_radius(point)
    panel = core.panel_certificate(
        point, str(h), control,
        displacement_upper=arb(core.upper(arb(str(h))*speed)),
        radius_upper=arb(right_text), height_upper=arb(core.upper(height)))
    if panel is None:
        return None, point
    return {
        **point["metadata"], **panel,
        "left": left_text, "right": right_text,
        "actual_phase_interval": core.bounds(phase),
        "actual_center_real_interval": core.bounds(c.real),
        "actual_center_imaginary_interval": core.bounds(c.imag),
        "path_speed_upper": core.upper(speed),
        "path_height_upper": core.upper(height),
        "phase_family": "exact psi47 exp(-1/t) blend" if Decimal(right_text) <= Decimal("0.37") else "exact psi45",
        "quadratic_rate_lower": core.lower(
            -arb(panel["complete_rate_upper"])/arb(right_text)**2),
    }, point


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--probe", action="store_true")
    parser.add_argument("--stop", default="0.45")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    if args.probe:
        result = []
        for left, right in (("0.4498", "0.45"), ("0.3649", "0.3651")):
            row, point = certify(left, right)
            result.append({"cell": row, "point": point["metadata"]})
        record = {"status": "New actual-path interval assessments; not a connected cover.",
                  "case": result}
        target = WORK/"one-nome-first-join-assessment-54.json"
        target.write_text(json.dumps(record, indent=2)+"\n")
        print(json.dumps(record, indent=2), flush=True)
        return
    assert args.stop == "0.45"
    assessment_path = WORK/"one-nome-first-join-assessment-54.json"
    assessment = json.loads(assessment_path.read_text())
    reused = {}
    for case in assessment["case"]:
        row = case["cell"]
        assert row and row["negative"]
        row = {**row, "proof_input": assessment_path.name}
        reused[(row["left"], row["right"])] = row
    assert set(reused) == {("0.3649", "0.3651"), ("0.4498", "0.45")}
    queue = []

    def subdivision(left_text, right_text, width_text):
        left, right, width = Decimal(left_text), Decimal(right_text), Decimal(width_text)
        while left < right:
            stop = min(left+width, right)
            queue.append((str(left), str(stop), None))
            left = stop

    subdivision("0.36", "0.3649", "0.0002")
    queue.append(("0.3649", "0.3651", reused[("0.3649", "0.3651")]))
    subdivision("0.3651", "0.37", "0.0002")
    subdivision("0.37", "0.4498", "0.001")
    queue.append(("0.4498", "0.45", reused[("0.4498", "0.45")]))
    output = Path(__file__).with_suffix(".json")
    rows = []
    if args.resume and output.exists():
        record = json.loads(output.read_text())
        assert record["requested_interval"] == ["0.36", "0.45"]
        rows = record["cell"]
        for row, (left, right, _) in zip(rows, queue):
            assert Decimal(row["left"]) == Decimal(left)
            assert Decimal(row["right"]) == Decimal(right)
    started = time.monotonic()

    def save(status):
        record = {
            "status": status,
            "configuration": {
                "precision_bits": core.ctx.prec, "rows": core.J,
                "vector_columns": core.M, "p_cutoff": core.P_CUTOFF,
                "remaining_source_cutoff": core.SOURCE_CUTOFF,
                "coefficient_radius": "1.2",
                "phase": "actual psi47 on [.36,.37], exact psi45 thereafter",
            },
            "computation_thread_limit": 1,
            "requested_interval": ["0.36", "0.45"],
            "certified_through": rows[-1]["right"] if rows else "0.36",
            "cell_count": len(rows),
            "new_cell_count": sum("proof_input" not in row for row in rows),
            "reused_new54_cell_count": sum("proof_input" in row for row in rows),
            "minimum_complete_gap_lower": min([
                float(row["complete_gap_rational"].split('/')[0])/1000
                for row in rows]+[1.0]),
            "minimum_quadratic_rate_lower": min([
                row["quadratic_rate_lower"] for row in rows]+[10.0]),
            "maximum_rate_upper": max([
                row["complete_rate_upper"] for row in rows]+[-10.0]),
            "maximum_center_Jacobian_factor_upper": max([
                row["path_speed_upper"] for row in rows]+[1.0]),
            "new_point_seconds_total": sum(row["point_seconds"] for row in rows
                                           if "proof_input" not in row),
            "current_process_seconds": time.monotonic()-started,
            "cell": rows,
            "scope": "Complete actual-path operator, source, and scalar bound including every infinite tail and the actual center Jacobian. Original coarea and trace-class Gaussian prefactor are unchanged.",
        }
        output.write_text(json.dumps(record, indent=2)+"\n")
        return record

    for left, right, previous in queue[len(rows):]:
        if previous is None:
            row, point = certify(left, right)
            if row is None or not row["negative"]:
                print(json.dumps({"failed_interval": [left, right], "cell": row,
                                  "point": point["metadata"]}, indent=2), flush=True)
                save("Incomplete actual-path cover: the displayed new cell did not certify.")
                raise AssertionError("Actual-path cover incomplete.")
        else:
            row = previous
        rows.append(row)
        save("In progress: every displayed actual-path cell passed; target not yet complete.")
        if len(rows) % 10 == 0 or Decimal(right) in (Decimal("0.37"), Decimal("0.45")):
            print(json.dumps({"certified_through": right, "cells": len(rows),
                              "rate_upper": row["complete_rate_upper"],
                              "complete_gap": row["complete_gap_rational"],
                              "seconds": time.monotonic()-started}), flush=True)
    assert Decimal(rows[0]["left"]) == Decimal("0.36")
    assert Decimal(rows[-1]["right"]) == Decimal("0.45")
    for previous, following in zip(rows, rows[1:]):
        assert Decimal(previous["right"]) == Decimal(following["left"])
    result = save("Successful outward complete-operator certificate on the actual connected first join [.36,.45].")
    assert result["minimum_complete_gap_lower"] > 0
    assert result["minimum_quadratic_rate_lower"] > 0
    assert result["maximum_center_Jacobian_factor_upper"] < 9
    print(json.dumps({key: value for key, value in result.items() if key != "cell"}, indent=2), flush=True)


if __name__ == "__main__":
    main()
