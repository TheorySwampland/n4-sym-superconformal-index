# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""Intrinsic left-preimage source difference, before CM/ghost completion.

Computes only the new A_L B_R minus canonically converted B_L B_R
source: full-current boost difference, A-sector tidal term, and the
same-chirality connection's A/B sign difference. No earlier full source
or four-point calculation is imported or rerun.
"""
from fractions import Fraction as F
from itertools import combinations
import json
import numpy as np

I2=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]],complex)
Z=np.diag([1,-1]).astype(complex)
def kron(items):
    a=np.ones((1,1),complex)
    for b in items:
        a=np.kron(a,b)
    return a
E=[kron([Z]*n+[s]+[I2]*(4-n)) for n in range(5) for s in (X,Y)]
g=[1j*E[9],*E[:9]]
I=np.eye(32,dtype=complex)
C=g[0]@g[2]@g[4]@g[6]@g[8]
chi=g[0]
for a in range(1,10):
    chi=chi@g[a]
pos=np.flatnonzero(np.diag(chi).real==1)
H=1j*g[0]@g[1]@g[2]@g[3]@g[4]
r=(-1,)*4+(1,)*5
T=np.zeros((10,16,10,16),complex)
for i in range(1,10):
    for j in range(1,10):
        block=r[i-1]*C.conj().T@H@(9*int(i==j)*I-g[i]@g[j])
        T[i,:,j,:]=block[np.ix_(pos,pos)]

def current_data(a,b):
    vector=np.zeros((10,10),complex)
    if a==0:
        vector[0,b]=vector[b,0]=1
        spin=(g[0]@g[b])[np.ix_(pos,pos)].T
    else:
        vector[a,b]=1;vector[b,a]=-1
        spin=(-(g[a]@g[b]))[np.ix_(pos,pos)].T
    return vector,spin

def right2(U,a,b):
    vector,spin=current_data(a,b)
    return 2*np.einsum('ij,kajb->kaib',vector,U)+np.einsum('ab,icjb->icja',spin,U)

def spin_left2(U,i):
    spin=current_data(0,i)[1]
    return np.einsum('ab,ibjc->iajc',spin,U)

def exact(U):
    assert np.max(np.abs(U))<2**50
    assert np.array_equal(U.real,np.rint(U.real))
    assert np.array_equal(U.imag,np.rint(U.imag))
    return U

def inner(U,V):
    exact(U);exact(V)
    u=np.rint(U.real).astype(np.int64).ravel();ui=np.rint(U.imag).astype(np.int64).ravel()
    v=np.rint(V.real).astype(np.int64).ravel();vi=np.rint(V.imag).astype(np.int64).ravel()
    real=sum(int(a)*int(b)+int(c)*int(d) for a,b,c,d in zip(u,v,ui,vi))
    imaginary=sum(int(a)*int(d)-int(c)*int(b) for a,b,c,d in zip(u,v,ui,vi))
    assert imaginary==0
    return real

Tflat=T.reshape(160,160)
PL9=exact(Tflat@Tflat.conj().T/9)
PR9=exact(Tflat.conj().T@Tflat/9)
norm=inner(T,T)
def project81(U):
    return exact(PL9@U.reshape(160,160)@PR9).reshape(T.shape)

# -2 J_A,L J_B,R minus -2 J_B,L J_B,R, only AdS boost terms:
# J_A,L-J_B,L=-2 K_spin,L; two doubled matrices cancel the factor4.
current=sum(spin_left2(right2(T,0,i),i) for i in range(1,5))
tidal35=np.zeros_like(T)
connection5=np.zeros_like(T)
for i in range(1,10):
    ji=1 if i<=4 else -1
    tidal35[i]=2*(ji+29)*T[i]
    connection5[i]=-(9+ji)*T[i]
raw35=35*current+tidal35+7*connection5
images={'current':(project81(current),81),
        'tidal':(project81(tidal35),35*81),
        'same_connection':(project81(connection5),5*81),
        'sum':(project81(raw35),35*81)}

def stats(U,den):
    scalar=F(inner(T,U),den*norm)
    norm2=F(inner(U,U),den*den*norm)
    return {'scalar_over_k':str(scalar),'norm_squared_over_k_squared':str(norm2),
            'off_scalar_norm_squared_over_k_squared':str(norm2-scalar*scalar)}
output={name:stats(U,den) for name,(U,den) in images.items()}
assert F(output['current']['scalar_over_k'])==-F(308,81)
assert F(output['tidal']['scalar_over_k'])==F(104,63)
assert F(output['same_connection']['scalar_over_k'])==-F(16,9)
assert F(output['sum']['scalar_over_k'])==-F(2228,567)

# Extract the three paired invariant channel multipliers of the new source.
def chiral2(a,b):
    vector,spin=current_data(a,b)
    return 2*np.kron(vector,np.eye(16))+np.kron(np.eye(10),spin)
I160=np.eye(160,dtype=complex)
CA4=-sum(chiral2(a,b)@chiral2(a,b) for a,b in combinations(range(1,5),2))
CS4=-sum(chiral2(a,b)@chiral2(a,b) for a,b in combinations(range(5,10),2))
EA720=exact(5*(CA4-6*I160)@PL9)
ES720=exact(4*(CS4-10*I160)@PL9)
E0720=80*PL9-EA720-ES720
channel={}
for name,enum in [('A',EA720),('S',ES720),('0',E0720)]:
    basis=exact(enum@Tflat).reshape(T.shape)
    norm_basis=inner(basis,basis)
    channel[name]={key:str(F(720*inner(basis,U),den*norm_basis))
                   for key,(U,den) in images.items()}
# Full reconstruction uses one common rational denominator and compares
# every projected coefficient, not only scalar expectation values.
import math
coeff=[F(channel[name]['sum']) for name in ('A','S','0')]
common=math.lcm(*(value.denominator for value in coeff))
reconstructed=sum((common*c.numerator//c.denominator)*(enum@Tflat)
                  for c,enum in zip(coeff,(EA720,ES720,E0720)))
U,den=images['sum']
assert np.array_equal(720*common*U.reshape(160,160),den*reconstructed)
print(json.dumps({'scope':'Intrinsic left-preimage difference only; not the complete Ward amplitude',
                  'contribution':output,'paired_invariant_multiplier_over_k':channel,
                  'full_projected_coefficient_reconstruction':True},indent=2))
