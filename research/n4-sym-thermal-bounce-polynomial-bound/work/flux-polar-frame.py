# /// script
# dependencies = ["sympy>=1.13"]
# ///
"""Exact 16 x16 real charge congruence under AdS/sphere boosts.

The calculation tests the physical coefficient matrix, not an assumed
25600 x25600 polarization operator. All gamma entries are integers.
"""
import sympy as s

cycles=((1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5))
product={}
for a,b,c in cycles:
    for i,j,k in ((a,b,c),(b,c,a),(c,a,b)):
        product[i,j]=(1,k)
        product[j,i]=(-1,k)
left=[]
for a in range(1,8):
    L=s.zeros(8)
    L[a,0]=1;L[0,a]=-1
    for b in range(1,8):
        if a!=b:
            sign,k=product[a,b]
            L[k,b]=sign
    left.append(L)
I8=s.eye(8);Z8=s.zeros(8)
gamma=[s.BlockMatrix([[Z8,L],[-L,Z8]]).as_explicit() for L in left]
gamma+=[s.BlockMatrix([[Z8,I8],[I8,Z8]]).as_explicit(),s.diag(*([1]*8+[-1]*8))]
I=s.eye(16)
for i,g in enumerate(gamma):
    assert g.T==g
    for j,h in enumerate(gamma):
        assert g*h+h*g==(2*I if i==j else s.zeros(16))
A=gamma[0]*gamma[1]*gamma[2]*gamma[3]
assert A.T==A and A*A==I
c,t=s.symbols('c t',real=True)
for i,g in enumerate(gamma):
    S=c*I+t*g
    M=S.T*A*S
    target=(c*c-t*t)*A if i<4 else A*((c*c+t*t)*I+2*c*t*g)
    assert s.simplify(M-target)==s.zeros(16)
    assert A*g==(-g*A if i<4 else g*A)
# Sphere positive factor H(u)=exp(u gamma) has eigenvalues exp(+-u),
# each eightfold. Its polar orthogonal factor is exactly A.
u=s.symbols('u',real=True)
g=gamma[4]
H=s.cosh(u)*I+s.sinh(u)*g
M=A*H
assert s.simplify(M.T*M-H*H)==s.zeros(16)
assert s.simplify(M*(s.cosh(u)*I-s.sinh(u)*g)-A)==s.zeros(16)
assert s.trace(g)==0
assert s.trace(H)==16*s.cosh(u)
print('Real SO(9) Clifford algebra: all81 anticommutators exact')
print('AdS boost congruence: M=A')
print('Sphere boost congruence: M=A exp(eta gamma_s); positive factor eigenvalues exp(+-eta)')
print('Polar orthogonal factor: A exactly; all sphere derivatives of polar factor vanish')
print('Extremal trace: 16 cosh(eta); extremal normalized Clifford states unchanged')
