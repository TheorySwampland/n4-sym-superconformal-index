"""Exact certificate for the quadratic-field root-algebra construction."""

from pathlib import Path
import json

import sympy as sp

x = sp.Symbol("x")
curve = 4 * x**3 + 372 * x + 376


def add(u, v):
    return tuple(sp.cancel(a + b) for a, b in zip(u, v))


def scale(c, u):
    return tuple(sp.cancel(c * a) for a in u)


def mul(u, v):
    a, b = u
    c, d = v
    return sp.cancel(a * c + curve * b * d), sp.cancel(a * d + b * c)


def inv(u):
    a, b = u
    norm = sp.cancel(a * a - curve * b * b)
    return sp.cancel(a / norm), sp.cancel(-b / norm)


def translated_factor(wx, wy):
    """Return -S(z-w) in Q(x)[y]/(y^2-curve)."""
    slope = (wy / (2 * (x - wx)), 1 / (2 * (x - wx)))
    shifted_x = add(mul(slope, slope), (-x - wx, 0))
    shifted_y = add((0, -1), scale(2, mul(slope, add((x, 0), scale(-1, shifted_x)))))
    tangent = add(scale(6, shifted_x), (22, 0))
    return scale(-1, mul(add(shifted_y, tangent), inv(add(shifted_y, scale(-1, tangent)))))


def rational_remainder(value, polynomial):
    numerator, denominator = sp.fraction(sp.cancel(value))
    denominator_inverse = sp.invert(denominator, polynomial, x)
    return sp.rem(numerator * denominator_inverse, polynomial, x)


def multiplication_matrix(value, polynomial):
    degree = sp.degree(polynomial, x)
    columns = []
    for exponent in range(degree):
        remainder = rational_remainder(value * x**exponent, polynomial)
        columns.append([sp.expand(remainder).coeff(x, row) for row in range(degree)])
    return sp.Matrix.hstack(*(sp.Matrix(column) for column in columns))


def main():
    # The tangent at a=(3,40) is y=6x+22 and has triple intersection.
    tangent_identity = sp.expand(curve - (6 * x + 22) ** 2 - 4 * (x - 3) ** 3) == 0
    # Coordinate origin shifted by a: physical spectators 0 and a 2-torsion
    # point become -a=(3,-40) and (23,240), respectively.
    spectators = [(sp.Integer(3), sp.Integer(-40)), (sp.Integer(23), sp.Integer(240))]
    current = (sp.Integer(1), sp.Integer(0))
    records = []
    for n, spectator in enumerate(spectators, start=1):
        current = mul(current, translated_factor(*spectator))
        a, b = current
        d_a, d_b = sp.cancel(1 - a), -b
        norm = sp.cancel(d_a**2 - curve * d_b**2)
        numerator, denominator = sp.fraction(norm)
        lead = sp.Poly(numerator, x).LC()
        polynomial = sp.Poly(numerator, x).monic().as_expr()
        norm_denominator = sp.cancel(denominator / lead)
        degree = sp.degree(polynomial, x)
        primitive = sp.degree(sp.gcd(sp.fraction(sp.cancel(d_b))[0], polynomial), x) == 0
        squarefree = sp.degree(sp.gcd(polynomial, sp.diff(polynomial, x)), x) == 0
        root_y = rational_remainder(-d_a / d_b, polynomial)
        curve_relation = rational_remainder(root_y**2 - curve, polynomial) == 0
        # The physical residue multiplier is B*q; E remains arbitrary in this algebra.
        weight = rational_remainder(d_b * norm_denominator, polynomial)
        derivative = sp.diff(polynomial, x)
        duality = []
        for exponent in range(degree):
            test = sp.rem(weight * x**exponent, polynomial, x)
            matrix_value = multiplication_matrix(test / derivative, polynomial)
            duality.append(sp.simplify(sp.trace(matrix_value) - sp.expand(test).coeff(x, degree - 1)) == 0)
        records.append({
            "spectator_count": n,
            "root_degree": int(degree),
            "expected_degree": 3 * n,
            "primitive_x_coordinate": bool(primitive),
            "squarefree": bool(squarefree),
            "curve_relation_mod_root_polynomial": bool(curve_relation),
            "all_weighted_residue_duality_checks": all(duality),
            "monic_root_polynomial": str(polynomial),
            "physical_residue_multiplier_mod_polynomial": str(weight),
        })
    result = {"tangent_identity": tangent_identity, "record": records}
    target = Path(__file__).with_suffix(".json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
