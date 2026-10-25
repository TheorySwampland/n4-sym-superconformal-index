# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "python-flint==0.8.0"]
# ///
"""Finish the cached Schur determinant with global scalar denominator clearing."""
import sympy as S
from flint import fmpq, fmpq_poly, fmpq_mpoly_ctx
from pathlib import Path
import json,time
L,t=S.symbols('L t');F=S.QQ.frac_field(L);P=F.poly_ring(t)
unit=Path('research/n4-sym-index-dressed-entropy');work=unit/'work';tmp=unit/'tmp'
alg=json.loads((work/'finite-beta-three-minority-accessory-algebra-41.json').read_text())
gam=json.loads((work/'finite-beta-three-minority-cleared-schur-41.json').read_text())
stamp=time.monotonic();ctx=fmpq_mpoly_ctx.get(('L','t'));zpoly=fmpq_poly();opoly=fmpq_poly([1]);zero=ctx.constant(0)
def log(*msg):print(*msg,'seconds',round(time.monotonic()-stamp,2),flush=True)
def up(poly):
 d=poly.to_dict();n=max((key[0] for key in d),default=-1)
 arr=[fmpq(0)]*(n+1)
 for key,value in d.items():arr[key[0]]=fmpq(str(value))
 return fmpq_poly(arr)
def pair(value):return up(value.numer),up(value.denom)
def monic(p):return p*(1/p[p.degree()])
def lcm(a,b):return monic((a//a.gcd(b))*b)
def parse_matrix(name):
 return [[pair(F.from_sympy(S.sympify(v))) for v in row] for row in alg['multiplication'][name]]
rawr=parse_matrix('r');rawq=parse_matrix('q');T=opoly
for M in (rawr,rawq):
 for row in M:
  for n,d in row:T=lcm(T,d)
Nr=[[n*(T//d) for n,d in row] for row in rawr]
Nq=[[n*(T//d) for n,d in row] for row in rawq]
def mm(A,B):
 return [[sum((A[i][k]*B[k][j] for k in range(7) if A[i][k] and B[k][j]),zpoly) for j in range(7)] for i in range(7)]
T2=T*T;T3=T2*T;Nq2=mm(Nq,Nq)
M0=[[T3 if i==j else zpoly for j in range(7)] for i in range(7)]
Ns=[M0,[[v*T2 for v in row] for row in Nr],[[v*T2 for v in row] for row in Nq],[[v*T for v in row] for row in mm(Nr,Nr)],[[v*T for v in row] for row in mm(Nr,Nq)],[[v*T for v in row] for row in Nq2],mm(Nq2,Nq)]
def embed(p):return ctx.from_dict({(j,0):v for j,v in enumerate(p.coeffs()) if v})
Ns=[[[embed(v) for v in row] for row in M] for M in Ns]
log('Structure common denominator degree',T.degree())
# All entries of Gamma share one scalar lambda denominator D.
parsed=[];D=opoly
for row in gam['Gamma']:
 outrow=[]
 for entry in row:
  out=[]
  for value in entry:
   p=P.from_sympy(S.sympify(value));rec={}
   for power,coef in p.items():
    n,d=pair(coef);rec[power[0]]=(n,d);D=lcm(D,d)
   out.append(rec)
  outrow.append(out)
 parsed.append(outrow)
Gamma=[]
for row in parsed:
 outrow=[]
 for entry in row:
  out=[]
  for rec in entry:
   dd={}
   for power,(n,d) in rec.items():
    poly=n*(D//d)
    for j,v in enumerate(poly.coeffs()):
     if v:dd[(j,power)]=v
   out.append(ctx.from_dict(dd))
  outrow.append(tuple(out))
 Gamma.append(outrow)
log('Gamma common denominator degree',D.degree(),'entry degrees',max(v.degrees()[0] for row in Gamma for entry in row for v in entry if v),max(v.degrees()[1] for row in Gamma for entry in row for v in entry if v))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,b):
 out=[zero]*7
 for i in range(7):
  if not a[i]:continue
  for j in range(7):
   if not b[j]:continue
   prod=a[i]*b[j]
   for k in range(7):
    if Ns[i][k][j]:out[k]+=prod*Ns[i][k][j]
 return tuple(out)
co0=sub(mul(Gamma[1][1],Gamma[2][2]),mul(Gamma[1][2],Gamma[2][1]));log('Cofactor 0')
co1=sub(mul(Gamma[1][0],Gamma[2][2]),mul(Gamma[1][2],Gamma[2][0]));log('Cofactor 1')
co2=sub(mul(Gamma[1][0],Gamma[2][1]),mul(Gamma[1][1],Gamma[2][0]));log('Cofactor 2')
raw=add(sub(mul(Gamma[0][0],co0),mul(Gamma[0][1],co1)),mul(Gamma[0][2],co2))
W=D**3*T**6
log('Raw determinant degrees',max(v.degrees()[0] for v in raw),max(v.degrees()[1] for v in raw),'scalar denominator degree',W.degree())
lam,theta=ctx.gens();U=[(j+theta-5)*(j+theta+3-3*lam) for j in range(5)]
V=(U[0]*U[1]*U[2])**2*U[3];s=theta*(1-theta)
reduced=[]
for v in raw:
 quotient=v//V;assert quotient*V==v
 acoustic=quotient//s;assert acoustic*s==quotient
 reduced.append(acoustic)
log('Schur divisor and acoustic factor removed')
coeff=[[zpoly for i in range(7)] for j in range(8)]
for i,p in enumerate(reduced):
 while p:
  d=p.degrees()[1];assert d%2==0
  terms={power[0]:value for power,value in p.to_dict().items() if power[1]==d}
  arr=[fmpq(0)]*(max(terms,default=-1)+1)
  for degree,value in terms.items():arr[degree]=value*((-1)**(d//2))
  c=fmpq_poly(arr);coeff[d//2][i]+=c;p-=embed(c)*s**(d//2)
log('Reflection conversion complete')
common=W
for row in coeff:
 for v in row:
  if v:common=common.gcd(v)
W=W//common;coeff=[[v//common for v in row] for row in coeff]
log('Common cancellation degree',common.degree(),'final denominator degree',W.degree(),'numerator max degree',max(v.degree() for row in coeff for v in row if v))
record={'batch':42,'basis':alg['basis'],'physical_dimension':8,'relative_algebra_dimension':7,'identity':'det(H_theta)=s*sum_j s^j sum_i numerator[j][i](lambda)*basis[i]/denominator(lambda); coefficient j=7 is det(K)','denominator_coefficients_ascending_lambda':[str(v) for v in W.coeffs()],'numerator_coefficients_ascending_s_basis_lambda':[[[str(c) for c in v.coeffs()] for v in row] for row in coeff],'structure_denominator_coefficients_ascending_lambda':[str(v) for v in T.coeffs()],'Gamma_denominator_coefficients_ascending_lambda':[str(v) for v in D.coeffs()],'initial_scalar_denominator_degree':int(D.degree()*3+T.degree()*6),'common_cancellation_degree':int(common.degree()),'seconds':time.monotonic()-stamp,'scan_used':False}
(work/'finite-beta-three-minority-bloch-polynomial-42.json').write_text(json.dumps(record,indent=2)+'\n')
log('Exact degree-seven Bloch polynomial saved')
