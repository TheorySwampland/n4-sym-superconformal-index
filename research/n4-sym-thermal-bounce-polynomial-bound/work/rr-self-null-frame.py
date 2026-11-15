# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""New self-null rotation/boost trace and fixed-energy frame conversion.

Only the previously uncomputed J^{i9} J^{0i} overlap is evaluated here.
Previously established diagonal boost Hessians enter as exact inputs.
The current acts on ket coefficients; the fixed rest dual selects BB.
All Clifford entries and traces below are exact Gaussian integers after
using twice each spin generator.
"""
from fractions import Fraction as F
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

def current2(U,vector,spin2):
    """Twice the closed current, acting on both chiral ket factors."""
    return (2*np.einsum('ij,jakb->iakb',vector,U)
            +2*np.einsum('ij,kajb->kaib',vector,U)
            +np.einsum('ab,ibjc->iajc',spin2,U)
            +np.einsum('ab,icjb->icja',spin2,U))

cross=[]
for i in range(1,9):
    boost_vector=np.zeros((10,10));boost_vector[0,i]=boost_vector[i,0]=1
    rotation_vector=np.zeros((10,10));rotation_vector[i,9]=1;rotation_vector[9,i]=-1
    # Invariant rest Gamma0 intertwining reverses the spin boost and
    # preserves spatial rotations. Transpose accounts for ket coefficients.
    boost_spin2=(g[0]@g[i])[np.ix_(pos,pos)].T
    rotation_spin2=(-(g[i]@g[9]))[np.ix_(pos,pos)].T
    ket1=current2(T,boost_vector,boost_spin2)
    ket2=current2(ket1,rotation_vector,rotation_spin2)
    value=np.vdot(T,ket2)
    assert value==0
    cross.append(0)

sum_h=4*F(20,81)+4*F(97,81)
canonical_radial_degree=1
raw_radial_degree=3
principal_can=-(sum_h-8*canonical_radial_degree)/2
principal_raw=-(sum_h-8*raw_radial_degree)/2
spin=sum_h
scalar_gram=F(-8)
assert principal_raw+scalar_gram==principal_can
assert principal_can+spin==F(62,9)
print(json.dumps({'rotation_boost_overlap':cross,
                  'transverse_sum_h':str(sum_h),
                  'raw_principal_divided_by_mu_squared':str(principal_raw),
                  'scalar_gram_divided_by_mu_squared':str(scalar_gram),
                  'canonical_principal_divided_by_mu_squared':str(principal_can),
                  'spin_transport_divided_by_mu_squared':str(spin),
                  'canonical_local_frame_divided_by_mu_squared':str(principal_can+spin),
                  'scope':'Each self-null representative in the specified radial G0-image frame; not a mass'},indent=2))
