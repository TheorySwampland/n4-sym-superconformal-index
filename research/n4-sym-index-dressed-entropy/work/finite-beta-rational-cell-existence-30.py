# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact finite-cell length and nondegeneracy at (n,k)=(3,4)."""

from pathlib import Path
import json
import sympy as sp

z, v = sp.symbols("z v")
variables = sp.symbols("a0 a1 a2 b1 b2 b3")
a0, a1, a2, b1, b2, b3 = variables
A = z**3+a2*z**2+a1*z+a0
B = z**4+b3*z**3+b2*z**2+b1*z-1
E = sp.expand(z*sp.diff(A*B, z, 2)-2*sp.diff(A, z)*B
              -9*A*sp.diff(B, z))
equations = sp.Poly(E, z).all_coeffs()
assert len(equations) == 6
basis = sp.groebner(equations, *variables, order="grevlex")
assert basis.is_zero_dimensional

def standard_monomial(basis_object):
    """Enumerate the finite complement of a leading-monomial ideal."""
    assert basis_object.is_zero_dimensional
    dimension = len(basis_object.gens)
    leading = [poly.LM(order=basis_object.order).exponents
               for poly in basis_object.polys]
    seen = set()
    pending = [(0,)*dimension]
    while pending:
        exponent = pending.pop()
        if exponent in seen:
            continue
        if any(all(x >= y for x, y in zip(exponent, generator))
               for generator in leading):
            continue
        seen.add(exponent)
        if len(seen) > 1000:
            raise RuntimeError("Unexpectedly large quotient in this fixed example.")
        for index in range(dimension):
            following = list(exponent)
            following[index] += 1
            pending.append(tuple(following))
    return sorted(seen)

full_monomial = standard_monomial(basis)
assert len(full_monomial) == 20
assert len(full_monomial) == sp.binomial(6, 3)

# Every a0=0 point is the unique degenerate boundary point. The local theorem
# gives length four; adding a0^5 computes the same boundary primary quotient.
boundary_basis = sp.groebner(list(basis)+[a0**5],
                             *variables, order="grevlex")
boundary_monomial = standard_monomial(boundary_basis)
assert len(boundary_monomial) == 4
assert boundary_basis.reduce(a0**4)[1] == 0

jacobian = sp.Matrix(equations).jacobian(variables)
determinant = sp.expand(jacobian.det(method="domain-ge"))
determinant_reduced = sp.factor(basis.reduce(determinant)[1])
singular_regular_basis = sp.groebner(
    list(basis)+[determinant_reduced, v*a0-1],
    v, *variables, order="grevlex")
assert list(singular_regular_basis) == [sp.Integer(1)]

data = {
    "status": "Exact rational finite-cell algebra; no root search, no uniform rank bound, and no physical-cycle claim.",
    "n": 3,
    "k": 4,
    "scale_gauge": "B(0)=-1",
    "variables": [str(variable) for variable in variables],
    "polynomial_A": str(A),
    "polynomial_B": str(B),
    "coefficient_equation": [str(equation) for equation in equations],
    "groebner_order": "grevlex",
    "full_groebner_basis": [str(poly) for poly in basis],
    "full_standard_monomial_exponent": full_monomial,
    "full_quotient_length": len(full_monomial),
    "boundary_groebner_basis": [str(poly) for poly in boundary_basis],
    "boundary_standard_monomial_exponent": boundary_monomial,
    "boundary_quotient_length": len(boundary_monomial),
    "regular_fiber_length": len(full_monomial)-len(boundary_monomial),
    "coefficient_jacobian_determinant_reduced": str(determinant_reduced),
    "regular_singular_locus_groebner_basis": [
        str(poly) for poly in singular_regular_basis],
    "regular_scale_class_count": 4,
}
Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")
print(json.dumps({
    "full_quotient_length": len(full_monomial),
    "boundary_quotient_length": len(boundary_monomial),
    "regular_fiber_length": len(full_monomial)-len(boundary_monomial),
    "regular_singular_locus_groebner_basis": [
        str(poly) for poly in singular_regular_basis],
    "regular_scale_class_count": 4,
}, indent=2))
