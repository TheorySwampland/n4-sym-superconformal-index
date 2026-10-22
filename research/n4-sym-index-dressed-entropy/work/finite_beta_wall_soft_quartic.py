import itertools
import argparse
import json
from functools import lru_cache
import sympy as s
ap = argparse.ArgumentParser()
ap.add_argument("--output")
args = ap.parse_args()
A,B,u,Z=s.symbols("A B u Z")
cs={1:2,-1:-2,-2:1,2:-1}
def fac(x): return s.factor(x)
@lru_cache(None)
def ft(l,typ,jj):
    Bl=B**l;Zl=Z**l
    C=fac(sum(c*Bl**(-h) for h,c in cs.items()))
    if typ in ("zero","inf"):
        K=s.S(0) if l==0 else C*(Zl if typ=="inf" else 1)/(Zl-1)
        return fac((l*u)**jj*K)
    z=s.Integer(typ)
    K=sum(c*Bl**(-h)*A**h/(z-A**h) for h,c in cs.items())
    if l:K+=C*Zl/(Zl-1)
    if jj==0:return fac(K)
    K1=sum(-c*Bl**(-h)*A**h*z/(z-A**h)**2 for h,c in cs.items())
    if jj==1:return fac(K1+l*u*K)
    K2=sum(c*Bl**(-h)*A**h*z*(z+A**h)/(z-A**h)**3 for h,c in cs.items())
    return fac(K2+2*l*u*K1+(l*u)**2*K)
def ty(aa,bb):return 1 if aa==bb else (-1 if aa>0 and bb>0 else ("inf" if aa==0 else "zero"))
def MM(l):
    U=ft(0,1,0)-ft(l,1,0)
    Dm=ft(0,-1,0)
    return s.Matrix([[U,-2*ft(l,"inf",0)],[-ft(l,"zero",0),U+Dm-ft(l,-1,0)]]).applyfunc(fac)
U=fac(ft(0,1,0)-ft(1,1,0))
p=fac(2*ft(1,"inf",0)/U)
q=fac(2*ft(-1,"inf",0)/U)
Zmass=fac(((B-A)*(B-A*A)/((A*B-1)*(A*A*B-1)))**2)
# Impose the exact nodal mass crossing before forming higher vertices.
subs={Z:Zmass}
pp=fac(p.subs(subs));qq=fac(q.subs(subs))
@lru_cache(None)
def fm(l,typ,jj):return fac(ft(l,typ,jj).subs(subs))
vp=[pp,s.S.One,s.S.One];vm=[qq,s.S.One,s.S.One]
bare=0
for aa in range(3):
    for bb in range(3):
        part=0
        for i in range(3):
            for j in range(3):
                part+=(-1)**(i+j)*s.binomial(2,i)*s.binomial(2,j)*vp[aa]**(2-i)*vm[aa]**(2-j)*vp[bb]**i*vm[bb]**j*fm(i-j,ty(aa,bb),2)
        bare+=fac(part)
bare=fac(bare/8)
bp=[];bm=[]
for aa in (0,1):
    bp.append(fac(sum(-2*vp[aa]*vp[bb]*fm(1,ty(aa,bb),1)+vp[bb]**2*fm(2,ty(aa,bb),1) for bb in range(3))))
    bm.append(fac(sum(-2*vm[aa]*vm[bb]*fm(-1,ty(aa,bb),1)+vm[bb]**2*fm(-2,ty(aa,bb),1) for bb in range(3))))
M2=MM(2).subs(subs).applyfunc(fac)
B2=B*B
minus=fac((B2-A)*(B2-A*A)-Zmass*(A*B2-1)*(A*A*B2-1))
plus=fac((B2-A)*(B2-A*A)+Zmass*(A*B2-1)*(A*A*B2-1))
det2=fac(-2*(B2-1)**4*minus*plus/(B2**4*(A-1)**2*(A+1)**2*(A*A+1)*(Zmass**2-1)))
sol=[fac((M2[1,1]*bp[0]-M2[0,1]*bp[1])/det2),fac((-M2[1,0]*bp[0]+M2[0,0]*bp[1])/det2)]
feedback=fac((bm[0]*sol[0]+2*bm[1]*sol[1])/4)
beta=fac(bare-feedback)
phi=A**4+A**3+A**2+A+1
def field_reduce(expr):
    num,den=s.fraction(s.cancel(expr))
    return s.rem(num*s.invert(den,phi,A),phi,A)
Psi=(A**6*B**2-4*A**4*B**3-A**4*B**2-4*A**4*B
     +A**3*B**4+4*A**3*B**3+6*A**3*B**2+4*A**3*B+A**3
     -4*A**2*B**3-A**2*B**2-4*A**2*B+B**2)
expected=16*A*(A*A-B)**2*(B-1)**2*(A*A*B-1)**2*(A*A+A+1)*Psi/(
    B**3*(A-1)**3*(A+1)**3*(A-B)**2*(A*A+1)**4*(A*B-1)**2)
assert fac(beta-expected)==0
assert s.diff(beta,u)==0
bracket=(B-A)**2*(B-A*A)**2-Z*(A*B-1)**2*(A*A*B-1)**2
expected_det=-2*(B-1)**4*bracket/(B**4*(A-1)**2*(A+1)**2*(A*A+1)*(Z-1))
assert fac(MM(1).det()-expected_det)==0
assert all(fac(v)==0 for v in MM(1).subs(subs)*s.Matrix([pp,1]))
assert all(fac(v)==0 for v in MM(-1).subs(subs)*s.Matrix([qq,1]))
C3=field_reduce(s.cancel(beta/(B-A*A)**2).subs(B,A*A)*A**4)
normalized=s.factor(beta/(pp*qq)**2)
C4=field_reduce(s.cancel(normalized/(B-A)**2).subs(B,A)*A*A)
assert C3==16*(1+2*A+2*A*A)
assert C4==1+2*A+2*A**3
report={
    "status":"exact symbolic identities verified",
    "mass_surface":str(Zmass),
    "right_kernel_first":str(pp),
    "left_kernel_first":str(qq),
    "quartic":str(beta),
    "bloch_parameter_derivative":str(s.diff(beta,u)),
    "class3_leading":str(C3),
    "class4_regular_frame_leading":str(C4),
    "class3_cyclotomic_norm":str(s.resultant(phi,C3,A)),
    "class4_cyclotomic_norm":str(s.resultant(phi,C4,A)),
    "sympy_version":s.__version__,
}
encoded=json.dumps(report,indent=2)+"\n"
if args.output:
    from pathlib import Path
    Path(args.output).write_text(encoded)
else:
    print(encoded,end="")
