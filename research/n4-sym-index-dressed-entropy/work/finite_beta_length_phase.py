# /// script
# requires-python = ">=3.11"
# dependencies = ["python-flint"]
# ///
"""Certify the complete physical degree-three cone obstruction."""

from flint import acb, arb, ctx


def main():
    ctx.prec = 192
    pi = arb.pi()
    beta = pi / arb(15).sqrt()
    q = acb(0, 2 * pi / 5).exp()
    p = acb(-beta, -pi / 5).exp()
    v = p * q**2
    h1, h2, h3 = [1 - (1 - v**m) ** 2 / (1 - p**m) ** 2 for m in (1, 2, 3)]
    first, second, third = h1**3, h1 * h2, h3
    a = [
        ((1 - q) ** 2 * first + 3 * (1 - q**2) * second + 2 * (1 + q + q**2) * third) / 6,
        ((1 - q) * (q + 2) ** 2 * first + 3 * q**2 * (1 + q) * second + 2 * (1 - q**3) * third) / 6,
        ((1 + q) * (1 + q + q**2) * first + 3 * (1 - q**3) * second + 2 * (1 - q) * (1 - q**2) * third) / 6,
    ]
    b = [a[0], (1 - q**-1) * a[1], (1 - q**-1) * (1 - q**-2) * a[2]]
    bounds = ((279, 474, 31), (207, 1044, 233))
    for name, vectors, floors in zip(("root", "physical_weight_limit"), (a, b), bounds):
        for index, value in enumerate(vectors, 1):
            print(f"{name}_{index} = {value}")
        for index, floor in enumerate(floors):
            area = (vectors[index].conjugate() * vectors[(index + 1) % 3]).imag
            assert arb(floor) < area < arb(floor + 1)
            print(f"{name}_area_{index + 1} = {area}")


if __name__ == "__main__":
    main()
