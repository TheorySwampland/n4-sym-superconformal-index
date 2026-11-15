# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""New physical RR image from the same-chirality Y J nonzero-mode term.

The inverse-picture B dual selects the A->B conversion. Its coefficient
is D=diag(1_4,4/5_5) k in product TT gauge. This script evaluates that
new source after final physical projection, without rerunning a previous
background or four-point calculation.
"""
from fractions import Fraction as F
from itertools import combinations
import numpy as np
import json
I2=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex)
def kron(items):
 a=np.ones((1,1),complex)
 for b in items:a=np.kron(a,b)
 return a
e=[kron([Z]*n+[s]+[I2]*(4-n)) for n in range(5) for s in (X,Y)]
g=[1j*e[9],*e[:9]];I=np.eye(32,dtype=complex)
C=g[0]@g[2]@g[4]@g[6]@g[8]
chi=g[0]
for a in range(1,10):chi=chi@g[a]
pos=np.flatnonzero(np.diag(chi).real==1)
H=1j*g[0]@g[1]@g[2]@g[3]@g[4];r=(-1,)*4+(1,)*5
T=np.array([[r[i]*C.conj().T@H@(9*int(i==j)*I-g[i+1]@g[j+1])
             for j in range(9)] for i in range(9)])
T=T[:,:,pos,:][:,:,:,pos].transpose(0,2,1,3).reshape(144,144)
def integer(A):
 assert np.max(np.abs(A))<2**50
 assert np.array_equal(A.real,np.rint(A.real))
 assert np.array_equal(A.imag,np.rint(A.imag))
 return A

def inner(A,B):
 integer(A);integer(B)
 value=sum(complex(a).conjugate()*complex(b) for a,b in zip(A.ravel(),B.ravel()))
 assert value.imag==0 and value.real==round(value.real)
 return int(value.real)
Pleft9=integer(T@T.conj().T/9);Pright9=integer(T.conj().T@T/9)
D5=np.diag(np.repeat([5]*4+[4]*5,16))
source405=integer(Pleft9@(D5@T+T@D5)@Pright9)

def current2(a,b):
 v=np.zeros((9,9));v[a-1,b-1]=1;v[b-1,a-1]=-1
 spin=(-(g[a]@g[b]))[np.ix_(pos,pos)].T
 return 2*np.kron(v,np.eye(16))+np.kron(np.eye(9),spin)
CA4=-sum(current2(a,b)@current2(a,b) for a,b in combinations(range(1,5),2))
CS4=-sum(current2(a,b)@current2(a,b) for a,b in combinations(range(5,10),2))
W70=integer((CA4-CS4+8*np.eye(144))@T/2)
# W70 represents sqrt(70) W in the same normalization as T represents R.
assert np.array_equal(source405,720*T+9*W70)
norm=inner(T,T)
scalar=F(inner(T,source405),405*norm)
assert scalar==F(16,9)
# Chiral source multipliers from the exact subgroup projectors.
EA720=integer(5*(CA4-6*np.eye(144))@Pleft9)
ES720=integer(4*(CS4-10*np.eye(144))@Pleft9)
E0720=80*Pleft9-EA720-ES720
# Use integer-scaled projectors, with exact image identities.
for label,E720,mult in [('A',EA720,F(2)),('S',ES720,F(8,5)),('0',E0720,F(82,45))]:
 assert np.array_equal(mult.denominator*E720@source405,
                       405*mult.numerator*E720@T)
print(json.dumps({'physical_scalar_over_k':str(scalar),
 'W_coefficient_over_k':'sqrt(70)/45',
 'closed_channel_multiplier_over_k':{'A':'2','S':'8/5','0':'82/45'},
 'full_image_identity':'source405 = 720*T + 9*W70',
 'scope':'New same-chirality connection-mode contribution; not a complete BRST source'},indent=2))
