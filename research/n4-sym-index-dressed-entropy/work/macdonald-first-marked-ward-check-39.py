"""Exact finite checks of the thermal Ward telescope used in batch 39.

Run with: uv run --with sympy <script>
"""

import json
from pathlib import Path
import sympy as sp


def partitions(degree, rank, maximum=None):
    if rank == 0:
        if degree == 0:
            yield ()
        return
    if maximum is None:
        maximum = degree
    for first in range(min(degree, maximum), -1, -1):
        for tail in partitions(degree - first, rank - 1, first):
            yield (first,) + tail


def pochhammer(value, p, length):
    return sp.sympify(sp.prod(1 - value * p**j for j in range(length)))


u, p, t, x, z = sp.symbols("u p t x z", nonzero=True)
left_residue = sp.residue((t*z-x)*(p*z/t-x)/(z*(z-x)*(p*z-x)), z, x)
right_residue = sp.residue((t*z-p*x)*(p*z/t-p*x)/(z*(z-p*x)*(p*z-p*x)), z, x)
assert sp.factor(left_residue + right_residue) == 0
kernel = (1 - p*x) / ((1-u) - (p-u*t)*x)
assert sp.factor(kernel * (1 - u*(1-t*x)/(1-p*x)) - 1) == 0
assert sp.factor((1-u)*(1-t*u/p) * u*t/((1-u)*(p-u*t)) - u*t/p) == 0


checks = []
for rank, maximum_degree, pv, tv in [
    (1, 4, sp.Rational(1, 3), sp.Rational(2, 5)),
    (2, 4, sp.Rational(1, 3), sp.Rational(2, 5)),
    (3, 3, sp.Rational(1, 3), sp.Rational(2, 5)),
    (2, 3, sp.Rational(2, 7), sp.Rational(3, 5)),
]:
    original = 0
    dressed = 0
    count = 0
    star = (1-u)/(pv-u*tv)
    for degree in range(maximum_degree + 1):
        for rows in partitions(degree, rank):
            count += 1
            contents = [pv**rows[i] * tv**(rank-i-1) for i in range(rank)]
            ratio = sp.prod(
                pochhammer(tv**(rank-i), pv, rows[i])
                / pochhammer(pv*tv**(rank-i-1), pv, rows[i])
                for i in range(rank)
            )
            current = sum(
                sp.prod(
                    (1-tv*contents[j]/contents[ell])
                    * (1-(pv/tv)*contents[j]/contents[ell])
                    / ((1-contents[j]/contents[ell])*(1-pv*contents[j]/contents[ell]))
                    for ell in range(rank) if ell != j
                )
                for j in range(rank)
            )
            original += ratio * current * u**degree
            multiplier = sp.prod(
                (tv*star-value)*(pv*star/tv-value)
                / ((star-value)*(pv*star-value))
                for value in contents
            )
            # Expand one finite rational term; the possible simple u^-1 pole is retained.
            dressed += u**degree * ratio * sp.series(
                sp.cancel(multiplier - 1), u, 0, maximum_degree-degree+1
            ).removeO()
    chi = (1-pv)/(1-tv)
    transformed = sp.series(
        chi*u*tv/((1-u)*(pv-u*tv)) * dressed,
        u, 0, maximum_degree+1,
    ).removeO()
    discrepancy = sp.expand(original - transformed)
    assert discrepancy == 0, (rank, maximum_degree, discrepancy)
    checks.append({
        "rank": rank,
        "maximum_u_degree": maximum_degree,
        "p": str(pv),
        "t": str(tv),
        "partition_count": count,
        "exact": True,
    })


def block_weight(v, w):
    return (
        p**4/(1+p) * (-1)**v * p**sp.Rational(v*(v-5), 2)
        * pochhammer(-1/p, p, w)
        / (pochhammer(p, p, 2-v)*pochhammer(p, p, w)*pochhammer(-1, p, v))
        * u**(v+w)
    )


star = p*(1-u)/(p*p+u)


def wall_multiplier(value):
    return (-star/p-value)*(-p*p*star-value)/((star-value)*(p*star-value))


rank_two = sp.factor(sum(block_weight(v, w) for v in range(3) for w in range(v+1)))
dressed_rank_two = sum(
    block_weight(v, w)*wall_multiplier(-p**(v-1))*wall_multiplier(p**w)
    for v in range(3) for w in range(v+1)
)
first_source = -p*p/(2*(1-p*p))*(1-u*u)*(1-u*u/(p*p))*(1-u*u/p**4)
assert sp.factor(dressed_rank_two-rank_two+p*p*first_source/u) == 0

result = {
    "status": "passed",
    "opposite_edge_residue": True,
    "thermal_kernel_identity": True,
    "physical_first_source_prefactor": True,
    "finite_thermal_ward_checks": checks,
    "depth_one_six_block_identity": True,
    "scope": "Exact finite algebra for the analytic Ward proof; no current norm inferred.",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
