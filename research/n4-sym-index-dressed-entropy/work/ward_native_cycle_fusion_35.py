"""Current-homology fusion map in the rank-two q^2 u^2 block.

Run with uv run <this-file> --h 2.  This separates the current differential
from the mixed relation; it does not repeat the earlier full-complex test.
All ranks are computed modulo the prime in the imported finite complex.
"""

import argparse
from collections import defaultdict
import importlib.util
import json
from pathlib import Path


source = Path(__file__).with_name("ward_native_skew_cohomology_32.py")
spec = importlib.util.spec_from_file_location("skew_complex", source)
skew = importlib.util.module_from_spec(spec)
spec.loader.exec_module(skew)


def calculate(hdegree):
    complex_ = skew.Complex(2, 2, hdegree, a=2, b=3, kappa=5)
    sectors = defaultdict(list)
    for (weight, _), monomials in complex_.bases().items():
        for monomial in monomials:
            theta = sum(complex_.variable[i][0] == "theta" for i in monomial[1])
            current = len(monomial[1]) - theta
            sectors[weight, theta, current].append(monomial)
    lookup = {key: {monomial: i for i, monomial in enumerate(basis)}
              for key, basis in sectors.items()}
    current_columns = {}
    fusion_columns = {}
    current_rank = {}
    for key, basis in sectors.items():
        weight, theta, current = key
        cur_target = lookup.get((weight, theta, current + 1), {})
        fus_target = lookup.get((weight, theta - 1, current), {})
        cur_columns, fus_columns = [], []
        for monomial in basis:
            differential = complex_.differential(monomial)
            cur_columns.append({cur_target[term]: value for term, value in differential.items()
                                if term in cur_target})
            fus_columns.append({fus_target[term]: value for term, value in differential.items()
                                if term in fus_target})
        current_columns[key] = cur_columns
        fusion_columns[key] = fus_columns
        current_rank[key] = skew.sparse_rank(cur_columns)

    cohomology = {}
    for key, basis in sectors.items():
        weight, theta, current = key
        cohomology[key] = (len(basis) - current_rank.get(key, 0)
                           - current_rank.get((weight, theta, current - 1), 0))

    fusion_rank = {}
    for key, basis in sectors.items():
        weight, theta, current = key
        if theta == 0:
            continue
        top_dimension = len(sectors.get((weight, theta, current + 1), []))
        incoming = current_columns.get((weight, theta - 1, current - 1), [])
        columns = []
        for cur, fus in zip(current_columns[key], fusion_columns[key]):
            column = dict(cur)
            column.update({top_dimension + row: value for row, value in fus.items()})
            columns.append(column)
        columns.extend({top_dimension + row: value for row, value in column.items()}
                       for column in incoming)
        fusion_rank[key] = (skew.sparse_rank(columns) - current_rank[key]
                            - current_rank.get((weight, theta - 1, current - 1), 0))

    invariant_cohomology = {}
    invariant_fusion = {}
    for theta in range(3):
        for current in range(hdegree + 1):
            value = (cohomology.get((0, theta, current), 0)
                     - cohomology.get((2, theta, current), 0))
            if value:
                invariant_cohomology[f"theta={theta},current={current}"] = value
            if theta:
                value = (fusion_rank.get((0, theta, current), 0)
                         - fusion_rank.get((2, theta, current), 0))
                if value:
                    invariant_fusion[f"theta={theta}->{theta-1},current={current}"] = value
    return {
        "N": 2,
        "q_u_h_degree": [2, 2, hdegree],
        "parameters_a_b_kappa": [2, 3, 5],
        "prime": skew.PRIME,
        "current_cohomology_invariant_dimension": invariant_cohomology,
        "induced_fusion_invariant_rank": invariant_fusion,
        "weight_sector_cohomology": [[*key, value] for key, value in sorted(cohomology.items())],
        "weight_sector_fusion_rank": [[*key, value] for key, value in sorted(fusion_rank.items())],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--h", type=int, default=2)
    args = parser.parse_args()
    print(json.dumps(calculate(args.h), indent=2))


if __name__ == "__main__":
    main()
