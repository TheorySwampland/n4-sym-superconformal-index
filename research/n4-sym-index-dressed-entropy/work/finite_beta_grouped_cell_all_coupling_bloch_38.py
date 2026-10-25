# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact all-coupling grouped-cell characteristic polynomial and Hurwitz test.

Arithmetic is in Q(r)[v]/(v^2 + (r-1)^2 v/(2r) + 1).
There is no rank cutoff, frequency grid, or floating-point inference.
"""

import itertools
import json
from pathlib import Path
import sympy as sp

r, t, x, s, lam = sp.symbols('r t x s lam')
K = sp.QQ.frac_field(r)
rr = K.convert(r)
aa = (rr - 1)**2 / (2*rr)

class Q:
    def __init__(self,a=0,b=0):
        self.a,self.b=K.convert(a),K.convert(b)
    def __add__(self,z):
        if not isinstance(z,Q): z=Q(z)
        return Q(self.a+z.a,self.b+z.b)
    __radd__=__add__
    def __neg__(self): return Q(-self.a,-self.b)
    def __sub__(self,z): return self+-z
    def __rsub__(self,z): return -self+z
    def __mul__(self,z):
        if not isinstance(z,Q): z=Q(z)
        return Q(self.a*z.a-self.b*z.b,self.a*z.b+self.b*z.a-aa*self.b*z.b)
    __rmul__=__mul__
    def inv(self):
        norm=self.a*self.a-aa*self.a*self.b+self.b*self.b
        return Q((self.a-aa*self.b)/norm,-self.b/norm)
    def __truediv__(self,z):
        if not isinstance(z,Q):z=Q(z)
        return self*z.inv()
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        out=Q(1)
        for j in range(n):out=out*self
        return out
    def __repr__(self):return str((K.to_sympy(self.a),K.to_sympy(self.b)))

def padd(a,b):
    return [(a[i] if i<len(a) else Q())+(b[i] if i<len(b) else Q()) for i in range(max(len(a),len(b)))]
def pmul(a,b):
    c=[Q() for _ in range(len(a)+len(b)-1)]
    for i,u in enumerate(a):
        for j,v in enumerate(b):c[i+j]=c[i+j]+u*v
    return c
def pdiff(a):
    return [j*a[j] for j in range(1,len(a))]
def det(mat):
    out=[Q()]
    n=len(mat)
    for p in itertools.permutations(range(n)):
        sign=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        term=[Q(sign)]
        for i in range(n):term=pmul(term,mat[i][p[i]])
        out=padd(out,term)
    return out

v=Q(0,1)
w=[v,Q(1),-rr*v,Q(-rr)]
A=[v,-(v+1),Q(1)]
B=[rr**2*v,rr*(v+1),Q(1)]
coupling=3*(rr-1)/(2*(rr+1))
equation=padd([Q()]+pdiff(pdiff(pmul(A,B))),pmul([Q(-3+2*coupling)],pmul(pdiff(A),B)))
equation=padd(equation,pmul([Q(-3-2*coupling)],pmul(A,pdiff(B))))
assert all(q.a==0 and q.b==0 for q in equation)
D=[[Q() for j in range(4)] for i in range(4)]
C=[[Q() for j in range(4)] for i in range(4)]
for i in range(4):
    for j in range(4):
        if i!=j:
            D[i][j]=-w[i]*w[j]/(2*(w[i]-w[j])**2)
            C[i][j]=w[j]/(2*(w[i]-w[j]))
    D[i][i]=-sum(D[i][j] for j in range(4) if i!=j)
M=[[[D[i][j],C[i][j]-Q(sp.Rational(1,4))*(i==j),Q(sp.Rational(1,4))*(i==j)] for j in range(4)] for i in range(4)]

def to_s(expr):
    residual=sp.Poly(expr,t)
    out=0
    while residual.degree()>0:
        n=residual.degree()
        assert n%2==0,n
        c=residual.LC()*(-1)**(n//2)
        out+=c*s**(n//2)
        residual=sp.Poly(sp.cancel(residual.as_expr()-c*(t*(1-t))**(n//2)),t)
    out+=residual.as_expr()
    return sp.factor(out)

coeff=[]
for k in range(1,5):
    poly=[Q()]
    for idx in itertools.combinations(range(4),k):
        poly=padd(poly,pmul([Q((-1)**k)],det([[M[i][j] for j in idx] for i in idx])))
    assert all(v.b==0 for v in poly),poly
    expr=sum(K.to_sympy(v.a)*t**j for j,v in enumerate(poly))
    sr=to_s(expr)
    sl=sp.factor(sr.subs(r,(3+2*lam)/(3-2*lam)))
    coeff.append(sl)
A3,A2,A1,A0=coeff
h=sp.symbols('h')
certificate={
    'quadratic_relation':'2*r*v**2+(r-1)**2*v+2*r=0',
    'lambda':'3*(r-1)/(2*(r+1))',
    'h':'1-lambda**2',
    's':'theta*(1-theta)',
    'cell_equation_exact':True,
    'characteristic_lambda':[str(c) for c in coeff],
    'positive_polynomial':{},
}
det_h=None
for name,expr in [('A3',A3),('A2',A2),('A1',A1),('A0/s',A0/s),('H2',A3*A2-A1),('H3',A3*A2*A1-A1**2-A3**2*A0)]:
    pp=sp.Poly(sp.expand(expr),lam)
    assert all(k[0]%2==0 for k,c in pp.terms())
    hh=sp.factor(sum(c*(1-h)**(k[0]//2) for k,c in pp.terms()))
    numerator,denominator=sp.fraction(hh)
    pol=sp.Poly(numerator,h,s)
    assert all(c>0 for c in pol.coeffs()),(name,hh)
    certificate['positive_polynomial'][name]={
        'numerator':str(sp.expand(numerator)),
        'denominator':str(denominator),
        'coefficient_count':len(pol.coeffs()),
        'all_coefficients_strictly_positive':True,
    }
    if name=='A0/s':
        det_h=sp.Poly(numerator,h)
assert sp.factor(sp.diff(A0,s).subs(s,0)-A1.subs(s,0))==0
certificate['acoustic_slope_exact']=-1
hh3,hh2,hh1,hh0=det_h.all_coeffs()
hurwitz_h=sp.Poly(sp.expand(hh2*hh1-hh3*hh0),s)
assert all(c>0 for c in hurwitz_h.all_coeffs())
certificate['determinant_as_h_polynomial_hurwitz']={
    'cubic_hurwitz_difference':str(hurwitz_h.as_expr()),
    'all_s_coefficients_positive':True,
    'consequence':'No nonzero-frequency Bloch zero for Re(1-lambda**2)>=0 on the regular branch',
}
optical=sp.factor(A1.subs(s,0).subs(lam**2,1-h))
assert sp.factor(optical-(8*h+1)*(4*h+5)**2/1296)==0
certificate['optical_endpoint_factor']=str(optical)
certificate['physical_endpoint_characteristic_matches_batch29']=all(
    sp.factor(c.subs(lam,1)-d)==0 for c,d in zip(coeff,[
        s+sp.Rational(1,2),
        3*s**2/8+s/2+sp.Rational(35,432),
        s**3/16+5*s**2/32+35*s/432+sp.Rational(25,1296),
        s*(81*s**3+324*s**2+540*s+400)/20736,
    ])
)
assert certificate['physical_endpoint_characteristic_matches_batch29']
output=Path(__file__).with_suffix('.json')
output.write_text(json.dumps(certificate,indent=2)+'\n')
print('Exact cell identity, characteristic polynomial, positive Hurwitz coefficients, and acoustic slope: PASS')
