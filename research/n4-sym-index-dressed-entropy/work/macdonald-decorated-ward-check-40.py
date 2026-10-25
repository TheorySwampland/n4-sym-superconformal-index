"""Exact finite checks of the decorated thermal Ward identity.

Run with uv run --with sympy <script>. The algebraic auxiliary roots are summed
by polynomial reduction, so no root branch or floating-point residue is chosen.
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
    for first in range(min(maximum, degree), -1, -1):
        for tail in partitions(degree - first, rank - 1, first):
            yield (first,) + tail


def pochhammer(value, nome, length):
    return sp.sympify(sp.prod(1 - value * nome**j for j in range(length)))


def g(value, spectral, p, t):
    return (t*spectral-value)*(p*spectral/t-value) / (
        (spectral-value)*(p*spectral-value)
    )


z, u = sp.symbols("z u")
p, t = sp.Rational(1, 3), sp.Rational(2, 5)
c = t*(p-1)/((t-1)*(p-t))
checks = []

for spectral in [(sp.Rational(2),), (sp.Rational(2), sp.Rational(5, 7))]:
    phi = sp.cancel(sp.prod(g(z, value, p, t) for value in spectral))
    numerator_phi, denominator_phi = sp.fraction(phi)
    kernel_numerator = (1-p*z)*numerator_phi*denominator_phi.subs(z, p*z)
    kernel_denominator = sp.expand(
        kernel_numerator-u*(1-t*z)*numerator_phi.subs(z, p*z)*denominator_phi
    )
    kernel = sp.cancel(kernel_numerator/kernel_denominator)
    _, reduced_denominator = sp.fraction(kernel)
    assert sp.degree(reduced_denominator, z) == 3*len(spectral)+1
    assert sp.cancel(kernel*(1-u*(1-t*z)/(1-p*z)*phi.subs(z, p*z)/phi)-1) == 0
    assert sp.cancel(kernel.subs(z, 0)-1/(1-u)) == 0
    assert sp.cancel(sp.limit(kernel, z, sp.oo)-p/(p-u*t)) == 0
    assert sp.cancel(kernel.subs(z, 1/p)) == 0

    rank, maximum = 2, 3
    left = 0
    right_content = 0
    count = 0
    for degree in range(maximum+1):
        for rows in partitions(degree, rank):
            count += 1
            contents = [p**rows[i]*t**(rank-i-1) for i in range(rank)]
            qpoly = sp.prod(z-x for x in contents)
            derivative = sp.diff(qpoly, z)
            weight = sp.prod(
                pochhammer(t**(rank-i), p, rows[i])
                / pochhammer(p*t**(rank-i-1), p, rows[i])
                for i in range(rank)
            )
            decoration = sp.prod(phi.subs(z, x) for x in contents)
            q_residue = [
                sp.cancel(
                    qpoly.subs(z, t*x)*qpoly.subs(z, p*x/t)
                    / (x*derivative.subs(z, x)*qpoly.subs(z, p*x))
                )
                for x in contents
            ]
            qp_residue = [
                sp.cancel(
                    qpoly.subs(z, t*x/p)*qpoly.subs(z, x/t)
                    / (x*qpoly.subs(z, x/p)*derivative.subs(z, x))
                )
                for x in contents
            ]
            left += u**degree*weight*decoration*c*sum(q_residue)
            all_content = 0
            for x, qres, qpres in zip(contents, q_residue, qp_residue):
                all_content += qres*kernel.subs(z, x)
                all_content += qpres*kernel.subs(z, x/p)
            right_content += u**degree*weight*decoration*c*sp.series(
                sp.cancel(all_content), u, 0, maximum-degree+1
            ).removeO()
    difference = sp.series(sp.cancel(left-right_content), u, 0, maximum+1).removeO()
    assert sp.expand(difference) == 0

    # Independent finite rational residue check for a nontrivial partition.
    source = sp.Rational(1, 7)
    kn, kd = [sp.Poly(value.subs(u, source), z) for value in sp.fraction(kernel)]
    assert sp.gcd(kd, kd.diff()).degree() == 0
    contents = [p*t, sp.Integer(1)]  # rank two, partition (1,0)
    qpoly = sp.prod(z-x for x in contents)
    gnumerator = sp.expand(qpoly.subs(z, t*z)*qpoly.subs(z, p*z/t))
    gdenominator = sp.expand(qpoly*qpoly.subs(z, p*z))
    other = sp.Poly(z*gdenominator, z)
    inverse = sp.invert(other, kd)
    remainder = sp.rem(kn*sp.Poly(gnumerator, z)*inverse, kd)
    auxiliary_sum = sp.cancel(remainder.nth(kd.degree()-1)/kd.LC())
    rational_current = sp.cancel(kernel.subs(u, source)*gnumerator/(z*gdenominator))
    content_sum = sum(
        sp.residue(rational_current, z, location)
        for location in sorted(set(contents+[x/p for x in contents]))
    )
    endpoint_sum = 1/(1-source)-p/(p-source*t)
    assert sp.cancel(auxiliary_sum+content_sum+endpoint_sum) == 0
    checks.append({
        "current_factor_count": len(spectral),
        "reduced_kernel_degree": kd.degree(),
        "rank": rank,
        "thermal_degree_checked": maximum,
        "partition_count": count,
        "thermal_pairing": True,
        "all_auxiliary_residues": True,
        "auxiliary_residue_sum_at_sample": str(auxiliary_sum),
    })

result = {
    "status": "passed",
    "exact_arithmetic": True,
    "checks": checks,
    "scope": "Decorated one-box spectral trace; no claim that it equals a higher physical mark.",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2)+"\n")
print(json.dumps(result, indent=2))
