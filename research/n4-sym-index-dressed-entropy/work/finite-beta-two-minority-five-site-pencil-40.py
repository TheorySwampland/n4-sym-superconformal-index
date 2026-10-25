# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact full five-dimensional Bloch determinant in the accessory quotient.

This is the original symbolic derivation used for the batch-40 certificate.
It retains alpha=1,z and beta=1,z,z^2, reduces only by the stationary
accessory equation, and writes intermediate exact expressions to unit/tmp.
There is no frequency or coupling sampling.
"""
import sympy as S
from pathlib import Path
z,a,L,t,s,y,u=S.symbols('z a L t s y u')
k=3;l=5
b2=a*(3*L+4)/(2*(L-2))
b1=(3*L**2*a**2+12*L**2+22*L*a**2-12*L+24*a**2-24)/(4*(L-2)*(2*L-3))
b0=-a*(3*L**3*a**2-36*L**3+4*L**2*a**2-148*L**2-108*L*a**2+156*L-144*a**2+288)/(24*(L-2)*(L-1)*(2*L-3))
A=z*z+a*z+1;B=z**3+b2*z*z+b1*z+b0
f=(9*L**4-340*L**2+576)*a**4+(-72*L**4+1540*L**2-1728)*a*a+144*(L*L-1)*(L*L-4)
fp=S.Poly(f,a)
def variation(alpha,beta):
 Q=alpha*B+A*beta
 h=z*z*S.diff(Q,z,2)+(2*t-l+1)*z*S.diff(Q,z)+t*(t-l)*Q+L*(k*z*(S.diff(alpha,z)*B+S.diff(A,z)*beta)-2*z*(alpha*S.diff(B,z)+A*S.diff(beta,z))+t*(k*alpha*B-2*A*beta))
 return [S.expand(h).coeff(z,j) for j in range(l)],[S.expand(Q).coeff(z,j) for j in range(l)]
cols=[variation(z**h,0) for h in range(2)]+[variation(0,z**j) for j in range(k)]
H=S.Matrix.hstack(*[S.Matrix(h) for h,q in cols]);K=S.Matrix.hstack(*[S.Matrix(q) for h,q in cols])
print('matrices ready',flush=True)
h=S.cancel(H.det(method='domain-ge'));print('H determinant ready',flush=True)
kdet=S.cancel(K.det(method='domain-ge'));print('K determinant ready',flush=True)
def mod(expr):
 num,den=S.fraction(S.cancel(expr));return S.cancel(S.Poly(num,a).rem(fp).as_expr()/den)
h=mod(h);kdet=mod(kdet)
print('reduced determinants',flush=True)
ki=S.invert(kdet, f,a)
D=mod(h*ki)
D=S.factor(D)
Path('research/n4-sym-index-dressed-entropy/tmp/two_minority_k3_det_40.txt').write_text(str(D))
print('Ddegree',S.degree(D,t),flush=True)
# Convert theta-reflection invariant quotient to s.
R=S.Poly(S.cancel(D/(-t*(1-t))),t);out=0
while R.degree()>0:
 d=R.degree();assert d%2==0,(d,R)
 c=S.factor(R.LC()*(-1)**(d//2));out+=c*s**(d//2)
 R=S.Poly(S.cancel(R.as_expr()-c*(t*(1-t))**(d//2)),t)
P=S.factor(out+R.as_expr())
P=P.subs(a*a,y)
# Verify evenness of L, then convert it to u.
num,den=S.fraction(P)
def even(expr):
 p=S.Poly(expr,L);assert all(m[0]%2==0 for m,c in p.terms());return sum(c*u**(m[0]//2) for m,c in p.terms())
P=S.factor(even(num)/even(den))
Path('research/n4-sym-index-dressed-entropy/tmp/two_minority_k3_P_40.txt').write_text(str(P))
print('P=',P,flush=True)
fu=(9*u*u-340*u+576)*y*y+(-72*u*u+1540*u-1728)*y+144*(u-1)*(u-4)
N=S.fraction(P)[0]
R=S.factor(S.resultant(fu,N,y))
Path('research/n4-sym-index-dressed-entropy/tmp/two_minority_k3_resultant_40.txt').write_text(str(R))
print('resultant=',R,flush=True)
