"""Exact modular rank probe for the principal SL(4) Koszul complex.

This is a bounded diagnostic, not an entropy computation.  The representation
is End(C^4)^{tensor 3}; the three operators are power-sum differences on
C[s1,s2,s3,t1,t2,t3]/(all variables^4).
"""

import itertools
import json
from pathlib import Path

from flint import nmod_mat

N = 4
K = 3
PRIME = 1000003
RANK = N - 1
basis = list(itertools.product(range(N), repeat=2 * K))
graded = {}
for monomial in basis:
    graded.setdefault(sum(monomial), []).append(monomial)


def component(q, degree):
    answer = []
    for mask in itertools.combinations(range(1, RANK + 1), q):
        for monomial in graded.get(degree + sum(mask), []):
            answer.append((mask, monomial))
    return answer


rows = []
for degree in range(-sum(range(1, RANK + 1)), 2 * K * (N - 1) + 1):
    domain = component(1, degree)
    codomain = component(2, degree)
    lookup = {key: i for i, key in enumerate(codomain)}
    matrix = nmod_mat(len(codomain), len(domain), PRIME)
    for column, (mask, monomial) in enumerate(domain):
        for operator in range(1, RANK + 1):
            if operator in mask:
                continue
            new_mask = tuple(sorted(mask + (operator,)))
            exterior_sign = (-1) ** sum(j < operator for j in mask)
            for variable in range(2 * K):
                if monomial[variable] + operator >= N:
                    continue
                new_monomial = list(monomial)
                new_monomial[variable] += operator
                row = lookup[(new_mask, tuple(new_monomial))]
                sign = exterior_sign * (1 if variable < K else -1)
                matrix[row, column] = (int(matrix[row, column]) + sign) % PRIME
    matrix_rank = matrix.rank()
    row = {
        "degree": degree,
        "domain": len(domain),
        "codomain": len(codomain),
        "rank_mod_prime": matrix_rank,
    }
    rows.append(row)
    print(json.dumps(row), flush=True)

rank_total = sum(row["rank_mod_prime"] for row in rows)
result = {
    "N": N,
    "tensor_power": K,
    "prime": PRIME,
    "representation_dimension": N ** (2 * K),
    "generic_zero_weight_dimension": 256,
    "middle_differential_rank_mod_prime": rank_total,
    "generic_upper_bound_for_middle_rank": 7680,
    "status": (
        "no_jump_certified_by_semicontinuity"
        if rank_total == 7680
        else "rational_rank_required_before_claiming_a_jump"
    ),
    "graded_rank": rows,
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({k: v for k, v in result.items() if k != "graded_rank"}), flush=True)
