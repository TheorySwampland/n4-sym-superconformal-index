# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "python-flint==0.9.0"]
# ///
"""Exact period-four frozen cell and outward-rounded geometric constants."""

from pathlib import Path
import json

import sympy as sp
from flint import arb, ctx

z, lam = sp.symbols("z lambda")
A = z**2 - 2*z + 10
B = z**2 + 10*z + 250
residual = sp.expand(z*sp.diff(A*B, z, 2) - sp.diff(A, z)*B
                     - 5*A*sp.diff(B, z))
assert residual == 0
coupling = sp.symbols("coupling")
r_c = (2*coupling+3)/(2*coupling-3)
b_c = 2*(9-4*coupling**2)/(9-8*coupling**2)
A_c = z**2-2*z+b_c
B_c = z**2-2*r_c*z+r_c**2*b_c
coupling_residual = sp.factor(
    z*sp.diff(A_c*B_c, z, 2)
    -(3-2*coupling)*sp.diff(A_c, z)*B_c
    -(3+2*coupling)*A_c*sp.diff(B_c, z))
assert coupling_residual == 0
a_generic, b_generic, r_generic = sp.symbols("a b r")
A_g = z**2+a_generic*z+b_generic
B_g = z**2+r_generic*a_generic*z+r_generic**2*b_generic
resultant_expected = b_generic*(1-r_generic)**2*(
    b_generic*(1+r_generic)**2-r_generic*a_generic**2)
assert sp.expand(sp.resultant(A_g, B_g, z)-resultant_expected) == 0
# Verify the coupling Jacobian without choosing square-root branches. Its
# roots use y^2 = 9/(9-8 coupling^2); reduce every numerator in that quotient.
y = sp.symbols("y")
roots_c = [1+sp.I*y, 1-sp.I*y,
           r_c*(1+sp.I*y), r_c*(1-sp.I*y)]
D_c = sp.zeros(4)
for i in range(4):
    for j in range(i+1, 4):
        dij = sp.factor(roots_c[i]*roots_c[j]/(
            2*(roots_c[i]-roots_c[j])**2))
        D_c[i, i] += dij
        D_c[j, j] += dij
        D_c[i, j] -= dij
        D_c[j, i] -= dij

def quotient_zero(expression):
    numerator = sp.together(expression).as_numer_denom()[0]
    remainder = sp.rem(numerator, y*y-9/(9-8*coupling**2), y)
    return sp.factor(remainder) == 0

t_c = coupling**2
nonzero_eigenvalue = (4*t_c-9)/12
pair_sum = (20*t_c-21)/12
pair_product = (4*t_c-9)*(8*t_c-9)/108
assert quotient_zero(sp.trace(D_c)-nonzero_eigenvalue-pair_sum)
assert quotient_zero(sp.trace(D_c*D_c)-nonzero_eigenvalue**2
                     -pair_sum**2+2*pair_product)
# For a symmetric four-by-four zero-row-sum matrix, four times a principal
# cofactor is the product of its three nonzero eigenvalues.
cofactor_c = D_c[:3, :3].det()
assert quotient_zero(4*cofactor_c-nonzero_eigenvalue*pair_product)
char_c_expected = lam*(lam-nonzero_eigenvalue)*(
    lam**2-pair_sum*lam+pair_product)
w = [1+3*sp.I, 1-3*sp.I, -5+15*sp.I, -5-15*sp.I]
D = sp.zeros(4)
for i in range(4):
    for j in range(i+1, 4):
        dij = sp.simplify(w[i]*w[j] / (2*(w[i]-w[j])**2))
        D[i, i] += dij
        D[j, j] += dij
        D[i, j] -= dij
        D[j, i] -= dij
D = sp.simplify(D)
assert D*sp.ones(4, 1) == sp.zeros(4, 1)
char_D = sp.factor(D.charpoly(lam).as_expr())
expected_D = lam*(lam+sp.Rational(5, 12))*(
    (lam+sp.Rational(1, 24))**2+sp.Rational(231, 72**2))
assert sp.expand(char_D-expected_D) == 0
char_H = sp.factor((D.conjugate().T*D).charpoly(lam).as_expr())
expected_H = lam*(lam-sp.Rational(25, 144))*(
    (lam-sp.Rational(145, 2592))**2
    - sp.Rational(25*265, 2592**2))
assert sp.expand(char_H-expected_H) == 0
char_real = sp.factor(sp.re(D).charpoly(lam).as_expr())
expected_real = lam*(lam+sp.Rational(5, 12))*(
    lam+sp.Rational(1, 9))*(lam-sp.Rational(1, 36))
assert sp.expand(char_real-expected_real) == 0
sine_squares = {}
for i in range(4):
    for j in range(i+1, 4):
        value = sp.simplify(sp.Abs(w[i]-w[j])**2/(4*sp.Abs(w[i]*w[j])))
        assert value in [sp.Rational(9, 10), sp.Rational(9, 5)]
        sine_squares[f"{i+1},{j+1}"] = str(value)

ctx.prec = 160
pi = arb.pi()
a = 2*arb(3).atan()/pi
h = arb(5).log()/pi
clearance = ((2-2*a)**2+4*h*h).sqrt()
assert clearance > 1
assert clearance < 2*a
assert clearance < 4-2*a
assert clearance < (4+4*h*h).sqrt()
assert clearance < 4
inverse_norm = (arb(2592)/(145-5*arb(265).sqrt())).sqrt()/(pi*pi)
assert inverse_norm < arb("0.65")
data = {
    "status": "Exact fixed-dimensional frozen-cell algebra and rigorous arithmetic; no full-rank stationary or cycle claim.",
    "polynomial_A": str(A),
    "polynomial_B": str(B),
    "polynomial_residual": str(residual),
    "coupling_branch_residual": str(coupling_residual),
    "coupling_branch_r": str(r_c),
    "coupling_branch_b": str(b_c),
    "generic_scaled_quadratic_resultant": str(resultant_expected),
    "coupling_jacobian_characteristic_polynomial": str(sp.factor(char_c_expected)),
    "coupling_trace_zero_inverse_two_norm_upper": "25/pi**2",
    "discriminant_A": str(sp.discriminant(A, z)),
    "discriminant_B": str(sp.discriminant(B, z)),
    "resultant": str(sp.resultant(A, B, z)),
    "jacobian_divided_by_pi_squared": [[str(D[i, j]) for j in range(4)]
                                      for i in range(4)],
    "jacobian_characteristic_polynomial": str(char_D),
    "squared_singular_characteristic_polynomial": str(char_H),
    "real_part_characteristic_polynomial": str(char_real),
    "sine_denominator_modulus_squared": sine_squares,
    "arithmetic_precision_bits": ctx.prec,
    "centered_real_coordinate_a": str(a),
    "centered_imaginary_coordinate_h": str(h),
    "minimum_repeated_cell_pole_distance": str(clearance),
    "trace_zero_jacobian_inverse_two_norm": str(inverse_norm),
}
Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")
print(json.dumps(data, indent=2))
