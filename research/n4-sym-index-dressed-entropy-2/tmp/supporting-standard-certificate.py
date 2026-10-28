"""Exact fixed-point arithmetic for the eighteenth-root basic Bethe sector."""
from fractions import Fraction as F
from math import isqrt, factorial
import json


def atan_interval(x, n=45):
    s = sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n)), F(0))
    e = x**(2*n+1)/F(2*n+1)
    return (s-e, s) if n % 2 else (s, s+e)


def log_interval(x, n=110):
    z = (x-1)/(x+1)
    s = 2*sum((z**(2*j+1)/F(2*j+1) for j in range(n)), F(0))
    e = 2*z**(2*n+1)/(F(2*n+1)*(1-z*z))
    return s, s+e


def add(a,b): return a[0]+b[0], a[1]+b[1]
def neg(a): return -a[1], -a[0]
def sub(a,b): return add(a,neg(b))
def mul(a,b):
    p=[x*y for x in a for y in b]
    return min(p),max(p)
def inv(a):
    assert a[0]>0
    return 1/a[1],1/a[0]
def div(a,b): return mul(a,inv(b))
def const(x): return F(x),F(x)
def power(a,n):
    out=const(1)
    for j in range(n): out=mul(out,a)
    return out

def sqrt_one(x):
    scale=10**40
    k=isqrt(x.numerator*scale**2//x.denominator)
    lo,hi=F(k,scale),F(k+1,scale)
    assert lo*lo<=x<hi*hi
    return lo,hi

def sqrt_interval(a):
    return sqrt_one(a[0])[0],sqrt_one(a[1])[1]

a5=atan_interval(F(1,5)); a239=atan_interval(F(1,239))
pi=sub(mul(const(16),a5),mul(const(4),a239))
L=log_interval(F(4))
pi2=power(pi,2); L2=power(L,2)
num=mul(mul(const(F(136,27)),L),mul(pi2,sub(mul(const(95),pi2),mul(const(432),L2))))
den=power(add(mul(const(25),pi2),mul(const(144),L2)),2)
pressure=div(num,den)
s=div(sub(sqrt_interval(add(const(4),mul(const(3),div(pi2,L2)))),const(1)),const(3))
assert F(17,15)<s[0]<s[1]<F(57,50)
tolerance=mul(div(L,const(2)),mul(power(sub(s,const(1)),2),add(s,const(1))))
target=sub(div(mul(mul(const(8),pi),sqrt_interval(const(2))),const(75)),mul(const(F(1088,3375)),L))

enclosures={
    'basic_pressure': (F('0.0270078920178706'),F('0.0270078920178707')),
    'sharp_tolerance':(F('0.0270126062091537'),F('0.0270126062091538')),
    'rational_target_tolerance':(F('0.0270072867669839'),F('0.0270072867669840')),
}
values={'basic_pressure':pressure,'sharp_tolerance':tolerance,'rational_target_tolerance':target}
for key,(lo,hi) in enclosures.items():
    actual=values[key]
    assert lo<actual[0]<=actual[1]<hi
assert pressure[0]>F(27,1000)
assert pressure[0]>target[1]
assert pressure[1]<tolerance[0]
assert sub(tolerance,pressure)[0]>F('0.0000047141912830')
assert sub(pressure,target)[0]>F('0.0000006052508866')

# Entire regulator interval 0<=delta<=1/100.
assert F(4,3)<L[0]<L[1]<F(7,5)
assert F(3)<pi[0]
Dmax=F(25,576)+F(281,1200)**2
assert F(2,27)/Dmax>F(3,4)
assert F(17,27)/Dmax>5
assert F(76,121)/Dmax>5
assert sum((F(3,4)**j/F(factorial(j)) for j in range(4)),F(0))>2
assert sum((F(5)**j/F(factorial(j)) for j in range(7)),F(0))>100
assert F(1,2)*F(99,100)**2/(1+F(1,20000))>F(49,100)

print(json.dumps({'status':'PASS','method':'Exact rational interval arithmetic; alternating Machin series, positive atanh series, and integer square roots','enclosure':{k:[str(x) for x in v] for k,v in enclosures.items()},'uniform_modular_box':'|X1|<1/2, |X2|=|X3|<1/100, |Q|<1/20000, |1+a_m|>49/100','scope':'One isolated standard Bethe contribution only; no full-index pressure claim'},indent=2))
