# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact Jacobi reduction and a six-site cell; no stationary search."""

from pathlib import Path
import json
import sympy as sp

j, k, a, z = sp.symbols("j k a z")
d_j = j*(k-j)+k+2
raise_coefficient = j*(j-1)+(4-k)*j-2*(k-1)
diagonal_coefficient = j*(j-1)+(1-k)*j-(k+2)
lower_coefficient = j*(j-1)-(k+2)*j
assert sp.expand(raise_coefficient-(j+2)*(j-k+1)) == 0
assert sp.expand(diagonal_coefficient+d_j) == 0
assert sp.expand(lower_coefficient-j*(j-k-3)) == 0
h_j = (k+2)*(k+1)*k/((j+1)*(k-j)*(k+1-j)*(k+2-j))
symmetrizer_residual = sp.factor(
    h_j*(j+1)*(k+2-j)
    - h_j.subs(j, j+1)*(j+2)*(k-j-1))
assert symmetrizer_residual == 0
row_sum_residual = sp.expand(
    (j+1)*(k-j)+(j+1)*(k+2-j)-2*(d_j-1))
assert row_sum_residual == 0
single_color_log_derivative_residual = sp.factor(
    z*(z-1)*((k+1)/z-2/(z-1))+(1-k)*z+(k+1))
assert single_color_log_derivative_residual == 0

sample_k = 4
D = sp.diag(*[d_j.subs({j: r, k: sample_k}) for r in range(sample_k)])
T = sp.zeros(sample_k)
for r in range(sample_k):
    if r > 0:
        T[r, r-1] = (r+1)*(sample_k-r)
    if r < sample_k-1:
        T[r, r+1] = (r+1)*(sample_k+2-r)
H = sp.diag(*[h_j.subs({j: r, k: sample_k}) for r in range(sample_k)])
assert H*T == (H*T).T
spectral_polynomial = sp.factor((T+a*D).det()/D.det())
spectral_numerator = 45*a**4-84*a**2+16
assert sp.expand(spectral_polynomial-spectral_numerator/45) == 0
A = z*z+a*z+1
B = (z**4-3*a*z**3+(15*a*a-8)*z*z/2
     +(-45*a**3+54*a)*z/2+(315*a*a-378)/2)
E = sp.expand(z*sp.diff(A*B, z, 2)-sp.diff(A, z)*B
              -(sample_k+3)*A*sp.diff(B, z))
for coefficient in sp.Poly(E, z).all_coeffs():
    assert sp.rem(coefficient, spectral_numerator, a) == 0
C = sp.diff(B, z)
c = sp.Matrix([sp.expand(C).coeff(z, r) for r in range(sample_k)])
for entry in (T+a*D)*c:
    assert sp.rem(entry, spectral_numerator, a) == 0

# The reciprocal transform is checked on the same exact algebraic cell.
A_recip = sp.cancel(z**sample_k*B.subs(z, 1/z)/B.subs(z, 0))
B_recip = sp.expand(z**2*A.subs(z, 1/z)/A.subs(z, 0))
E_recip = sp.factor(z*sp.diff(A_recip*B_recip, z, 2)
                    -(sample_k-1)*sp.diff(A_recip, z)*B_recip
                    -(2*sample_k+1)*A_recip*sp.diff(B_recip, z))
num_recip = sp.together(E_recip).as_numer_denom()[0]
for coefficient in sp.Poly(num_recip, z).all_coeffs():
    assert sp.rem(coefficient, spectral_numerator, a) == 0

# Check the repetition identity as a polynomial identity before imposing E=0.
repetition = 3
A_rep, B_rep = A.subs(z, z**repetition), B.subs(z, z**repetition)
E_rep = sp.expand(
    z*sp.diff(A_rep*B_rep, z, 2)
    -(2*repetition-1)*sp.diff(A_rep, z)*B_rep
    -((4+sample_k)*repetition-1)*A_rep*sp.diff(B_rep, z))
assert sp.expand(E_rep-repetition**2*z**(repetition-1)
                 *E.subs(z, z**repetition)) == 0

data = {
    "status": "Symbolic identities supporting an all-k analytic classification; no numerical stationary solve or all-rank physical claim.",
    "general_raised_coefficient": str(sp.factor(raise_coefficient)),
    "general_diagonal_coefficient": str(sp.factor(diagonal_coefficient)),
    "general_lowered_coefficient": str(sp.factor(lower_coefficient)),
    "general_symmetrizer_residual": str(symmetrizer_residual),
    "general_interior_row_sum_residual": str(row_sum_residual),
    "single_color_log_derivative_residual": str(single_color_log_derivative_residual),
    "sample_k": sample_k,
    "sample_spectral_polynomial": str(spectral_polynomial),
    "sample_A": str(A),
    "sample_B": str(B),
    "sample_force_polynomial_before_spectral_reduction": str(sp.factor(E)),
    "sample_force_polynomial_after_spectral_reduction": "0",
    "sample_reciprocal_force_polynomial_after_spectral_reduction": "0",
    "repetition_factor_checked": repetition,
    "repetition_identity_residual": "0",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")
print(json.dumps(data, indent=2))
