"""Reproducible quadrature and local collision diagnostic for pole subtraction."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from complex_gap_fredholm import GapEquation
from complex_gap_pole_quadrature import PoleGapEquation, pair


def main() -> None:
    directory = Path(__file__).parent
    a = .05+3j
    reference = PoleGapEquation(96, order=40, panel_scale=4, subtractions=7)
    matrix = reference.matrix(a)
    changed = PoleGapEquation(96, order=40, panel_scale=4,
                              subtractions=4, tail_terms=96)
    changed_matrix = changed.matrix(a)
    result = {
        "gap": pair(a), "modes": 96,
        "reference_quadrature": reference.last_diagnostic,
        "alternative_quadrature": changed.last_diagnostic,
        "alternative_matrix_difference": float(np.max(np.abs(matrix-changed_matrix))),
        "direct_quadrature": [], "local_scaling": [],
    }
    for nodes in [384, 768, 1536]:
        direct = GapEquation(96, nodes)
        result["direct_quadrature"].append({
            "nodes_per_variable": nodes,
            "matrix_difference": float(np.max(np.abs(matrix-direct.matrix(a)))),
            **direct.evaluate(a),
        })
    for filename, indices in [("complex_gap_pole_256.json", [1, 2]),
                              ("complex_gap_pole_1024.json", [0, 1]),
                              ("complex_gap_pole_offaxis.json", [0, 1, 2, 3])]:
        record = json.loads((directory/filename).read_text())
        for index in indices:
            item = record["sample"][index]
            a = complex(*item["gap"])
            delta = a-3j
            edge = complex(*item["edge_function"])
            intercept = complex(*item["intercept"])
            edge_leading = np.pi/32*(a*delta)**1.5
            intercept_leading = -delta**4/(128*np.pi)
            result["local_scaling"].append({
                "gap": pair(a), "modes": record["modes"],
                "edge_ratio_to_leading": pair(edge/edge_leading),
                "shifted_intercept_ratio_to_leading": pair(
                    (intercept+3j/np.pi**2)/intercept_leading),
                "weighted_last_ten": item["weighted_last_ten"],
            })
    path = directory/"complex_gap_pole_diagnostic.json"
    path.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
