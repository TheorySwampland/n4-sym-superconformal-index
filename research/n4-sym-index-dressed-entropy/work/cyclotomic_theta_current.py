"""New finite-rank calculation of the cyclotomic completed current."""
import cmath
from itertools import permutations
from math import factorial
import json
from pathlib import Path


def cycles(permutation):
    remaining = set(range(len(permutation)))
    answer = []
    while remaining:
        first = min(remaining)
        current = first
        block = []
        while current in remaining:
            remaining.remove(current)
            block.append(current)
            current = permutation[current]
        answer.append(block)
    return answer


def cycle_power(block, exponent):
    if sum(exponent[i] for i in block):
        return None
    running = 0
    partial = []
    for i in block:
        running -= exponent[i]
        partial.append(running)
    return sum(partial) - len(block) * min(partial)


def current(N, lam, modes):
    answer = 0j
    for permutation in permutations(range(N)):
        blocks = cycles(permutation)
        coefficient = (-1) ** (N - len(blocks))
        for block in blocks:
            coefficient /= 1 - lam ** len(block)
        source_value = 0j
        for exponent, weight in modes:
            power = 0
            for block in blocks:
                value = cycle_power(block, exponent)
                if value is None:
                    break
                power += value
            else:
                source_value += weight * lam**power
        answer += coefficient * source_value
    return answer * lam ** (-N * (N - 1) // 2) * (1 - lam) ** N / factorial(N)


def power_pair_modes(N, power):
    modes = []
    for i in range(N):
        for j in range(N):
            exponent = [0] * N
            exponent[i] += power
            exponent[j] -= power
            modes.append((tuple(exponent), 1))
    return modes


def pair(value):
    return [value.real, value.imag]


def main():
    records = []
    for d, N in [(2, 2), (2, 4), (2, 6), (3, 3), (3, 6), (4, 4)]:
        omega = cmath.exp(2j * cmath.pi / d)
        m = N // d
        leading = (1 - omega) ** N / (d**m * factorial(m))
        source = {
            "constant": [((0,) * N, 1)],
            "p1_pminus1": power_pair_modes(N, 1),
            "pd_pminusd": power_pair_modes(N, d),
        }
        target = {"constant": leading, "p1_pminus1": 0j, "pd_pminusd": d * d * m * leading}
        evaluations = []
        for h in (0.001, 0.00001):
            lam = omega * (1 - h) ** (1 / d)
            for name, modes in source.items():
                normalized = h**m * current(N, lam, modes)
                evaluations.append({
                    "h": h, "source": name,
                    "scaled_current": pair(normalized),
                    "predicted_limit": pair(target[name]),
                    "absolute_error": abs(normalized - target[name]),
                })
        records.append({"polygon_order": d, "rank": N, "evaluation": evaluations})
    result = {
        "scope": "Fresh checks of the exact cyclotomic cycle formula and leading polygon-current evaluation; no physical powered-kernel pressure is tested.",
        "record": records,
    }
    Path(__file__).with_name("cyclotomic-theta-current.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"cases": len(records), "source_types": 3, "radial_parameters": 2}))


if __name__ == "__main__":
    main()
