from functools import cache
from fractions import Fraction
from math import factorial, prod
from collections import Counter
import time
@cache
def parts(n,m=None):
    if n==0:return ((),)
    if m is None:m=n
    return tuple((a,)+p for a in range(min(n,m),0,-1) for p in parts(n-a,a))
@cache
def removals(lam,k):
    out=[]
    for mu in parts(sum(lam)-k):
        if len(mu)>len(lam) or any(mu[i]>lam[i] for i in range(len(mu))):continue
        cells={(i,j) for i,a in enumerate(lam) for j in range(mu[i] if i<len(mu) else 0,a)}
        if not cells:continue
        if any((i+1,j) in cells and (i,j+1) in cells and (i+1,j+1) in cells for i,j in cells):continue
        reached={next(iter(cells))}
        while True:
            old=len(reached)
            reached|={b for i,j in reached for b in [(i+1,j),(i-1,j),(i,j+1),(i,j-1)] if b in cells}
            if len(reached)==old:break
        if len(reached)==len(cells):out.append((mu,(-1)**(len({i for i,j in cells})-1)))
    return tuple(out)
@cache
def char(lam,nu):
    if not nu:return int(not lam)
    return sum(sign*char(mu,nu[1:]) for mu,sign in removals(lam,nu[0]))
@cache
def z(nu):return prod(m**a*factorial(a) for m,a in Counter(nu).items())
def target_char(nu):
    coeff=[1,0,0,0]
    for m in nu:
        for k in range(3,m-1,-1):coeff[k]+=coeff[k-m]
    return coeff[3]-coeff[2]
def B(lam):
    seq=(0,)+lam;beta=[a-i for i,a in enumerate(seq)]
    if len(set(beta))<len(beta):return None,0
    inv=sum(beta[i]<beta[j] for i in range(len(beta)) for j in range(i+1,len(beta)))
    out=tuple(a+i for i,a in enumerate(sorted(beta,reverse=True)))
    out=tuple(a for a in out if a)
    return out,(-1)**inv
for d in range(6,16):
    start=time.monotonic();P=parts(d)
    weights=[(nu,Fraction(target_char(nu),z(nu))) for nu in P if target_char(nu)]
    def kron(lam,mu):
        return sum((w*char(lam,nu)*char(mu,nu) for nu,w in weights),Fraction())
    T=[Fraction(),Fraction()];counts=[0,0]
    for l in P:
        m,s=B(l)
        if not s:continue
        g=kron(l,m);T[0]+=s*g;counts[0]+=bool(g)
        n,t=B(m)
        if t:
            h=kron(l,n);T[1]+=s*t*h;counts[1]+=bool(h)
    print('d=',d,'mu=',(d-3,3),'Tr KB=',T[0],'Tr KB2=',T[1],'xi2=',T[1]-T[0],'nonzero_pairs=',counts,'seconds=',round(time.monotonic()-start,3),flush=True)
