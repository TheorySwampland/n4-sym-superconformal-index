"""Rational interval certificate for the displayed Colombo action family.

This certifies a maximum of an action formula, not signed-index dominance.
Run: uv run python <this-file>
"""
from fractions import Fraction as F
import json

def add(a,b):return a[0]+b[0],a[1]+b[1]
def scale(a,c):return (a[0]*c,a[1]*c) if c>=0 else (a[1]*c,a[0]*c)
def mul(a,b):
 v=[x*y for x in a for y in b];return min(v),max(v)
def inv(a):
 assert a[0]>0
 return 1/a[1],1/a[0]
def arctan_interval(x,n):
 s=sum((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(n))
 t=(-1)**n*x**(2*n+1)/F(2*n+1)
 return min(s,s+t),max(s,s+t)
PI=add(scale(arctan_interval(F(1,5),20),16),scale(arctan_interval(F(1,239),6),-4))
PI2=mul(PI,PI)

def frac(x):return x-x.numerator//x.denominator
def b2(x):return x*x-x+F(1,6)
def b3(x):return x*(x-F(1,2))*(x-1)
def certificate(theta=F(13,10),L=50):
 u=-F(5*L,4*(L+1));K=F(3*L,2*(L+1))*theta
 cv=[F(s+1,L) for s in range(L)]
 cc=[F(3*s-2*L+1,3*L) for s in range(L)]
 C=sum(x**3+3*y**3 for x,y in zip(cv,cc))
 Bmax=sum(abs(x)+3*abs(y) for x,y in zip(cv,cc))/6
 Amax=F(L,5) # |B3| <=1/(12sqrt3)<1/20, four L terms.
 v2=scale(inv(PI2),K*K)
 def value(m,n):
  xv=[frac(-n*c) for c in cv];xc=[frac(F(2*m,3)-n*c) for c in cc]
  A=sum(b3(x)+3*b3(y) for x,y in zip(xv,xc))
  B=sum(c*b2(x)+3*d*b2(y) for c,d,x,y in zip(cv,cc,xv,xc))
  X=m*u+n;D=add((X*X,X*X),scale(v2,m*m));Di=inv(D)
  out=add((C/3,C/3),scale(Di,-B))
  out=add(out,scale(mul(Di,Di),-F(2,3)*A*X))
  return scale(out,K)
 rows=[(value(m,n),m,n) for m in [1,2] for n in range(-2,7)]
 winner=max(rows,key=lambda x:x[0][0])
 # For m>=3 use |X|/(X²+a²)² <=1/(2a³).
 m=3;tail_m=K*C/3+PI[1]**2*Bmax/(m*m*K)+PI[1]**3*Amax/(3*m**3*K*K)
 # For m1,2 and n outside[-2,6], |m*u+n|>3.
 R=F(3);tail_n=K*(C/3+Bmax/R**2+F(2,3)*Amax/R**3)
 second=max([v[1] for v,m,n in rows if (m,n)!=(winner[1],winner[2])]+[tail_m,tail_n,F(0),K*C/3])
 assert winner[0][0]>second
 return {'theta':str(theta),'L':L,'winner':[winner[1],winner[2]],'rate_interval':[str(x) for x in winner[0]],'rate_decimal':[float(x) for x in winner[0]],'competing_upper':float(second),'m_ge_3_upper':float(tail_m),'n_tail_upper':float(tail_n),'surface_rate':float(K*C/3),'Bmax':str(Bmax),'candidate_count':len(rows)}
if __name__=='__main__':
 out=certificate();print(json.dumps(out,indent=2))
