# /// script
# dependencies = ["numpy>=2.0"]
# ///

"""All-unraised first-massive RR / two constant-RR scalar kernel.

BMP arXiv:1311.7461 Appendix A and C defines the massive vertices.
The four-spin correlator is Hartl--Schlotterer arXiv:1011.1249 Eq.(6.1).
The current-descendant Ward identity retains its central and Lie terms.
Positions are (massive bra infinity, background 1, background z, ket 0).
All vertices have picture (-1/2,-1/2); there is no background PCO.

alpha'=4 and m=1. The output uses the common reduced-trace convention
of mixed-nsns-scalar-block.md. Relative to literal BMP RR kets in the
CCY bracket, each canonical external RR ket contributes 1/2; the two
supply 1/4. The remaining overall radial/analytic-bra phase is matched
consistently with the same-null NSNS convention. The separately computed
on-shell residue 16*zeta_B^2 then checks the reduced log residue 32.

All arrays are dyadic Gaussian rationals. Scaling by 128 before the
closed contraction makes it exact Gaussian-integer arithmetic in bounded
complex128 entries; explicit integer and range checks are retained.
"""
import contextlib,io,runpy,time
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
 d=runpy.run_path(str(Path(__file__).with_name('konishi-flux-mixing.py')))
g=d['gamma']; C=d['charge']; Cd=d['charge_dagger']; chir=d['chirality']; P=d['positive']; H=d['H']; refl=d['reflection']; I=d['identity']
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



# Closed tensor contraction. Rows of each polarization are right-moving
# vector-spinor indices; columns are left-moving ones.
A=g[1]@g[2]@g[3]@g[4]
fplus=ch(Cd@(1j*(g[0]+g[9])@A))
fminus=ch(Cd@(1j*(g[0]-g[9])@A))
T=d['TM9_positive'][:,:,pos,:][:,:,:,pos].transpose(0,2,1,3).reshape(144,144)
Cs=coef.reshape(4,144,16,16,144)*128
assert np.array_equal(Cs.real,np.rint(Cs.real))
assert np.array_equal(Cs.imag,np.rint(Cs.imag))
G=np.zeros((4,4),complex)
# Opposite incoming massive momentum changes the analytic bra tensor sign.
for p in range(4):
 Y=np.einsum('ij,jbcd->ibcd',-T,Cs[p],optimize=True)
 Y=np.einsum('ij,ajcd->aicd',fplus,Y,optimize=True)
 Y=np.einsum('ij,abjd->abid',fminus,Y,optimize=True)
 Y=np.einsum('ij,abcj->abci',T,Y,optimize=True)
 for q in range(4):
  G[p,q]=np.einsum('abcd,abcd->',Y,Cs[q],optimize=True)
assert np.array_equal(G.real,np.rint(G.real))
assert np.count_nonzero(G.imag)==0
assert np.max(np.abs(G))<2**50
# 81 from the two vector-spinor projectors, 128^2 from integer scaling,
# 128 from the two unit massive RR polarizations, 2 from null gamma units.
raw=[[Fraction(int(value.real),81*4194304) for value in row] for row in G]
reduced=[[-value/4 for value in row] for row in raw]
expected=[
 [Fraction(64,9),Fraction(-22,9),Fraction(2,81),Fraction(0)],
 [Fraction(-22,9),Fraction(32),Fraction(-22,9),Fraction(0)],
 [Fraction(2,81),Fraction(-22,9),Fraction(64,9),Fraction(0)],
 [Fraction(0)]*4,
]
assert reduced==expected
assert reduced[1][1]==2*16 # independent complete cubic residue
print(json.dumps({
 'basis':['1','1/z','1/z^2','1/(z-1)'],
 'reduced_kernel_matrix_divided_by_m_squared':[[str(x) for x in row] for row in reduced],
 'radial_coefficients':['64/9','32','64/9'],
 'log_residues_divided_by_m_squared':{'zero':'32','one':'0','infinity':'32'},
 'round_hadamard_finite_part':'0',
 'background_picture_changes':0,
},indent=2))
