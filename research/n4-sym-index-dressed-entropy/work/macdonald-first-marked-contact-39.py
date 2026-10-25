"""One exact diagnostic of a per-partition pole-ceiling shortcut."""

from collections import Counter
from fractions import Fraction
import importlib.util
import json
from pathlib import Path


directory = Path(__file__).parent
source = directory / "macdonald-first-marked-trace-38.py"
spec = importlib.util.spec_from_file_location("first_marked_38", source)
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)

rows = (4, 2, 2, 1)
nome = Fraction(1, 2)
summed = Counter()
terms = []
for marked in range(len(rows)):
    if marked and rows[marked] == rows[marked - 1]:
        continue
    term = probe.term_series(probe.term_factor(rows, marked), nome, 1, -1)
    for exponent, value in term.items():
        summed[exponent] += value
    terms.append({
        "added_row": marked + 1,
        "laurent_coefficient": {str(exponent): str(value) for exponent, value in term.items()},
    })

assert summed[-2] == Fraction(14175, 64)
assert summed[-1] == Fraction(163755, 32)
result = {
    "rank": 4,
    "partition": rows,
    "nome": str(nome),
    "normal_coordinate": "delta=t/t0-1, t0=-2",
    "shifted_row": [1, 0, 1, 1],
    "defect_count": 0,
    "contact": {"sign": "+", "height": 0, "denominator_multiplicity": 2, "numerator_multiplicity": 0},
    "added_row_term": terms,
    "completed_partition_laurent_coefficient": {
        str(exponent): str(value) for exponent, value in sorted(summed.items()) if value
    },
    "requested_rational_pole_order": 1,
    "actual_rational_pole_order": 2,
    "status": "Exact excess pole remains after the full added-row sum for this partition.",
}
output = Path(__file__).with_suffix(".json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
