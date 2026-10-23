"""Exact algebra certificate for the one-nome trace and first rank defect.

Run with uv run --with sympy python <this-file>. The assertions are symbolic;
they do not estimate the unresolved complex finite-rank operator norm.
"""

import json

import sympy as sp


def certificate():
    P, Q, X, p, z, h1, h2 = sp.symbols("P Q X p z h1 h2")
    h = (3 * X - 3 * X**2 - Q * (1 - P)) / (1 - Q)
    f = 1 - (1 - X)**3 / ((1 - P) * (1 - Q))

    # The complete source split uses only the balancing relation X^3=P Q.
    source_residual = sp.factor(f + P / (1 - P) - h / (1 - P))
    assert sp.cancel(source_residual - (X**3 - P * Q) / ((1 - P) * (1 - Q))) == 0

    # Generic m-th logarithmic coefficient of the Pochhammer quotient.
    product_log = (-3 * P * X - 3 * X**2 - Q - P**2 * Q
                   + 3 * X + 3 * P * X**2 + 2 * P * Q) / (1 - Q)
    assert sp.cancel(product_log - (1 - P) * h) == 0

    # All positive-degree column norms equal 1-p, via their generating function.
    column_norm_generator = (1 - p * z) / (1 - z)
    assert sp.cancel(sp.diff(sp.log(column_norm_generator), z)
                     - (1 / (1 - z) - p / (1 - p * z))) == 0
    assert sp.cancel(column_norm_generator - 1 - (1 - p) * z / (1 - z)) == 0

    # A direct degree-two finite Gram calculation fixes both normalization factors.
    # P_(2)=p_2+(1+p)e_2, P_(1,1)=e_2.
    row_norm = (1 - p) * (1 - p**2)
    finite_p2_norm = row_norm + (1 + p)**2
    finite_p11_norm = row_norm + (1 - p)**2
    stable_p2_norm = 2 * (1 - p**2)
    stable_p11_norm = 2 * (1 - p)**2
    source_degree_two_defect = (
        h2 * (finite_p2_norm - stable_p2_norm) / (2 * (1 - p**2))
        + h1**2 * (finite_p11_norm - stable_p11_norm) / (2 * (1 - p)**2)
    )
    e_degree_two = ((1 - p)**2 * h1**2 + (1 - p**2) * h2) / 2
    assert sp.cancel(source_degree_two_defect - p * e_degree_two / (1 - p)**2) == 0

    # At rank one the auxiliary index is identically one, another normalization check.
    stable_degree_one = h1 - h1 / (1 - p)
    assert sp.cancel(-stable_degree_one - p * (1 - p) * h1 / (1 - p)**2) == 0

    return {
        "source_split_residual": str(source_residual),
        "balancing_relation": "X^3=P*Q",
        "pochhammer_log_identity": True,
        "all_degree_column_norm": "1-p",
        "rank_one_normalization": True,
        "rank_two_first_defect": True,
        "uniform_complex_operator_bound": "not established",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))
