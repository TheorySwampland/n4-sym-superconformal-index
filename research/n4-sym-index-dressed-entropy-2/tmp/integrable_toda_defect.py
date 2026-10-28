# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Bound one exact full-source Toda defect; no rank asymptotic or sampling."""

import argparse
import json
from pathlib import Path

from flint import acb, arb, ctx


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    ctx.prec = 192
    pi = arb.pi()
    beta = pi / arb(15).sqrt()
    radius = (-beta).exp()
    scalar = acb(0, 2 * pi / 5).exp()
    angular = acb(-beta, -pi / 5).exp()
    electric = angular * scalar**2
    max_mode = 24
    max_order = 24

    coefficient = {}
    source_norm = arb(0)
    source_sum = acb(0)
    for mode in range(2, max_mode + 1):
        # At the exact fifth root every resonant source is identically zero.
        if mode % 5 == 0:
            value = acb(0)
        else:
            value = (1 - scalar**mode) * (
                1 - (1 - electric**mode) ** 2 / (1 - angular**mode) ** 2
            ) / mode
        coefficient[mode] = value
        coefficient[-mode] = value
        source_norm += 2 * abs(value)
        source_sum += value

    # The full omitted Laurent source is bounded in l1, including both signs.
    first_tail = max_mode + 1
    tail_norm = 2 * (
        8 * radius**first_tail / (1 - radius)
        + 4 * radius ** (2 * first_tail) / (1 - radius**2)
    ) / (first_tail * (1 - radius**first_tail) ** 2)

    term = {0: acb(1)}
    exponential = {0: acb(1)}
    for order in range(1, max_order + 1):
        product = {}
        for left_mode, left_value in term.items():
            for right_mode, right_value in coefficient.items():
                if right_value == 0:
                    continue
                mode = left_mode + right_mode
                product[mode] = product.get(mode, acb(0)) + left_value * right_value / order
        term = product
        for mode, value in term.items():
            exponential[mode] = exponential.get(mode, acb(0)) + value

    factorial = arb(1)
    for value in range(2, max_order + 2):
        factorial *= value
    taylor_tail = source_norm.exp() * source_norm ** (max_order + 1) / factorial
    source_tail = source_norm.exp() * tail_norm.expm1()
    coefficient_error = taylor_tail + source_tail
    defect_mid = 1 - exponential.get(0, acb(0)) + exponential.get(1, acb(0))
    # Each Laurent coefficient differs by at most the l1 error; two occur.
    defect_error = 2 * coefficient_error
    defect = defect_mid + acb(arb(0, defect_error), arb(0, defect_error))
    first_nonunitary_variance = coefficient[2] / (1 - scalar**2) ** 2
    tilted_variance = first_nonunitary_variance / (
        1 - 2 * coefficient[2] / (1 - scalar**2)
    )

    assert defect.imag > arb(1) / 5
    assert defect.imag < arb(1) / 3
    assert first_nonunitary_variance.real < -arb(13) / 100
    assert tilted_variance.real < -arb(9) / 100
    assert coefficient_error < arb(1) / 10**8

    result = {
        "precision_bits": ctx.prec,
        "max_mode": max_mode,
        "max_exponential_order": max_order,
        "finite_source_l1_norm": str(source_norm),
        "omitted_source_l1_bound": str(tail_norm),
        "exponential_taylor_tail_bound": str(taylor_tail),
        "exponential_source_tail_bound": str(source_tail),
        "single_laurent_coefficient_error": str(coefficient_error),
        "full_toda_defect_delta": str(defect),
        "second_mode_rescaled_variance": str(first_nonunitary_variance),
        "second_mode_tilted_variance": str(tilted_variance),
        "status": "PASS",
        "scope": "Exact rank-two identity and complete coefficient tails only; no finite-rank sampling or large-rank conclusion.",
    }
    text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(text)
    print(text, end="")


if __name__ == "__main__":
    main()
