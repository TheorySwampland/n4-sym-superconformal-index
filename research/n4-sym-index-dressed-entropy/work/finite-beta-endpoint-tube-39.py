# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Arb geometry and complete-force majorants on one endpoint capsule.

No force quadrature, equilibrium solve, or finite matrix is evaluated.
The segment endpoints and numerical parameters are exact decimals.
"""

import argparse
import json
import os
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"

from flint import acb, arb, ctx

ctx.prec = 160
ctx.threads = 1
HERE = Path(__file__).parent
ii, pi = acb(0, 1), arb.pi()
beta, gamma = pi / arb(15).sqrt(), pi / 5
alpha, bv = 2 * gamma, gamma - ii * beta
p, q = (-beta - ii * gamma).exp(), (2 * ii * gamma).exp()
v = p * q**2
c1 = (1 - q) * (v - p) * (2 - v - p) / (1 - p)**2
ap = p.abs_upper()
b0 = acb(arb("0.8732287215143614"), arb("-0.6160069996394419"))
b1 = acb(arb("0.7444828430811031"), arb("-0.7302720623697617"))
radius = arb("0.002")
rho, rout, ry, rsm = [arb(z) for z in ("1.08", "1.13", "1.4", "1.45")]
SUBDIVISION, CUT = 64, 48


def ellipse(r):
    return (r + 1 / r) / 2, (r - 1 / r) / 2


ao, bo = ellipse(rout)
ay, by = ellipse(ry)
asm, bsm = ellipse(rsm)
poles = [acb(alpha), acb(-alpha), bv, -bv, 2 * bv, -2 * bv]
bases = [(v*v, 1, -6, 2), (q*v, 2, -5, 1),
         (q*p*p, 1, 0, 2), (v, -2, -3, 1), (q*p, -2, -1, 1)]


def lower_min(values):
    seq = iter(values)
    answer = next(seq).lower()
    for value in seq:
        value = value.lower()
        answer = ((answer+value-abs(answer-value))/2).lower()
    return answer


def upper_max(values):
    seq = iter(values)
    answer = next(seq).upper()
    for value in seq:
        value = value.upper()
        answer = ((answer+value+abs(answer-value))/2).upper()
    return answer


def zero_bound(r):
    assert r < 2*pi
    return r/(6*(1-(r/(2*pi))**2))


def product_tail(span, cutoff):
    ex, first = span.exp(), ap**(cutoff+1)
    assert ex*first < 1
    total = 4*ex*first/((1-ap)*(1-ex*first))
    weighted = first*((cutoff+2)-(cutoff+1)*ap)/(1-ap)**2
    for base, exponent, _, _ in bases:
        z = base.abs_upper()*ex
        assert z*first < 1
        total += 2*abs(exponent)*z*weighted/(1-z*first)
    return total.upper()


def rectangle(index):
    t = arb(2*index+1)/(2*SUBDIVISION)
    center = b0+t*(b1-b0)
    xr = (b1.real-b0.real).abs_upper()/(2*SUBDIVISION)+radius
    yr = (b1.imag-b0.imag).abs_upper()/(2*SUBDIVISION)+radius
    box = acb(arb(center.real, xr), arb(center.imag, yr))
    reach = radius+(b1-b0).abs_upper()/(2*SUBDIVISION)
    return box, center, reach


def certify_box(b, center, reach):
    ab, lb = b.abs_upper(), b.abs_lower()
    assert lb > 0
    dabs = 2*ab*asm
    span = 2*((b.imag.abs_upper()*asm)**2+(b.real.abs_upper()*bsm)**2).sqrt()
    ey = span.exp()
    center_lower = center.abs_lower()
    assert center_lower > reach
    margins = [(pole/center).imag.abs_lower()-bo
               -pole.abs_upper()*reach/(center_lower*(center_lower-reach))
               for pole in poles]
    assert all(m > 0 for m in margins)
    needed_separation = []

    def factor_majorant(a, angle, depth):
        radial = a.abs_upper()*ey
        candidates = []
        if radial < 1:
            candidates.append(radial/(1-radial))
        if radial < arb("0.9"):
            return candidates[0]
        distances = []
        for lift in range(-2, 3):
            z0 = (angle*gamma+2*pi*lift-ii*depth*beta)/(2*b)
            dx = (z0.real.abs_lower()-asm).lower()
            dy = (z0.imag.abs_lower()-bsm).lower()
            dx = dx if dx > 0 else arb(0)
            dy = dy if dy > 0 else arb(0)
            distances.append(2*lb*(dx*dx+dy*dy).sqrt())
        outside = 6*pi-abs(angle)*gamma-depth*beta-dabs
        if outside > 0:
            distances.append(outside)
            margin = lower_min(distances)
            if margin > 0:
                candidates.append((pi/2)*((span+depth*beta)/2).exp()/margin)
                needed_separation.append(margin)
        assert candidates, (angle, depth, b)
        return min(candidates, key=lambda z: float(z.upper()))

    mr = zero_bound(dabs)+zero_bound(dabs+alpha)
    for n in (1, 2):
        mr += 2*zero_bound(dabs+n*bv.abs_upper())
    mr += 2*c1.abs_upper()*span.cosh()
    for n in range(3, 21):
        mr += 4*factor_majorant(p**n, n, n)
    for base, exponent, angle, depth in bases:
        for k in range(21):
            mr += 2*abs(exponent)*(k+1)*factor_majorant(base*p**k, angle+k, depth+k)
    mr += product_tail(span, 20)
    return {
        "b": b,
        "cauchy_disk_center": center,
        "cauchy_disk_radius": reach.upper(),
        "absolute_upper": ab,
        "absolute_lower": lb,
        "smooth_majorant": mr.upper(),
        "smooth_argument_radius_upper": dabs.upper(),
        "smooth_imaginary_span_upper": span.upper(),
        "cauchy_margin": [m.lower() for m in margins],
        "low_product_divisor_distance_lower": lower_min(needed_separation),
        "product_force_tail": product_tail(span, CUT),
        "source_column_majorant": (ab*(b.imag.abs_upper()*ao+b.real.abs_upper()*bo).cosh()).upper(),
    }


def main(radius_text="0.002", output_name="finite-beta-endpoint-tube-39.json"):
    global radius
    radius = arb(radius_text)
    assert rout < ry < rsm
    rows = [certify_box(*rectangle(j)) for j in range(SUBDIVISION)]
    bmax = upper_max(r["absolute_upper"] for r in rows)
    mr = upper_max(r["smooth_majorant"] for r in rows)
    tail = upper_max(r["product_force_tail"] for r in rows)
    cy = (2/(rout*(1-(rho/rout)**2))).upper()
    input_tails = []
    for start in (64, 96, 128, 160):
        assert arb(2*start+3)/(2*start+1) < rho**2
        compact = (5+bmax*mr*(2*start+1)/4)/rho**(2*start)
        input_tails.append({"first_unrepresented_input": start,
                            "compact_column_sup_majorant": str(compact.upper()),
                            "weighted_output_norm_majorant": str((cy*compact).upper())})
    quadrature = []
    for j, count in ((0, 128), (63, 192), (95, 192), (127, 256)):
        error = bmax*mr*(2*j+1)*(ry/rho)**(2*j)*ry**(-2*count)/(1-1/ry)
        quadrature.append({"density_input": j, "quadrature_count": count,
                           "input_weighted_sample_error": str(error.upper())})
    record = {
        "status": "Certified complete-product geometry and force majorants on endpoint capsule; no equilibrium or inverse assertion.",
        "precision_bits": ctx.prec,
        "threads": ctx.threads,
        "segment_endpoint_exact_decimal": [[str(b0.real), str(b0.imag)], [str(b1.real), str(b1.imag)]],
        "endpoint_tube_radius": radius_text,
        "segment_subdivision": SUBDIVISION,
        "coefficient_radius": "1.08", "outer_ellipse_radius": "1.13",
        "quadrature_ellipse_radius": "1.4", "smooth_ellipse_radius": "1.45",
        "product_cutoff": CUT,
        "endpoint_absolute_upper": str(bmax),
        "endpoint_absolute_lower": str(lower_min(r["absolute_lower"] for r in rows)),
        "smooth_majorant": str(mr),
        "smooth_argument_radius_upper": str(upper_max(r["smooth_argument_radius_upper"] for r in rows)),
        "smooth_imaginary_span_upper": str(upper_max(r["smooth_imaginary_span_upper"] for r in rows)),
        "six_cauchy_margin_lower": [str(lower_min(r["cauchy_margin"][j] for r in rows)) for j in range(6)],
        "low_product_divisor_distance_lower": str(lower_min(r["low_product_divisor_distance_lower"] for r in rows)),
        "full_product_force_tail_upper": str(tail),
        "source_column_sup_majorant": str(upper_max(r["source_column_majorant"] for r in rows)),
        "weighted_output_coefficient_factor": str(cy),
        "input_tail_majorant": input_tails,
        "sample_quadrature_error_majorant": quadrature,
        "boxes": [{"index": j, **{k: [str(z) for z in val] if isinstance(val, list) else str(val)
                                    for k, val in row.items()}} for j, row in enumerate(rows)],
        "passed": True,
    }
    path = HERE / output_name
    path.write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({k: v for k, v in record.items() if k != "boxes"}, indent=2), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--radius", default="0.002")
    parser.add_argument("--output", default="finite-beta-endpoint-tube-39.json")
    args = parser.parse_args()
    main(args.radius, args.output)
