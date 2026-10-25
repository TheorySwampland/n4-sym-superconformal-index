"""Exact first-marked highest coefficient by summing Pieri terms.

All arithmetic is rational at a chosen rational first nome.
"""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial
import argparse
import json
from pathlib import Path


def partition(degree, length, largest=None):
    if degree == 0:
        yield (0,) * length
    elif length:
        if largest is None:
            largest = degree
        for first in range(min(largest, degree), 0, -1):
            for rest in partition(degree - first, length - 1, first):
                yield (first,) + rest


def b_factor(rows):
    result = Counter()
    for row, width in enumerate(rows):
        for column in range(width):
            arm = width - column - 1
            leg = sum(other > column for other in rows[row + 1 :])
            result[arm, leg + 1] += 1
            result[arm + 1, leg] -= 1
    return result


def term_factor(rows, added_row):
    rank = len(rows)
    result = Counter()
    upper = list(rows)
    upper[added_row] += 1
    for row, width in enumerate(upper):
        for power in range(width):
            result[power, rank - row] += 1
            result[power + 1, rank - row - 1] -= 1
    for key, value in b_factor(rows).items():
        result[key] += value
    for key, value in b_factor(upper).items():
        result[key] -= value
    for row in range(added_row):
        gap = rows[row] - rows[added_row]
        distance = added_row - row
        result[gap, distance - 1] += 2
        result[gap - 1, distance + 1] += 2
        result[gap, distance] -= 2
        result[gap - 1, distance] -= 2
    return {key: value for key, value in result.items() if value}


def multiply(left, right, maximum):
    result = [Fraction(0)] * (maximum + 1)
    for i, value in enumerate(left):
        for j, other in enumerate(right[: maximum - i + 1]):
            result[i + j] += value * other
    return result


def reciprocal(poly, maximum):
    result = [1 / poly[0]]
    for degree in range(1, maximum + 1):
        value = sum(poly[k] * result[degree - k] for k in range(1, min(degree, len(poly) - 1) + 1))
        result.append(-value / poly[0])
    return result


@lru_cache(None)
def factor_series(p, depth, x, y, exponent, maximum):
    value = p**x * (-p ** (-depth)) ** y
    poly = [Fraction(int(k == 0)) - value * comb(y, k) for k in range(y + 1)]
    valuation = int(poly[0] == 0)
    poly = poly[valuation:]
    assert poly and poly[0] != 0, (x, y)
    if exponent < 0:
        poly = reciprocal(poly, maximum)
    result = [Fraction(1)]
    for _ in range(abs(exponent)):
        result = multiply(result, poly, maximum)
    return valuation * exponent, result


def term_series(factors, p, depth, target):
    valuation = sum(
        exponent
        for (x, y), exponent in factors.items()
        if p**x * (-p ** (-depth)) ** y == 1
    )
    maximum = target - valuation
    if maximum < 0:
        return {}
    result = [Fraction(1)]
    for (x, y), exponent in factors.items():
        _, series = factor_series(p, depth, x, y, exponent, maximum)
        result = multiply(result, series, maximum)
    return {valuation + i: value for i, value in enumerate(result) if value}


def highest_h(rank, p, depth):
    half = rank // 2
    result = (-1) ** (half - 1) * p ** (depth * (depth + 1) * rank * rank // 2) / half
    for j in range(1, depth * rank + 1):
        result /= 1 - p**j
    for j in range(1, rank):
        result /= 1 - (-p**depth) ** j
    return result


def coefficient(rank, degree, p=Fraction(1, 2), depth=1):
    assert rank % 2 == 0
    target = -(rank // 2 - 1)
    summed = Counter()
    count = 0
    for rows in partition(degree, rank):
        for added in range(rank):
            if added and rows[added] == rows[added - 1]:
                continue
            for power, value in term_series(term_factor(rows, added), p, depth, target).items():
                summed[power] += value
            count += 1
    excess = {str(power): str(value) for power, value in summed.items() if power < target and value}
    assert not excess, (rank, degree, excess)
    leading = summed[target] * (-2) ** (rank // 2 - 1)
    chi = (1 - p) / (1 + p ** (-depth))
    value = highest_h(rank, p, depth) * leading / chi
    return value, count


def run(rank, maximum_degree, depth=1, p=Fraction(1, 2)):
    result = []
    total = 0
    for degree in range(maximum_degree + 1):
        value, count = coefficient(rank, degree, p=p, depth=depth)
        result.append(str(value))
        total += count
        print(f"rank={rank} degree={degree} coefficient={value}", flush=True)
    return {
        "rank": rank,
        "depth": depth,
        "nome": str(p),
        "maximum_degree": maximum_degree,
        "coefficient": result,
        "pieri_term_count": total,
        "all_excess_poles_cancelled": True,
    }


def evaluate_factor(factors, p, t):
    result = Fraction(1)
    for (x, y), exponent in factors.items():
        result *= (1 - p**x * t**y) ** exponent
    return result


def check_complete_mark(maximum_degree=10):
    p, t = Fraction(1, 2), Fraction(2, 3)
    count = 0
    for rank in range(2, 7):
        for degree in range(maximum_degree + 1):
            for rows in partition(degree, rank):
                norm = Fraction(1)
                for row, width in enumerate(rows):
                    for exponent in range(width):
                        norm *= (1 - p**exponent * t**(rank-row))
                        norm /= (1 - p**(exponent+1) * t**(rank-row-1))
                x = [p**width * t**(rank-row-1) for row, width in enumerate(rows)]
                summed = Fraction(0)
                raw = Fraction(0)
                for marked in range(rank):
                    weight = Fraction(1)
                    for other in range(rank):
                        if other == marked:
                            continue
                        ratio = x[marked] / x[other]
                        weight *= (1 - t*ratio) * (1 - p/t*ratio)
                        weight /= (1 - ratio) * (1 - p*ratio)
                    summed += weight
                    if marked == 0 or rows[marked] < rows[marked-1]:
                        term = evaluate_factor(term_factor(rows, marked), p, t) / norm
                        assert term == weight
                        raw += term
                    else:
                        assert weight == 0
                assert raw == summed
                count += 1
    return count


def laurent_multiply(left, right):
    result = Counter()
    for i, coefficient in left.items():
        for j, other in right.items():
            result[i+j] += coefficient*other
    return {degree: value for degree, value in result.items() if value}


def laurent_power(poly, exponent):
    result = {0: Fraction(1)}
    for _ in range(exponent):
        result = laurent_multiply(result, poly)
    return result


def check_candidate(data):
    rank = data["rank"]
    half = rank // 2
    p = Fraction(data["nome"])
    monomial = 2*half*(half-1)
    r = laurent_multiply({0:p*p, 2:-1}, {0:2*p*p, 1:p*p-1, 2:-2})
    r = {degree:value/(2*(1-p*p)**2) for degree,value in r.items()}
    c = {0:-p*p/(2*(1-p*p))}
    for shift in (0, 2, 4):
        c = laurent_multiply(c, {0:1, 2:-p**(-shift)})
    ss = Counter(r)
    for degree,value in c.items():
        ss[degree-1] -= p*p*value
    difference = Counter(laurent_power(r, half))
    for degree,value in laurent_power(ss, half).items():
        difference[degree] -= value
    expected = {
        degree+monomial+1:value/(p*p*factorial(half))
        for degree,value in difference.items() if value
    }
    actual = {degree:Fraction(value) for degree,value in enumerate(data["coefficient"]) if Fraction(value)}
    actual = laurent_multiply(actual, {0:1, 1:p**(-2)-1, 2:-p**(-2)})
    assert actual == expected, (rank, p)
    return True


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rank", type=int, default=4)
    parser.add_argument("--degree", type=int, default=18)
    parser.add_argument("--depth", type=int, default=1)
    parser.add_argument("--nome", type=Fraction, default=Fraction(1, 2))
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    if args.verify:
        directory = Path(__file__).parent
        checked = []
        for rank in (2, 4, 6, 8):
            data = json.loads((directory / f"macdonald-first-marked-trace-rank-{rank}-depth-1-38.json").read_text())
            check_candidate(data)
            checked.append({"rank":rank, "nome":data["nome"], "through_degree":data["maximum_degree"]})
        data = json.loads((directory / "macdonald-first-marked-trace-third-nome-38.json").read_text())
        check_candidate(data)
        checked.append({"rank":4, "nome":"1/3", "through_degree":17})
        result = {
            "generic_complete_mark_partition_count":check_complete_mark(),
            "generic_complete_mark_identity":True,
            "candidate_checks":checked,
            "status":"Exact finite checks; the all-rank candidate is not a theorem."
        }
        (directory / "macdonald-first-marked-trace-check-38.json").write_text(json.dumps(result, indent=2)+"\n")
        print(json.dumps(result, indent=2))
        raise SystemExit(0)
    data = run(args.rank, args.degree, args.depth, args.nome)
    if args.nome == Fraction(1, 3) and args.rank == 4 and args.depth == 1:
        name = "macdonald-first-marked-trace-third-nome-38.json"
    elif args.nome != Fraction(1, 2):
        label = f"{args.nome.numerator}-{args.nome.denominator}"
        name = f"macdonald-first-marked-trace-rank-{args.rank}-depth-{args.depth}-nome-{label}-38.json"
    else:
        name = f"macdonald-first-marked-trace-rank-{args.rank}-depth-{args.depth}-38.json"
    output = Path(__file__).with_name(name)
    output.write_text(json.dumps(data, indent=2) + "\n")
