# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""Superspace evaluation of the null principal KK scalar R^4 Hessian.

This evaluates the four-external-derivative class on the leading null shell.
It does not evaluate the lower-derivative quadratic kernel or background shift.
"""
from itertools import combinations
from fractions import Fraction
from collections import defaultdict
import json
import numpy as np

eta = [-1] + [1]*9
I2=np.eye(2,dtype=complex)
paulis=(np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex))
Z=np.diag([1,-1]).astype(complex)
def kron(items):
    out=np.ones((1,1),complex)
    for a in items: out=np.kron(out,a)
    return out
E=[kron([Z]*n+[s]+[I2]*(4-n)) for n in range(5) for s in paulis]
g=[1j*E[9],*E[:9]]
C=g[0]@g[2]@g[4]@g[6]@g[8]
chi=g[0]
for a in range(1,10): chi=chi@g[a]
pos=np.flatnonzero(np.diag(chi).real==1)

def parity(seq):
    return -1 if sum(seq[i]>seq[j] for i in range(len(seq)) for j in range(i+1,len(seq)))%2 else 1

def wedge_sign(a,b):
    neg=0
    while a:
        bit=a&-a
        neg+=(b&(bit-1)).bit_count()
        a-=bit
    return -1 if neg%2 else 1

def poly_add(out,pol,c=1):
    for m,v in pol.items(): out[m]+=c*v

def wedge_small(a,b):
    out=defaultdict(complex)
    for am,av in a.items():
        for bm,bv in b.items():
            if not am&bm: out[am|bm]+=wedge_sign(am,bm)*av*bv
    return {m:v for m,v in out.items() if v}

triples=list(combinations(range(10),3))
forms={}
for tri in triples:
    B=(C@g[tri[0]]@g[tri[1]]@g[tri[2]])[np.ix_(pos,pos)]
    assert np.array_equal(B.T,-B)
    forms[tri]={(1<<i)|(1<<j):2*B[i,j] for i in range(16) for j in range(i+1,16) if B[i,j]}
form_product={}
def get_product(a,b):
    if len(set(a))<3 or len(set(b))<3: return {}
    sa,sb=parity(a),parity(b)
    aa,bb=tuple(sorted(a)),tuple(sorted(b))
    if aa>bb: aa,bb=bb,aa
    key=(aa,bb)
    if key not in form_product: form_product[key]=wedge_small(forms[aa],forms[bb])
    return form_product[key],sa*sb

def add_pair(out,a,b,c):
    if len(set(a))<3 or len(set(b))<3: return
    prod,sign=get_product(a,b)
    poly_add(out,prod,c*sign)

def round_gaussian(pol):
    out={}
    for m,v in pol.items():
        ar,ai=round(v.real),round(v.imag)
        assert v.real==ar and v.imag==ai,(m,v)
        if ar or ai: out[m]=(ar,ai)
    return out

def square_exact(pol):
    out={}
    items=list(pol.items())
    for i,(am,(ar,ai)) in enumerate(items):
        for bm,(br,bi) in items[i+1:]:
            if am&bm: continue
            sign=2*wedge_sign(am,bm)
            rr=sign*(ar*br-ai*bi); ii=sign*(ar*bi+ai*br)
            m=am|bm
            old=out.get(m,(0,0)); out[m]=(old[0]+rr,old[1]+ii)
    return {m:v for m,v in out.items() if v!=(0,0)}
FULL=(1<<16)-1
def top_exact(a,b):
    rr=ii=0
    for am,(ar,ai) in a.items():
        z=b.get(FULL^am)
        if z is not None:
            br,bi=z; sign=wedge_sign(am,FULL^am)
            rr+=sign*(ar*br-ai*bi); ii+=sign*(ar*bi+ai*br)
    return rr,ii

def curvature_form(R):
    # Return 4Q_R=2 sum_{M<N,Q<R,P} eta_PP R_MNQR B_MNP B_QRP.
    out=defaultdict(complex)
    for (m,n,q,r),val in R.items():
        if not val: continue
        for p in range(10): add_pair(out,(m,n,p),(q,r,p),2*eta[p]*val)
    return out

def pair_tensor_from_diagonal(vals):
    return {(a,b,a,b):v for (a,b),v in vals.items()}
C0diag={}
for a,b in combinations(range(5),2):
    v=3 if (a,b)==(0,1) else (-1 if a<2 else 1)
    C0diag[(a,b)]=eta[a]*eta[b]*v
Q0=round_gaussian(curvature_form(pair_tensor_from_diagonal(C0diag)))
Q02=square_exact(Q0)
base=top_exact(Q02,Q02)
print('background',len(Q0),len(Q02),base,flush=True)
assert base[1]==0 and base[0]!=0


def delta_riemann(p,Y,H):
    h=np.zeros((10,10))
    for a in range(5): h[a,a]=-3*Y*eta[a]
    h[5:,5:]=H
    pp=list(p)+[0]*5
    out={}
    # delta R_abcd = 1/2 (h_ad,bc+h_bc,ad-h_ac,bd-h_bd,ac).
    for a,b in combinations(range(10),2):
        for c,d in combinations(range(10),2):
            v=(h[a,d]*pp[b]*pp[c]+h[b,c]*pp[a]*pp[d]
               -h[a,c]*pp[b]*pp[d]-h[b,d]*pp[a]*pp[c])/2
            if v: out[(a,b,c,d)]=v
    return out

def eps_value(seq,full):
    if set(seq)!=set(full) or len(set(seq))<len(seq): return 0
    return parity(seq)

def delta_five(p,v):
    out={}
    for inds in combinations(range(10),5):
        ext=[x for x in inds if x<5]; inte=[x for x in inds if x>=5]
        value=0
        if len(ext)==4:
            missing=next(x for x in range(5) if x not in ext)
            value=2*v[inte[0]-5]*eps_value(ext+[missing],range(5))*eta[missing]*p[missing]
        elif len(ext)==1:
            missing=next(x for x in range(5,10) if x not in inte)
            value=-2*p[ext[0]]*eps_value(inte+[missing],range(5,10))*v[missing-5]
        if value: out[inds]=value
    return out

def flux_form(p,v):
    out=defaultdict(complex)
    f=delta_five(p,v)
    # 4Q_DF=i sum_{M,N<P,Q<R<S} partial_M F_NPQRS B_MNP B_QRS.
    for inds,val in f.items():
        for pair in combinations(inds,2):
            tri=tuple(x for x in inds if x not in pair)
            sgn=parity(pair+tri)
            for m in range(5):
                if p[m]: add_pair(out,(m,*pair),tri,1j*p[m]*val*sgn)
    return out

def principal(p,Y,H,v):
    R=curvature_form(delta_riemann(p,Y,H))
    F=flux_form(p,v)
    total=defaultdict(complex); poly_add(total,R); poly_add(total,F)
    values=[]
    for pol in (R,F,total):
        sq=square_exact(round_gaussian(pol)); result=top_exact(Q02,sq)
        values.append((Fraction(180*6*result[0],base[0]),Fraction(180*6*result[1],base[0])))
    return values

cases={
'Y_Hdiag':(1,np.diag([9,0,0,0,0]),[0]*5),
'Htraceless':(0,np.diag([1,-1,0,0,0]),[0]*5),
'grad':(0,np.zeros((5,5)),[1,0,0,0,0]),
}
for direction,p in [('radial',[1,1,0,0,0]),('boundary',[1,0,1,0,0])]:
    for name,(Y,H,v) in cases.items():
        print(direction,name,principal(p,Y,H,v),flush=True)

def full_tensor_entry(R,a,b,c,d):
    if a==b or c==d: return 0
    sa=1 if a<b else -1; sb=1 if c<d else -1
    return sa*sb*R.get((min(a,b),max(a,b),min(c,d),max(c,d)),0)

def check_lift(p,Y,H,v):
    assert sum(eta[a]*p[a]**2 for a in range(5))==0
    assert np.trace(H)==9*Y
    R=delta_riemann(p,Y,H)
    for b in range(10):
        for d in range(10):
            assert sum(eta[a]*full_tensor_entry(R,a,b,a,d) for a in range(10))==0
    f=delta_five(p,v)
    for inds in combinations(range(10),5):
        comp=tuple(x for x in range(10) if x not in inds)
        star=parity(inds+comp)*np.prod([eta[x] for x in comp])*f.get(comp,0)
        assert star==f.get(inds,0),(inds,star,f.get(inds,0))

p=[5,3,4,0,0]; Y=5; H=np.diag([3,6,9,12,15]); v=[3,0,4,0,0]
check_lift(p,Y,H,v)
result=principal(p,Y,H,v)
metric_expected=4**4*(12*sum(x*x for x in H.flat)+324*Y**2)
flux_expected=4**4*96*sum(x*x for x in v)
assert result==[(metric_expected,0),(flux_expected,0),(metric_expected+flux_expected,0)],result
print('generic null consistency',result,flush=True)
Hoff=np.zeros((5,5)); Hoff[0,1]=Hoff[1,0]=1
check_lift([1,0,1,0,0],0,Hoff,[0,0,0,1,0])
result=principal([1,0,1,0,0],0,Hoff,[0,0,0,1,0])
assert result==[(24,0),(96,0),(120,0)]
print('off-diagonal and rotated profile',result,flush=True)
angular_metric=12*285+324
angular_flux=96*21
assert angular_metric==3744 and angular_flux==2016
assert angular_metric+angular_flux==5760
print(json.dumps({'angular_metric':angular_metric,'angular_five_form':angular_flux,
                  'angular_total':angular_metric+angular_flux,
                  'scope':'Coefficient of s^2 X^2 |p_boundary|^4 modulo the leading scalar equation; not the full quadratic kernel'},indent=2))

# An independent contraction of the stated pure Weyl invariant fixes the
# relative curvature convention; this is not a comparison to a fitted probe term.
def array4(R):
    out=np.zeros((10,10,10,10))
    for (a,b,c,d),v in R.items():
        out[a,b,c,d]=v; out[b,a,c,d]=-v
        out[a,b,d,c]=-v; out[b,a,d,c]=v
    return out

def direct_weyl4(c):
    args=[c,c,c,c]+[np.array(eta)]*8
    t1=np.einsum('hmnk,pmnq,hrsp,qrsk,h,m,n,k,p,q,r,s->',*args,optimize=True)
    t2=np.einsum('hkmn,pqmn,hrsp,qrsk,h,m,n,k,p,q,r,s->',*args,optimize=True)
    return t1+t2/2
c0=array4(pair_tensor_from_diagonal(C0diag))
c1=array4(delta_riemann([1,0,1,0,0],1,np.diag([9,0,0,0,0])))
w0=direct_weyl4(c0)
v1=(direct_weyl4(c0+c1)+direct_weyl4(c0-c1))/2-w0
v2=(direct_weyl4(c0+2*c1)+direct_weyl4(c0-2*c1))/2-w0
c2=(16*v1-v2)/12
assert w0==180 and c2==1296,(w0,c2)
print('direct pure-Weyl contraction',{'background':int(w0),'quadratic':int(c2)})
