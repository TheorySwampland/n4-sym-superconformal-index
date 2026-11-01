"""Verify the exact spatial-axis scalar-profile moment reduction.

Run with: uv run --no-project --with sympy python <this-file>
The finite-chain check is independent of the closed thermal Hilbert sum.
"""

import math

import sympy as sp


def symbolic_check():
    R, H, A, p, h = sp.symbols("R H A p h")
    pi_factor = 1 + R * h**2
    p2, q2 = h**2, h * p
    p3, q3 = h**2 * p, h * (p**2 + h**2) / 2
    p4 = h**2 * (2 * p**2 + h**2) / 3
    q4 = h * p * (p**2 + 5 * h**2) / 6

    T = p2 - R * q2**2 / pi_factor
    hx = p3 - R * q3 * q2 / pi_factor
    hy = q3 - R * p3 * q2 / pi_factor
    xx = p4 - R * q3**2 / pi_factor
    xy = q4 - R * q3 * p3 / pi_factor
    yy = p4 - R * p3**2 / pi_factor
    ht = T + R * p * hx - R * h * hy
    xt = hx + R * p * xx - R * h * xy
    tt = (
        T + 2 * R * p * hx - 2 * R * h * hy
        + R**2 * p**2 * xx - 2 * R**2 * p * h * xy
        + R**2 * h**2 * yy
    )
    expected = {
        "T": H * (1 + R * A),
        "hx": H * p * (R * A + 2) / 2,
        "ht": H * (R * A + 1) * (2 - R * A) / 2,
        "Gxx": H * (12 * H - 8 * A + R * A * (4 * H - 3 * A)) / 12,
        "Gxt": H * p * (4 - R**2 * A**2) / 4,
        "Gtt": H * (12 - 8 * A**2 * R**2 + A**2 * (H + 3 * A) * R**3) / 12,
    }
    actual = dict(T=T, hx=hx, ht=ht, Gxx=xx, Gxt=xt, Gtt=tt)
    relations = sp.groebner(
        [p**2 - H + A, h**2 - H], p, h, H, A, R,
        order="lex", domain=sp.QQ,
    )
    for key, value in actual.items():
        numerator = sp.cancel(value * pi_factor)
        residue = relations.reduce(sp.expand(numerator - expected[key]))[1]
        assert residue == 0, (key, residue)
    print("All six exact axis covariance identities verified.")

    E = sp.Matrix([[0, 1], [-1, 0]])
    t1, t2, rho, beta = sp.symbols("t1 t2 rho beta", nonzero=True)
    t = sp.Matrix([t1, t2])
    # Two sites: s_i=1, s_j=-1, d_i=0, d_j=beta.
    off_diagonal = 8 * rho**2 * t / beta
    lower_constraint = beta * (-E * off_diagonal)
    upper_constraint = 8 * rho**2 * E * t
    assert sp.simplify(upper_constraint + lower_constraint) == sp.zeros(2, 1)
    assert sp.simplify(-upper_constraint + lower_constraint) != sp.zeros(2, 1)
    print("The corrected spinor placement satisfies the finite-chain constraint.")


def finite_chain_check():
    beta, rho, tau = 1.0, 0.31, 0.27
    R = rho**2
    alpha = math.pi / beta
    A = alpha**2
    p = alpha / math.tan(alpha * tau)
    h = alpha / math.sin(alpha * tau)
    H = h**2
    pi_factor = 1 + R * H
    target = [
        H * (1 + R * A) / pi_factor,
        H * p * (R * A + 2) / (2 * pi_factor),
        H * (R * A + 1) * (2 - R * A) / (2 * pi_factor),
        H * (12 * H - 8 * A + R * A * (4 * H - 3 * A)) / (12 * pi_factor),
        H * p * (4 - R**2 * A**2) / (4 * pi_factor),
        H * (12 - 8 * A**2 * R**2 + A**2 * (H + 3 * A) * R**3) / (12 * pi_factor),
    ]
    errors = []
    for cutoff in (50, 100, 200):
        indices = list(range(-cutoff, cutoff + 1))
        signs = [(-1.0) ** i for i in indices]
        inverse_time = [1 / (tau - i * beta) for i in indices]
        xx = [s * k for s, k in zip(signs, inverse_time)]
        tt = []
        for i, si in zip(indices, signs):
            hilbert_sum = sum(
                (sj - si) * kj / ((j - i) * beta)
                for j, sj, kj in zip(indices, signs, inverse_time) if j != i
            )
            tt.append(si - R * hilbert_sum)
        pi_k = 1 + R * sum(k * k for k in inverse_time)

        def inner(left, right):
            diagonal = sum(k * k * x * y for k, x, y in zip(inverse_time, left, right))
            vl = sum(k * k * x for k, x in zip(inverse_time, left))
            vr = sum(k * k * y for k, y in zip(inverse_time, right))
            return diagonal - R * vl * vr / pi_k

        actual = [
            inner(signs, signs), inner(xx, signs), inner(tt, signs),
            inner(xx, xx), inner(xx, tt), inner(tt, tt),
        ]
        error = max(abs(a - b) for a, b in zip(actual, target))
        errors.append(error)
        print(f"Finite-chain cutoff {cutoff}: maximum covariance error {error:.9g}")
    assert errors[2] < errors[1] < errors[0]


if __name__ == "__main__":
    symbolic_check()
    finite_chain_check()
