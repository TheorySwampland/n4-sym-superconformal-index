"""Exact fixed-transverse numerator via adjoint plethysm and Kostant harmonics.

Retained exploratory computation; no extrapolation in rank is justified.
Use uv run python scalar_numerator.py --rank 2 --bound 4.
"""
from collections import defaultdict
from itertools import product
import argparse
import json
import time


def compute(rank, bound):
    start = time.time()
    zero = (0, 0, 0, 0)
    if rank == 2:
        weights = [((-1,), 1), ((0,), 1), ((1,), 1)]
    elif rank == 3:
        weights = [((0, 0), 2), ((1, 0), 1), ((-1, 0), 1),
                   ((0, 1), 1), ((0, -1), 1), ((1, 1), 1), ((-1, -1), 1)]
    else:
        raise ValueError(rank)
    polys = {zero: {(0,) * rank: 1}}
    # g=(1-x)h, h=(u+v-uv-p-q+pq)/((1-p)(1-q)).
    # The independent p,q variables are specialized only after extraction.
    letters = []
    for p, q in product(range(bound + 1), repeat=2):
        for a, b, sign in [(1, 0, 1), (0, 1, 1), (1, 1, -1)]:
            letters.append(((a, b, p, q), sign))
        if p + q:
            letters.append(((0, 0, p, q), -1))
    betas = sorted((beta for beta in product(range(bound + 1), repeat=4)
                    if 0 < sum(beta) <= 2 * bound), key=lambda b: (sum(b), b))
    last_degree = 0
    for beta in betas:
        degree = sum(beta)
        if degree != last_degree:
            print(f'rank={rank} bound={bound} degree={degree} '
                  f'elapsed={time.time()-start:.1f}s', flush=True)
            last_degree = degree
        out = defaultdict(int)
        for letter, sign in letters:
            maxima = [beta[i] // letter[i] for i in range(4) if letter[i]]
            max_m = min(maxima)
            letter_degree = sum(letter)
            for m in range(1, max_m + 1):
                rest = tuple(beta[i] - m * letter[i] for i in range(4))
                prev = polys[rest]
                scale = sign * letter_degree
                for weight, mult in weights:
                    shifted_weight = tuple(m * w for w in weight)
                    coeff = scale * mult
                    for monomial, value in prev.items():
                        z = tuple(monomial[i + 1] + shifted_weight[i]
                                  for i in range(rank - 1))
                        out[(monomial[0],) + z] += coeff * value
                        out[(monomial[0] + m,) + z] -= coeff * value
        assert all(value % degree == 0 for value in out.values())
        polys[beta] = {monomial: value // degree
                       for monomial, value in out.items() if value}
    results = {}
    for b in range(bound + 1):
        numerator = defaultdict(int)
        for r in range(b + 1):
            poly = polys[(b-r, b-r, r, r)]
            if rank == 2:
                for (d, weight), value in poly.items():
                    if weight >= 0:
                        numerator[d + r + weight] += value
                        if weight:
                            numerator[d + r + weight - 1] -= value
            else:
                for d in range(2*b + 1):
                    for a, bb in product(range(2*b + 1), repeat=2):
                        p, q = 2*a-bb, 2*bb-a
                        if min(p, q) < 0:
                            continue
                        mult = (poly.get((d,a,bb), 0)
                                - poly.get((d,a+1,bb), 0)
                                - poly.get((d,a,bb+1), 0)
                                + poly.get((d,a+2,bb+1), 0)
                                + poly.get((d,a+1,bb+2), 0)
                                - poly.get((d,a+2,bb+2), 0))
                        if mult:
                            for harmonic_degree in range(max(p,q), p+q+1):
                                numerator[d + r + harmonic_degree] += mult
        numerator = {d: c for d, c in sorted(numerator.items()) if c}
        results[b] = {'degree': max(numerator, default=-1),
                      'coefficient': numerator}
        print(json.dumps({'rank': rank, 'b': b, **results[b]}), flush=True)
    print(f'elapsed={time.time()-start:.1f}s polys={len(polys)} '
          f'monomials={sum(map(len,polys.values()))}', flush=True)
    return results


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--rank', type=int, required=True)
    parser.add_argument('--bound', type=int, required=True)
    args = parser.parse_args()
    compute(args.rank, args.bound)
