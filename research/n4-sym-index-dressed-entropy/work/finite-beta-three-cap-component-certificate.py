"""Exact potential certificate for three outliers and at most one core.

Run with:
    uv run research/n4-sym-index-dressed-entropy/work/finite-beta-three-cap-component-certificate.py

Reuse the unchanged rational cell-enumeration engine from the two-outlier
certificate. Every inequality is checked exactly, including the two possible
strip lifts and repeated phase labels. No external dependency is required.
"""

import importlib.util
from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path


def main() -> None:
    engine_path = Path(__file__).with_name(
        "finite-beta-two-cap-component-certificate.py"
    )
    spec = importlib.util.spec_from_file_location(
        "two_cap_component_certificate", engine_path
    )
    assert spec is not None and spec.loader is not None
    engine = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(engine)

    total = [0, 0, 0, 0]
    case_count = 0
    for phase in combinations_with_replacement(range(10), 3):
        counts = engine.certify([0, *phase], (-1, 1), Fraction(5, 8))
        total = [left + right for left, right in zip(total, counts)]
        case_count += 1

    assert case_count == 220, case_count
    assert total == [320, 713, 1480, 4914], total
    print(
        "Three outliers and one core:",
        case_count,
        "phase multisets; cell/inequality counts =",
        total,
    )
    print("All 4914 exact quadratic inequalities passed at ratio 5/8.")
    print("Core domain: [-1, 1]; repeated phase labels included.")
    print("Fewer vertices follow by adding fictitious strip vertices.")


if __name__ == "__main__":
    main()
