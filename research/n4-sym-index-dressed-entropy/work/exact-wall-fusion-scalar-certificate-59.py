# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Complete-source scalar certificate for the saturated residue family.

This evaluates two local coefficients of the exact physical pair. It does
not assert a lower bound for the signed sum of all residue branches.
"""

import json
from pathlib import Path
import time

from flint import acb, arb, ctx


ctx.prec = 256
TAIL_LOG = []
KERNEL_TAIL = []


def pochhammer_log_abs(z, nome, count):
    """Log modulus with a complete absolute logarithmic product tail."""
    product = acb(1)
    power = acb(1)
    for _ in range(count):
        product *= 1 - z * power
        power *= nome
    assert not product.contains(0)
    q = abs(nome)
    first = abs(z) * q**count
    assert q < 1 and first < arb(1) / 2
    tail = first / ((1 - q) * (1 - first))
    TAIL_LOG.append(str(tail))
    return abs(product).log() + arb(0, tail.upper())


def theta_log_abs(z, nome, count):
    return pochhammer_log_abs(z, nome, count) + pochhammer_log_abs(
        nome / z, nome, count
    )


def logarithmic_theta_derivative(z, nome, count):
    value = acb(0)
    power = acb(1)
    for _ in range(count):
        first = z * power
        second = nome * power / z
        value += -first / (1 - first) + second / (1 - second)
        power *= nome
    q = abs(nome)
    first_tail = abs(z) * q**count
    second_tail = q ** (count + 1) / abs(z)
    assert first_tail < arb(1) / 2 and second_tail < arb(1) / 2
    tail = (
        first_tail / (1 - first_tail) + second_tail / (1 - second_tail)
    ) / (1 - q)
    KERNEL_TAIL.append(str(tail))
    error = arb(0, tail.upper())
    return value + acb(error, error)


def main():
    started = time.monotonic()
    pi = arb.pi()
    radical = arb(17).sqrt()
    p = acb(-4 * pi * radical / 1361, -33 * pi / 1361).exp()
    q = -(p**50)
    a = -(p**17)
    pp = pochhammer_log_abs(p, p, 2500)
    qq = pochhammer_log_abs(q, q, 100)
    aa = pp + qq
    cc = 4 * pp - 2 * qq - 3 * sum(
        theta_log_abs(p**k, q, 100) for k in range(1, 34)
    )
    kappa = 2 * cc
    lam = (
        -abs(a).log()
        + theta_log_abs(a, p, 2500)
        + theta_log_abs(a, q, 100)
        - 2 * aa
        - cc
    )
    pressure = 3 * kappa / 10 + lam / 5
    gravity = 16352 * pi * radical / 23137
    assert pressure > arb("12.09146811925423")
    assert pressure < arb("12.09146811925424")
    assert pressure - gravity > arb("2.93689357840947")
    anchor = -(p**2)
    period = p**100
    chi_plus = logarithmic_theta_derivative(period / anchor, period, 100)
    chi_minus = logarithmic_theta_derivative(a / anchor, period, 100)
    assert not chi_plus.contains(0) and not chi_minus.contains(0)
    result = {
        "kind": "Arb interval local-scalar certificate; no full-period lower bound",
        "precision_bits": ctx.prec,
        "p_pochhammer_terms": 2500,
        "q_pochhammer_terms": 100,
        "log_abs_C": str(cc),
        "log_abs_kappa": str(kappa),
        "log_abs_lambda": str(lam),
        "raw_residue_pressure": str(pressure),
        "gravity_pressure": str(gravity),
        "residual_residue_pressure": str(pressure - gravity),
        "fixed_anchor": "b=-p^2, strictly inside every prescribed annulus",
        "kernel_chi_plus": str(chi_plus),
        "kernel_chi_minus": str(chi_minus),
        "log_abs_chi_plus": str(abs(chi_plus).log()),
        "log_abs_chi_minus": str(abs(chi_minus).log()),
        "all_product_log_tail_bounds": TAIL_LOG,
        "kernel_derivative_tail_bounds": KERNEL_TAIL,
        "elapsed_seconds": time.monotonic() - started,
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "all_product_log_tail_bounds"}, indent=2))


if __name__ == "__main__":
    main()
