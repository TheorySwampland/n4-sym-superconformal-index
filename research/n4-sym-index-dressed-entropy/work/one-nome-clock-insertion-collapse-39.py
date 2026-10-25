"""Enclose the physical clock-spectator insertion from its powered-nome bound.

Run with uv run --with python-flint==0.9.0 python <this-file>.
The enclosure is analytic; no Bethe roots or numerical gamma quadrature enter.
"""

import json
from pathlib import Path

from flint import acb, arb, ctx


ctx.prec = 256


def error_square(radius):
    return acb(arb(0, radius.upper()), arb(0, radius.upper()))


def clock_enclosure(theta_text, n):
    theta = arb(theta_text)
    pi = arb.pi()
    p = acb(-theta / 17, -5 * pi / 102).exp()
    pn = p**n
    epsilon = (-n * theta / 17).exp()
    q_abs = epsilon**50
    scalar_abs = (-n * theta).exp()

    cutoff = 1
    while epsilon ** (cutoff + 1) > arb(2) ** -240:
        cutoff += 1
    product = acb(1)
    power = pn
    for _ in range(cutoff):
        product *= 1 - power
        power *= pn
    logarithmic_tail = epsilon ** (cutoff + 1) / (
        (1 - epsilon) * (1 - epsilon ** (cutoff + 1))
    )
    pochhammer = product * (1 + error_square(logarithmic_tail.expm1()))
    reference = 2 / pochhammer

    vector_bound = 2 * epsilon / (1 - epsilon) ** 2
    source_bound = 2 * q_abs / (1 - q_abs) ** 2 + 6 * (
        scalar_abs + scalar_abs**2
    ) / ((1 - scalar_abs) * (1 - epsilon) * (1 - q_abs))
    absolute_error = 2 * vector_bound.exp() * source_bound.expm1()
    insertion = reference + error_square(absolute_error)

    return {
        "theta": theta_text,
        "spectator_count": n,
        "ordinary_root_count": 3 * n if n % 3 else None,
        "vertical_bethe_fiber": n % 3 == 0,
        "nome_magnitude": str(epsilon),
        "pochhammer_cutoff": cutoff,
        "pochhammer_log_tail_bound": str(logarithmic_tail),
        "pure_vector_reference": str(reference),
        "physical_absolute_error_bound": str(absolute_error),
        "physical_insertion_enclosure": str(insertion),
        "physical_insertion_nonzero": bool(abs(insertion) > 0),
    }


output = {
    "precision_bits": ctx.prec,
    "method": "Exact clock multiplication and uniform physical source bound",
    "case": [
        clock_enclosure(theta, n)
        for theta in ("1.3", "2")
        for n in (8, 17, 32, 48, 64, 96)
    ],
}
destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(output, indent=2) + "\n")
print(destination)
for case in output["case"]:
    print(
        case["theta"],
        case["spectator_count"],
        case["physical_absolute_error_bound"],
        case["physical_insertion_nonzero"],
    )
