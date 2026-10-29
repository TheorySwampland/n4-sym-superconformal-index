"""One exact SU(2), L=2 certificate for a proposed scalar-tail sign rule."""

from collections import defaultdict
from fractions import Fraction


L = 2
H = 2 * L


def product(left, right):
    result = defaultdict(Fraction)
    for a, ca in left.items():
        for b, cb in right.items():
            key = tuple(x + y for x, y in zip(a, b))
            if key[1] <= L and key[2] <= L:
                result[key] += ca * cb
    return {key: value for key, value in result.items() if value}


source = [defaultdict(Fraction) for _ in range(H + 1)]
for m in range(1, H + 1):
    for a in (0, 1):
        for b in (0, 1):
            for i in range(H // m + 1):
                for j in range(H // m + 1):
                    grade = m * (a + b + i + j)
                    if not 1 <= grade <= H:
                        continue
                    for epsilon in (0, 1):
                        coefficient = Fraction(-((-1) ** (a + b + epsilon)), m)
                        for z in (-m, 0, m):
                            key = (m * (j + epsilon), m * (a + j),
                                   m * (b + j), m * (i - j), z)
                            if key[1] <= L and key[2] <= L:
                                source[grade][key] += coefficient

exponential = [{(0, 0, 0, 0, 0): Fraction(1)}]
for grade in range(1, H + 1):
    layer = defaultdict(Fraction)
    for k in range(1, grade + 1):
        for key, value in product(source[k], exponential[grade - k]).items():
            layer[key] += Fraction(k, grade) * value
    exponential.append({key: value for key, value in layer.items() if value})

regular = defaultdict(lambda: defaultdict(Fraction))
for (x, u, v, p, z), value in exponential[H].items():
    if (u, v, p) == (L, L, 0):
        regular[x][z] += value

# For sl_2, the spin-j harmonic covariant has generalized exponent x^j.
numerator = defaultdict(Fraction)
for intrinsic, character in regular.items():
    for j in range(max(abs(z) for z in character) + 1):
        numerator[intrinsic + j] += character[j] - character[j + 1]
numerator = {a: value for a, value in sorted(numerator.items()) if value}

coefficient = {}
for a in range(max(numerator) + 5):
    coefficient[a] = numerator.get(a, 0) + coefficient.get(a - 2, 0)

print("N=2, L=2, exact complete SU source")
print("Casimir numerator:", {a: str(value) for a, value in numerator.items()})
print("Index coefficient:", {a: str(value) for a, value in coefficient.items() if value})
print("Numerator at +1:", sum(numerator.values()))
print("Numerator at -1:", sum((-1) ** a * value for a, value in numerator.items()))
