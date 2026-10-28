from fractions import Fraction as F
from math import factorial

class I:
    def __init__(self,a,b=None):
        self.a=F(a); self.b=F(a if b is None else b)
        assert self.a<=self.b
    def __add__(self,o):
        o=o if isinstance(o,I) else I(o)
        return I(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return I(-self.b,-self.a)
    def __sub__(self,o):return self+-o if isinstance(o,I) else self+I(-o)
    def __rsub__(self,o):return I(o)+-self
    def __mul__(self,o):
        o=o if isinstance(o,I) else I(o)
        z=[self.a*o.a,self.a*o.b,self.b*o.a,self.b*o.b]
        return I(min(z),max(z))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=o if isinstance(o,I) else I(o)
        assert o.a>0 or o.b<0
        return self*I(1/o.b,1/o.a)
    def square(self):
        if self.a>=0:return I(self.a*self.a,self.b*self.b)
        if self.b<=0:return I(self.b*self.b,self.a*self.a)
        return I(0,max(self.a*self.a,self.b*self.b))

class C:
    def __init__(self,r,i=0):
        self.r=r if isinstance(r,I) else I(r);self.i=i if isinstance(i,I) else I(i)
    def __add__(self,o):
        o=o if isinstance(o,C) else C(o)
        return C(self.r+o.r,self.i+o.i)
    __radd__=__add__
    def __neg__(self):return C(-self.r,-self.i)
    def __sub__(self,o):return self+-o if isinstance(o,C) else self+C(-o)
    def __rsub__(self,o):return C(o)+-self
    def __mul__(self,o):
        o=o if isinstance(o,C) else C(o)
        return C(self.r*o.r-self.i*o.i,self.r*o.i+self.i*o.r)
    __rmul__=__mul__
    def __truediv__(self,o):
        o=o if isinstance(o,C) else C(o)
        den=o.r.square()+o.i.square();num=self*C(o.r,-o.i)
        return C(num.r/den,num.i/den)

pilo=F(333,106);pihi=F(355,113)
def s_poly(x,degree):return sum(((-1)**k*x**(2*k+1)/factorial(2*k+1) for k in range((degree+1)//2)),F(0))
def c_poly(x,degree):return sum(((-1)**k*x**(2*k)/factorial(2*k) for k in range(degree//2+1)),F(0))
def sc(divisor):
    lo=pilo/divisor;hi=pihi/divisor
    return I(s_poly(lo,7),s_poly(hi,9)),I(c_poly(hi,6),c_poly(lo,8))
s5,c5=sc(36);s15,c15=sc(12);s20,c20=sc(9)
x=C(c20,s20);u=C(-s5/4,c5/4);p=C(s15/4,-c15/4)
h=1-((1-u)*(1-u))/((1-p)*(1-p));g=(1-x)*h;f=x+g
E=f.r-1
H2=h.r.square()+h.i.square()
assert E.a>F(29,100)
assert H2.a>F(26,25)**2
print('PASS: Re(f1-1)>29/100; |h1|>26/25')
print('Certified decimal enclosure for Re(f1-1):',float(E.a),float(E.b))
print('Certified decimal enclosure for |h1|^2:',float(H2.a),float(H2.b))
z=F(3,5)
blog=2*sum((z**(2*k+1)/F(2*k+1) for k in range(20)),F(0))
berr=2*z**41/(41*(1-z*z))
assert blog>F(693,500) and blog+berr<F(1387,1000)
Dhi=F(25,576)+(F(1387,1000)/(2*pilo))**2
assert F(693,500)/(18*Dhi)>F(5,6)
s=F(5,6)
assert 1+s+s*s/2+s*s*s/6>F(25,11)
print('PASS: boundary modular |A|<11/25, hence rational Jacobian |lambda_k|>N/4')
