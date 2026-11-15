# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""New radial-eigenframe, full-subtraction and product-scalar pullback identities."""
import sympy as s

x=s.symbols('x',positive=True)
g=s.sqrt(22/x**2+42*x**2)
b=s.Matrix([s.sqrt(22)/x/g,s.sqrt(42)*x/g])
norm_derivative=s.simplify((b.diff(x).T*b.diff(x))[0].subs(x,1))
assert norm_derivative==s.Rational(231,256)
normal_shift=-s.Rational(2,7)*norm_derivative/2
assert normal_shift==-s.Rational(33,256)
bright_similarity=-s.Rational(4,2)+s.Rational(3,4)*s.Rational(2,7)
assert bright_similarity==-s.Rational(25,14)
metric=s.Rational(19231,9072)+normal_shift+bright_similarity
assert metric==s.Rational(4255,20736)
round_total=metric+10+s.Rational(37,16)
assert round_total==s.Rational(259567,20736)

PB=s.diag(1,0,0);PR=s.diag(0,0,1);I3=s.eye(3)
log_quartic=256*(PB+PR)+16*I3
log_state=-256*(PB+PR)
log_metric=-16*I3
assert log_quartic+log_state+log_metric==s.zeros(3)

X=s.symbols('X0:10',real=True)
eta=(-1,)+(1,)*9
A=sum(eta[i]*X[i]**2 for i in range(5))
S=sum(X[i]**2 for i in range(5,10))
Q=A-S;X2=A+S
J=(-1,)+(1,)*4+(-1,)*5
def hTT(m,n):
    return (Q*eta[m]*int(m==n)+29*X2*J[m]*int(m==n)
            -5*X[m]*X[n]*(eta[m]*J[n]+eta[n]*J[m]))/70
def hRNC(m,n):
    return (Q*eta[m]*int(m==n)+X2*J[m]*int(m==n)
            -X[m]*X[n]*(eta[m]*J[n]+eta[n]*J[m]))/6
xi=[s.Rational(8,105)*Q*eta[m]*X[m]-s.Rational(13,105)*X2*J[m]*X[m] for m in range(10)]
for m in range(10):
    for n in range(10):
        assert s.expand(hRNC(m,n)-hTT(m,n)-s.diff(xi[m],X[n])-s.diff(xi[n],X[m]))==0
F=A/21+S/5
v=[F*X[a] for a in range(5)]
for a in range(5):
    first=-sum(eta[m]*s.diff(v[a],X[m],2) for m in range(10))
    assert s.expand(first+s.Rational(8,3)*X[a])==0
    for bidx in range(5):
        old=(s.Rational(3,7)*A+s.Rational(2,5)*S)*eta[a]*int(a==bidx)-X[a]*X[bidx]/7
        commutator=-eta[a]*s.diff(v[bidx],X[a])-eta[bidx]*s.diff(v[a],X[bidx])
        target=(A*eta[a]*int(a==bidx)-X[a]*X[bidx])/3
        assert s.expand(old+commutator-target)==0
print('Bright radial eigenvector term:',normal_shift,'k')
print('Bright equation similarity:',bright_similarity,'k')
print('Specified radial-family accounting:',round_total,'k (not a physical mass)')
print('Full scalar logarithmic stub cancellation: exact matrix zero')
print('TT to product RNC: all100 metric components and all scalar derivative coefficients verified')
