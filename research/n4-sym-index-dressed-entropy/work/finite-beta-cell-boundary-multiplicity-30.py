# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact local obstruction for one cell; the all-size proof is analytic."""

from pathlib import Path
import json
import math
import sympy as sp

p, q, n_symbol, k_symbol = sp.symbols("p q n k")
weight = (n_symbol+2*k_symbol)*p+k_symbol*q-(p+q)**2
positive_form = p*(n_symbol-p)+(k_symbol-q)*(2*p+q)
assert sp.expand(weight-positive_form) == 0

n, k = 3, 4
length = n+k
order = k//math.gcd(n, k)
u, z = sp.symbols("u z")
alpha = {i: sp.Integer(0) for i in range(1, n+1)}
alpha[n] = u
beta = {j: sp.Integer(0) for j in range(1, k)}

def W(i, j):
    return (n+2*k)*i+k*j-(i+j)**2

def coefficient(expression, power):
    return sp.expand(expression).coeff(u, power)

for power in range(1, order+1):
    for r in range(1, n):
        rhs = sum(
            W(i, k+r-i)*alpha[i]*beta[k+r-i]
            for i in range(r+1, n+1)
        )
        value = coefficient(rhs, power)/sp.Integer(r*(n-r))
        assert value >= 0
        alpha[r] += value*u**power
    for h in range(1, k):
        rhs = h*(n+2*k-h)*alpha.get(h, 0)
        rhs += sum(
            W(i, h-i)*alpha[i]*beta[h-i]
            for i in range(1, min(n, h-1)+1)
        )
        value = coefficient(rhs, power)/sp.Integer(h*(k-h))
        assert value >= 0
        beta[h] += value*u**power

H = sp.expand(sum(i*alpha[i]*beta[k-i] for i in range(1, n+1)))
gamma = coefficient(H, order)
assert gamma == 58320
for power in range(order):
    assert coefficient(H, power) == 0

A = z**n-sum(alpha[i]*z**(n-i) for i in range(1, n+1))
B = z**k-1+sum(beta[j]*z**(k-j) for j in range(1, k))
E = sp.expand(z*sp.diff(A*B, z, 2)
              -(n-1)*sp.diff(A, z)*B
              -(2*n+k-1)*A*sp.diff(B, z))
for h in range(1, length):
    row = E.coeff(z, length-h-1)
    if h != k:
        for power in range(order+1):
            assert coefficient(row, power) == 0
    else:
        for power in range(order):
            assert coefficient(row, power) == 0
        assert coefficient(row, order) == length*gamma
assert length*gamma == 408240

# Retain the explicit positive chain lower bound in the theorem.
lower = sp.Rational(2*k, k-n)
residue_path = [n]
for power in range(2, order):
    previous = residue_path[-1]
    residue = (power*n) % k
    residue_path.append(residue)
    if previous+n < k:
        lower *= sp.Rational(W(n, previous), residue*(k-residue))
    else:
        lower *= sp.Rational(W(n, previous), residue*(n-residue))
        lower *= sp.Rational(n+2*k-residue, k-residue)
lower_gamma = n*lower
assert gamma >= lower_gamma > 0

data = {
    "status": "Exact finite formal calculation supporting the analytic local-multiplicity theorem; no stationary search.",
    "cell_multiplicity": [n, k],
    "local_length": order,
    "positive_weight_identity_residual": "0",
    "alpha_through_first_obstruction_order": {str(i): str(alpha[i]) for i in alpha},
    "beta_through_first_obstruction_order": {str(j): str(beta[j]) for j in beta},
    "residue_path_before_first_zero": residue_path,
    "first_reduced_obstruction_coefficient": str(gamma),
    "positive_chain_lower_bound": str(lower_gamma),
    "first_original_E_obstruction_coefficient": str(length*gamma),
    "eliminated_equation_residual_through_first_obstruction_order": "0",
}
Path(__file__).with_suffix(".json").write_text(json.dumps(data, indent=2)+"\n")
print(json.dumps(data, indent=2))
