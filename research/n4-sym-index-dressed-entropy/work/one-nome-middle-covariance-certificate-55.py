"""Complete fixed-Gram covariance certificate on the actual middle profile.

Run with uv run --with python-flint --with numpy python <this-file>.
Only a rational rank-one Gram is added to the complete batch-54 engine.
All accepted gaps, sources, rates, and infinite tails use outward Arb balls.
"""

import argparse
from decimal import Decimal
import importlib.util
import json
import math
from pathlib import Path
import time

WORK = Path(__file__).parent
spec = importlib.util.spec_from_file_location(
    "join54", WORK/"one-nome-first-join-certificate-54.py")
path = importlib.util.module_from_spec(spec)
spec.loader.exec_module(path)
core = path.core
arb, acb, arb_mat = core.arb, core.acb, core.arb_mat
core.J = 128
core.COEFFICIENT_RADIUS = arb("1.1")
core.SQRT_K = [arb(k).sqrt() for k in range(1, core.J+1)]
core.BINOMIAL = [[math.comb(k-1, n-1) if n <= k else 0
                  for n in range(1, core.M+1)] for k in range(1, core.J+1)]
GRAM_NUMERATOR = [
    2398884, 75850559, -43174752, 14155937, 2512798, -10499949,
    12950766, -12365898, 10433221, -8147020, 6016860, -4250915,
    2889488, -1896377, 1199662, -728860, 423469, -230502,
    112222, -44473, 10494, 8878, -14908, 21330,
]
GRAM_DENOMINATOR = 100000000


def fixed_gram(numerator=7, denominator=5):
    scale = arb(numerator)/denominator
    g = [arb(value)/GRAM_DENOMINATOR for value in GRAM_NUMERATOR]
    size = len(g)
    q0 = scale*sum((g[k-1]*g[k-1]/k for k in range(1, size+1)), arb(0))
    eta = arb_mat(core.J-1, 1)
    for n in range(2, size):
        eta[n-2, 0] = scale*arb(n).sqrt()*sum((
            g[k-1]*g[k+n-1]/arb(k*(k+n)).sqrt()
            for k in range(1, size-n+1)), arb(0))
    compressed = arb_mat(core.J-1, core.J-1)
    for i in range(1, size):
        for j in range(1, size):
            compressed[i-1, j-1] = scale*g[i]*g[j]
    return compressed, eta, q0


def derivative_bound(radius_upper, height_upper):
    r, y = radius_upper, height_upper
    a = (1+y*y).sqrt()
    b = y+a
    nu = [core.image_nu(m, y, a) for m in range(core.SOURCE_CUTOFF+2)]
    derivative_rem = sum((
        abs(core.G_SOURCE[m-1])*nu[m]*(nu[m-1]+nu[m+1])
        for m in range(1, core.SOURCE_CUTOFF+1)), arb(0))
    derivative_rem += a*a/b**3*(
        (1+b*b)*core.source_tail(b*b, core.tail_second)
        +(b*b-1)*core.source_tail(b*b, core.tail_first))
    derivative_rem *= 2/(1-r*r)
    derivative_linear = 1/(1-r*r)
    derivative_scalar = 2*r/(1-r*r)
    for m in range(1, core.SOURCE_CUTOFF+1):
        derivative_linear += abs(core.F_SOURCE[m-1])*(
            r**(m-1)*nu[m]+r**m*(nu[m-1]+nu[m+1])/(1-r*r))
        derivative_scalar += 2*abs(core.F_SOURCE[m-1])*r**(2*m-1)
    n = core.SOURCE_CUTOFF+1
    P, Q, X = core.P, core.Q, core.X
    cf = (1/(1-P**n)+(Q/P)**n/(1-Q**n)
          +3*((X/P)**n+(X*X/P)**n)/((1-P**n)*(1-Q**n)))
    z = P*r*b
    assert z < 1
    first, zero = core.tail_first(z), core.tail_zero(z)
    derivative_linear += cf*a*(
        P*first/z+((first-zero)/b**2+(first+zero))/(1-r*r))
    derivative_scalar += 2*cf*P**n*r**(2*n-1)/(1-P*r*r)
    return derivative_rem, derivative_linear, derivative_scalar


def panel_certificate(point, left_text, right_text, gram):
    midpoint, h, speed, height = path.path_panel(left_text, right_text)
    assert Decimal(str(point["metadata"]["center_radius"])) == midpoint
    displacement = arb(core.upper(arb(str(h))*speed))
    height = arb(core.upper(height))
    control_text = core.choose_control_radius(point)
    control = arb(control_text)
    r, c = point["r"], point["c"]
    assert 0 < displacement < control
    control_height = 2*(c.imag+control)/(1-(r+control)**2)
    assert control_height < core.NESTING
    theta = (control-displacement)/(control+displacement)
    drem, dlinear, dscalar = derivative_bound(arb(right_text), height)
    epsilon = (theta*point["vector_error"]+point["remaining_error"]
               +displacement*drem)
    tail_gap = arb(1)/2-epsilon
    if not tail_gap > 0:
        return {"failure": "scalar tail gap", "epsilon_upper": core.upper(epsilon)}
    compressed, eta, q0 = gram
    full = (core.identity(core.J, tail_gap)+theta*point["nystrom"]
            -point["remaining"])
    finite = arb_mat([[full[i, j] for j in range(1, core.J)]
                      for i in range(1, core.J)])+compressed
    midpoint_matrix = core.np.array([
        [float(finite[i, j].mid()) for j in range(core.J-1)]
        for i in range(core.J-1)])
    proposed = min(float(core.np.linalg.eigvalsh(midpoint_matrix)[0]),
                   core.lower(tail_gap))
    gap_integer = math.floor(proposed*1000)-1
    if gap_integer < 10:
        return {"failure": "finite gap", "proposed_gap": proposed,
                "epsilon_upper": core.upper(epsilon)}
    gap = arb(gap_integer)/1000
    assert tail_gap > gap
    pivot = core.ldl_positive(finite-core.identity(core.J-1, gap))
    if pivot is None:
        return {"failure": "Arb LDL", "proposed_gap": proposed}
    w = point["tau"]+eta
    solved = finite.solve(w)
    quadratic = (w.transpose()*solved)[0, 0]
    assert quadratic >= 0
    source_error = point["linear_error"]+displacement*dlinear
    resolvent = (quadratic.sqrt()+source_error/gap.sqrt())**2
    scalar = point["scalar"]+displacement*dscalar
    rate = scalar+q0+resolvent
    return {
        "left": left_text, "right": right_text,
        "radial_center": str(midpoint), "radial_half_width": str(h),
        "path_displacement_upper": core.upper(displacement),
        "path_speed_upper": core.upper(speed),
        "path_height_upper": core.upper(height),
        "complex_control_radius": control_text,
        "complex_control_height_upper": core.upper(control_height),
        "Harnack_factor_lower": core.lower(theta),
        "remaining_derivative_upper": core.upper(drem),
        "linear_derivative_upper": core.upper(dlinear),
        "scalar_derivative_upper": core.upper(dscalar),
        "complete_upper_operator_error": core.upper(epsilon),
        "scalar_infinite_tail_gap_lower": core.lower(tail_gap),
        "complete_gap_rational": f"{gap_integer}/1000",
        "finite_LDL_pivot_lower": pivot,
        "Gram_constant_upper": core.upper(q0),
        "finite_resolvent_quadratic_upper": core.upper(quadratic),
        "complete_source_error_upper": core.upper(source_error),
        "complete_resolvent_upper": core.upper(resolvent),
        "complete_scalar_upper": core.upper(scalar),
        "complete_rate_upper": core.upper(rate),
        "negative": bool(rate < 0),
    }


def new_point(radius_text):
    phase = path.actual_phase(radius_text)
    c = arb(radius_text)*acb(phase.cos(), phase.sin())
    return core.point_data(radius_text, center_value=c)


def configuration(scale):
    return {
        "precision_bits": core.ctx.prec, "rows": core.J,
        "vector_columns": core.M, "p_cutoff": core.P_CUTOFF,
        "remaining_source_cutoff": core.SOURCE_CUTOFF,
        "coefficient_radius": "1.1", "phase": "exact psi54 = psi45 on [.45,.6]",
        "Gram_scale": f"{scale}/5", "Gram_vector_numerator": GRAM_NUMERATOR,
        "Gram_vector_denominator": GRAM_DENOMINATOR,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--probe")
    parser.add_argument("--scale", type=int, default=7)
    parser.add_argument("--width", default="0.001")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    gram = fixed_gram(args.scale)
    if args.probe:
        point = new_point(args.probe)
        r = Decimal(args.probe)
        rows = []
        for htext in ("0.00025", "0.0005", "0.001", "0.002"):
            h = Decimal(htext)
            row = panel_certificate(point, str(r-h), str(r+h), gram)
            rows.append(row)
        record = {"status": "New55 outward complete covariance assessments; not a connected cover.",
                  "configuration": configuration(args.scale),
                  "point": point["metadata"], "panel": rows}
        output = WORK/f"one-nome-middle-covariance-assessment-{args.probe}-{args.scale}-55.json"
        output.write_text(json.dumps(record, indent=2)+"\n")
        print(json.dumps(record, indent=2), flush=True)
        return
    output = Path(__file__).with_suffix(".json")
    rows = []
    reused = []
    for radius, left_text, right_text in (("0.45", "0.45", "0.4505"),
                                          ("0.6", "0.5995", "0.6")):
        filename = f"one-nome-middle-covariance-assessment-{radius}-{args.scale}-55.json"
        assessment = json.loads((WORK/filename).read_text())
        assert assessment["configuration"] == configuration(args.scale)
        panel = next(row for row in assessment["panel"]
                     if row.get("radial_half_width") == "0.0005")
        assert panel["negative"]
        reused.append({**assessment["point"], **panel,
                       "left": left_text, "right": right_text,
                       "proof_input": filename,
                       "parent_certified_interval": [panel["left"], panel["right"]]})
    if args.resume and output.exists():
        previous = json.loads(output.read_text())
        assert previous["configuration"] == configuration(args.scale)
        rows = previous["cell"]
    if not rows:
        rows.append(reused[0])
    left = Decimal(rows[-1]["right"])
    stop, width = Decimal("0.5995"), Decimal(args.width)
    started = time.monotonic()

    def save(status):
        record = {
            "status": status, "configuration": configuration(args.scale),
            "computation_thread_limit": 1,
            "requested_interval": ["0.45", "0.6"],
            "certified_through": str(left), "cell_count": len(rows),
            "new_cell_count": sum("proof_input" not in row for row in rows),
            "reused_new55_cell_count": sum("proof_input" in row for row in rows),
            "minimum_complete_gap_lower": min([
                int(row["complete_gap_rational"].split('/')[0])/1000
                for row in rows]+[1.0]),
            "maximum_rate_upper": max([row["complete_rate_upper"]
                                        for row in rows]+[-10.0]),
            "maximum_center_Jacobian_factor_upper": max([
                row["path_speed_upper"] for row in rows]+[1.0]),
            "new_point_seconds_total": sum(row["point_seconds"] for row in rows
                                           if "proof_input" not in row),
            "current_process_seconds": time.monotonic()-started,
            "cell": rows,
            "scope": "Complete original-frame covariance operator, source, scalar, every infinite tail, and actual path Jacobian. Original positive coarea measure and actual trace-class determinant retained.",
        }
        output.write_text(json.dumps(record, indent=2)+"\n")
        return record

    while left < stop:
        right = min(left+width, stop)
        midpoint = (left+right)/2
        point = new_point(str(midpoint))
        row = panel_certificate(point, str(left), str(right), gram)
        if not row.get("negative", False):
            print(json.dumps({"failed_interval": [str(left), str(right)],
                              "point": point["metadata"], "panel": row}, indent=2), flush=True)
            save("Incomplete connected middle cover: displayed new cell did not certify.")
            raise AssertionError("Connected middle covariance cover incomplete.")
        rows.append({**point["metadata"], **row})
        left = right
        save("In progress: every displayed complete covariance cell passed; target not yet complete.")
        if len(rows) % 5 == 0 or left == stop:
            print(json.dumps({"certified_through": str(left), "cells": len(rows),
                              "complete_rate_upper": row["complete_rate_upper"],
                              "complete_gap": row["complete_gap_rational"],
                              "seconds": time.monotonic()-started}), flush=True)
    if left == stop:
        rows.append(reused[1])
        left = Decimal("0.6")
    assert Decimal(rows[0]["left"]) == Decimal("0.45")
    assert Decimal(rows[-1]["right"]) == Decimal("0.6")
    for previous, following in zip(rows, rows[1:]):
        assert Decimal(previous["right"]) == Decimal(following["left"])
    result = save("Successful outward complete covariance certificate on the connected actual interval [.45,.6].")
    assert result["minimum_complete_gap_lower"] > 0
    assert result["maximum_rate_upper"] < 0
    print(json.dumps({key: value for key, value in result.items() if key != "cell"}, indent=2), flush=True)


if __name__ == "__main__":
    main()
