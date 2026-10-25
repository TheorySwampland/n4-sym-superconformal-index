"""Uniform positive cone certificate for every augmented hook (a, 2, 1).

The symbolic input is the batch-36 exact Pieri formula.  The proof partitions
the whole integer arm/degree domain into finitely many regions, then records
nonnegative polynomial or Newton-basis coefficient identities on each region.
The finite arm values 4,...,11 are base cases of that uniform proof.
"""

from pathlib import Path
import json

import sympy as s


ROOT = Path(__file__).resolve().parent
a, h, u, t, d, x, m = s.symbols("a h u t d x m")
variables = {str(v): v for v in (a, h, u, t, d, x, m)}
lines = (ROOT / "ward_native_augmented_hook_symbolic_36.txt").read_text().splitlines()
values = [s.sympify(line.split(" = ", 1)[1], locals=variables) for line in lines[:2]]

# Divide the original vector by the positive polynomial
# G_a = [a-2]_h!/(1+h) = product_{j=3}^{a-2} [j]_h, for a>=4.
AA, BB = [s.Poly(s.cancel((1 + h) * value), u) for value in values]
A = [AA.coeff_monomial(u**j) for j in range(5)]
B = [BB.coeff_monomial(u**j) for j in range(5)]
D = [s.cancel(B[j] - h * A[j]) for j in range(5)]


def reverse(value, shift):
    """h^(2a-shift) value(a,1/h,h^(-a)), with t=h^a formal."""
    return s.cancel(t**2 / h**shift * value.subs({h: 1 / h, t: 1 / t}, simultaneous=True))


# The derivative-vector reciprocal identity is proved as a rational identity.
for j in range(5):
    assert s.cancel(B[j] - reverse(A[4 - j], 1)) == 0

S0 = D[0]
S1 = h * (1 + h) * S0
S3 = reverse(S0, 1)
S2 = s.cancel((1 + h) * S3 / h**2)
C1 = s.cancel((D[1] - h**2 * S0) / (1 - h))
C2 = s.cancel((D[2] - S2 + h * S1) / (1 - h))
C = [s.Integer(0), C1, C2, reverse(C1, 1), s.Integer(0)]
S = [S0, S1, S2, S3, s.Integer(0)]
R = [s.cancel(A[j] - C[j] - (S[j - 1] if j else 0)) for j in range(5)]

for j in range(5):
    assert s.cancel(B[j] - C[j] - h * R[j] - S[j]) == 0
    assert s.cancel(R[j] - reverse(R[4 - j], 2)) == 0
assert s.cancel(C2 - reverse(C2, 1)) == 0

primitive = {
    "S0": S0, "C1": C1, "C2": C2,
    "R0": R[0], "R1": R[1], "R2": R[2],
}


def binomial_polynomial(value, degree):
    return s.prod(value - j for j in range(degree)) / s.factorial(degree)


def rational_data(value):
    numerator, denominator = s.fraction(s.cancel(value))
    scalar, factors = s.factor_list(denominator)
    hp = power = 0
    for factor, exponent in factors:
        if factor == h:
            hp = exponent
        elif factor == h - 1:
            power = exponent
        else:
            raise AssertionError((factor, exponent))
    terms = s.Poly(numerator, h, t).terms()
    return scalar, hp, power, terms


def polynomial_certificate(value, degree_bound):
    """Prove absence of h=0 and h=1 poles for every integer a>=4."""
    scalar, hp, power, terms = rational_data(value)
    for (k, j), coefficient in terms:
        assert j * 4 + k - hp >= 0
    for order in range(power):
        moment = sum(coefficient * binomial_polynomial(j * a + k, order)
                     for (k, j), coefficient in terms)
        assert s.expand(moment) == 0
    # These bounds also ensure that all reciprocal cone terms are polynomials.
    for (k, j), coefficient in terms:
        margin = s.expand(degree_bound - (j * a + k - hp - power))
        assert margin.subs(a, 4) >= 0
        assert margin.coeff(a) >= 0
    return {"h_power": int(hp), "pole_order": int(power),
            "scalar": str(scalar), "degree_bound": str(degree_bound)}


def coefficient_polynomial(value, arm, degree, test_arm, test_degree):
    """Exact [h^d] after t=h^a on a region with fixed active shifts."""
    scalar, hp, power, terms = rational_data(value)
    total = 0
    for (k, j), coefficient in terms:
        shift = j * a + k - hp
        margin = s.Poly(s.expand((d - shift).subs({a: arm, d: degree}, simultaneous=True)), x, m)
        active = test_degree >= j * test_arm + k - hp
        if active:
            assert all(v >= 0 for v in margin.coeffs())
            total += coefficient * binomial_polynomial(d - shift + power - 1, power - 1)
        else:
            # Inactive shifts remain strictly above d throughout this region.
            opposite = s.Poly(-margin.as_expr() - 1, x, m)
            assert all(v >= 0 for v in opposite.coeffs())
    result = s.expand(total * (-1)**power / scalar)
    return s.Poly(result.subs({a: arm, d: degree}, simultaneous=True).expand(), x, m)


regions = []
for degree in range(7):
    regions.append((f"low_{degree}", 12 + m, s.Integer(degree), 12, degree))
regions.append(("lower_interval", 11 + x + m, 7 + x, 20, 10))
for offset in range(-3, 7):
    regions.append((f"middle_{offset}", 12 + m, 12 + m + offset, 12, 12 + offset))
regions.append(("upper_interval", 12 + x + m, 19 + 2 * x + m, 20, 27))
for offset in range(-4, 0):
    regions.append((f"high_{offset}", 12 + m, 2 * (12 + m) + offset, 12, 24 + offset))


def positive_certificate(polynomial):
    if all(v >= 0 for v in polynomial.coeffs()):
        return {"basis": "x^i m^j", "expression": str(polynomial.as_expr())}
    # Newton expansion in m is positive on every nonnegative integer m.
    terms = []
    reconstructed = 0
    for order in range(polynomial.degree(m) + 1):
        difference = s.expand(sum((-1)**(order - j) * s.binomial(order, j)
                                  * polynomial.as_expr().subs(m, j)
                                  for j in range(order + 1)))
        assert all(v >= 0 for v in s.Poly(difference, x).coeffs())
        terms.append(str(difference))
        reconstructed += difference * binomial_polynomial(m, order)
    assert s.expand(reconstructed - polynomial.as_expr()) == 0
    return {"basis": "binomial(m,j)", "coefficient_in_x": terms}


artifact = {
    "normalization": "V_(a,2,1) / product_{j=3}^{a-2} [j]_h, a>=4",
    "symbolic_cone_identity": True,
    "primitive": {}, "region": [], "base": {},
}
for name, value in primitive.items():
    degree_bound = a if name == "S0" else 2 * a - (2 if name.startswith("R") else 1)
    artifact["primitive"][name] = {
        "expression": str(value),
        "polynomial_proof": polynomial_certificate(value, degree_bound),
    }

newton_count = 0
for label, arm, degree, test_arm, test_degree in regions:
    row = {"name": label, "arm": str(arm), "degree": str(degree), "certificate": {}}
    for name, value in primitive.items():
        polynomial = coefficient_polynomial(value, arm, degree, test_arm, test_degree)
        proof = positive_certificate(polynomial)
        newton_count += proof["basis"] == "binomial(m,j)"
        row["certificate"][name] = proof
    artifact["region"].append(row)

for arm in range(4, 12):
    base = {}
    for name, value in primitive.items():
        polynomial = s.Poly(s.cancel(value.subs({a: arm, t: h**arm})), h)
        assert all(v >= 0 for v in polynomial.coeffs())
        base[name] = str(polynomial.as_expr())
    artifact["base"][str(arm)] = base

output = ROOT / "ward_native_augmented_hook_cone_37.json"
output.write_text(json.dumps(artifact, indent=2) + "\n")
print("Exact vector and reciprocal identities: proved")
print("Primitive polynomial identities:", len(primitive))
print("Uniform region identities:", len(regions) * len(primitive))
print("Newton-basis identities:", newton_count)
print("Finite base arms: 4,...,11")
print("Uniform augmented-hook cone: proved for every a>=4")
print("Artifact:", output)
