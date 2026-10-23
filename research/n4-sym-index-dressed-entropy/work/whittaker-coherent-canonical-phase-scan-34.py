#!/usr/bin/env python3
"""The bounded rank-four phase-location experiment authorized in batch 34."""

import argparse
import importlib.util
import json
from pathlib import Path
import resource
import time

from flint import acb, arb, ctx

path = Path(__file__).with_name("whittaker-coherent-canonical-34.py")
spec = importlib.util.spec_from_file_location("canonical34", path)
canonical34 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(canonical34)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    started = time.monotonic()
    ctx.prec = 512
    ctx.threads = 1
    rank = 4
    phase_count = 32
    radius = arb(16) / 25
    damping = arb(6) / 7
    source = canonical34.Source(
        acb(-arb(39) / 510, -5 * arb.pi() / 102).exp()
    )
    planned = canonical34.plan(
        rank, source, acb(radius), damping, arb(1) / 100,
        ["9/10", "93/100", "19/20", "97/100", "49/50"],
    )
    result = {
        "method": "Exact canonical affine determinant on a fixed phase circle, with complete-source tail bounds",
        "rank": rank,
        "activity_radius": "16/25",
        "phase_count": phase_count,
        "arb_bits": 512,
        "threads": 1,
        "plan": canonical34.serialize_plan(planned),
        "case": [],
    }
    previous_path = Path(__file__).with_name("whittaker-coherent-canonical-rank-four-34.json")
    previous = json.loads(previous_path.read_text())
    for phase in range(phase_count):
        activity = radius * acb(0, 2 * arb.pi() * phase / phase_count).exp()
        if phase == phase_count // 2:
            row = {
                key: value for key, value in previous.items()
                if key.startswith(("canonical_", "damped_", "quadratic_", "auxiliary_"))
            }
            row["reused_previous_certified_negative_point"] = True
        else:
            row = canonical34.canonical(rank, source, activity, planned)
        row["phase_turn_numerator"] = phase
        row["phase_turn_denominator"] = phase_count
        row["activity"] = str(activity)
        result["case"].append(row)
        print(json.dumps({
            "phase": phase,
            "probe_lower": row["damped_probe_lower_float"],
            "probe_upper": row["damped_probe_upper_float"],
        }), flush=True)
    degree = 140
    norm_coefficient = source.coefficients(rank * rank, degree + 1)[degree]
    mass_numerator = norm_coefficient * planned["normalization_radius"] ** degree
    result["degree_140_positive_mass_lower"] = str(
        canonical34.lower(mass_numerator / planned["normalization_upper"])
    )
    result["degree_140_positive_mass_upper"] = str(
        canonical34.upper(mass_numerator / planned["normalization_lower"])
    )
    strongest = max(result["case"], key=lambda row: row["damped_probe_lower_float"])
    result["strongest_phase_turn_numerator"] = strongest["phase_turn_numerator"]
    result["strongest_certified_probe_lower"] = strongest["damped_probe_lower"]
    result["strongest_certified_probe_upper"] = strongest["damped_probe_upper"]
    result["elapsed_seconds"] = time.monotonic() - started
    result["max_rss_bytes_macos"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "strongest_phase": result["strongest_phase_turn_numerator"],
        "probe_lower": strongest["damped_probe_lower_float"],
        "probe_upper": strongest["damped_probe_upper_float"],
        "positive_degree_140_mass_lower": result["degree_140_positive_mass_lower"],
        "elapsed_seconds": result["elapsed_seconds"],
        "max_rss_bytes_macos": result["max_rss_bytes_macos"],
    }), flush=True)


if __name__ == "__main__":
    main()
