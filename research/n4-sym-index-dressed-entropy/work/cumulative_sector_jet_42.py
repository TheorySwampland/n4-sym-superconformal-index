"""Exact first-Fredholm-sector sign witness, with full finite physical jets.

Run with uv run python <path>. Only Python's standard library is required.
"""

from collections import defaultdict
from math import comb
import json
from pathlib import Path


def first_sector_jet(rank: int, height: int) -> dict[tuple[int, int], int]:
    """Return coefficients (physical height, angular charge) through height."""
    gamma = [{} for _ in range(height + 1)]
    for degree in range(1, height + 1):
        if degree % 2 == 0:
            coefficient = comb(degree // 2 + 2, 2)
            if degree >= 6:
                coefficient += comb((degree - 6) // 2 + 2, 2)
            gamma[degree][0] = coefficient
        elif degree >= 3:
            coefficient = -comb((degree - 3) // 2 + 2, 2)
            gamma[degree][1] = coefficient
            gamma[degree][-1] = coefficient

    # A_d is the coefficient of z^d in z d/dz log(E).
    logarithmic_derivative = [defaultdict(int) for _ in range(height + 1)]
    for degree in range(1, height + 1):
        for angular, coefficient in gamma[degree].items():
            for adams in range(1, height // degree + 1):
                target = logarithmic_derivative[degree * adams]
                target[(angular * adams, adams)] += degree * coefficient
                target[(angular * adams, -adams)] += degree * coefficient
                target[(angular * adams, 0)] -= 2 * degree * coefficient

    exponential = [{} for _ in range(height + 1)]
    exponential[0][(0, 0)] = 1
    for degree in range(1, height + 1):
        accumulator = defaultdict(int)
        for source_degree in range(1, degree + 1):
            for (angular, central), coefficient in logarithmic_derivative[source_degree].items():
                for (other_angular, other_central), other in exponential[degree - source_degree].items():
                    accumulator[(angular + other_angular, central + other_central)] += coefficient * other
        assert all(value % degree == 0 for value in accumulator.values())
        exponential[degree] = {
            key: value // degree for key, value in accumulator.items() if value
        }

    result = defaultdict(int)
    for degree in range(height + 1):
        for (angular, central), coefficient in exponential[degree].items():
            if central <= -rank - 1:
                result[(degree, angular)] -= (-central - rank) * coefficient
    return dict(result)


def main() -> None:
    rank, height = 2, 10
    jet = first_sector_jet(rank, height)
    output = {
        "rank": rank,
        "physical_height_cutoff": height,
        "method": "exact integer plethystic recurrence and central projection",
        "coefficient_z6_v0": jet[(6, 0)],
        "coefficient_z10_v0": jet[(10, 0)],
        "second_sector_onset": 2 * 2 * (rank + 2),
        "same_angular_parity_opposite_sign": jet[(6, 0)] * jet[(10, 0)] < 0,
    }
    assert output["coefficient_z6_v0"] == -10
    assert output["coefficient_z10_v0"] == 15
    assert output["same_angular_parity_opposite_sign"]
    output_path = Path(__file__).with_name("cumulative-sector-jet-42.json")
    output_path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
