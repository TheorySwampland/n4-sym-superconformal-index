"""Exact rational bounds used in finite-beta-source.md.

Run with: uv run python research/n4-sym-index-dressed-entropy/tmp/finite-beta-source-check.py
"""

from fractions import Fraction as F
from decimal import Decimal,localcontext,ROUND_FLOOR
D=10**30
def down(x):return F(x.numerator*D//x.denominator,D)
def up(x):return -down(-x)
def sqrtbounds(x):
 with localcontext() as c:
  c.prec=80;n=int(((Decimal(x.numerator)/Decimal(x.denominator)).sqrt()*D).to_integral_value(rounding=ROUND_FLOOR))
 lo=F(n,D);hi=F(n+1,D);assert lo*lo<=x<=hi*hi;return lo,hi
def atanbounds(x,N):
 S=sum(((-1)**j*x**(2*j+1)/F(2*j+1) for j in range(N)),F(0));T=(-1)**N*x**(2*N+1)/F(2*N+1)
 return down(min(S,S+T)),up(max(S,S+T))
a,b=atanbounds(F(1,5),30);c,d=atanbounds(F(1,239),10);piL=16*a-4*d;piU=16*b-4*c
def expbounds(x,N=120):
 assert x>=0;t=F(1);S=t
 for j in range(1,N+1):t=t*x/j;S+=t
 nex=t*x/(N+1);assert x<N+2
 return down(S),up(S+nex/(1-x/F(N+2)))
def emb(x):
 a,b=expbounds(x);return down(1/b),up(1/a)
s2L,s2U=sqrtbounds(F(2));alL=1+s2L/8;alU=1+s2U/8;beL=1/alU;beU=1/alL
s15L,s15U=sqrtbounds(F(15));CL,CU=sqrtbounds(F(75,2));EL=sqrtbounds(alL)[0]-1;EU=sqrtbounds(alU)[1]-1
BL=5*s15L/4;baseL=BL-CU*EU
gapL=[2*piL*baseL,2*piL*baseL/5,8*piL*baseL/5,2*piL*(2*BL/5-2*CU*EU/5-(alU-1)/2),2*piL*(3*BL/5-3*CU*EU/5-(alU-1)/2)]
g=list(map(F,['27.15','5.43','21.72','10.30','15.73']));assert all(x>y for x,y in zip(gapL,g));print('gap lower',[float(x) for x in gapL],flush=True)
H,T1,R1,T2,R2=[emb(x)[1] for x in g];B=[]
for m in range(1,13):
 ds=[]
 for lo,hi in [(m*alL,m*alU),(m*beL,m*beU)]:
  n=round(float((lo+hi)/2));assert F(n)-F(1,2)<lo<hi<F(n)+F(1,2);assert not lo<=n<=hi
  ds.append(min(abs(lo-n),abs(hi-n)))
 den=1-emb(2*piL*min(ds))[1]
 B.append(up(((R1**m+T1**m+2*R2**m+2*T2**m)/den+H**m)/(m*(1-H**m))))
print('B upper',[float(v) for v in B],flush=True)
C=up((2*(1+emb(F('16.29'))[1]+2*emb(F('10.30'))[1]+2*emb(F('4.87'))[1])+emb(F('21.72'))[1])/(1-H));assert C<F('2.04');print('C upper',float(C),flush=True)
for h,bound in [(F(0),F('.356')),(F(1,2),F('.603')),(F(1),F('1.045')),(F(2),F('3.802'))]:
 eh=expbounds(h)[1];partial=4*sum((eh**m*sqrtbounds(v)[1] for m,v in enumerate(B,1)),F(0));rho=emb(F('2.715')-h)[1];tail=4*sqrtbounds(F('2.04'))[1]*rho**13/(1-rho);total=partial+tail
 assert total<bound
 print('h,partial,tail,total',float(h),float(partial),float(tail),float(total),flush=True)
astar=2*sum(B,F(0))+2*F('2.04')*T1**13/(1-T1);assert astar<F('.014595');print('a_star upper',float(astar),flush=True)
