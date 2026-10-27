"""Outward finite-rank diagnostic for the exact complex first-mode model.

Run with ``uv run --with python-flint python <file>``.  The compact
Hubbard--Stratonovich integral is enclosed by Arb and its infinite tail by
an explicit bound.  No large-rank asymptotic is inferred from finite ranks.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

from flint import acb, acb_mat, arb, ctx


PHASE = {
    "moderate": ("4/5", "-1"),
    "strong": ("-1/10", "17/10"),
    "moderate_plus": ("4/5", "-21/20"),
}


def rational(value: str) -> arb:
    numerator, separator, denominator = value.partition("/")
    return arb(numerator) / arb(denominator) if separator else arb(value)


def physical_source(label: str) -> acb:
    alpha, beta = map(rational, PHASE[label])
    p = acb(-arb(1) / 17, alpha).exp()
    q = acb(-arb(50) / 17, 3 * beta - alpha).exp()
    x = acb(-1, beta).exp()
    return 1 - (1 - x) ** 3 / ((1 - p) * (1 - q))


def run_one(
    label: str, rank: int, cutoff: int, bits: int, panels: int, panel_log: Path | None
) -> dict:
    started = time.monotonic()
    f = physical_source(label)
    count = 0

    def integrand(x: acb, analytic: bool) -> acb:
        nonlocal count
        count += 1
        if analytic:
            # The integrand is entire.  On a complex ball, evaluating its
            # determinant entrywise loses the shared-argument cancellations.
            # Instead use the actual positive Haar bound
            # |D_N(g)| <= D_N(max |Re g|), evaluated at one real point.
            source_bound = abs((f * x).real).upper()
            real_argument = acb(rank * source_bound)
            real_values = [real_argument.bessel_i(k) for k in range(rank)]
            positive_det = acb_mat(
                [
                    [real_values[abs(j - k)] for k in range(rank)]
                    for j in range(rank)
                ]
            ).det().real.upper()
            if not positive_det.is_finite() or not positive_det > 0:
                positive_det = (rank**2 * source_bound).exp()
            bound = (
                rank**2
                * abs(f)
                * abs(x)
                / 2
                * (-rank**2 * f * x**2 / 4).real.exp()
                * positive_det
            ).upper()
            return acb(arb(0, bound), arb(0, bound))
        argument = rank * f * x
        values = [argument.bessel_i(k) for k in range(rank)]
        determinant = acb_mat(
            [[values[abs(j - k)] for k in range(rank)] for j in range(rank)]
        ).det()
        return (rank**2 * f / 2) * x * (
            -rank**2 * f * x**2 / 4
        ).exp() * determinant

    compact = acb(0)
    for panel in range(panels):
        piece = acb.integral(
            integrand,
            arb(cutoff * panel) / panels,
            arb(cutoff * (panel + 1)) / panels,
            rel_tol=arb(2) ** (-bits),
            abs_tol=arb(2) ** (-bits),
            eval_limit=200000,
            depth_limit=30,
            use_heap=True,
        )
        compact += piece
        if panel_log:
            with panel_log.open("a") as stream:
                stream.write(
                    json.dumps({"panel": panel, "value": str(piece), "evaluations": count})
                    + "\n"
                )
    a = f.real
    tail = (
        abs(f)
        / a
        * arb(cutoff)
        / (cutoff - 2)
        * (-rank**2 * a * cutoff * (cutoff - 4) / 4).exp()
    )
    error = arb(0, tail.upper())
    whole = compact + acb(error, error)
    modulus = abs(whole)
    nonzero = modulus > 0
    rate = modulus.log() / rank**2 if nonzero else arb("nan")
    saddle = f + (f * (f - 1)).sqrt()
    action = (saddle - 1 - saddle.log()) / 2
    result = {
        "label": label,
        "alpha_radian": PHASE[label][0],
        "three_equal_beta_radian": PHASE[label][1],
        "rank": rank,
        "precision_bits": ctx.prec,
        "requested_integral_bits": bits,
        "cutoff": cutoff,
        "panels": panels,
        "analytic_ball_bound": "positive Haar Toeplitz determinant at max |Re(f*x)|",
        "source_f": str(f),
        "formal_saddle_g": str(saddle),
        "formal_action": str(action),
        "compact_integral": str(compact),
        "tail_modulus_bound": str(tail),
        "whole_integral_enclosure": str(whole),
        "nonzero_certified": bool(nonzero),
        "log_modulus_over_rank_squared": str(rate),
        "integrand_evaluations": count,
        "elapsed_seconds": time.monotonic() - started,
        "scope": "exact finite-rank pure first-mode model; no bath or asymptotic claim",
    }
    print(json.dumps(result), flush=True)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--label", choices=PHASE, default="moderate")
    parser.add_argument("--rank", type=int, default=4)
    parser.add_argument("--precision", type=int, default=384)
    parser.add_argument("--integral-bits", type=int, default=40)
    parser.add_argument("--cutoff", type=int, default=6)
    parser.add_argument("--panels", type=int, default=48)
    parser.add_argument("--panel-log", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.rank < 1 or args.cutoff <= 4:
        parser.error("rank must be positive and cutoff must exceed four")
    ctx.prec = args.precision
    result = run_one(
        args.label, args.rank, args.cutoff, args.integral_bits, args.panels, args.panel_log
    )
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
