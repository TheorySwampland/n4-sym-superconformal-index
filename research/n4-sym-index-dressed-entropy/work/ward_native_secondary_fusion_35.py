"""Exact rational secondary fusion at N=2, q^2 u^2 h^2.

Run with uv run --with sympy <this-file>.
The output specifies an odd current class x, a current homotopy y, and
the nonzero secondary class z=d_K y, using explicit trace bases.
"""

from itertools import permutations, product
import importlib.util
import json
from pathlib import Path

import sympy as sp


source = Path(__file__).with_name("ward_native_skew_cohomology_32.py")
spec = importlib.util.spec_from_file_location("skew_complex", source)
skew = importlib.util.module_from_spec(spec)
spec.loader.exec_module(skew)


def exact_add(out, term, value):
    out[term] = out.get(term, 0) + value
    if not out[term]:
        del out[term]


def exact_atom(self, index, scale=1):
    key = ((), (index,)) if self.variable[index][-1] else ((index,), ())
    return {key: scale}


# Retain the previously defined matrix/sign convention, but replace its two
# modular arithmetic entry points before constructing any differential.
skew.add_poly = exact_add
skew.Complex.atom = exact_atom
C = skew.Complex(2, 2, 2, a=2, b=3, kappa=5)


def rational(poly):
    return {term: sp.Integer(value) for term, value in poly.items()}


def trace_word(*matrices):
    result = matrices[0]
    for matrix in matrices[1:]:
        result = skew.matrix_product(result, matrix)
    out = {}
    for i in range(2):
        for term, value in result[i][i].items():
            skew.add_poly(out, term, value)
    return out


def times(*polys):
    result = {((), ()): 1}
    for poly in polys:
        result = skew.mul_poly(result, poly)
    return result


def linear(polys, coefficients):
    out = {}
    for poly, coefficient in zip(polys, coefficients):
        for term, value in poly.items():
            out[term] = out.get(term, 0) + coefficient * value
    return {term: sp.factor(value) for term, value in out.items() if value}


def theta_count(term):
    return sum(C.variable[index][0] == "theta" for index in term[1])


def diff(poly, part):
    out = {}
    for term, coefficient in poly.items():
        before = theta_count(term)
        for target, value in C.differential(term).items():
            after = theta_count(target)
            if (part == "current" and after != before) or (part == "fusion" and after != before - 1):
                continue
            out[target] = out.get(target, 0) + coefficient * value
    return {term: sp.factor(value) for term, value in out.items() if value}


def matrix(polys, rows=None):
    if rows is None:
        rows = sorted(set().union(*(set(poly) for poly in polys)))
    return sp.Matrix([[poly.get(term, 0) for poly in polys] for term in rows]), rows


def cycles(permutation):
    remaining = set(range(len(permutation)))
    result = []
    while remaining:
        start = min(remaining)
        cycle = [start]
        remaining.remove(start)
        current = permutation[start]
        while current != start:
            cycle.append(current)
            remaining.remove(current)
            current = permutation[current]
        result.append(cycle)
    return result


def invariant_four(matrices):
    candidates = [rational(times(*(trace_word(*(matrices[i] for i in cycle))
                                  for cycle in cycles(permutation))))
                  for permutation in permutations(range(4))]
    mat, _ = matrix(candidates)
    pivots = mat.rref()[1]
    return [candidates[i] for i in pivots]


T0, T1, T2 = (C.matrix("theta", i) for i in range(3))
c1, c2 = (C.matrix("c", i) for i in (1, 2))
x_labels = ["tr(T0) tr(c1 T1)", "tr(T1) tr(c1 T0)", "tr(c1 T0 T1)",
            "tr(T0) tr(c2 T0)", "tr(c2 T0 T0)"]
x_basis = [rational(poly) for poly in (
    times(trace_word(T0), trace_word(c1, T1)),
    times(trace_word(T1), trace_word(c1, T0)),
    trace_word(c1, T0, T1),
    times(trace_word(T0), trace_word(c2, T0)),
    trace_word(c2, T0, T0))]
x_boundaries = [diff(rational(poly), "current") for poly in (
    times(trace_word(T0), trace_word(T2)), trace_word(T0, T2))]
x_differential, _ = matrix([diff(poly, "current") for poly in x_basis])
x_boundary_matrix, x_rows = matrix(x_boundaries)
for coefficients in x_differential.nullspace():
    candidate = linear(x_basis, coefficients)
    test, _ = matrix(x_boundaries + [candidate])
    if test.rank() > x_boundary_matrix.rank():
        x = candidate
        x_coefficients = coefficients
        break
else:
    raise AssertionError("No nonboundary current class found")

y_labels, y_basis = [], []
for i, j, k in product(range(3), repeat=3):
    if i + j + k != 2:
        continue
    X, Y, T = C.matrix("X", i), C.matrix("Y", j), C.matrix("theta", k)
    y_labels.extend([f"tr(X{i}) tr(Y{j}) tr(T{k})", f"tr(X{i} Y{j}) tr(T{k})",
                     f"tr(X{i} T{k}) tr(Y{j})", f"tr(Y{j} T{k}) tr(X{i})",
                     f"tr(X{i} Y{j} T{k})"])
    y_basis.extend(rational(poly) for poly in (
        times(trace_word(X), trace_word(Y), trace_word(T)),
        times(trace_word(X, Y), trace_word(T)),
        times(trace_word(X, T), trace_word(Y)),
        times(trace_word(Y, T), trace_word(X)), trace_word(X, Y, T)))

y_differentials = [diff(poly, "current") for poly in y_basis]
fusion_x = diff(x, "fusion")
augmented, _ = matrix(y_differentials + [fusion_x])
y_matrix, rhs = augmented[:, :-1], augmented[:, -1]
y_solution, parameters = y_matrix.gauss_jordan_solve(rhs)
y_solution = y_solution.subs({parameter: 0 for parameter in parameters})
y = linear(y_basis, y_solution)
z = diff(y, "fusion")
assert not diff(x, "current")
assert not linear([diff(y, "current"), fusion_x], [1, -1])
assert not diff(z, "current")

first_page_images = [diff(linear(y_basis, coefficients), "fusion")
                     for coefficients in y_matrix.nullspace()]
first_page_matrix, _ = matrix(first_page_images)
secondary_matrix, _ = matrix(first_page_images + [z])
assert secondary_matrix.rank() == first_page_matrix.rank() + 1

middle_one = []
for ghost_mode in (1, 2):
    for i, j, k in product(range(2), repeat=3):
        if i + j + k + ghost_mode != 2:
            continue
        middle_one.extend(invariant_four([
            C.matrix("X", i), C.matrix("Y", j),
            C.matrix("theta", k), C.matrix("c", ghost_mode)]))
outgoing, _ = matrix([diff(poly, "current") for poly in middle_one])
assert len(middle_one) == 36
assert y_matrix.rank() == 27
assert outgoing.rank() == 9

result = {
    "N": 2,
    "q_u_h_degree": [2, 2, 2],
    "parameters_a_b_kappa": [2, 3, 5],
    "arithmetic": "exact rational",
    "current_triangle_dimensions_degree_0_1_2": [30, 36, 9],
    "current_triangle_differential_ranks": [27, 9],
    "current_triangle_H1": 0,
    "double_theta_closed_dimension": len(x_differential.nullspace()),
    "double_theta_boundary_dimension": x_boundary_matrix.rank(),
    "x_trace_expression": [[label, str(value)] for label, value in zip(x_labels, x_coefficients) if value],
    "y_trace_expression": [[label, str(value)] for label, value in zip(y_labels, y_solution) if value],
    "z_definition": "z=d_K y, with d_K T_n=sum_{i+j=n}(2^j X_i Y_j-5*3^j Y_i X_j)",
    "current_homotopy_identity": "d_current y = d_K x",
    "full_pair_identity": "d(x-y)=-z",
    "first_page_image_rank": first_page_matrix.rank(),
    "rank_after_adjoining_z": secondary_matrix.rank(),
    "z_monomial_count": len(z),
}
s = sp.Symbol("s")
C = skew.Complex(2, 2, 2, a=s, b=1, kappa=5)
universal_x = linear(x_basis, [1 / (1 + s), -s / (s - 1), 1, 0, 0])
result["universal_x_s_current_closed"] = all(
    sp.cancel(value) == 0 for value in diff(universal_x, "current").values())
result["universal_x_s_definition"] = (
    "tr(T0)tr(c1T1)/(1+s)-s*tr(T1)tr(c1T0)/(s-1)+tr(c1T0T1)")
print(json.dumps(result, indent=2))
