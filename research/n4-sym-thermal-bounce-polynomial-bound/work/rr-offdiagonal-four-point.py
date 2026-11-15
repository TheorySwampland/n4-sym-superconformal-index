# /// script
# dependencies = ["numpy>=2.0"]
# ///

"""Off-diagonal W-R four-point kernel with two constant-RR insertions.

The chiral Ward tensor is inherited unchanged; the new calculation inserts
W70=2(C_A-C_S+2)R in the massive bra and retains the R ket.
Both mixed and full five-form backgrounds are evaluated.

BMP arXiv:1311.7461 Appendix A and C defines the massive vertices.
The four-spin correlator is Hartl--Schlotterer arXiv:1011.1249 Eq.(6.1).
The current-descendant Ward identity retains its central and Lie terms.
Positions are (massive bra infinity, background 1, background z, ket 0).
All vertices have picture (-1/2,-1/2); there is no background PCO.

alpha'=4 and m=1. The output uses the common reduced-trace convention
of mixed-nsns-scalar-block.md. Relative to literal BMP RR kets in the
CCY bracket, each canonical external RR ket contributes 1/2; the two
supply 1/4. The remaining overall radial/analytic-bra phase and normalization
are inherited from the completed diagonal component. The newly computed
off-diagonal logarithmic residues vanish in every channel.

All arrays are dyadic Gaussian rationals. Scaling by 128 before the
closed contraction makes it exact Gaussian-integer arithmetic in bounded
complex128 entries; explicit integer and range checks are retained.
"""
import time
from fractions import Fraction
import json
import numpy as np
I2=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
def kron(items):
 out=np.ones((1,1),complex)
 for item in items:out=np.kron(out,item)
 return out
E=[kron([Z]*n+[s]+[I2]*(4-n)) for n in range(5) for s in (X,Y)]
g=[1j*E[9],*E[:9]]
I=np.eye(32,dtype=complex)
C=g[0]@g[2]@g[4]@g[6]@g[8];Cd=C.conj().T
chir=g[0]
for a in range(1,10):chir=chir@g[a]
P=(I+chir)/2
H=1j*g[0]@g[1]@g[2]@g[3]@g[4]
refl=np.array([-1]*4+[1]*5)
pos=np.flatnonzero(np.diag(P).real==1)
assert len(pos)==16 and np.array_equal(P,np.diag(np.diag(P)))
def ch(M):return M[np.ix_(pos,pos)]
eta=np.array([-1]+[1]*9)
GM=[ch(x@C) for x in g]
T1=sum((eta[u]*np.einsum('ab,cd->abcd',GM[u],GM[u]) for u in range(10)))
T2=sum((eta[u]*np.einsum('ad,cb->abcd',GM[u],GM[u]) for u in range(10)))
KA=T1/2;KB=T2/2
# All even Clifford blades are monomial. Store their row permutations.
def mono(M):
 if not np.any(M):return None
 p=np.argmax(np.abs(M),axis=1);v=M[np.arange(16),p]
 assert np.count_nonzero(M)==16 and np.all(v!=0)
 return p,v

def act(op,X,axis):
 if op is None:return np.zeros_like(X)
 p,v=op;s=[1]*X.ndim;s[axis]=16
 return np.take(X,p,axis=axis)*v.reshape(s)

tmat={(j,q):ch(-(g[j]@g[q]-g[q]@g[j])/4) for j in range(1,10) for q in range(10)}
t={key:mono(v) for key,v in tmat.items()}
M1=[eta[q]*ch(-g[0]@g[q]) for q in range(10)];M4=[eta[q]*ch(g[0]@g[q]) for q in range(10)]
m1=[mono(x) for x in M1];m4=[mono(x) for x in M4]

def LR(X,j,which,first):
 # first=True gives bra-current sum with M1 on axis0, otherwise ket M4 axis3.
 out=np.zeros_like(X)
 for q in range(10):
  if t[j,q] is not None:
   y=act(t[j,q],X,which)
   out+=act(m1[q] if first else m4[q],y,0 if first else 3)
 return out

start=time.time()
R={(k,i,axis):LR(X,i,axis,False) for k,X in enumerate((KA,KB)) for i in range(1,10) for axis in (1,2)}

coef=np.zeros((4,9,16,16,16,9,16),complex)
for j in range(1,10):
 for i in range(1,10):
  vals=[]
  for k,X in enumerate((KA,KB)):
   a0=-LR(R[k,i,1],j,1,True)-LR(R[k,i,2],j,2,True)
   ap=-LR(R[k,i,1],j,2,True)
   am=-LR(R[k,i,2],j,1,True)
   # central term: M1_i M4_j -delta_ij sum_p eta_pp M1_p M4_p
   central=act(m1[i],act(m4[j],X,3),0)
   if i==j:
    for q in range(10):central-=eta[q]*act(m1[q],act(m4[q],X,3),0)
   # Lie bracket term: f t4 = -[t(j,p),t(i,q)] on index4.
   comm=np.zeros_like(X)
   for p in range(10):
    mat=np.zeros((16,16),complex)
    for q in range(10):
     mat-=M4[q]@(tmat[j,p]@tmat[i,q]-tmat[i,q]@tmat[j,p])
    if np.any(mat):
     # sums reduce to a monomial for fixed j,i,p.
     comm+=act(m1[p],act(mono(mat),X,3),0)
   vals.append((a0+central+comm,ap,am))
  a0a,apa,ama=vals[0];a0b,apb,amb=vals[1]
  coef[0,j-1,:,:,:,i-1,:]=(apa+apb)/16
  coef[1,j-1,:,:,:,i-1,:]=2*(i==j)*KA+(a0a-amb)/16
  coef[2,j-1,:,:,:,i-1,:]=ama/16
  coef[3,j-1,:,:,:,i-1,:]=2*(i==j)*KB+(a0b+apb+amb)/16



# New W70 = sqrt(70) W insertion. No earlier diagonal contraction rerun.
A=g[1]@g[2]@g[3]@g[4]
fplus=ch(Cd@(1j*(g[0]+g[9])@A))
fminus=ch(Cd@(1j*(g[0]-g[9])@A))
T=np.array([[ch(refl[i]*Cd@H@(9*int(i==j)*I-g[i+1]@g[j+1]))
             for j in range(9)] for i in range(9)]).transpose(0,2,1,3)
def left_current2(U,a,b):
 vector=np.zeros((9,9));vector[a-1,b-1]=1;vector[b-1,a-1]=-1
 spin=ch(-(g[a]@g[b])).T
 return 2*np.einsum('ij,jakb->iakb',vector,U)+np.einsum('ab,ibjc->iajc',spin,U)
from itertools import combinations
CA4T=-sum(left_current2(left_current2(T,a,b),a,b) for a,b in combinations(range(1,5),2))
CS4T=-sum(left_current2(left_current2(T,a,b),a,b) for a,b in combinations(range(5,10),2))
W70=(CA4T-CS4T)/2+4*T
assert np.vdot(T,W70)==0
assert np.vdot(W70,W70)==70*np.vdot(T,T)
assert np.array_equal(W70.real,np.rint(W70.real))
assert np.array_equal(W70.imag,np.rint(W70.imag))
T=T.reshape(144,144);W70=W70.reshape(144,144)
Cs=coef.reshape(4,144,16,16,144)*128
assert np.array_equal(Cs.real,np.rint(Cs.real))
assert np.array_equal(Cs.imag,np.rint(Cs.imag))
answer={}
for label,bg1,bg2 in [('mixed',fplus,fminus),('full',fplus+fminus,fplus+fminus)]:
 G=np.zeros((4,4),complex)
 for p in range(4):
  Y=np.einsum('ij,jbcd->ibcd',-W70,Cs[p],optimize=True)
  Y=np.einsum('ij,ajcd->aicd',bg1,Y,optimize=True)
  Y=np.einsum('ij,abjd->abid',bg2,Y,optimize=True)
  Y=np.einsum('ij,abcj->abci',T,Y,optimize=True)
  for q in range(4):G[p,q]=np.einsum('abcd,abcd->',Y,Cs[q],optimize=True)
 assert np.array_equal(G.real,np.rint(G.real))
 assert np.count_nonzero(G.imag)==0
 assert np.max(np.abs(G))<2**50
 # Same common reduced convention as mixed-rr-external; output numerator /sqrt70.
 M=[[-Fraction(int(value.real),4*81*4194304) for value in row] for row in G]
 finite_over_2pi=-M[0][3]-M[3][0]+M[2][3]+M[3][2]
 # Near z=0: coefficient of |z|^-2 is M11, plus expansion f3=-1-z-...;
 # z^-2 times conjugate f3 has no angular log; at infinity f3~z^-1+z^-2+... .
 residue_zero=M[1][1]
 residue_inf=M[1][1]+M[1][3]+M[3][1]+M[3][3]
 residue_one=M[3][3]
 answer[label]={'matrix_times_sqrt70_over_m2':[[str(x) for x in row] for row in M],
                'round_finite_times_sqrt70_over_2pi_m2':str(finite_over_2pi),
                'log_radial_residue_zero':str(residue_zero),
                'log_radial_residue_one':str(residue_one),
                'log_radial_residue_infinity':str(residue_inf)}
print(json.dumps(answer,indent=2))
