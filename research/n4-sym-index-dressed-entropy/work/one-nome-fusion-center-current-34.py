"""Exact certificate for center-shift currents of the three-string residue.

Run with uv run --with sympy python <this-file>.
"""

import json

import sympy as sp


def certificate():
    x, u, v, U, V = sp.symbols("x u v U V")
    field = sp.QQ.frac_field(u, v)
    R = (1 + u + u * v)**3 - 27 * u**2 * v
    A = u + u * v - 2
    B = 2 * u * v - u - 1
    C = u * v - 2 * u + 1
    La, Lb = 3 * C / R, -3 * B / R
    two_denominator_anomaly = -U * La - (U + V) * Lb
    assert sp.cancel(two_denominator_anomaly - 3 * (A * U + B * V) / R) == 0
    assert sp.cancel(two_denominator_anomaly.subs({U: B, V: -A}, simultaneous=True)) == 0

    # Differentiate log[(1+u+uv)/(u^2 v)^(1/3)] without choosing a cube root.
    logarithmic_Hesse_derivative = (
        u * (1 + v) * U + u * v * V
    ) / (1 + u + u * v) - (2 * U + V) / 3
    assert sp.cancel(3 * (1 + u + u * v) * logarithmic_Hesse_derivative
                     - A * U - B * V) == 0

    divisors = [
        sp.Poly(x**3 + u * (x + 1)**3, x, domain=field),
        sp.Poly(1 - v * x**3, x, domain=field),
        sp.Poly((x + 1)**3 + 1 / (u * v), x, domain=field),
    ]
    base_current = [9 * u * v * (u - 1) / R,
                    9 * u * (v - 1) / R,
                    -9 * u * (u * v - 1) / R]
    assert sp.cancel(sum(base_current)) == 0
    numerator = {"canonical": ((x + 1)**6, sp.Integer(1)),
                 "b_cubic": ((x + 1)**3, -u * v),
                 "a_cubic": (x**3 * (x + 1)**3, -u)}
    output = {}
    for name, (poly, multiplier) in numerator.items():
        actual = []
        for i, divisor in enumerate(divisors):
            other = sp.Poly(1, x, domain=field)
            for j, item in enumerate(divisors):
                if i != j:
                    other *= item
            inverse = sp.invert(other, divisor)
            remainder = (sp.Poly(-poly * (B * x + C), x, domain=field)
                         * inverse).rem(divisor)
            current = sp.cancel(remainder.nth(2) / divisor.LC())
            assert sp.cancel(current - multiplier * base_current[i]) == 0
            actual.append(str(sp.factor(current)))
        output[name] = actual
    return {
        "two_denominator_anomaly_divided_by_fused_value": str(3 * (A * U + B * V) / R),
        "HL_tangent": {"dlogu_ds": "h*(2*u*v-u-1)",
                       "dlogv_ds": "-h*(u+u*v-2)"},
        "three_denominator_family_anomaly_divided_by_h_and_fused_value": output,
        "exact_symbolic_check": "passed",
        "scope": "Exact center current and Hesse cancellation; does not choose a physical wall-transport cycle.",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
