"""Symbolic author certificate for the exact Gaussian Whittaker transfer.

Run with uv run --with sympy python <this-file>.
This does not estimate the physical finite-variable operator norm.
"""

import json

import sympy as sp


def certificate():
    u, v, t, s, z, w, h = sp.symbols("u v t s z w h")
    evolved = sp.exp(t * u * v / (1 + s * t)) / (1 + s * t)
    assert sp.simplify(sp.diff(evolved, s) + sp.diff(evolved, u, v)) == 0
    assert sp.simplify(evolved.subs(s, 0) - sp.exp(t * u * v)) == 0

    b = 1 - z
    denominator = b + z * t
    transformed = sp.exp(t * u * v / denominator) / denominator
    assert sp.simplify(transformed.subs(t, 1) - sp.exp(u * v)) == 0

    after_w_denominator = 1 - w + w * t
    composed_denominator = sp.expand((1 - z) * after_w_denominator + z * t)
    composite_parameter = z + w - z * w
    assert sp.expand(composed_denominator
                     - (1 - composite_parameter + composite_parameter * t)) == 0

    for degree in range(9):
        original = (u * v)**degree / sp.factorial(degree)
        heated = sum(
            (-z / b)**k / sp.factorial(k) * sp.diff(original, u, k, v, k)
            for k in range(degree + 1)
        )
        # Every surviving term is balanced, so rescaling each coordinate by
        # b^(-1/2) divides the (u v)^n term by b^n without square-root choices.
        actual = sum(
            sp.expand(heated).coeff(u, n).coeff(v, n) * (u * v)**n / b**(n + 1)
            for n in range(degree + 1)
        )
        expected = sum(
            sp.binomial(degree, n) * (-z)**(degree - n) / b**(degree + 1)
            * (u * v)**n / sp.factorial(n)
            for n in range(degree + 1)
        )
        assert sp.cancel(actual - expected) == 0
        source_trace = sum(
            sp.binomial(degree, n) * (-z)**(degree - n) * h**n
            / b**(degree + 1)
            for n in range(degree + 1)
        )
        assert sp.cancel(source_trace - (h - z)**degree / b**(degree + 1)) == 0

    return {
        "heat_equation": True,
        "identity_kernel_fixed": True,
        "composition_parameter": str(composite_parameter),
        "number_projection_checked_through_degree": 8,
        "finite_source_trace": True,
        "physical_Schur_cutoff_bound": "not established",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
