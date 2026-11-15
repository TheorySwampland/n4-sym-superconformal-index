# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Historical retained-subset calculation: excludes the connection mode in same-chirality-connection.md.

Exact non-rest RR frame compression on the p_S=0 AdS momentum slice."""
from itertools import product
import sympy as s

E, v = s.symbols("E v", real=True)
q = E**2 - v**2
eta = s.diag(-1, *([1] * 9))
J = s.diag(0, 1, 1, 1, 1, -1, -1, -1, -1, 0)
p = s.Matrix([E, v] + [0] * 8)
PA = s.diag(-1, 1, 1, 1, 1, 0, 0, 0, 0, 0) + p * p.T / q
PS = s.diag(0, 0, 0, 0, 0, 1, 1, 1, 1, 1)
PT = PA + PS
weight = (20 * PA + 97 * PS) / 81
reflected = -PA + PS

def mixed(a, b, c, d):
    return (2 * J[a, b] * eta[c, d] + 58 * eta[a, b] * J[c, d]
            - 5 * (eta[c, a] * J[d, b] + eta[c, b] * J[d, a]
                   + eta[d, a] * J[c, b] + eta[d, b] * J[c, a])) / 70

def null_sum(a, b, c, d):
    return -s.Integer(int(bool(a == b and 1 <= a <= 8))) * s.Integer(int(bool(c == d and c in (0, 9))))

def compression(hessian):
    A = s.Matrix(10, 10, lambda a, b:
                 sum(hessian(a, b, c, d) * p[c] * p[d]
                     for c, d in product((0, 1), repeat=2)) / 2)
    C = sum(hessian(a, b, c, d) * p[a] * p[d] * weight[c, b]
            for a, d in product((0, 1), repeat=2)
            for b, c in product(range(10), repeat=2))
    aweight = sum(A[a, b] * weight[a, b] for a, b in product(range(10), repeat=2))
    apt = sum(A[a, b] * PT[a, b] for a, b in product(range(10), repeat=2))
    return s.factor((C-aweight)/q), s.factor((C-aweight-apt)/q)

def intrinsic_current(hessian):
    spatial = 0
    boost = 0
    for a, b, c, d in product(range(10), repeat=4):
        h = hessian(a, b, c, d)
        if h == 0:
            continue
        spatial += h * (reflected[a, b] * reflected[c, d]
                        - reflected[a, d] * reflected[c, b]) / 2
        boost += h * s.Rational(77, 324) / q * (
            p[a] * p[b] * reflected[c, d] - p[a] * p[d] * reflected[c, b]
            - p[c] * p[b] * reflected[a, d] + p[c] * p[d] * reflected[a, b])
    return s.factor(spatial), s.factor(boost)

def in_velocity(expr):
    u = s.symbols("u")
    num, den = s.fraction(s.cancel(expr))
    return s.factor(s.expand(num).subs({E**2: 1 + u, v**2: u}) /
                    s.expand(den).subs({E**2: 1 + u, v**2: u}))

for label, hessian in (("mixed", mixed), ("two_null", null_sum),
                       ("full", lambda *idx: mixed(*idx) + null_sum(*idx))):
    equation, canonical = compression(hessian)
    spatial, boost = intrinsic_current(hessian)
    print(label, "equation/k =", equation)
    print(label, "canonical/k =", canonical)
    print(label, "intrinsic spatial/k =", in_velocity(spatial))
    print(label, "intrinsic boost/k =", in_velocity(boost))
    print(label, "completed raw RR background equation/k =", in_velocity(equation + spatial + boost))
    if label == "full":
        assert s.simplify(equation.subs(v, 0) - s.Rational(346, 135)) == 0
        assert s.simplify(canonical.subs(v, 0) - s.Rational(886, 135)) == 0
        assert s.simplify(spatial + 4) == 0
        assert s.simplify(boost - s.Rational(154, 81)) == 0
        expected = s.Rational(1316, 2835) - s.Rational(341, 567) * v**2/q - s.Rational(10, 81) * v**4/q**2
        assert s.simplify(equation + spatial + boost - expected) == 0
        print("full frame equation in u=v^2/q:", in_velocity(equation))
        print("full frame canonical in u=v^2/q:", in_velocity(canonical))
