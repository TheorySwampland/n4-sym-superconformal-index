"""Exact degree-one Macdonald insertion jets at p=1/2, t=-2.

This computes the full thermal sum at each retained u-degree before reading
its Laurent pole.  All factors use the finite-variable Pieri/norm formula.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb
import json


def partitions(total, length, maximum=None):
    if not length:
        if total == 0:
            yield ()
        return
    if maximum is None:
        maximum = total
    for first in range(min(total, maximum), -1, -1):
        for tail in partitions(total - first, length - 1, first):
            yield (first,) + tail


def hook_factors(lam):
    out = Counter()
    for i, width in enumerate(lam):
        for j in range(width):
            arm = width - j - 1
            leg = sum(w > j for w in lam[i + 1 :])
            out[arm, leg + 1] += 1
            out[arm + 1, leg] -= 1
    return out


def moment_factors(nu, added, rank):
    kap = list(nu)
    kap[added] += 1
    kap = tuple(kap)
    out = Counter()
    for i in range(added):
        gap = nu[i] - nu[added]
        dist = added - i
        out[gap, dist - 1] += 2
        out[gap - 1, dist + 1] += 2
        out[gap, dist] -= 2
        out[gap - 1, dist] -= 2
    for key, value in hook_factors(nu).items():
        out[key] += value
    for key, value in hook_factors(kap).items():
        out[key] -= value
    for i, width in enumerate(kap):
        for r in range(width):
            out[r, rank - i] += 1
            out[r + 1, rank - i - 1] -= 1
    return {key: value for key, value in out.items() if value}


def multiply(a, b, order):
    out = [F(0) for _ in range(order + 1)]
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b[: order + 1 - i]):
            out[i + j] += ai * bj
    return out


def inverse(a, order):
    out = [1 / a[0]]
    for k in range(1, order + 1):
        out.append(-sum(a[j] * out[k - j] for j in range(1, min(k, len(a) - 1) + 1)) / a[0])
    return out


def power(a, exponent, order):
    if exponent < 0:
        a = inverse(a, order)
        exponent = -exponent
    result = [F(1)] + [F(0)] * order
    for _ in range(exponent):
        result = multiply(result, a, order)
    return result


def jet(factors, order=8):
    shift = 0
    series = [F(1)] + [F(0)] * order
    for (pk, tl), exponent in factors.items():
        # 1 - p**pk * (t0 + eps)**tl at p=1/2 and t0=-2.
        raw = [F(0)] * (max(order + 2, tl + 1))
        raw[0] = F(1)
        for r in range(tl + 1):
            raw[r] -= F(1, 2) ** pk * comb(tl, r) * F(-2) ** (tl - r)
        if raw[0] == 0:
            shift += exponent
            raw = raw[1:]
        series = multiply(series, power(raw, exponent, order), order)
    return shift, series


def compute(rank, max_degree):
    records = []
    for degree in range(max_degree + 1):
        aggregate = defaultdict(F)
        worst = 0
        singular_terms = []
        term_count = 0
        for nu in partitions(degree, rank):
            for added in range(rank):
                if added and nu[added - 1] == nu[added]:
                    continue
                shift, series = jet(moment_factors(nu, added, rank))
                worst = min(worst, shift)
                term_count += 1
                if shift < 0:
                    singular_terms.append((nu, added + 1, -shift))
                for k, coefficient in enumerate(series):
                    if shift + k <= 0:
                        aggregate[shift + k] += coefficient
        pole_terms = {str(-k): str(v) for k, v in aggregate.items() if k < 0 and v}
        records.append({
            "u_degree": degree,
            "summands": term_count,
            "largest_term_pole": -worst,
            "aggregate_poles": pole_terms,
            "constant": str(aggregate[0]),
            "singular_terms": singular_terms,
        })
    return records


if __name__ == "__main__":
    result = {str(rank): compute(rank, 12) for rank in (3, 4, 5)}
    print(json.dumps(result, indent=2))
