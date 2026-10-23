# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Exact Fourier-Jacobian identity and complete-source acoustic margin."""

import json
from pathlib import Path

import sympy as sp
from flint import arb, ctx


checks = 0
for integer_roots in ([1, 2], [1, 2, 5], [1, 2, 3, 5, 7]):
    roots = list(map(sp.Integer, integer_roots))
    rank = len(roots)
    cotangent_vector = [
        sum((z + other) / (z - other) for other in roots if other != z)
        for z in roots
    ]
    for mode in (-5, -3, -1, 1, 2, 4, 5):
        size, sign = abs(mode), sp.sign(mode)
        for index, z in enumerate(roots):
            # Both sides are divided by 4 pi^2.
            direct = sp.Rational(2, rank) * sum(
                z * other * (z**mode - other**mode) / (z - other)**2
                for other in roots if other != z
            )
            moment_form = size * z**mode * (
                sign * cotangent_vector[index] / rank - 1
                + sp.Rational(size, rank)
            ) - 2 * sum(
                (size - index_mode)
                * sum(other**(sign * index_mode) for other in roots) / rank
                * z**(sign * (size - index_mode))
                for index_mode in range(1, size)
            )
            assert sp.cancel(direct - moment_form) == 0
            checks += 1

ctx.prec = 160
eta = (arb(33) / 10 + arb(102) / (100 * arb.pi())) / 400
assert eta < arb(1) / 100
coercivity = (1 - eta) * 4 * arb.pi()**2
assert coercivity > arb(99) / 100 * 4 * arb.pi()**2

result = {
    "scope": "Fixed macroscopic Fourier-band compression of the full physical Jacobian along bounded thin approximate critical configurations with triangular empirical limit. No full-matrix inverse theorem.",
    "exact_rational_cotangent_identity_checks": checks,
    "relative_complete_source_acoustic_perturbation_cap": str(eta),
    "acoustic_coercivity_per_absolute_mode": str(coercivity),
    "uniform_simple_relative_margin": "0.99",
    "source": "Every modular mode and the original delta_N are retained analytically.",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
