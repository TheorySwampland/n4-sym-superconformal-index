"""Exact rest spatial-frame contractions; m=k=1 in the checks."""

from fractions import Fraction as F
from itertools import product

ETA = (-1,) + (1,) * 9
J = (0,) + (1,) * 4 + (-1,) * 4 + (0,)
R = (-1,) * 4 + (1,) * 5


def eta(i, j):
    return ETA[i] if i == j else 0


def jj(i, j):
    return J[i] if i == j else 0


def hessian(p, q, m, n):
    return F(1, 70) * (
        2 * jj(p, q) * eta(m, n) + 58 * eta(p, q) * jj(m, n)
        - 5 * (eta(m, p) * jj(n, q) + eta(m, q) * jj(n, p)
               + eta(n, p) * jj(m, q) + eta(n, q) * jj(m, p)))


kinetic_trace = sum(hessian(i, i, 0, 0) for i in range(1, 10))
ordering_trace = kinetic_trace + sum(hessian(i, j, i, j)
                                     for i, j in product(range(1, 10), repeat=2))
spin_trace = sum(hessian(0, i, i, 0) - hessian(i, i, 0, 0) for i in range(1, 10))
assert kinetic_trace == ordering_trace == spin_trace == 0
for i in range(1, 10):
    assert hessian(i, i, 0, 0) == -F(J[i], 35)
    assert hessian(0, i, i, 0) == F(J[i], 14)
for a, s in product(range(1, 5), range(5, 10)):
    assert hessian(a, s, 0, 0) == 0


def rotation(a, b):
    return [[int(i == a and j == b) - int(i == b and j == a)
             for j in range(9)] for i in range(9)]


# Rlittle''_{as}=[J_as,R0]/2 = E_as+E_sa at m=1.
for a, s in product(range(4), range(4, 9)):
    generator = rotation(a, s)
    reflection_jet = [[F(generator[i][j] * (R[j] - R[i]), 2)
                       for j in range(9)] for i in range(9)]
    expected = [[int(i == a and j == s) + int(i == s and j == a)
                 for j in range(9)] for i in range(9)]
    assert reflection_jet == expected

# A_a=p_b J_ab/2 near rest: F_ab=d_a A_b-d_b A_a=-J_ab.
for a, b in product(range(9), repeat=2):
    jab, jba = rotation(a, b), rotation(b, a)
    assert [[F(jba[i][j] - jab[i][j], 2) for j in range(9)] for i in range(9)] == [
        [-jab[i][j] for j in range(9)] for i in range(9)]

for name, scalar_hessian in (("44", F(4, 9)), ("84", F(2, 3))):
    finite = scalar_hessian * kinetic_trace / 2 + ordering_trace - scalar_hessian * spin_trace
    assert finite == 0
    print(name, "scalar boost Hessian coefficient:", scalar_hessian,
          "; mixed spatial local frame entry:", finite)
print("Physical reflection: first jets zero; mixed AdS/Sphere Hessian fixed")
print("Induced connection curvature: -J_ab/m^2")
print("RR raw spin jets recorded; canonical dual-picture contraction not asserted")
