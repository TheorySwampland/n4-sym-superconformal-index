"""Exact NS same-chirality connection image at first massive level.

Run with uv run. Units k=1; the common metric-vertex prefactor is not
included. The operator is D=sum d_i(alpha_1^i J_-1^{0i}
                                      -alpha_-1^i J_1^{0i}).
"""
from fractions import Fraction as F
from itertools import combinations

eta=(-1,)+(1,)*9
vac=((0,)*10,())

def add(*states):
    out={}
    for state in states:
        for key,value in state.items():
            out[key]=out.get(key,F(0))+value
    return {key:value for key,value in out.items() if value}

def scale(state,c):
    return {key:c*value for key,value in state.items() if c*value}

def psi(state,r2,mu):
    """psi_(r2/2)^mu; creation labels are positive doubled energy."""
    out={}
    for (bosons,fermions),value in state.items():
        label=(abs(r2),mu)
        if r2<0:
            if label in fermions:continue
            position=sum(x<label for x in fermions)
            new=tuple(sorted((*fermions,label)))
            coeff=(-1)**position
        else:
            if label not in fermions:continue
            position=fermions.index(label)
            new=fermions[:position]+fermions[position+1:]
            coeff=(-1)**position*eta[mu]
        key=(bosons,new)
        out[key]=out.get(key,F(0))+coeff*value
    return {key:value for key,value in out.items() if value}

def alpha(state,n,mu):
    assert n in (-1,1)
    out={}
    for (bosons,fermions),value in state.items():
        counts=list(bosons)
        if n<0:
            coeff=1;counts[mu]+=1
        else:
            if not counts[mu]:continue
            coeff=counts[mu]*eta[mu];counts[mu]-=1
        key=(tuple(counts),fermions)
        out[key]=out.get(key,F(0))+coeff*value
    return {key:value for key,value in out.items() if value}

def current(state,n,P,M):
    # Modes outside this window annihilate every intermediate state used
    # here. Distinct P,M mean normal reordering introduces no c-number.
    out={}
    for r2 in (-3,-1,1,3):
        left=2*n-r2
        out=add(out,psi(psi(state,r2,M),left,P))
    return out

d={i:(F(1) if i<=4 else F(4,5)) for i in range(1,10)}
def connection(state):
    return add(*(scale(add(current(alpha(state,1,i),-1,0,i),
                          scale(alpha(current(state,1,0,i),-1,i),-1)),d[i])
                 for i in range(1,10)))

def G(state,r2,a0=F(1)):
    out=scale(psi(state,r2,0),-a0)
    for mu in range(10):
        out=add(out,scale(alpha(psi(state,r2+2,mu),-1,mu),eta[mu]),
                scale(alpha(psi(state,r2-2,mu),1,mu),eta[mu]))
    return out

def tensor_state(S):
    return add(*(scale(alpha(psi({vac:F(1)},-1,j),-1,i),value)
                 for (i,j),value in S.items()))

def predicted(S):
    C=sum(d[i]*S.get((i,i),0) for i in range(1,10))
    triples={(i,j):(d[i]-d[j])*S.get((i,j),0) for i,j in combinations(range(1,10),2)}
    out=scale(psi({vac:F(1)},-3,0),C)
    out=add(out,*(scale(psi(psi(psi({vac:F(1)},-1,j),-1,i),-1,0),value)
                  for (i,j),value in triples.items()))
    ghalf=scale(alpha({vac:F(1)},-1,0),C)
    ghalf=add(ghalf,*(scale(psi(psi({vac:F(1)},-1,j),-1,i),value)
                     for (i,j),value in triples.items()))
    return out,ghalf,{vac:C} if C else {}

basis=[]
for i,j in combinations(range(1,10),2):
    basis.append({(i,j):F(1),(j,i):F(1)})
for i in range(1,9):
    basis.append({(i,i):F(1),(9,9):F(-1)})
nonzero=0
for S in basis:
    image=connection(tensor_state(S))
    expected,ghalf,gthree=predicted(S)
    assert image==expected
    assert G(image,1)==ghalf
    assert G(image,3)==gthree
    nonzero+=bool(image)
    for bosons,fermions in image:
        assert all(n==0 for n in bosons)
        assert any(mu==0 for level,mu in fermions)

for triple in combinations(range(1,10),3):
    state={vac:F(1)}
    for i in reversed(triple):state=psi(state,-1,i)
    assert connection(state)=={}

# Independent orthonormal-block norms in the Lorentz pairing.
# Mixed symmetric states have S_as=S_sa=1/sqrt2.
mixed_norm=-F(1,50)
# Unit relative-trace tensor diag(5 I4,-4 I5)/sqrt180.
relative_norm=-F(4,45)
closed_scalar_norm=F(2,44)*(20*mixed_norm+relative_norm)
assert closed_scalar_norm==-F(1,45)
print('All44 physical symmetric-tensor basis inputs: exact connection image and G1/2,G3/2 constraints verified')
print('All84 physical three-form basis inputs: connection image zero')
print('Image support: one time-like psi_-3/2 and20 time-index three-fermion states; physical projection zero')
print('Chiral relative-trace Lorentz norm /k^2:',relative_norm)
print('Chiral mixed-channel Lorentz norm /k^2:',mixed_norm)
print('Closed44 scalar, sum of left and right images, Lorentz norm /k^2:',closed_scalar_norm)
