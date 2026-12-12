"""Exact algebra for the vacuum crossing estimate. Run with uv run --with sympy."""
from sympy import Matrix, Poly, Rational as R, Symbol, diff, expand, log, simplify, sqrt, symbols

r, w, y, t, m, q = symbols("r w y t m Q")
x = (1 + y) / 2
ell = log((1 - sqrt(1 - x)) / (1 + sqrt(1 - x)))
ell_deriv = [simplify(diff(ell, y, n).subs(y, 0)) for n in (1, 2, 3)]
assert ell_deriv == [sqrt(2), -sqrt(2)/2, 7*sqrt(2)/4]

# m = j - 2*k. A single term K has log given by the two one-variable logs.
nu = (r + 10) / sqrt(2)
def factor(sign):
    return -5*log(x) + (nu + sign*m)*ell/2

def log_jet(i, k):
    return simplify(diff(factor(1) + (-1)**k * factor(-1), y, i+k).subs(y, 0))

dy, dw = log_jet(1, 0), log_jet(0, 1)
yy, ww = log_jet(2, 0) + dy**2, log_jet(0, 2) + dw**2
yyy = log_jet(3, 0) + 3*log_jet(2, 0)*dy + dy**3
yww = log_jet(1, 2) + 2*log_jet(1, 1)*dw + dy*ww
D = expand(yyy - yww - 10*dy).subs(m**2, q/2)
B = expand(yy - 3*ww + 10).subs(m**2, q/2)
assert dy == r and expand(D - (r-1)*(r**2-q)) == 0 and B == r**2 + r - 3*q

# Coefficients of 1, sigma, tau, and the three combinations of (3).
basis = Matrix([[1, 0, -R(1,6)], [0, -R(1,2), R(1,2)], [0, R(1,2), R(1,2)]])
change = Matrix([[1, 1, 1], [0, R(1,3), 0], [1, 0, -1]])
swap = Matrix([[0,0,1], [0,1,0], [1,0,0]])
assert change*swap == Matrix.diag(1,1,-1)*change
op = Matrix([[6*D - 2*r, -30*D + 84*r, 37 - 5*B]])
S, A, T = map(expand, op*change*basis)
assert S == expand(6*r**3 - 11*r**2 - 7*r + 37 + (21 - 6*r)*q)
assert A == expand((10*r**3 - 5*r**2 - 23*r - 37 - (10*r + 5)*q)/2)
assert T == expand((10*r**2 + 47*r - 74 - 30*q)/3)

# Exact rational outer bounds on the spin and energy region.
for k, bound in [(4, "-4.35"), (6, "-1.52"), (8, "1.31"), (9, "2.72")]:
    assert 2*k*k > (10 + R(bound))**2
lo = S.subs(q, 0)
assert lo.subs(r, -R("1.52")) == R(18043,15625)
assert diff(lo, r) == 18*r**2 - 22*r - 7
assert expand(lo.subs(r, 1+t)) == 25 - 11*t + 7*t**2 + 6*t**3

spin_s = (r + R("1.52"))*(r + R("4.35"))/3
spin_at = (r - R("1.31"))*(r + R("1.52"))/3
for p, upper, lower, expected in [
    (S, spin_s, "3.5", [4, R(1313,50), R(28843,500), 135]),
    (A, spin_at, "2.72", [R(10,3), R(1411,60), R(136771,3000), R(3227,12500)]),
    (T, spin_at, "1.31", [R(449,30), R(1577,1000)]),
]:
    assert all(x <= 0 for x in Poly(diff(p, q).subs(r, t+R(lower)), t).all_coeffs())
    coeffs = Poly(p.subs(q, upper).subs(r, t+R(lower)), t).all_coeffs()
    assert coeffs == expected and all(x > 0 for x in coeffs) and coeffs[-1] > R(1,4)
print("Exact vacuum functional and polynomial margins verified.")
