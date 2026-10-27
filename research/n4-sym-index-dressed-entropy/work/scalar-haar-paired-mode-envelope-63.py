"""Certify the explicit full-mode Haar envelope derived in batch 63.

Run with: uv run --with python-flint <this-file>
Only the new explicit envelope is evaluated; no prior experiment is rerun.
"""

import json
from pathlib import Path

from flint import arb, ctx


def envelope(t):
    k = 2 * t / (1 - t * t)
    center = (1 + t * t) / (1 - t * t)
    maximizer = (2 * center + (center * center + 3 * k * k).sqrt()) / 3
    return 2 * maximizer * (k * k - (maximizer - center) ** 2)


def main():
    ctx.prec = 192
    radius = arb(7) / 20
    retained = 16
    partial = sum(
        (envelope(radius**mode) / mode for mode in range(1, retained + 1)),
        arb(0),
    )
    tail = 8 * radius ** (2 * (retained + 1)) / (
        (retained + 1)
        * (1 - radius**2)
        * (1 - radius ** (retained + 1)) ** 3
    )
    complete_upper_expression = partial + tail
    rate_upper_expression = -6 * radius.log() + complete_upper_expression
    proposed_entropy = arb.pi() * arb(15).sqrt() / 2
    checks = {
        "positive_tail": bool(tail > 0),
        "tail_below_1_690e_minus_16": bool(tail < arb("1.690e-16")),
        "complete_envelope_below_1_834378916": bool(
            complete_upper_expression < arb("1.834378916")
        ),
        "benchmark_upper_below_8_133311663": bool(
            rate_upper_expression < arb("8.133311663")
        ),
        "rounded_upper_above_proposed_entropy": bool(
            arb("8.133311663") > proposed_entropy
        ),
    }
    result = {
        "precision_bits": ctx.prec,
        "radius": "7/20",
        "retained_modes": retained,
        "transverse_density": 6,
        "partial_envelope": str(partial),
        "tail_upper_expression": str(tail),
        "complete_envelope_upper_expression": str(complete_upper_expression),
        "benchmark_rate_upper_expression": str(rate_upper_expression),
        "proposed_entropy": str(proposed_entropy),
        "checks": checks,
        "all_checks_pass": all(checks.values()),
        "scope": "Upper envelope only; no phase optimization or equality claim.",
    }
    output = Path(__file__).with_suffix(".json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    if not result["all_checks_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
