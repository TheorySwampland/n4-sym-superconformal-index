# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""One-thread cache producer for future cells; the cover stays sole aggregator."""
import hashlib
import json
import subprocess
import sys
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).parent
ENGINE = HERE / "finite-beta-linear-endpoint-continuation-39.py"
DEST = HERE / "finite-beta-linear-endpoint-39"
SUMMARY = HERE / "finite-beta-linear-endpoint-cover-39.json"
MANIFEST = HERE / "finite-beta-linear-endpoint-precompute-39.json"
engine_hash = hashlib.sha256(ENGINE.read_bytes()).hexdigest()
published = []

for j in reversed(range(100)):
    left = Decimal("0.5") + Decimal(j) / 200
    right = left + Decimal("0.005")
    key = f"b{j:03d}"
    state = json.loads(SUMMARY.read_text())
    assert state["engine_sha256"] == engine_hash
    if state.get("passed") or Decimal(state["covered_until"]) + Decimal("0.02") >= left:
        print(json.dumps({"stop_before_frontier": key}), flush=True)
        break
    path = DEST / f"{key}.json"
    if path.exists():
        continue
    temporary = DEST / f"{key}.precompute"
    command = [sys.executable, str(ENGINE), "--center", str((left + right) / 2),
               "--half-width", "0.0025", "--padding", "0.000002",
               "--destination", str(temporary)]
    answer = subprocess.run(command, capture_output=True, text=True)
    if answer.returncode:
        (DEST / f"{key}.precompute.log").write_text(answer.stdout + answer.stderr)
        raise RuntimeError(f"Precomputation {key} failed: {answer.stderr[-1000:]}")
    result = json.loads(temporary.read_text())
    assert Decimal(result["center_parameter"]) == (left + right) / 2
    assert Decimal(result["half_width_parameter"]) == Decimal("0.0025")
    assert Decimal(result["padding"]) == Decimal("0.000002")
    assert hashlib.sha256(ENGINE.read_bytes()).hexdigest() == engine_hash
    state = json.loads(SUMMARY.read_text())
    assert not state.get("passed") and Decimal(state["covered_until"]) < left
    if path.exists():
        temporary.unlink()
        raise RuntimeError(f"Unexpected producer overlap at {key}; retained cover-owned file")
    temporary.replace(path)
    published.append({"cell": key, "file": str(path.relative_to(HERE)),
                      "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    MANIFEST.write_text(json.dumps({"engine_sha256": engine_hash, "cells": published,
                                   "status": "future cache production in progress"}, indent=2) + "\n")
    print(json.dumps({"published": key, "inverse_passed": result["passed"],
                      "density_margin": result["uniform_density_modulus_lower"]}), flush=True)

MANIFEST.write_text(json.dumps({"engine_sha256": engine_hash, "cells": published,
                               "status": "future cache production complete"}, indent=2) + "\n")
