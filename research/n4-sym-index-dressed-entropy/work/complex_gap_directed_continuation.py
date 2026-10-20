#!/usr/bin/env python3
"""One directed continuation from the lowest self-dual transmission root.

This is a floating-point diagnostic, not a root enclosure or a proof that
the continued branch exhausts the higher-sheet matching problem.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, root

from complex_gap_soft_matching import matching, pair


def continue_trace(
    initial: np.ndarray,
    anchor_trace: complex,
    parameters: np.ndarray,
    *,
    rtol: float,
    maxfev: int,
    error_limit: float,
) -> list[dict]:
    """Follow Dr = Dc while moving the central trace linearly to one."""
    values = initial.copy()
    rows = []
    for parameter in parameters:
        target = (1 - parameter) * anchor_trace + parameter

        def residual(vector: np.ndarray) -> np.ndarray:
            q = complex(vector[0], vector[1])
            h = complex(vector[2], vector[3])
            result = matching(q, h, rtol=rtol)
            first = result["right_determinant"] - result["middle_determinant"]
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
        }
        rows.append(row)
        print(json.dumps(row), flush=True)
        if error > error_limit or not inside or q.imag < -1e-8:
            break
        values = solved.x
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    q = 3 - 2 * math.sqrt(2)
    eta = brentq(
        lambda value: matching(q, 1j * value)["middle_determinant"].real,
        0.4,
        2.0,
    )
    anchor_trace = matching(q, 1j * eta, rtol=1e-12)["middle_trace"]
    initial = np.array([q, 0.0, 0.0, eta])
    coarse = continue_trace(
        initial,
        anchor_trace,
        np.linspace(0.0, 1.0, 41),
        rtol=2e-10,
        maxfev=100,
        error_limit=1e-6,
    )
    # The stored run reaches t = .925 reliably, then needs smaller steps
    # as the marked negative-real q cut is approached.
    starts = [row for row in coarse if abs(row["t"] - 0.925) < 1e-12]
    refined = []
    if starts and starts[0]["error"] < 1e-7:
        start = starts[0]
        refined = continue_trace(
            np.array(start["q"] + start["h"]),
            anchor_trace,
            np.arange(0.93, 0.966, 0.0025),
            rtol=1e-11,
            maxfev=150,
            error_limit=1e-7,
        )
    output = {
        "anchor_q": q,
        "anchor_eta": eta,
        "anchor_trace": pair(anchor_trace),
        "coarse_rtol": 2e-10,
        "refined_rtol": 1e-11,
        "rows": coarse,
        "refined_rows": refined,
        "status": "Uncertified continuation; target not reached in the stored run.",
    }
    if arguments.output:
        arguments.output.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
