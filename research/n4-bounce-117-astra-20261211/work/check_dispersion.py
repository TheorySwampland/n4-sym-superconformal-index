"""Exact certificate for the three charge-three vacuum dispersion kernels.

From the unit root run
uv run --no-project --with sympy==1.14.0 python work/check_dispersion.py
"""
from math import comb
from sympy import Matrix, Poly, Rational as R, cancel, diag, diff, expand, factorial, log, series, symbols

x, y, w, L = symbols("x y w L")
M = Matrix([[R(1,6), R(5,12), R(5,9)], [1, R(1,2), -R(2,3)], [1, -R(1,2), R(1,3)]])
J = diag(1, -1, 1)
P = Matrix([[
    6*x*(252*x**5-516*x**4-345*x**3+1145*x**2-933*x+222),
    -15*(12*x**6+12*x**5+67*x**4-235*x**3+389*x**2-280*x+70),
    20*x*(72*x**5-264*x**4+324*x**3-127*x**2+54*x-24),
]])
Q = Matrix([[
    -36*x*(x-2)*(x-1)*(42*x**4+19*x**3-45*x**2+52*x-26),
    90*x**2*(x-1)*(2*x**4+3*x**3+13*x**2-32*x+16),
    -120*x*(x-2)*(x-1)*(12*x**4-14*x**3+9*x**2+10*x-5),
]])

def reflect(row):
    return row.subs(x, 1-x)*M

def move(row):
    return ((1-x)**8*row.subs(x, -x/(1-x))*J).applyfunc(cancel)

U = move(P)
for row in (reflect(P)-P, reflect(Q)+Q, move(Q)+Q, P+U+reflect(U)):
    assert all(expand(v) == 0 for v in row)
for p,q in zip(P,Q):
    approx = expand(p + q*sum(x**(-k)/k for k in range(1,9)))
    assert all(approx.coeff(x,k)==0 for k in range(3,9))
print("Crossing, gluing and decay identities verified.")

def shift(f):
    # L = -log(4y/(1+y)^2)
    return expand(cancel(y*diff(f,y) + (y-1)/(1+y)*diff(f,L) - f))

def rho_poly(f):
    return expand((1-y)*sum(a*(4*y)**k*(1+y)**(17-2*k)
                            for (k,),a in Poly(f,x).terms()))

def bernstein_positive(f):
    p = Poly(expand(f),w)
    n = p.degree() + 32
    # Coefficients of (1+t)^n f(t/(1+t)).
    coeffs = [sum(v*comb(n-j,k-j) for (j,),v in p.terms() if j<=k)
              for k in range(n+1)]
    assert all(c >= 0 for c in coeffs) and any(c>0 for c in coeffs)
    return next(i for i,c in enumerate(coeffs) if c)

for i,name in enumerate("SAT"):
    raw = rho_poly(U[i])+L*rho_poly(Q[i])
    f = shift(shift(raw)) if i==0 else raw
    # The chosen combination has polynomial coefficients, no residual denominator.
    p = Poly(f,y)
    degree = p.degree()
    trans = Poly(sum(a*(1-w)**k*(1+w)**(degree-k)
                     for (k,),a in p.terms()), w,L).as_expr()
    a,b = trans.coeff(L,0), trans.coeff(L,1)
    log_lower = sum(w**(2*k)/k for k in range(1,7))
    low = a+b*log_lower
    high = (1-w*w)*low + b*w**14/7
    order = 11 if i==0 else 13
    assert bernstein_positive(low)==order
    assert bernstein_positive(high)==order
    assert expand(low).coeff(w,order)>0
    # Uniform endpoint asymptotics and the two S-channel double poles.
    low_y = series(f.subs(L, L+2*sum((-1)**(k+1)*y**k/k for k in range(1,5))), y, 0, 4).removeO().expand()
    if i==0:
        assert low_y.coeff(L)==170496*y**3
        assert all(low_y.coeff(y,k)==0 for k in range(3))
        assert raw.coeff(L).coeff(y,1)==7488 and raw.coeff(L).coeff(y,3)==42624
    elif i==1:
        assert low_y.coeff(y,0)==1050
    else:
        assert low_y.coeff(L).coeff(y,1)==4800 and low_y.coeff(y,0)==0
    print(name,"positive, order at y=1:",order)

a,b = symbols("a b")
def singlet(l):
    return 2**(l+1)*factorial(l+2)**2/factorial(2*l+4)*a

# First radial correction at ordinary dimension 6 and spin zero.
c2 = 1+R(3,7)+R(2,5)+2*(R(3,7)-R(2,5))
assert c2==R(66,35)
s6 = 4**6*singlet(0)
s8 = 4**8*((6*a+b)/60+R(3,4)*singlet(2))+c2*s6
t8 = 4**8*6*(12*a+b)/60
rhs = (42624*s6+7488*s8+4800*t8)/(2*4**9)
assert expand(rhs-R(42,5)*(124*a+9*b)) == 0
print("Free right hand side verified with pi^2 omitted.")
