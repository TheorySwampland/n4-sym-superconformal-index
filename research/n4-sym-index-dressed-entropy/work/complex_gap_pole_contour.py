"""Sampled argument-principle diagnostic for the reduced gap equation.

Winding numbers here are numerical estimates. Segment sampling and mode-tail
checks do not constitute certified operator or analytic-contour bounds.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.linalg import svdvals

from complex_gap_pole_quadrature import PoleGapEquation, pair


def evaluate(eq: PoleGapEquation, a: complex) -> dict:
    d, operator = eq.coefficient(a)
    degree = eq.degree
    edge = np.dot(degree+1, d)
    intercept = 16/(np.pi**3*a*a)*(operator[0]@d)
    sign, logabs = np.linalg.slogdet(operator[1:, 1:])
    singular = svdvals(operator[1:, 1:])
    mass = -16/np.pi
    mu2 = a*a*mass/4*(1+d[1])
    invariant = 256*np.pi**2*intercept**2-mass*mu2+4*mass**2
    return {
        "gap": pair(a), "edge_function": pair(edge), "intercept": pair(intercept),
        "constant_invariant": pair(invariant),
        "fuchsian_coupling_squared": pair(mass**2/(np.pi**2*invariant)),
        "determinant_phase": pair(sign), "determinant_logabs": float(logabs),
        "edge_numerator_phase": pair(sign*edge/abs(edge)),
        "edge_numerator_logabs": float(logabs+np.log(abs(edge))),
        "weighted_last_ten": float(np.sum(np.abs((degree[-10:]+1)*d[-10:]))),
        "relative_last_ten": float(np.sum(np.abs((degree[-10:]+1)*d[-10:]))/abs(edge)),
        "smallest_singular_value": float(singular[-1]),
        "condition": float(singular[0]/singular[-1]),
        **eq.last_diagnostic,
    }


def winding(items: list[dict], key: str) -> dict:
    value = np.array([complex(*item[key]) for item in items])
    increment = np.angle(np.roll(value, -1)/value)
    return {"winding": float(np.sum(increment)/(2*np.pi)),
            "max_phase_increment": float(np.max(np.abs(increment)))}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--modes", type=int, default=192)
    parser.add_argument("--rectangle", default="0.2,1.2,3.2,5.8")
    parser.add_argument("--horizontal", type=int, default=4)
    parser.add_argument("--vertical", type=int, default=12)
    parser.add_argument("--refine-phase", type=float, default=1.0)
    parser.add_argument("--max-refinement", type=int, default=4)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    left, right, bottom, top = map(float, args.rectangle.split(','))
    corners = [left+1j*bottom, right+1j*bottom, right+1j*top, left+1j*top]
    count = [args.horizontal, args.vertical, args.horizontal, args.vertical]
    contour = []
    for i in range(4):
        contour += list(np.linspace(corners[i], corners[(i+1)%4], count[i], endpoint=False))
    eq = PoleGapEquation(args.modes)
    samples = {a: evaluate(eq, a) for a in contour}
    for level in range(args.max_refinement):
        added = []
        for i, a in enumerate(contour):
            b = contour[(i+1)%len(contour)]
            aa, bb = samples[a], samples[b]
            changes = [abs(np.angle(complex(*bb[key])/complex(*aa[key])))
                       for key in ['edge_function', 'determinant_phase', 'edge_numerator_phase']]
            ratio = abs(complex(*bb['edge_function'])/complex(*aa['edge_function']))
            if max(changes) > args.refine_phase or max(ratio, 1/ratio) > 4:
                added.append((i, (a+b)/2))
        if not added:
            break
        for i, a in reversed(added):
            samples[a] = evaluate(eq, a)
            contour.insert(i+1, a)
    items = [samples[a] for a in contour]
    result = {"modes": args.modes, "rectangle": [left, right, bottom, top],
              "points": len(items), "orientation": "counterclockwise",
              "edge_winding": winding(items, 'edge_function'),
              "denominator_winding": winding(items, 'determinant_phase'),
              "numerator_winding": winding(items, 'edge_numerator_phase'),
              "minimum_edge_modulus": min(abs(complex(*i['edge_function'])) for i in items),
              "maximum_relative_last_ten": max(i['relative_last_ten'] for i in items),
              "minimum_singular_value": min(i['smallest_singular_value'] for i in items),
              "sample": items}
    args.output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k != 'sample'}, indent=2))


if __name__ == '__main__':
    main()
