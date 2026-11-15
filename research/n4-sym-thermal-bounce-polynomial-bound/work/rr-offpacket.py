# /// script
# dependencies = ["numpy>=2.0"]
# ///
"""Historical retained-subset calculation: excludes the connection mode in same-chirality-connection.md.

Factorized rest RR raw-background image and its Spin(5) 14 component.

No closed-state 25600 x 25600 matrix is formed. Coefficients are 160 x160
matrices; doubled chiral currents have Gaussian-integer entries.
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
euclidean=[kron([Z]*n+[s]+[I2]*(4-n)) for n in range(5) for s in (X,Y)]
g=[1j*euclidean[9],*euclidean[:9]]
I=np.eye(32,dtype=complex)
C=g[0]@g[2]@g[4]@g[6]@g[8]
chi=g[0]
for a in range(1,10):
    chi=chi@g[a]
pos=np.flatnonzero(np.diag(chi).real==1)
H=1j*g[0]@g[1]@g[2]@g[3]@g[4]
reflection=(-1,)*4+(1,)*5
T=np.zeros((10,16,10,16),complex)
for i in range(1,10):
    for j in range(1,10):
        block=reflection[i-1]*C.conj().T@H@(9*int(i==j)*I-g[i]@g[j])
        T[i,:,j,:]=block[np.ix_(pos,pos)]

def matrices(a,b):
    vector=np.zeros((10,10),complex)
    if a==0:
        vector[0,b]=vector[b,0]=1
        spin=(g[0]@g[b])[np.ix_(pos,pos)].T
    else:
        vector[a,b]=1
        vector[b,a]=-1
        spin=(-(g[a]@g[b]))[np.ix_(pos,pos)].T
    return vector,spin

def left2(U,a,b):
    vector,spin=matrices(a,b)
    return 2*np.einsum('ij,jakb->iakb',vector,U)+np.einsum('ab,ibjc->iajc',spin,U)

def right2(U,a,b):
    vector,spin=matrices(a,b)
    return 2*np.einsum('ij,kajb->kaib',vector,U)+np.einsum('ab,icjb->icja',spin,U)

def total2(U,a,b):
    return left2(U,a,b)+right2(U,a,b)

def integer_array(U):
    assert np.max(np.abs(U))<2**50
    assert np.array_equal(U.real,np.rint(U.real))
    assert np.array_equal(U.imag,np.rint(U.imag))
    return U

def inner_integer(U,V):
    integer_array(U);integer_array(V)
    ur=np.rint(U.real).astype(np.int64).ravel();ui=np.rint(U.imag).astype(np.int64).ravel()
    vr=np.rint(V.real).astype(np.int64).ravel();vi=np.rint(V.imag).astype(np.int64).ravel()
    real=sum(int(a)*int(c)+int(b)*int(d) for a,b,c,d in zip(ur,ui,vr,vi))
    imag=sum(int(a)*int(d)-int(b)*int(c) for a,b,c,d in zip(ur,ui,vr,vi))
    assert imag==0
    return real

Tflat=T.reshape(160,160)
Pleft9=integer_array(Tflat@Tflat.conj().T/9)
Pright9=integer_array(Tflat.conj().T@Tflat/9)
assert np.array_equal(Pleft9@Pleft9,9*Pleft9)
assert np.array_equal(Pright9@Pright9,9*Pright9)
assert np.array_equal(Pleft9@Tflat,9*Tflat)
assert np.array_equal(Tflat@Pright9,9*Tflat)

def project81(U):
    return integer_array(Pleft9@U.reshape(160,160)@Pright9).reshape(T.shape)

norm_T=inner_integer(T,T)
boost_square={i:total2(total2(T,0,i),0,i) for i in range(1,10)}
# Equation-frame local CM/spin image, multiplied by 280/k.
frame280=sum((41 if i<=4 else 29)*boost_square[i] for i in range(1,9))
# Full Freund--Rubin intrinsic current: -2 boost_A +2 rotation_A -2 rotation_S.
intrinsic280=np.zeros_like(T)
for a,b in combinations(range(10),2):
    coeff=(-1 if a==0 and b<=4 else
           1 if 1<=a<b<=4 else
           -1 if 5<=a<b<=9 else 0)
    if coeff:
        intrinsic280+=140*coeff*left2(right2(T,a,b),a,b)

frame=project81(frame280)
intrinsic=project81(intrinsic280)
full=frame+intrinsic
den=280*81

def stats(U,denominator):
    scalar=F(inner_integer(T,U),denominator*norm_T)
    norm=F(inner_integer(U,U),denominator**2*norm_T)
    return scalar,norm,norm-scalar**2

frame_stats=stats(frame,den)
intrinsic_stats=stats(intrinsic,den)
full_stats=stats(full,den)
assert frame_stats[0]==F(346,135)
assert intrinsic_stats[0]==-F(170,81)
assert full_stats[0]==F(188,405)

# Product-invariant TT representative, with identical curvature.
frame_invariant280=40*sum(boost_square[i] for i in range(1,5))+28*sum(boost_square[i] for i in range(5,10))
full_invariant=project81(frame_invariant280+intrinsic280)
invariant_stats=stats(full_invariant,den)
assert invariant_stats[0]==F(488,567)
assert np.array_equal(3150*full_invariant,3249*intrinsic+9530*den*T)
for a,b in [*combinations(range(1,5),2),*combinations(range(5,10),2)]:
    assert np.count_nonzero(total2(full_invariant,a,b))==0

# Six multiplicity-free Spin(4) x Spin(5) scalar channels on the chiral128.
I160=np.eye(160,dtype=complex)
def chiral2(a,b):
    vector,spin=matrices(a,b)
    return 2*np.kron(vector,np.eye(16))+np.kron(np.eye(10),spin)

CA4=-sum(chiral2(a,b)@chiral2(a,b) for a,b in combinations(range(1,5),2))
CS4=-sum(chiral2(a,b)@chiral2(a,b) for a,b in combinations(range(5,10),2))
EA720=integer_array(5*(CA4-6*I160)@Pleft9)
ES720=integer_array(4*(CS4-10*I160)@Pleft9)
E0720=80*Pleft9-EA720-ES720
spin_reflection=(g[1]@g[2]@g[3]@g[4])[np.ix_(pos,pos)].T
chiral_reflection=np.kron(np.diag((1,)+reflection),spin_reflection)
channels=[]
channel_images=[]
for label,enum,rank in (('A',EA720,24),('S',ES720,32),('0',E0720,8)):
    for sign in (-1,1):
        projector1440=integer_array(enum@(I160+sign*chiral_reflection))
        assert np.trace(projector1440)==1440*rank
        assert np.array_equal(projector1440@projector1440,1440*projector1440)
        basis=integer_array(projector1440@Tflat).reshape(T.shape)
        norm_basis=inner_integer(basis,basis)
        assert F(norm_basis,1440**2*norm_T)==F(rank,128)
        coefficient=F(1440*inner_integer(basis,full_invariant),den*norm_basis)
        intrinsic_coefficient=F(1440*inner_integer(basis,intrinsic),den*norm_basis)
        channels.append({'sector':label,'reflection_sign':sign,'dimension':rank,
                         'full_multiplier_over_k':str(coefficient),
                         'intrinsic_multiplier_over_k':str(intrinsic_coefficient)})
        channel_images.append((coefficient,basis))

import math
common=math.lcm(*(c.denominator for c,basis in channel_images))
reconstructed=sum((common*c.numerator//c.denominator)*basis for c,basis in channel_images)
assert np.array_equal(1440*common*full_invariant,den*reconstructed)

# Spin(5) traceless rank-two part of the frame: -29/70 (K9²-ΣKs²/5).
q20=5*boost_square[9]-sum(boost_square[i] for i in range(5,10))
sector14=project81(-29*q20)
den14=70*20*81
sector14_stats=stats(sector14,den14)
assert sector14_stats[0]==0
assert inner_integer(intrinsic,sector14)==0
casimir4=-sum(total2(total2(sector14,a,b),a,b) for a,b in combinations(range(5,10),2))
assert np.array_equal(casimir4,40*sector14)
# The remainder is a Spin(5) singlet; denominators differ by exactly five.
singlet=5*full-sector14
for a,b in combinations(range(5,10),2):
    assert np.count_nonzero(total2(singlet,a,b))==0
for a,b in combinations(range(1,5),2):
    assert np.count_nonzero(total2(full,a,b))==0

print(json.dumps({
    'representation':'160 x160 coefficient matrix, chiral-factorized currents',
    'state_integer_norm':norm_T,
    'frame':dict(zip(('scalar_over_k','norm_squared_over_k2','offpacket_norm_squared_over_k2'),map(str,frame_stats))),
    'intrinsic':dict(zip(('scalar_over_k','norm_squared_over_k2','offpacket_norm_squared_over_k2'),map(str,intrinsic_stats))),
    'full_raw_background':dict(zip(('scalar_over_k','norm_squared_over_k2','offpacket_norm_squared_over_k2'),map(str,full_stats))),
    'spin5_14':{'casimir':10,'scalar_overlap':str(sector14_stats[0]),'norm_squared_over_k2':str(sector14_stats[1]),'intrinsic_overlap':0},
    'remaining_image':'Spin(4) x Spin(5) singlet',
    'product_invariant_gauge':dict(zip(('scalar_over_k','norm_squared_over_k2','offpacket_norm_squared_over_k2'),map(str,invariant_stats))),
    'invariant_channel':channels,
    'scope':'Raw RR metric background at rest in equation frame; no full SFT closure or mass claim'
},indent=2))
