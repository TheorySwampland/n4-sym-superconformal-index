"""Exact finite linear systems for the evaluation contour at charge three."""
from sympy import Matrix, Rational as R, binomial, diag, eye, zeros

M = Matrix([[R(1,6), R(5,12), R(5,9)], [1, R(1,2), -R(2,3)], [1, -R(1,2), R(1,3)]])
J = diag(1, -1, 1)
# Polynomial columns represent one row each at a given power of z.
C = Matrix(9,9,lambda i,j: (-1)**i*binomial(j,i))
U = Matrix(9,9,lambda i,j: (-1)**i*binomial(8-j,i-j) if i>=j else 0)
assert C*C == U*U == (C*U)**3 == eye(9)
assert M*M == J*J == (M*J)**3 == eye(3)

def flatten(*matrices):
    return Matrix([x for A in matrices for x in A])

def column(index):
    P,Q = zeros(9,3),zeros(9,3)
    (P if index<27 else Q)[(index%27)//3,index%3]=1
    eq=flatten(P-C*P*M, P+U*P*J+C*U*P*J*M, Q+C*Q*M, Q+U*Q*J)
    end=Matrix([P[0,0],P[0,2],Q[0,1]])
    H=Matrix(9,9,lambda i,j: R(1,j-i) if j>i else 0)
    tail=(P+H*Q)[3:9,:]
    return eq, end, flatten(tail)

parts = list(zip(*(column(j) for j in range(54))))
eq, end, tail = [Matrix.hstack(*A) for A in parts]
rank = [A.rank() for A in (eq, eq.col_join(end), eq.col_join(end).col_join(tail))]
print("constraint ranks:",rank,"successive dimensions:",[54-r for r in rank])
assert [54-r for r in rank]==[13,10,3]
