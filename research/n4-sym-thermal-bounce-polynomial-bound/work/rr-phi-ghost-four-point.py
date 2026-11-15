# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""New all-RR four-point test with dphi ground-state bra.

Both bra chiralities are c :dphi e^{-phi/2}: S_ground, at the first
massive momentum. Incoming RR is the canonical BMP first-level scalar.
Only one ket current descendant is needed on each chirality.
No earlier physical four-point calculation is imported or rerun.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
I2=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex)
def kron(items):
 out=np.ones((1,1),complex)
 for item in items:out=np.kron(out,item)
 return out
E=[kron([Z]*n+[s]+[I2]*(4-n)) for n in range(5) for s in (X,Y)]
g=[1j*E[9],*E[:9]];I=np.eye(32,dtype=complex)
C=g[0]@g[2]@g[4]@g[6]@g[8];Cd=C.conj().T
chir=g[0]
for a in range(1,10):chir=chir@g[a]
pos=np.flatnonzero(np.diag(chir).real==1)
ch=lambda M:M[np.ix_(pos,pos)]
eta=(-1,)+(1,)*9
A=g[1]@g[2]@g[3]@g[4];H=1j*g[0]@A
flux=ch(Cd@H)
GM=[ch(x@C) for x in g]
T1=sum(eta[u]*np.einsum('ab,cd->abcd',GM[u],GM[u]) for u in range(10))
T2=sum(eta[u]*np.einsum('ad,cb->abcd',GM[u],GM[u]) for u in range(10))
KA=T1/2;KB=T2/2

def mono(M):
 if not np.any(M):return None
 p=np.argmax(np.abs(M),axis=1);v=M[np.arange(16),p]
 assert np.count_nonzero(M)==16
 return p,v

def act(op,T,axis):
 if op is None:return np.zeros_like(T)
 p,v=op;shape=[1]*T.ndim;shape[axis]=16
 return np.take(T,p,axis=axis)*v.reshape(shape)

t={(j,q):mono(ch(-(g[j]@g[q]-g[q]@g[j])/4)) for j in range(1,10) for q in range(10)}
m={q:mono(eta[q]*ch(g[0]@g[q])) for q in range(10)}
def LR(T,j,axis):
 out=np.zeros_like(T)
 for q in range(10):
  if t[j,q] is not None:out+=act(m[q],act(t[j,q],T,axis),3)
 return out

coef=np.zeros((4,16,16,16,9,16),complex)
for j in range(1,10):
 a1=LR(KA,j,1);a2=LR(KA,j,2)
 b1=LR(KB,j,1);b2=LR(KB,j,2)
 # Original single-ket-current coefficients in f=(1,1/z,1/z²,1/(z-1)).
 c1=(a1-b2)/4;c2=a2/4;c3=(b1+b2)/4
 # Correct BPZ dphi ghost factor: -(1+z)/2 on this chirality.
 coef[0,:,:,:,j-1,:]=-(c1+c3)/2
 coef[1,:,:,:,j-1,:]=-(c1+c2)/2
 coef[2,:,:,:,j-1,:]=-c2/2
 coef[3,:,:,:,j-1,:]=-c3

reflection=(-1,)*4+(1,)*5
TM=np.array([[reflection[l]*Cd@H@(9*int(l==j)*I-g[l+1]@g[j+1])
              for j in range(9)] for l in range(9)])
T=TM[:,:,pos,:][:,:,:,pos].transpose(0,2,1,3).reshape(144,144)
scaled=coef.reshape(4,16,16,16,144)*64
assert np.array_equal(scaled.real,np.rint(scaled.real))
assert np.array_equal(scaled.imag,np.rint(scaled.imag))
G=np.zeros((4,4),complex)
for p in range(4):
 # Bra ground spin matrix is -flux/4; incoming unit RR is TM9/(9sqrt128).
 # The signs and normalization divisors are kept outside the integer contraction.
 out=np.einsum('ij,jbcd->ibcd',-flux,scaled[p],optimize=True)
 out=np.einsum('ij,ajcd->aicd',flux,out,optimize=True)
 out=np.einsum('ij,abjd->abid',flux,out,optimize=True)
 out=np.einsum('ij,abcj->abci',T,out,optimize=True)
 for q in range(4):G[p,q]=np.einsum('abcd,abcd->',out,scaled[q],optimize=True)
assert np.array_equal(G.real,np.rint(G.real))
assert np.count_nonzero(G.imag)==0
assert np.max(np.abs(G))<2**50
# Literal unitGamma0A source, normalized specified test and physical BMP ket:
# kernel = (1/sqrt2) f^T M fbar at alpha'=4,m=1.
M=[[F(int(value.real),64**2*288) for value in row] for row in G]
# Ksum source = sqrt2 * Gamma0A on each background doubles this kernel.
full=[[2*x for x in row] for row in M]
finite_over_pi_sqrt2=2*(-full[0][3]-full[3][0]+full[2][3]+full[3][2])
result={'basis':['1','1/z','1/z^2','1/(z-1)'],
 'specified_test':'Both chiral dphi ghost descendants; bra ground bispinor -Cdag iGamma01234/4',
 'incoming_state':'Canonical BMP R, TM9/(9sqrt128)',
 'unitGamma0_source_matrix_with_common_1_over_sqrt2':[[str(x) for x in row] for row in M],
 'Ksum_source_matrix_with_common_1_over_sqrt2':[[str(x) for x in row] for row in full],
 'round_finite_divided_by_pi_over_sqrt2':str(finite_over_pi_sqrt2),
 'scope':'Raw specified ghost-test correlator; no external physical RR pairing conversion or modified-source dictionary assumed'}
print(json.dumps(result,indent=2))
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
