# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint==0.9.0"]
# ///
"""Certify the complete modular ratio of the folded Fourier Gaussian.

This is not a finite-rank eigenvalue integral or a physical cycle certificate.
"""

import json
from pathlib import Path

from flint import acb, arb, ctx


def main():
    ctx.prec = 192
    cutoff = 12
    imaginary = acb(0, 1)
    epsilon = (-arb.pi() * arb(15).sqrt() / 2).exp()
    nome = -imaginary * epsilon**5
    source = [-imaginary * epsilon, -epsilon**2, -epsilon**2]
    dual = [epsilon**4, imaginary * epsilon**3, imaginary * epsilon**3]
    radii = [epsilon, epsilon**2, epsilon**2,
             epsilon**4, epsilon**3, epsilon**3]

    total_majorant = sum((r / (1-r) for r in radii), arb(0)) / (1-epsilon**5)
    assert total_majorant < arb("0.005063") / 2
    log_partial = acb(0)
    for mode in range(1, cutoff+1):
        z = (sum((a**mode for a in source), acb(0))
             - sum((b**mode for b in dual), acb(0))) / (1-nome**mode)
        assert abs(z).upper() < total_majorant.upper()
        log_partial -= 2 * (1-z).log()
    partial = log_partial.exp()

    coefficient_tail = (
        sum((r**(cutoff+1) / (1-r) for r in radii), arb(0))
        / (1-epsilon**5)
    )
    log_tail = 2 * coefficient_tail / (1-total_majorant)
    absolute_tail = abs(partial) * (log_tail.exp()-1)
    radius = absolute_tail.upper()
    enclosure = acb(
        partial.real + arb(0, radius),
        partial.imag + arb(0, radius),
    )
    assert enclosure.real.lower() > arb("0.99")
    assert abs(enclosure-1).upper() < arb("0.0051")

    # Uniform bound on the whole physical regulator interval, using the
    # rational modular radii from the completed folded-force theorem.
    bound = arb(1) / 400
    uniform_radii = [bound, 2*bound**2, 2*bound**2,
                    3*bound**4, bound**3, bound**3]
    uniform_mass = (
        sum((r/(1-r) for r in uniform_radii), arb(0))
        / (1-bound**5)
    )
    uniform_log_bound = 2*uniform_mass/(1-uniform_mass)
    uniform_distance = uniform_log_bound.exp()-1
    assert uniform_log_bound.upper() < arb("0.00508")
    assert uniform_distance.upper() < arb("0.0051")

    result = {
        "scope": "Arb certificate for the continuum Fourier Gaussian ratio only; no physical contour identification.",
        "precision_bits": ctx.prec,
        "mode_cutoff": cutoff,
        "epsilon": str(epsilon),
        "partial_product": str(partial),
        "coefficient_tail_bound": str(coefficient_tail.upper()),
        "logarithmic_tail_bound": str(log_tail.upper()),
        "absolute_product_tail_bound": str(radius),
        "complete_zero_regulator_ratio": str(enclosure),
        "uniform_regulator_logarithm_bound": str(uniform_log_bound.upper()),
        "uniform_regulator_distance_from_one_bound": str(uniform_distance.upper()),
    }
    Path(__file__).with_suffix(".json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
