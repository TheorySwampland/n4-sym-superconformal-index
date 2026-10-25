# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "python-flint>=0.8"]
# ///
"""Exact stationary-cover certificate for the primitive (3,5) cell.

This reconstructs the two accessory equations, the seven-state eliminant,
its stationary Jacobian norm, and the two Cayley/Hurwitz certificates.
There is no parameter scan. Run with uv run <this-file>.
"""
from __future__ import annotations
import json
from pathlib import Path
import sympy as sp
from sympy.polys.matrices import DomainMatrix

L, a, b, r, q, u, h = sp.symbols("L a b r q u h")


def primitive_numerator(expr, *generators):
    num = sp.fraction(sp.factor(expr))[0]
    return sp.Poly(num, *generators).primitive()[1].as_expr()


def accessory_equations():
    c = {5: sp.Integer(1), 6: sp.Integer(0), 7: sp.Integer(0)}
    for j in range(4, -1, -1):
        d = j + 3
        Q = d * (d - 8)
        c[j] = sp.factor(-(
            a * (Q + L * (16 - 3*d)) * c[j+1]
            + b * (Q + L * (8 - 3*d)) * c[j+2]
            + (Q - 3*L*d) * c[j+3]
        ) / ((j-5) * (j+3-3*L)))
    old1 = primitive_numerator((7+3*L)*c[1] + (7-5*L)*b*c[0], a, b)
    old2 = primitive_numerator(2*(6+3*L)*c[2] + (12-2*L)*b*c[1] + 2*(6-5*L)*a*c[0], a, b)

    def change_gauge(expr, weight):
        out = 0
        for (pa, pb), coefficient in sp.Poly(expr, a, b).terms():
            exponent = weight - pa - 2*pb
            assert exponent >= 0 and exponent % 3 == 0
            out += coefficient * r**pb * q**(exponent//3)
        return sp.factor(out)
    return change_gauge(old1, 7), change_gauge(old2, 6)


def hurwitz_values(polynomial, variable):
    p = sp.Poly(polynomial, variable, domain=sp.ZZ)
    if p.LC() < 0:
        p = -p
    coefficients = p.all_coeffs()
    degree = p.degree()
    matrix = sp.Matrix(degree, degree, lambda i, j:
        coefficients[2*j-i+1] if 0 <= 2*j-i+1 <= degree else 0)
    values = []
    for order in range(1, degree+1):
        block = DomainMatrix.from_Matrix(matrix[:order, :order])
        values.append(int(block.domain.to_sympy(block.det())))
    return p, values


def cayley(polynomial, variable):
    p = sp.Poly(polynomial, variable)
    degree = p.degree()
    return sp.expand(sum(coefficient*(1-h)**power[0]*(1+h)**(degree-power[0])
                         for power, coefficient in p.terms()))


def main():
    G1, G2 = accessory_equations()
    resultant = sp.factor(sp.resultant(G1, G2, q))
    candidates = [factor for factor, exponent in sp.factor_list(resultant)[1]
                  if sp.degree(factor, r) == 7]
    assert len(candidates) == 1
    F = candidates[0]
    scalar = sp.factor(resultant / F)
    assert not scalar.has(r, q)
    A1 = sp.Poly(G1, q).nth(2)
    A2 = sp.Poly(G2, q).nth(2)
    linear = sp.factor(A2*G1 - A1*G2)
    linear_q = sp.factor(sp.diff(linear, q))
    q_value = sp.factor(-linear.subs(q, 0) / linear_q)
    discriminant = sp.discriminant(F, r)
    factored_discriminant = sp.factor_list(discriminant)
    critical = [factor for factor, exponent in factored_discriminant[1]
                if sp.degree(factor, L) == 48 and exponent == 1]
    assert len(critical) == 1
    critical = critical[0]
    cp = sp.Poly(critical, L)
    assert all(power[0] % 2 == 0 for power, coefficient in cp.terms())
    C = sp.expand(sum(coefficient*u**(power[0]//2)
                      for power, coefficient in cp.terms()))
    critical_cayley, critical_minors = hurwitz_values(cayley(C, u), h)
    assert all(value > 0 for value in critical_minors)
    _, halfplane_minors = hurwitz_values(sp.expand(C.subs(u, 1-h)), h)
    halfplane_signs = [1] + [int(sp.sign(v)) for v in halfplane_minors]
    routh_signs = halfplane_signs[:2] + [halfplane_signs[j]*halfplane_signs[j-1]
                                        for j in range(2, 25)]
    halfplane_count = sum(a != b for a, b in zip(routh_signs, routh_signs[1:]))
    assert halfplane_count == 2

    Q = 525*L**5 - 1285*L**4 - 6499*L**3 + 12397*L**2 + 6790*L - 12600
    chart_cayley, chart_minors = hurwitz_values(cayley(Q, L), h)
    assert all(value > 0 for value in chart_minors)
    leading = sp.factor(sp.Poly(F, r).LC())
    # If Res_q(G1,G2)=scalar*F and linear=A2*G1-A1*G2=Lq+D,
    # the Jacobian J=G1_r G2_q-G1_q G2_r equals -scalar*F_r/L
    # at a generic stationary point. The norm extends across chart collisions.
    linear_norm_numerator = sp.resultant(F, linear_q, r)
    jacobian_norm = sp.factor(scalar**7 * discriminant /
                              (leading**3 * linear_norm_numerator))
    payload = {
        "batch": 41,
        "generation": "computed exact accessory and Cayley/Hurwitz certificates",
        "gauge": "A(z)=z^3+z^2+r*z+q; B monic of degree five",
        "G1": str(G1), "G2": str(G2), "F": str(F),
        "resultant_scalar": str(scalar), "q_reconstruction": str(q_value),
        "leading_F": str(leading),
        "F_at_lambda_zero": str(sp.factor(F.subs(L, 0))),
        "discriminant_factors": [(str(f), int(e)) for f, e in factored_discriminant[1]],
        "critical_polynomial_C_u": str(C),
        "critical_Cayley_polynomial": str(critical_cayley.as_expr()),
        "critical_Hurwitz_values": [str(v) for v in critical_minors],
        "critical_halfplane_Hurwitz_values": [str(v) for v in halfplane_minors],
        "critical_roots_with_Re_u_less_than_one": halfplane_count,
        "chart_quintic": str(Q),
        "chart_Cayley_polynomial": str(chart_cayley.as_expr()),
        "chart_Hurwitz_values": [str(v) for v in chart_minors],
        "stationary_Jacobian_norm": str(jacobian_norm),
        "relative_algebra_dimension": 7,
        "physical_coefficient_dimension": 8,
        "scan_used": False,
        "conclusion": "All seven relative stationary cells are regular and nondegenerate for |lambda|<1; nonzero-frequency Bloch stability is not established by this certificate.",
    }
    destination = Path(__file__).with_suffix(".json")
    destination.write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({"output": str(destination),
                      "critical_degree_u": sp.degree(C, u),
                      "positive_critical_minors": len(critical_minors),
                      "positive_chart_minors": len(chart_minors),
                      "conclusion": payload["conclusion"]}, indent=2, default=int))


if __name__ == "__main__":
    main()
