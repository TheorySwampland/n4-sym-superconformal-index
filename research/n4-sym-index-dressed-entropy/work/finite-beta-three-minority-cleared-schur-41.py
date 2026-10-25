# /// script
# requires-python = ">=3.11"
# dependencies = ["sympy==1.14.0", "python-flint>=0.8"]
# ///
"""Construct the compact 3x3 Schur matrix in the seven-state accessory algebra.

The program preserves the complete matrix and deliberately does not expand
its determinant or claim a nonzero-frequency stability certificate.
"""
import sympy as S
from pathlib import Path
import json,time
L,t=S.symbols('L t');base=Path(__file__).parent
data=json.loads((base/'finite-beta-three-minority-accessory-algebra-41.json').read_text())
F=S.QQ.frac_field(L);P=F.poly_ring(t)
fzero=F.zero;fone=F.one;pzero=P.zero;pone=P.one
lam=P.convert(F.gens[0],F);theta=P.gens[0]
N=7;stamp=time.monotonic()
def fmat(name):return [[F.from_sympy(S.sympify(v)) for v in row] for row in data['multiplication'][name]]
Mr=fmat('r');Mq=fmat('q')
def mm(A,B):
 return [[sum((A[i][k]*B[k][j] for k in range(N) if A[i][k] and B[k][j]),fzero) for j in range(N)] for i in range(N)]
I=[[fone if i==j else fzero for j in range(N)] for i in range(N)]
Mq2=mm(Mq,Mq)
Ms=[I,Mr,Mq,mm(Mr,Mr),mm(Mr,Mq),Mq2,mm(Mq2,Mq)]
Ms=[[[P.convert(v,F) for v in row] for row in mat] for mat in Ms]
zero=(pzero,)*N;one=(pone,)+(pzero,)*(N-1)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(a,c):return tuple(x*c for x in a)
def gen(a,index):
 M=Ms[index]
 return tuple(sum((M[i][j]*a[j] for j in range(N) if M[i][j] and a[j]),pzero) for i in range(N))
def mul(a,b):
 out=[pzero]*N
 for i in range(N):
  if not a[i]:continue
  M=Ms[i]
  for j in range(N):
   if not b[j]:continue
   prod=a[i]*b[j]
   for k in range(N):
    if M[k][j]:out[k]+=prod*M[k][j]
 return tuple(out)
def Ai(a,i):
 return a if i in (2,3) else gen(a,1 if i==1 else 2)
def log(msg):print(msg,'seconds',round(time.monotonic()-stamp,2),flush=True)
log('Seven-state multiplication ready')
# Stationary B coefficients with A=z^3+z^2+r*z+q.
c={5:one,6:zero,7:zero}
for j in range(4,-1,-1):
 d=j+3;Q=d*(d-8)
 v=add(scale(c[j+1],Q+lam*(16-3*d)),scale(gen(c[j+2],1),Q+lam*(8-3*d)))
 v=add(v,scale(gen(c[j+3],2),Q-3*lam*d))
 c[j]=scale(v,P.exquo(-pone,(j-5)*(j+3-3*lam)))
log('Stationary B ready')
U=[(j+theta-5)*(j+theta+3-3*lam) for j in range(5)]
def prod(xs):
 out=pone
 for x in xs:out*=x
 return out
def source(d,h):
 j=d-h
 if j<0 or j>5:return zero
 x=d+theta
 return scale(c[j],x*(x-8)+lam*(8*h+5*theta-3*d))
def vf(d,i):
 x=d+theta
 return x*(x-8)+lam*(8*i-3*x)
Gamma=[[zero for h in range(3)] for d in range(3)]
for h in range(3):
 m=2+h;W={j:zero for j in range(m+1,m+4)}
 for j in range(m,-1,-1):
  d=j+3
  out=scale(source(d,h),-prod(U[j+1:m+1]))
  out=sub(out,scale(W[j+1],vf(d,2)))
  if j+1<=m:out=sub(out,scale(gen(W[j+2],1),vf(d,1)*U[j+1]))
  if j+2<=m:out=sub(out,scale(gen(W[j+3],2),vf(d,0)*U[j+1]*U[j+2]))
  W[j]=out
 delta=prod(U[:m+1])
 for d in range(3):
  out=scale(source(d,h),delta)
  for j in range(d+1):out=add(out,scale(Ai(W[j],d-j),vf(d,d-j)*prod(U[:j])))
  Gamma[d][h]=out
 log(f'Cleared column {h} ready')
# Preserve the compact matrix; do not expand its determinant.
payload={"basis":data["basis"],"Gamma":[[[str(P.to_sympy(v)) for v in Gamma[d][h]] for h in range(3)] for d in range(3)],"physical_dimension":8,"relative_algebra_dimension":7,"column_frequency_degree_bounds":[8,10,12],"identity":"det(H_theta)=det(Gamma)/((U0*U1*U2)^2*U3)","determinant_expanded":False}
Path(__file__).with_suffix(".json").write_text(json.dumps(payload,indent=2)+"\n")
log("Compact cleared Schur matrix saved; determinant expansion omitted")
