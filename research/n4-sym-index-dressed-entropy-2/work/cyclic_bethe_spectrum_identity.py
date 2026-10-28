"""Exact rational Jacobian identity used by cyclic-bethe-spectrum.md.

Run: uv run --with sympy python cyclic_bethe_spectrum_identity.py
All operations are in Q(A,X)[Y]/(Y^2-uY-v); no numerical evaluation.
"""
from sympy.polys.domains import QQ
from sympy.polys.fields import field

FIELD, A, X = field("A,X", QQ)
ZERO, ONE = FIELD.zero, FIELD.one
C = A * A + 1 / (A * A) + 2 * (A + 1 / A)
U = -(X * X - C * X + 1) / (X * (X + 1))
V = -1 / X
PAIR_ZERO, PAIR_ONE = (ZERO, ZERO), (ONE, ZERO)


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def neg(value):
    return -value[0], -value[1]


def scale(coefficient, value):
    return coefficient * value[0], coefficient * value[1]


def multiply(left, right):
    return (
        left[0] * right[0] + left[1] * right[1] * V,
        left[0] * right[1] + left[1] * right[0] + left[1] * right[1] * U,
    )


def inverse(value):
    norm = value[0] ** 2 + value[0] * value[1] * U - value[1] ** 2 * V
    return (value[0] + value[1] * U) / norm, -value[1] / norm


def rational_kernel(value):
    return inverse(add(value, neg(PAIR_ONE)))


def ordinary_kernel(value):
    result = PAIR_ZERO
    for argument, coefficient in ((A * A, 1), (1 / A, 2), (1 / (A * A), -1), (A, -2)):
        result = add(result, scale(coefficient, rational_kernel(scale(argument, value))))
    return result


def twisted_kernel(value):
    return {
        2: rational_kernel(scale(A * A, value)),
        -1: scale(2, rational_kernel(scale(1 / A, value))),
        -2: scale(-1, rational_kernel(scale(1 / (A * A), value))),
        1: scale(-2, rational_kernel(scale(A, value))),
    }


def polynomial_add(left, right):
    result = left.copy()
    for power, coefficient in right.items():
        result[power] = add(result.get(power, PAIR_ZERO), coefficient)
    return result


def polynomial_neg(value):
    return {power: neg(coefficient) for power, coefficient in value.items()}


def polynomial_multiply(left, right):
    result = {}
    for first_power, first_coefficient in left.items():
        for second_power, second_coefficient in right.items():
            power = first_power + second_power
            result[power] = add(
                result.get(power, PAIR_ZERO),
                multiply(first_coefficient, second_coefficient),
            )
    return result


def factor_product(prefactor, initial_power, factors):
    result = {initial_power: (prefactor, ZERO)}
    for root, multiplicity in factors:
        for _ in range(multiplicity):
            result = polynomial_multiply(result, {1: PAIR_ONE, 0: (-root, ZERO)})
    return result


def assert_equal(left, right, label):
    for power in set(left) | set(right):
        assert left.get(power, PAIR_ZERO) == right.get(power, PAIR_ZERO), (label, power)


points = [PAIR_ONE, (ZERO, X), (X, ZERO)]
matrix = []
for row in range(3):
    entries = []
    for column in range(3):
        if row == column:
            diagonal = PAIR_ZERO
            for target in range(3):
                ratio = multiply(points[row], inverse(points[target]))
                diagonal = add(diagonal, ordinary_kernel(ratio))
            entries.append(polynomial_add({0: diagonal}, polynomial_neg(twisted_kernel(PAIR_ONE))))
        else:
            ratio = multiply(points[row], inverse(points[column]))
            entries.append(polynomial_neg(twisted_kernel(ratio)))
    matrix.append(entries)

determinant = {}
for permutation, sign in (
    ((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1),
    ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1),
):
    term = polynomial_multiply(
        polynomial_multiply(matrix[0][permutation[0]], matrix[1][permutation[1]]),
        matrix[2][permutation[2]],
    )
    determinant = polynomial_add(determinant, term if sign == 1 else polynomial_neg(term))

xi = (1 - A * A * X) * (A - X) ** 2 / ((A * A - X) * (1 - A * X) ** 2)
fiber_norm = (xi + 1) ** 2 / xi
prefactor = -fiber_norm * A * A / ((A * A - 1) ** 3 * (A * A + 1) ** 2)
prediction = factor_product(prefactor, -6, ((A * A, 2), (A, 4), (ONE, 4), (1 / A, 2)))
assert_equal(determinant, prediction, "determinant")
print("Exact determinant identity: passed", flush=True)

adjugate_sum = {}
for row in range(3):
    for column in range(3):
        rows = [index for index in range(3) if index != row]
        columns = [index for index in range(3) if index != column]
        minor = polynomial_add(
            polynomial_multiply(matrix[rows[0]][columns[0]], matrix[rows[1]][columns[1]]),
            polynomial_neg(polynomial_multiply(matrix[rows[0]][columns[1]], matrix[rows[1]][columns[0]])),
        )
        adjugate_sum = polynomial_add(
            adjugate_sum, minor if (row + column) % 2 == 0 else polynomial_neg(minor)
        )

prefactor = fiber_norm * A * A * (A * A + A + 1) / ((A * A - 1) ** 2 * (A * A + 1) ** 2)
prediction = factor_product(prefactor, -4, ((A, 2), (ONE, 2), (1 / A, 2)))
prediction = polynomial_multiply(
    prediction,
    {2: (A * A - A + 1, ZERO), 1: (-2 * A, ZERO), 0: (A * A - A + 1, ZERO)},
)
assert_equal(adjugate_sum, prediction, "adjugate")
print("Exact adjugate identity: passed", flush=True)
