# /// script
# dependencies = ["numpy>=2.0", "sympy>=1.13"]
# ///
"""Complete product-invariant first-level constant-F5 map.

Nine NSNS invariant channels, six RR invariant channels. The actual BMP
44-RR and84-RR chiral tensors are contracted with finite projectors.
No closed 25600x25600 operator is formed and no prior script is run.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json, math, runpy
import numpy as np
import sympy as sp

basis = runpy.run_path(str(Path(__file__).with_name('ns-invariant-basis.py')))
ns_channels = basis['closed_scalar_channels']()
triples = basis['TRIPLES']
I2=np.eye(2,dtype=complex); X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex); Z=np.diag([1,-1]).astype(complex)
def kron(items):
 a=np.ones((1,1),complex)
 for b in items:a=np.kron(a,b)
 return a
e=[kron([Z]*n+[s]+[I2]*(4-n)) for n in range(5) for s in (X,Y)]
g=[1j*e[9],*e[:9]]; I=np.eye(32,dtype=complex)
C=g[0]@g[2]@g[4]@g[6]@g[8]; Cd=C.conj().T
chi=g[0]
for a in range(1,10):chi=chi@g[a]
pos=np.flatnonzero(np.diag(chi).real==1); P=(I+chi)/2
H=1j*g[0]@g[1]@g[2]@g[3]@g[4]; flux=Cd@H
reflection=(-1,)*4+(1,)*5
TM=np.array([[reflection[l]*Cd@H@(9*int(l==j)*I-g[l+1]@g[j+1])
              for j in range(9)] for l in range(9)])
TM=TM[:,:,pos,:][:,:,:,pos]
T=TM.transpose(0,2,1,3).reshape(144,144)

def integer(U):
 assert np.max(np.abs(U))<2**50
 assert np.array_equal(U.real,np.rint(U.real))
 assert np.array_equal(U.imag,np.rint(U.imag))
 return U

def reduce_scale(U,denominator):
 integer(U)
 common=denominator
 for x in np.rint(U.real).astype(np.int64).ravel():common=math.gcd(common,int(x))
 for x in np.rint(U.imag).astype(np.int64).ravel():common=math.gcd(common,int(x))
 return integer(U/common),denominator//common

def dot_exact(U,V):
 integer(U);integer(V)
 ur=np.rint(U.real).astype(np.int64).ravel();ui=np.rint(U.imag).astype(np.int64).ravel()
 vr=np.rint(V.real).astype(np.int64).ravel();vi=np.rint(V.imag).astype(np.int64).ravel()
 real=sum(int(a)*int(c)-int(b)*int(d) for a,b,c,d in zip(ur,ui,vr,vi))
 imag=sum(int(a)*int(d)+int(b)*int(c) for a,b,c,d in zip(ur,ui,vr,vi))
 assert imag==0
 return real

# Six physical RR projector images, in precisely the prior TM9 convention.
P9=integer(T@T.conj().T/9); I144=np.eye(144,dtype=complex)
def current2(a,b):
 v=np.zeros((9,9));v[a-1,b-1]=1;v[b-1,a-1]=-1
 s=(-(g[a]@g[b]))[np.ix_(pos,pos)].T
 return 2*np.kron(v,np.eye(16))+np.kron(np.eye(9),s)
CA4=-sum(current2(a,b)@current2(a,b) for a,b in combinations(range(1,5),2))
CS4=-sum(current2(a,b)@current2(a,b) for a,b in combinations(range(5,10),2))
EA=integer(5*(CA4-6*I144)@P9)
ES=integer(4*(CS4-10*I144)@P9)
E0=80*P9-EA-ES
R=np.kron(np.diag(reflection),(g[1]@g[2]@g[3]@g[4])[np.ix_(pos,pos)].T)
rr_channels=[]
for name,enum,dim in [('A',EA,24),('S',ES,32),('0',E0,8)]:
 for sign in (-1,1):
  coeff=integer(enum@(I144+sign*R)@T)
  coeff=coeff.reshape(9,16,9,16).transpose(0,2,1,3)
  coeff,den=reduce_scale(coeff,1440)
  rr_channels.append({'name':name,'sign':sign,'dimension':dim,'numerator':coeff,'denominator':den})

# Chiral tensors from BMP's two exact zero-background-momentum cubics.
U=[g[i]@C for i in range(1,10)]
Q44=np.array([[(U[k].T@P@flux@U[i])[np.ix_(pos,pos)] for k in range(9)] for i in range(9)])
forms=[]
for i,j,k in triples:
 forms.append({i:g[j+1]@g[k+1]@g[0]@C,
               j:g[k+1]@g[i+1]@g[0]@C,
               k:g[i+1]@g[j+1]@g[0]@C})
functionals=[]
for channel in ns_channels:
 N=channel['numerator']*channel['reflection']
 if channel['sector']==44:
  functional=np.einsum('ijkl,ikab->ljab',N,Q44,optimize=True)
  vertex_den=18
 else:
  functional=np.zeros((9,9,16,16),complex)
  for a,b in np.argwhere(N!=0):
   coefficient=int(N[a,b])
   for r,A in forms[a].items():
    for s,B in forms[b].items():
     functional[s,r]+=coefficient*(B.T@P@flux@A)[np.ix_(pos,pos)]
  vertex_den=36
 functional,den=reduce_scale(functional,channel['denominator']*vertex_den)
 functionals.append((functional,den))

# M_ja=L_ja/sqrt(d_NS,j*d_RR,a), with the common flux zeta stripped.
L=[]
for functional,den in functionals:
 L.append([F(-dot_exact(functional,rr['numerator']),den*rr['denominator']) for rr in rr_channels])
Lsp=sp.Matrix([[sp.Rational(x.numerator,x.denominator) for x in row] for row in L])
dns=[x['dimension'] for x in ns_channels];drr=[x['dimension'] for x in rr_channels]
FNR=sp.diag(*[sp.Rational(1,d) for d in dns])*Lsp
FRN=sp.diag(*[sp.Rational(1,d) for d in drr])*Lsp.T
assert FNR*sp.ones(6,1)==8*sp.ones(9,1)
assert FRN*sp.ones(9,1)==8*sp.ones(6,1)
D=sp.Matrix([21 if x['sector']==44 else -11 for x in ns_channels])
assert FRN*D==sp.zeros(6,1)
W=sp.Matrix([10,10,-8,-8,2,2])
VW=FNR*W
V2W=FRN*VW
rr_weight=sp.diag(*drr)/128;ns_weight=sp.diag(*dns)/128
assert (W.T*rr_weight*W)[0]==70
assert (sp.ones(6,1).T*rr_weight*W)[0]==0
norm_VW=(VW.T*ns_weight*VW)[0]/70
assert (sp.ones(9,1).T*ns_weight*VW)[0]==0
assert (D.T*ns_weight*VW)[0]==0
sector_derivative=sp.diag(*[-1 if channel['sector']==44 else 1 for channel in ns_channels])
derivative_B=FRN*sector_derivative*sp.ones(9,1)
assert derivative_B==sp.Rational(5,2)*sp.ones(6,1)
derivative_W_B=(W.T*rr_weight*derivative_B)[0]
state_correction_W_R=(W.T*rr_weight*FRN*sector_derivative*FNR*sp.ones(6,1))[0]
assert derivative_W_B==state_correction_W_R==0
C70=VW/4
C_sector_weight={sector:sum(sp.Rational(dns[j],128)*C70[j]**2/70
                           for j,channel in enumerate(ns_channels) if channel['sector']==sector)
                 for sector in (44,84)}
assert C_sector_weight=={44:sp.Rational(13,16),84:sp.Rational(3,16)}
G=FRN*FNR
krylov=[W]
while True:
 candidate=G*krylov[-1]
 if sp.Matrix.hstack(*krylov,candidate).rank()==len(krylov):break
 krylov.append(candidate)
 assert len(krylov)<=6
K=sp.Matrix.hstack(*krylov)
closure=K.gauss_jordan_solve(candidate)[0]
minimal_poly=sp.Symbol('x')**len(krylov)-sum(closure[j]*sp.Symbol('x')**j for j in range(len(krylov)))
full=sp.zeros(15)
full[:9,9:]=FNR;full[9:,:9]=FRN
out={
 'NS_channel':[{key:x[key] for key in ('sector','name','dimension','reflection')} for x in ns_channels],
 'RR_channel':[{key:x[key] for key in ('name','sign','dimension')} for x in rr_channels],
 'coupling_numerator_L':[[str(x) for x in row] for row in L],
 'normalization':'M_ja=L_ja/sqrt(dNS_j*dRR_a); common zeta stripped',
 'W70_RR_multiplier':list(map(str,W)),
 'V_W70_NS_multiplier':list(map(str,VW)),
 'V2_W70_RR_multiplier':list(map(str,V2W)),
 'norm_squared_VW_divided_by_zeta_squared':str(norm_VW),
 'C70_NS_multiplier':list(map(str,C70)),
 'C_sector_probability':{str(k):str(v) for k,v in C_sector_weight.items()},
 'radial_derivative_W_B':str(derivative_W_B),
 'kinematic_state_correction_W_R':str(state_correction_W_R),
 'RR_squared_flux_eigenvalue':{str(k):v for k,v in G.eigenvals().items()},
 'W_squared_flux_Krylov_dimension':len(krylov),
 'W_squared_flux_minimal_polynomial':str(sp.factor(minimal_poly)),
 'full_invariant_flux_eigenvalue':{str(k):v for k,v in full.eigenvals().items()},
}
print(json.dumps(out,indent=2))
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
