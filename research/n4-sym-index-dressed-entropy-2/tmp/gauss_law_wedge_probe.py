"""Exact rational Koszul ranks on Sym^4(Lambda^2 C^4).

This center-trivial representation occurs in End(C^4)^{tensor 4}.
The calculation tests middle-degree flatness at a principal nilpotent.
"""

import itertools
import json
from pathlib import Path

from flint import fmpq_mat

N = 4
DEGREE = 4
RANK = 3
pairs = list(itertools.combinations(range(N), 2))
pair_index = {pair: i for i, pair in enumerate(pairs)}
basis = [
    powers
    for powers in itertools.product(range(DEGREE + 1), repeat=len(pairs))
    if sum(powers) == DEGREE
]
lookup = {powers: i for i, powers in enumerate(basis)}
dimension = len(basis)

operators = []
for order in range(1, RANK + 1):
    wedge = {}
    for source, pair in enumerate(pairs):
        for position in range(2):
            if pair[position] < order:
                continue
            target = list(pair)
            target[position] -= order
            if target[0] == target[1]:
                continue
            sign = 1 if target[0] < target[1] else -1
            row = pair_index[tuple(sorted(target))]
            wedge[row, source] = wedge.get((row, source), 0) + sign
    operator = fmpq_mat(dimension, dimension)
    for column, powers in enumerate(basis):
        for (target, source), coefficient in wedge.items():
            if powers[source] == 0:
                continue
            new_powers = list(powers)
            new_powers[source] -= 1
            new_powers[target] += 1
            row = lookup[tuple(new_powers)]
            operator[row, column] += powers[source] * coefficient
    operators.append(operator)

zero_weight = 0
for powers in basis:
    count = [0] * N
    for power, pair in zip(powers, pairs):
        for vertex in pair:
            count[vertex] += power
    if len(set(count)) == 1:
        zero_weight += 1

ranks = []
for q in range(RANK):
    source_masks = list(itertools.combinations(range(RANK), q))
    target_masks = list(itertools.combinations(range(RANK), q + 1))
    target_lookup = {mask: i for i, mask in enumerate(target_masks)}
    matrix = fmpq_mat(len(target_masks) * dimension, len(source_masks) * dimension)
    for source_block, mask in enumerate(source_masks):
        for i, operator in enumerate(operators):
            if i in mask:
                continue
            sign = (-1) ** sum(j < i for j in mask)
            target_block = target_lookup[tuple(sorted(mask + (i,)))]
            for row in range(dimension):
                for column in range(dimension):
                    if operator[row, column]:
                        matrix[target_block * dimension + row, source_block * dimension + column] = sign * operator[row, column]
    ranks.append(matrix.rank())

cochain_dimensions = [dimension, 3 * dimension, 3 * dimension, dimension]
betti = [
    cochain_dimensions[q]
    - (ranks[q - 1] if q else 0)
    - (ranks[q] if q < RANK else 0)
    for q in range(RANK + 1)
]
generic = [zero_weight, 3 * zero_weight, 3 * zero_weight, zero_weight]
result = {
    "representation": "Sym^4(Lambda^2 C^4)",
    "dimension": dimension,
    "zero_weight_dimension": zero_weight,
    "exact_rational_differential_rank": ranks,
    "principal_betti": betti,
    "generic_betti": generic,
    "status": "no_jump" if betti == generic else "middle_degree_jump",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result), flush=True)
