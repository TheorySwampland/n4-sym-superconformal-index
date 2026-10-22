"""Finite algebra and radial-fold calculation for the Young boundary note."""

import cmath
import json
import math
from collections import Counter
from pathlib import Path


def partition(total, ceiling=None):
    if total == 0:
        yield ()
        return
    ceiling = total if ceiling is None else min(ceiling, total)
    for first in range(ceiling, 0, -1):
        for rest in partition(total - first, first):
            yield (first,) + rest


def shape_record(rows):
    cells = [(i, j) for j, length in enumerate(rows) for i in range(length)]
    boundary = Counter()
    for i, j in cells:
        for di, dj, coefficient in ((0, 0, 1), (1, 0, -1), (0, 1, -1), (1, 1, 1)):
            boundary[i + di, j + dj] += coefficient
    boundary = {point: value for point, value in boundary.items() if value}
    n = len(cells)
    r2 = sum(length * length for length in rows)
    hook_cross = 0
    for i, j in cells:
        arm = rows[j] - i - 1
        leg = sum(rows[k] > i for k in range(j + 1, len(rows)))
        hook_cross += (arm + 1) * leg + i * j
    assertions = {
        "zeroth": sum(boundary.values()) == 0,
        "first_t": sum(value * i for (i, j), value in boundary.items()) == 0,
        "first_u": sum(value * j for (i, j), value in boundary.items()) == 0,
        "second_tt": sum(value * i * i for (i, j), value in boundary.items()) == 0,
        "second_uu": sum(value * j * j for (i, j), value in boundary.items()) == 0,
        "second_tu": sum(value * i * j for (i, j), value in boundary.items()) == n,
        "weighted_t": sum(abs(value) * i for (i, j), value in boundary.items()) <= 2 * n,
        "weighted_u": sum(abs(value) * j for (i, j), value in boundary.items()) <= 2 * n,
        "hook_cross": 2 * hook_cross == n * n - r2,
    }
    if not all(assertions.values()):
        raise AssertionError((rows, assertions))
    return len(boundary)


def logtheta(z, q, cutoff=50):
    return math.fsum(
        math.log(abs(1 - z * q**j)) + math.log(abs(1 - q ** (j + 1) / z))
        for j in range(cutoff)
    )


def loggamma(z, p, q, cutoff=40):
    return math.fsum(
        math.log(abs(1 - p ** (i + 1) * q ** (j + 1) / z))
        - math.log(abs(1 - p**i * q**j * z))
        for i in range(cutoff)
        for j in range(cutoff)
    )


def radial_record(m):
    p = 0.19 * cmath.exp(0.21j)
    q = 0.11 * cmath.exp(-0.33j)
    a = 1.08 * cmath.exp(1.9j)
    x = 1.37 * cmath.exp(0.73j)
    z = p ** (-m) * x
    bp, bq = -math.log(abs(p)), -math.log(abs(q))
    s = math.log(abs(a))
    bw = bp + bq + s
    r, R = math.log(abs(x)), math.log(abs(z))
    quadratic = lambda radius: -bw * radius * radius / (2 * bp * bq)
    lhs = loggamma(z, p, q) + loggamma(a / z, p, q)
    base = loggamma(x, p, q) + loggamma(a / x, p, q)
    correction = 0.0
    orientation = 1 if m >= 0 else -1
    for j in range(0, m) if m >= 0 else range(m, 0):
        y = p**j / x
        raw = (-j * bp - r) / bq
        n = math.floor(raw)
        fraction = raw - n
        xi = q**n * y
        epsilon = bp * (bw / (2 * bq) - 1) - (s + bp) * fraction
        epsilon += logtheta(a * xi, q) - logtheta(p * xi, q)
        correction += orientation * epsilon
    rhs = quadratic(R) + base - quadratic(r) + correction
    return {"winding": m, "direct_log_modulus": lhs, "folded_log_modulus": rhs, "absolute_error": abs(lhs - rhs)}


def main():
    shape_count = 0
    maximum_boundary = 0
    for area in range(1, 15):
        for rows in partition(area):
            maximum_boundary = max(maximum_boundary, shape_record(rows))
            shape_count += 1
    radial = [radial_record(m) for m in (-7, -4, -1, 0, 1, 3, 7)]
    result = {
        "shape_identity": {"max_area": 14, "shape_count": shape_count, "maximum_boundary": maximum_boundary, "all_exact_assertions_passed": True},
        "radial_recurrence": radial,
        "maximum_radial_error": max(row["absolute_error"] for row in radial),
        "scope": "Finite shape algebra and numerical radial identity only; no contour-current norm is tested.",
    }
    target = Path(__file__).with_name("boundary-winding-anomaly.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"shape_count": shape_count, "maximum_radial_error": result["maximum_radial_error"]}))


if __name__ == "__main__":
    main()
