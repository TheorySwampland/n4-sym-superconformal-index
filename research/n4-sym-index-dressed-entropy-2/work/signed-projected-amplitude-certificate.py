# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Fixed-constant certificate for the completed projected-amplitude result."""

import argparse
import json
from fractions import Fraction
from pathlib import Path

from flint import acb, arb, ctx


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    ctx.prec = 256
    pi = arb.pi()
    beta = pi / arb(15).sqrt()
    zeta = acb(0, -2 * pi / 5).exp()
    p = acb(-beta, pi / 5).exp()
    u = zeta**2 * p
    h1 = 1 - (1 - u)**2 / (1 - p)**2
    g1 = (1 - zeta) * h1
    chi = abs(g1.sqrt().real)
    vacuum_pressure = beta / 10
    assert h1.real < arb(3) / 4
    assert chi < arb(19) / 10
    assert 1 - zeta.real > arb(69) / 100
    assert vacuum_pressure > arb(81) / 1000

    diagonal_gap = vacuum_pressure - arb(131) / 2208
    physical_point_gap = vacuum_pressure - arb(491) / 13800
    inner_disk_gap = vacuum_pressure - arb(73) / 6900
    assert diagonal_gap > arb(1) / 50
    assert physical_point_gap > arb(9) / 200
    assert inner_disk_gap > arb(7) / 100
    result = {
        "status": "PASS",
        "precision_bits": ctx.prec,
        "h1_boundary": str(h1),
        "first_field_real_part": str(chi),
        "vacuum_pressure": str(vacuum_pressure),
        "diagonal_macrofield_gap_lower": str(diagonal_gap),
        "physical_inner_field_gap_lower": str(physical_point_gap),
        "actual_inner_disk_rate_upper": str(Fraction(73, 6900)),
        "actual_inner_disk_relative_gap_lower": str(inner_disk_gap),
        "scope": (
            "Fixed limiting constants only. The full-mode stable-bath bound "
            "is imported; no finite-rank sampling or source truncation is used."
        ),
    }
    encoded = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(encoded)
    print(encoded, end="")


if __name__ == "__main__":
    main()
