"""Exact algebraic certificate for the three-string normal residue.

Run with uv run --with sympy python <this-file>.
The calculation is symbolic; no sampled theta value or large-rank fit enters.
"""

import json

import sympy as sp


def certificate():
    x, u, v = sp.symbols("x u v")
    field = sp.QQ.frac_field(u, v)
    q = sp.Poly(x**3 - v, x, domain=field)
    p = sp.Poly(1 + u * (1 + x)**3, x, domain=field)
    resultant = (1 + u + u * v)**3 - 27 * u**2 * v
    assert sp.expand(sp.resultant(q.as_expr(), p.as_expr(), x) - resultant) == 0
    inverse = sp.invert(p, q)

    expected = [
        -3 * u * (u * v - 2 * u + 1),
        3 * u * (2 * u * v - u - 1),
        u**2 * v**2 - 7 * u**2 * v + u**2 + 2 * u * v + 2 * u + 1,
        -3 * u * v * (u * v - 2 * u + 1),
        3 * u * v * (2 * u * v - u - 1),
    ]
    weights = []
    for k in range(5):
        remainder = (sp.Poly(x**k, x, domain=field) * inverse).rem(q)
        weight = sp.cancel(remainder.nth(2))
        assert sp.cancel(weight * resultant - expected[k]) == 0
        weights.append(weight)

    cubic_numerator = {
        "(a+b)^3": [1, 3, 3, 1],
        "a^3": [1, 0, 0, 0],
        "b^3": [0, 0, 0, 1],
    }
    linear_operator = {}
    for name, coefficient in cubic_numerator.items():
        la = sp.cancel(sum(coefficient[k] * weights[k] for k in range(4)))
        lb = sp.cancel(sum(coefficient[k] * weights[k + 1] for k in range(4)))
        linear_operator[name] = {"R_times_La": str(sp.factor(resultant * la)),
                                 "R_times_Lb": str(sp.factor(resultant * lb))}

    assert sp.cancel(sum(c * weights[k] for k, c in enumerate([1, 3, 3, 1]))
                     - 3 * (u * v - 2 * u + 1) / resultant) == 0
    assert sp.cancel(sum(c * weights[k + 1] for k, c in enumerate([1, 3, 3, 1]))
                     + 3 * (2 * u * v - u - 1) / resultant) == 0

    # Quotient-ring identity reproduces the monomial complete-intersection
    # normalization when u=0, v=1: only a^2 b^2 has residue one.
    assert [sp.cancel(w.subs({u: 0, v: 1})) for w in weights] == [0, 0, 1, 0, 0]

    a, b, c, zeta = sp.symbols("a b c zeta")
    zeta_polynomial = sp.Poly(zeta**2 + zeta + 1, zeta)
    p0 = a + b + c
    pp = a + zeta * b + zeta**2 * c
    pm = a + zeta**2 * b + zeta * c
    reduce_zeta = lambda expression: sp.rem(sp.Poly(sp.expand(expression), zeta),
                                           zeta_polynomial).as_expr()
    assert reduce_zeta(p0**3 + pp**3 + pm**3 - 3 * (a**3 + b**3 + c**3 + 6 * a * b * c)) == 0
    assert reduce_zeta(p0 * pp * pm - (a**3 + b**3 + c**3 - 3 * a * b * c)) == 0

    lam = sp.symbols("lambda")
    kappa = 3 * (lam + 6) / (lam - 3)
    assert sp.cancel(kappa**3 - 27 - 729 * (lam**3 - 27) / (lam - 3)**4) == 0

    P0, Pp, Pm = sp.symbols("P0 Pp Pm", nonzero=True)
    R_theta = resultant.subs({u: (Pp / Pm)**3, v: (P0 / Pp)**3}, simultaneous=True)
    I = P0**3 + Pp**3 + Pm**3
    J = P0 * Pp * Pm
    assert sp.cancel(R_theta - (I**3 - 27 * J**3) / Pm**9) == 0

    # Finite color accounting checks all 125000 triples, including ties.
    L = 50
    color_count = {"t^3": 0, "b^3": 0, "a^3": 0, "degree_six_zero": 0}
    for m0 in range(L):
        for m1 in range(L):
            for m2 in range(L):
                ia, ib, ic = int(m0 >= m1), int(m1 >= m2), int(m0 >= m2)
                degree = 3 * (2 - ia - ib + ic)
                assert degree in (3, 6)
                if degree == 6:
                    color_count["degree_six_zero"] += 1
                elif m0 >= m1 >= m2:
                    assert (ia, ib, ic) == (1, 1, 1)
                    color_count["t^3"] += 1
                elif m2 > m0 >= m1:
                    assert (ia, ib, ic) == (1, 0, 0)
                    color_count["b^3"] += 1
                else:
                    assert m1 >= m2 > m0
                    assert (ia, ib, ic) == (0, 1, 0)
                    color_count["a^3"] += 1
    assert sum(color_count[k] for k in ("t^3", "b^3", "a^3")) == L**2 * (L + 1) // 2

    return {"resultant": str(resultant),
            "R_times_monomial_residue_k_0_through_4": [str(e) for e in expected],
            "linear_operator": linear_operator,
            "Hesse_kappa": str(kappa),
            "Hesse_kappa_cubed_minus_27": str(729 * (lam**3 - 27) / (lam - 3)**4),
            "L": L, "color_count": color_count,
            "exact_symbolic_check": "passed",
            "scope": "Local two-denominator residue and Hesse resultant; no physical-cycle or pressure claim."}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
