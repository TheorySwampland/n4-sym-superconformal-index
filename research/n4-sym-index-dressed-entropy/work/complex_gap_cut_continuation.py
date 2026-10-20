#!/usr/bin/env python3
"""Continue the single stored branch after its negative-real q cut crossing.

The counterclockwise lifted equation Dr_up = Dc_up becomes
Dr = (y - 1) Dc in the principal lower-side chart. This diagnostic stops
at the unit-circle boundary; it is not a certified continuation.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import root

from complex_gap_soft_matching import matching, pair


def continue_in_cut_chart(
    initial: np.ndarray,
    anchor_trace: complex,
    parameters: np.ndarray,
    *,
    maxfev: int,
) -> list[dict]:
    values = initial.copy()
    rows = []
    for parameter in parameters:
        target = (1 - parameter) * anchor_trace + parameter

        def residual(vector: np.ndarray) -> np.ndarray:
            q = complex(vector[0], vector[1])
            h = complex(vector[2], vector[3])
            result = matching(q, h, rtol=1e-11)
            first = (
                result["right_determinant"]
                - (target - 1) * result["middle_determinant"]
            ) / (1 + abs(target - 1))
            second = (result["middle_trace"] - target) / (1 + abs(target))
            return np.array([first.real, first.imag, second.real, second.imag])

        solved = root(
            residual,
            values,
            options={"maxfev": maxfev, "xtol": 1e-9},
        )
        error = float(np.max(np.abs(residual(solved.x))))
        q = complex(solved.x[0], solved.x[1])
        h = complex(solved.x[2], solved.x[3])
        inside = bool(0 < abs(q) < 1 and abs(np.angle(q)) < math.pi)
        row = {
            "t": float(parameter),
            "q": pair(q),
            "h": pair(h),
            "target": pair(target),
            "error": error,
            "success": bool(solved.success),
            "calls": int(solved.nfev),
            "inside": inside,
            "sheet_lift": 1,
        }
        rows.append(row)
        print(json.dumps(row), flush=True)
        if error > 1e-7 or not inside or q.imag >= 0:
            break
        values = solved.x
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source",
        type=Path,
        default=Path(__file__).with_name("complex_gap_directed_continuation.json"),
    )
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    previous = json.loads(arguments.source.read_text())
    anchor_trace = complex(*previous["anchor_trace"])
    accepted = [
        row
        for row in previous["refined_rows"]
        if row["error"] < 1e-7 and row["success"]
    ]
    last, prior = accepted[-1], accepted[-2]
    # A single secant predictor from the last two accepted upper-side points.
    initial = (
        2 * np.array(last["q"] + last["h"])
        - np.array(prior["q"] + prior["h"])
    )
    coarse = continue_in_cut_chart(
        initial,
        anchor_trace,
        np.arange(0.9575, 1.00001, 0.0025),
        maxfev=150,
    )
    refined = []
    starts = [row for row in coarse if abs(row["t"] - 0.9625) < 1e-12]
    if starts and starts[0]["error"] < 1e-7:
        start = starts[0]
        refined = continue_in_cut_chart(
            np.array(start["q"] + start["h"]),
            anchor_trace,
            np.arange(0.963125, 0.980001, 0.000625),
            maxfev=180,
        )
    output = {
        "source": arguments.source.name,
        "anchor_trace": pair(anchor_trace),
        "rtol": 1e-11,
        "chart_equation": "Dr - (target_trace - 1) Dc = 0",
        "rows": coarse,
        "refined_rows": refined,
        "status": (
            "Uncertified continuation; the recorded path exits the unit disk "
            "before the target trace is attained."
        ),
    }
    if arguments.output:
        arguments.output.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
