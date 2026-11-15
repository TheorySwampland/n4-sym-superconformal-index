# /// script
# dependencies = ["numpy>=2.0", "sympy>=1.13"]
# ///
"""Complete linear compact-gauge supercurvature for the actual s_3 KK mode.

This evaluates 6 Q0^2 Q1^2. It does not include Q0^3 Q2 or density
variations. The prior principal calculator supplies the fixed Clifford
representation and exact exterior-algebra engine without rerunning its tests.
"""
from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
from collections import defaultdict
import json
import numpy as np
import sympy as sp

source=Path(__file__).with_name('kk-principal-vertex.py').read_text()
exec(compile(source[:source.index('cases={')], 'kk-principal-vertex.py:engine', 'exec'))

E5=tuple(range(5)); S5=tuple(range(5,10)); pairs=list(combinations(range(10),2))

def set_riemann(out,a,b,c,d,v):
    if not v:return
    for i,j,sgn in [(a,b,1),(b,a,-1)]:
        for k,l,ss in [(c,d,1),(d,c,-1)]:
            for inds in [(i,j,k,l),(k,l,i,j)]:
                val=sgn*ss*v
                if inds in out: assert out[inds]==val,(inds,out[inds],val)
                out[inds]=val

def bg_entry(a,b,c,d,X):
    if all(i<5 for i in (a,b,c,d)):
        v=-(int(a==c)*int(b==d)-int(a==d)*int(b==c))*eta[a]*eta[b]
        if a!=b and c!=d and {a,b}=={c,d}:
            sign=(1 if a<b else -1)*(1 if c<d else -1)
            v+=sign*X*C0diag[(min(a,b),max(a,b))]
        return v
    if all(i>=5 for i in (a,b,c,d)):
        return int(a==c)*int(b==d)-int(a==d)*int(b==c)
    return 0

def linear_riemann(q,dq,ddq,Y,v,S,X):
    out={}; H=6*Y*np.eye(5)+S
    for a,b in combinations(E5,2):
        for c,d in combinations(E5,2):
            val=-1.5*Y*(int(a==d)*eta[a]*ddq[b,c]+int(b==c)*eta[b]*ddq[a,d]
                       -int(a==c)*eta[a]*ddq[b,d]-int(b==d)*eta[b]*ddq[a,c])
            val+=3*q*Y*bg_entry(a,b,c,d,X)
            set_riemann(out,a,b,c,d,val)
    for a,b in combinations(S5,2):
        for c,d in combinations(S5,2):
            aa,bb,cc,dd=[i-5 for i in (a,b,c,d)]
            val=q*(3*(int(a==d)*S[bb,cc]+int(b==c)*S[aa,dd]
                         -int(a==c)*S[bb,dd]-int(b==d)*S[aa,cc])
                   -6*Y*bg_entry(a,b,c,d,X))
            set_riemann(out,a,b,c,d,val)
    for a,b in combinations(E5,2):
        for c in E5:
            for d in S5:
                val=-1.5*v[d-5]*(int(b==c)*eta[b]*dq[a]-int(a==c)*eta[a]*dq[b])
                set_riemann(out,a,b,c,d,val)
    for a in E5:
        for b in S5:
            for c in E5:
                for d in S5:
                    val=1.5*q*int(a==c)*eta[a]*S[b-5,d-5]-.5*ddq[a,c]*H[b-5,d-5]
                    set_riemann(out,a,b,c,d,val)
    for a in E5:
        for b in S5:
            for c,d in combinations(S5,2):
                val=2.5*dq[a]*(v[d-5]*int(b==c)-v[c-5]*int(b==d))
                set_riemann(out,a,b,c,d,val)
    return {(a,b,c,d):out.get((a,b,c,d),0) for a,b in pairs for c,d in pairs if out.get((a,b,c,d),0)}

def f0(inds):
    if len(set(inds))<5:return 0
    if set(inds)==set(E5) or set(inds)==set(S5):return 4*parity(inds)
    return 0

def f1dict(q,dq,Y,v):
    out=delta_five(dq,v)
    out[E5]=24*q*Y;out[S5]=24*q*Y
    return {i:c for i,c in out.items() if c}

def form_value(dic,inds):
    if len(set(inds))<len(inds):return 0
    return parity(inds)*dic.get(tuple(sorted(inds)),0)

def dF1dict(q,dq,ddq,Y,v,S):
    H=6*Y*np.eye(5)+S
    out={}
    for M in range(10):
        for inds in combinations(range(10),5):
            ext=[i for i in inds if i<5]; inte=[i for i in inds if i>=5]
            val=0
            if len(ext)==5 or len(inte)==5:
                val=24*(dq[M]*Y if M<5 else q*v[M-5])
            elif len(ext)==4:
                a=inte[0]-5; lam=next(i for i in E5 if i not in ext)
                eps=parity(ext+[lam])
                if M<5:
                    val=2*v[a]*eps*eta[lam]*(ddq[M,lam]+3*q*int(M==lam)*eta[M])
                else:
                    val=2*(S[M-5,a]+H[M-5,a])*eps*eta[lam]*dq[lam]
            elif len(ext)==1:
                mu=ext[0]; e=next(i for i in S5 if i not in inte)
                eps=parity(inte+[e])
                if M<5:
                    val=-2*(ddq[M,mu]+3*q*int(M==mu)*eta[M])*v[e-5]*eps
                else:
                    val=-2*dq[mu]*(S[M-5,e-5]+H[M-5,e-5])*eps
            if val:out[M,inds]=val
    return out

def derivative_flux_form(dF):
    out=defaultdict(complex)
    for (M,inds),val in dF.items():
        for pair in combinations(inds,2):
            tri=tuple(x for x in inds if x not in pair)
            add_pair(out,(M,*pair),tri,1j*val*parity(pair+tri))
    return out

def algebraic_flux_form(f1):
    out=defaultdict(complex)
    for pair in pairs:
        J=tuple(x for x in E5 if x not in pair) if set(pair)<=set(E5) else (tuple(x for x in S5 if x not in pair) if set(pair)<=set(S5) else ())
        if not J:continue
        back=f0(J+pair)
        for inds,val in f1.items():
            if not set(pair)<=set(inds):continue
            I=tuple(x for x in inds if x not in pair)
            add_pair(out,I,J,1.5*eta[pair[0]]*eta[pair[1]]*back*val*parity(I+pair))
    return out

def full_components(q,dq,ddq,Y,v,S,X):
    R=curvature_form(linear_riemann(q,dq,ddq,Y,v,S,X))
    DF=derivative_flux_form(dF1dict(q,dq,ddq,Y,v,S))
    FF=algebraic_flux_form(f1dict(q,dq,Y,v))
    return R,DF,FF

def integer_poly_sum(*parts):
    out=defaultdict(complex)
    for p in parts:poly_add(out,p)
    return round_gaussian(out)

def qq_value(*parts):
    sq=square_exact(integer_poly_sum(*parts))
    result=top_exact(Q02,sq)
    assert result[1]==0,result
    return F(180*6*result[0],base[0])

def check_linear(q,dq,ddq,Y,v,S,X):
    assert sum(eta[a]*ddq[a,a] for a in E5)==-3*q
    assert np.trace(S)==-21*Y
    R=linear_riemann(q,dq,ddq,Y,v,S,X)
    def re(a,b,c,d):
        if a==b or c==d:return 0
        return (1 if a<b else -1)*(1 if c<d else -1)*R.get((min(a,b),max(a,b),min(c,d),max(c,d)),0)
    f1=f1dict(q,dq,Y,v)
    for inds in combinations(range(10),5):
        comp=tuple(i for i in range(10) if i not in inds)
        star=parity(inds+comp)*np.prod([eta[i] for i in comp])*f1.get(comp,0)
        assert star==f1.get(inds,0),(inds,star,f1.get(inds,0))
    for a in range(10):
        for b in range(10):
            ric=sum(eta[c]*re(c,a,c,b) for c in range(10))
            stress=0
            for inds in combinations(range(10),4):
                metric=np.prod([eta[i] for i in inds])
                stress+=metric*(f0((a,*inds))*form_value(f1,(b,*inds))+form_value(f1,(a,*inds))*f0((b,*inds)))
            stress=stress/4 # 4! / 96
            assert ric==stress,(a,b,ric,stress)

harmonic_data=[
(F(0),1,0,np.array([-3,0,0,0,0]),np.zeros((5,5))),
(F(3,5),125,-9,np.array([564,0,0,0,0]),np.diag([1881,-423,-423,-423,-423])),
(F(4,5),125,212,np.array([927,0,0,0,0]),np.diag([492,-1236,-1236,-1236,-1236])),
(F(1),1,5,np.zeros(5),-21*np.eye(5))]

# One nontrivial complete linear Einstein and self-duality check.
q=1;dq=np.array([2,3,4,5,6]);ddq=np.diag([7,1,1,1,1]);ddq[0,1]=ddq[1,0]=2
_,scale,Y,v,S=harmonic_data[1]
check_linear(q,dq,ddq,Y,v,S,2)
print('Full linear Einstein and self-duality checks passed.',flush=True)
R,DF,FF=full_components(q,dq,ddq,Y,v,S,2)
print('Generic Q1 component sizes',[len(integer_poly_sum(p)) for p in (R,DF,FF)],flush=True)
print('Generic QQ contributions',qq_value(R),qq_value(DF,FF),qq_value(R,DF,FF),flush=True)

tnodes=[sp.Rational(t.numerator,t.denominator)**2 for t,*_ in harmonic_data]
mat=sp.Matrix([[t**j for t in tnodes] for j in range(4)])
weights=list(mat.inv()*sp.Matrix([1,sp.Rational(1,6),sp.Rational(1,16),sp.Rational(1,32)]))
weights=[F(int(w.p),int(w.q)) for w in weights]
print('Exact harmonic integration weights',weights,flush=True)

def angular_values(q,dq,ddq,X):
    totals=[F(0),F(0),F(0)]
    for weight,(_,scale,Y,v,S) in zip(weights,harmonic_data):
        R,DF,FF=full_components(q,dq,ddq,Y,v,S,X)
        assert not integer_poly_sum(FF),'Unexpected projected algebraic flux term'
        r=qq_value(R);f=qq_value(DF);both=qq_value(R,DF)
        assert both==r+f,'Unexpected odd-flux cross term'
        for j,val in enumerate([r,f,both]):totals[j]+=2*weight*val/(scale*scale)
    return totals

zero=np.zeros((5,5));zg=np.zeros(5)
qjet=np.diag([1.5,-1.5,0,0,0]);bjet=np.diag([1.5,-1.5,1,1,1])
u=np.diag([1,1,0,0,0]);vjet=np.diag([0,0,1,-1,0]);cross=np.zeros((5,5));cross[0,2]=cross[2,0]=1
jet_cases={
'q':(1,zg,qjet),
'B':(0,zg,bjet),
'q+B':(1,zg,qjet+bjet),
'U':(0,zg,u),
'V':(0,zg,vjet),
'W':(0,zg,cross),
'g_parallel':(0,np.array([0,1,0,0,0]),zero),
'g_spatial':(0,np.array([0,0,1,0,0]),zero),
}
all_results={}
for X in [0,1,-1]:
    results={name:angular_values(*data,X) for name,data in jet_cases.items()}
    coeffs=[]
    for part in range(3):
        vals={name:val[part] for name,val in results.items()}
        coeffs.append({'q2':vals['q'],'qB':(vals['q+B']-vals['q']-vals['B'])/3,
                       'B2':vals['B']/9,'U':vals['U']/2,'V':vals['V']/2,'W':-vals['W'],
                       'g_parallel':vals['g_parallel'],'g_spatial':vals['g_spatial']})
    all_results[X]=coeffs
    print('X',X, [{k:str(v) for k,v in c.items()} for c in coeffs],flush=True)
Path(__file__).with_suffix('.json').write_text(json.dumps({str(X):[{k:str(v) for k,v in c.items()} for c in coef] for X,coef in all_results.items()},indent=2)+'\n')

# Differential identities of the complete linear five-form, beyond principal order.
for _,scale,Y,v,S in harmonic_data:
    dF=dF1dict(q,dq,ddq,Y,v,S)
    for M in range(10):
        for inds in combinations(range(10),5):
            comp=tuple(i for i in range(10) if i not in inds)
            star=parity(inds+comp)*np.prod([eta[i] for i in comp])*dF.get((M,comp),0)
            assert star==dF.get((M,inds),0)
    for six in combinations(range(10),6):
        value=sum((-1)**j*dF.get((six[j],six[:j]+six[j+1:]),0) for j in range(6))
        assert value==0,('linear Bianchi',six,value)
print('Complete derivative five-form self-duality and Bianchi checks passed.',flush=True)
