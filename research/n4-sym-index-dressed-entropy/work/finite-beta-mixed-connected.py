"""Exact mixed canonical cumulants at the physical fifth root.

Run from the repository root:
    uv run sage -python research/n4-sym-index-dressed-entropy/work/finite-beta-mixed-connected.py

The cyclotomic polynomial assertions are exact. Decimal values are diagnostics.
"""

import json
from pathlib import Path

from sage.all import (
    ComplexField,
    CyclotomicField,
    FractionField,
    PolynomialRing,
    QQ,
    SetPartitions,
    SymmetricFunctions,
    factorial,
    prod,
)


R = FractionField(PolynomialRing(QQ, "t"))
t = R.gen()
U = PolynomialRing(R, "u")
u = U.gen()
S = SymmetricFunctions(R)
p = S.power()
P = S.hall_littlewood(t=t).P()
K = CyclotomicField(5)
zeta = K.gen()
KU = PolynomialRing(K, "u")
CC = ComplexField(336)
moment_cache = {}


def qpoch(n):
    return prod(1 - t**j for j in range(1, n + 1))


def moment(modes):
    modes = tuple(sorted(modes, reverse=True))
    if not modes:
        return U.one()
    if modes in moment_cache:
        return moment_cache[modes]
    result = U.zero()
    for nu, coefficient in P(p[list(modes)]):
        multiplicity = [list(nu).count(j) for j in set(nu)]
        b_nu = prod(qpoch(j) for j in multiplicity)
        w = prod(1 - u * t ** (-j) for j in range(len(nu)))
        result += U(coefficient**2 / b_nu) * w
    # Rank zero and rank one are exact finite-N calibrations.
    assert result(1) == 0
    assert result(t) == 1
    moment_cache[modes] = result
    return result


def cumulant(modes):
    result = U.zero()
    for partition in SetPartitions(len(modes)):
        size = len(partition)
        term = U((-1) ** (size - 1) * factorial(size - 1))
        for block in partition:
            term *= moment([modes[int(j) - 1] for j in block])
        result += term
    return result


def exact_root(f):
    coefficients = []
    for coefficient in f.list():
        numerator = coefficient.numerator()(zeta)
        denominator = coefficient.denominator()(zeta)
        assert denominator != 0
        coefficients.append(K(numerator) / K(denominator))
    return KU(coefficients)


def numerical_value(f, q, rank_u):
    return sum(
        CC(c.numerator()(q)) / CC(c.denominator()(q)) * rank_u**j
        for j, c in enumerate(f.list())
    )


def physical_c(m, delta):
    beta = CC.pi() / CC(15).sqrt()
    root = (2 * CC.pi() * CC.gen() / 5).exp()
    pq = (-beta - CC.pi() * CC.gen() / 5).exp()
    tq = root * (-delta).exp()
    vq = pq * root**2 * (delta / 2).exp()
    return (1 - tq**m) * (1 - (1 - vq**m) ** 2 / (1 - pq**m) ** 2) / m


case = {
    "1_4": ([1, 4], 3 - zeta - 3 * zeta**2 - 3 * zeta**3),
    "2_3": ([2, 3], 8 + zeta + 4 * zeta**2 + 3 * zeta**3),
    "1_1_3": ([1, 1, 3], 5 * zeta + 4 * zeta**2 + 3 * zeta**3),
}
beta = CC.pi() / CC(15).sqrt()
root = (2 * CC.pi() * CC.gen() / 5).exp()
output = {
    "status": "exact cyclotomic identities passed",
    "normalization": "A_m=P_m P_-m; source weight c_m=g_m/m",
    "cases": {},
}
for label, (modes, expected) in case.items():
    f = cumulant(modes)
    qf = exact_root(f)
    assert qf(1) == 0
    assert qf(zeta) == 0
    assert -qf.derivative()(1) == expected
    weighted_limit = beta * prod(physical_c(m, CC(0)) for m in modes) * CC(expected)
    diagnostic = {}
    for n in [100, 500]:
        delta = beta / n**2
        q = root * (-delta).exp()
        actual = numerical_value(f, q, q**n)
        weighted = n * prod(physical_c(m, delta) for m in modes) * actual
        diagnostic[str(n)] = str(weighted)
    output["cases"][label] = {
        "modes": modes,
        "root_polynomial_coefficients_ascending": [str(c) for c in qf.list()],
        "root_class_values": [str(qf(zeta**r)) for r in range(5)],
        "rank_first_coefficients_without_beta": [
            str(-zeta**r * qf.derivative()(zeta**r)) for r in range(5)
        ],
        "class_zero_exact_without_beta": str(expected),
        "physical_class_zero_limit_diagnostic": str(weighted_limit),
        "balanced_N_times_physical_cumulant_diagnostic": diagnostic,
    }

destination = Path(__file__).with_suffix(".json")
destination.write_text(json.dumps(output, indent=2) + "\n")
print(f"Exact identities passed; wrote {destination.name}")
